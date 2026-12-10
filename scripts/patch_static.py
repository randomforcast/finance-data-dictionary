"""Convert the artifact index.html into a standalone static page that talks to /api (Cloudflare Pages Functions + D1)."""
import sys, re
p = sys.argv[1]
s = open(p, encoding="utf-8").read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f"expected {count} got {n}: {old[:80]!r}")
    s = s.replace(old, new)

s = re.sub(r'<meta name="claude:search" content="', '<meta name="description" content="', s, count=1)

# state
rep('db=null,me=null,user=null,isOwner=false,', 'db=null,isOwner=false,reports=[],recentCm=[],adminTok=localStorage.getItem("sfdh-admin")||"",')

# discussion box
old_cm = s[s.index('function cmHtml(id){'):s.index('// ---- Reports')]
new_cm = r'''function cmHtml(id){
 if(!db)return `<small>${esc(T("讨论区暂时不可用。","Discussion is unavailable right now."))}</small>`;
 const Lc=comments[id]||[];
 return `<small>${esc(T("讨论与使用经验","Discussion and usage notes"))} (${Lc.length})</small>`+Lc.map(c=>`<p>${esc(c.t)} <small>· ${esc(c.name||T("读者","Reader"))} · ${esc((c.ts||"").slice(0,10))}</small></p>`).join("")+`<input class="f" id="nm-${esc(id)}" maxlength="40" placeholder="${esc(T("署名（可选）","Name (optional)"))}" style="margin:4px 0;max-width:260px"><input id="hp-${esc(id)}" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true"><textarea id="ta-${esc(id)}" maxlength="1000" placeholder="${esc(T("分享使用经验、合并时踩过的坑、新的引用论文…（含链接的留言需审核后显示）","Share usage tips, merge pitfalls, papers that use it… (comments with links appear after review)"))}"></textarea><div class="acts"><button class="btn" data-post="${esc(id)}">${esc(T("发表","Post"))}</button> <small id="cmm-${esc(id)}"></small></div>`;
}
'''
s = s.replace(old_cm, new_cm)

# watchlist note
rep('esc(db?T("关注的数据集在更新日志中有新记录时，会在条目上标“有更新”。只在打开本页时提醒，不发邮件。","Watched datasets get an “Updated” badge when the changelog has a new record for them. Shown only when you open this page; no email."):T("登录 Claude 后打开本页才能保存关注。","Sign in to Claude and open this page to save a watchlist."))',
    'esc(T("关注的数据集在更新日志中有新记录时，会在条目上标“有更新”。关注列表只保存在你这台设备的浏览器里，不需要登录，也不发邮件。","Watched datasets get an “Updated” badge when the changelog has a new record for them. The watchlist is kept in this browser only: no sign-in, no email."))')
rep('if(db&&me){const d=D.changes', '{const d=D.changes')

# submit form fallback
rep('`<p class="empty">${esc(T("登录 Claude 并打开本页后可以提交。","Sign in to Claude and open this page to submit."))}</p>`',
    '`<p class="empty">${esc(T("提交功能暂时不可用，请稍后再试。","Submissions are unavailable right now. Please try again later."))}</p>`')

# submit(): replace server write
old_sub = s[s.index(' if(mySubs.length>=20)'):s.index('function pending()')]
new_sub = r''' if(allEntries().some(x=>x.url===s.url)||mySubs.some(x=>x.url===s.url))return msg.textContent=T("该链接已收录或已提交。","That link is already listed or submitted.");
 s.hp=($("#s-hp")||{}).value||"";
 try{const j=await api("/submit",{body:s});mySubs=mySubs.concat([{k:j.k,name:s.name,url:s.url,ts:new Date().toISOString()}]);localStorage.setItem("sfdh-subs",JSON.stringify(mySubs));msg.className="okm";msg.textContent=T("已提交，等待审核。谢谢！","Submitted for review. Thank you!");setTimeout(route,1500)}
 catch(err){msg.textContent=errTxt(err)}
}
function errTxt(e){const c=e&&e.message;return c==="rate"?T("今天提交次数太多，请明天再试。","Too many submissions today. Please try again tomorrow."):c==="dup"?T("该链接已收录或已提交。","That link is already listed or submitted."):c==="bad"?T("内容未通过检查，请核对链接和说明。","The submission did not pass checks. Please review the link and description."):T("提交失败，请稍后再试。","Could not submit. Please try again later.")}
'''
s = s.replace(old_sub, new_sub)
# honeypot in submit form
rep('<div><button class="btn pri" id="s-go">', '<input id="s-hp" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true"><div><button class="btn pri" id="s-go">')

# queue page: login form when not owner, plus reports & held comments
rep('if(!isOwner){$("#main").innerHTML=`<p class="empty">${esc(T("仅站长可见。","Owner only."))}</p>`;return}',
    'if(!isOwner){$("#main").innerHTML=`<h2>${esc(u("queue"))}</h2><p>${esc(T("站长登录：输入管理密码。","Owner sign-in: enter the admin password."))}</p><div class="form"><input class="f" type="password" id="adm-pw" autocomplete="current-password"><div><button class="btn pri" id="adm-go">${esc(T("登录","Sign in"))}</button> <span id="adm-msg" class="err"></span></div></div>`;return}')
rep(''' (approved.length?`<h4>${esc(T("已公开的社区条目","Published community entries"))}</h4>`+approved.map(a=>`<p>${esc(a.name)} <button class="btn" data-unpub="${esc(a.id)}">${esc(T("撤下","Take down"))}</button></p>`).join(""):"");''',
''' (reports.length?`<h4>${esc(T("链接问题报告","Link problem reports"))}</h4>`+reports.map(c=>`<p><a href="#data" data-goto="${esc(c.e)}">${esc(c.e)}</a> ${esc(c.t)} <small>· ${esc((c.ts||"").slice(0,10))}</small> <button class="btn" data-hidecm="${esc(c.id)}">${esc(T("已处理","Done"))}</button></p>`).join(""):"")+
 (recentCm.length?`<h4>${esc(T("最近留言（含待审核）","Recent comments (incl. held)"))}</h4>`+recentCm.map(c=>`<p>${c.status==="held"?`<span class="b c">${esc(T("待审核","Held"))}</span> `:""}<a href="#data" data-goto="${esc(c.e)}">${esc(c.e)}</a> ${esc(c.t)} <small>· ${esc(c.name||"")} · ${esc((c.ts||"").slice(0,10))}</small> ${c.status==="held"?`<button class="btn" data-showcm="${esc(c.id)}">${esc(T("公开","Publish"))}</button>`:""}<button class="btn" data-hidecm="${esc(c.id)}">${esc(T("删除","Delete"))}</button></p>`).join(""):"")+
 (approved.length?`<h4>${esc(T("已公开的社区条目","Published community entries"))}</h4>`+approved.map(a=>`<p>${esc(a.name)} <button class="btn" data-unpub="${esc(a.id)}">${esc(T("撤下","Take down"))}</button></p>`).join(""):"")+
 `<p><button class="btn" id="adm-out">${esc(T("退出站长登录","Sign out"))}</button></p>`;''')

old_dec = s[s.index('async function decide(k,ok){'):s.index('// ---- events')]
new_dec = r'''async function decide(k,ok){
 const s=queue.find(x=>x.k===k);if(!s)return;
 if(ok&&checkUrl(s.url))return;
 try{await api("/admin/decide",{body:{k,ok}});decisions[k]=ok?"ok":"no";await loadApproved();await loadQueue()}catch(e){}
 route();
}
'''
s = s.replace(old_dec, new_dec)

rep('if(t.dataset.broken){if(!db){t.textContent=T("登录后可报告","Sign in to report");return}',
    'if(t.dataset.broken){if(!db){t.textContent=T("暂时无法报告","Reporting unavailable");return}')
rep('if(t.dataset.post){const ta=$("#ta-"+t.dataset.post),v=ta.value.trim();if(v)postComment(t.dataset.post,v,"comment").then(()=>{ta.value=""});return}',
    'if(t.dataset.post){const ta=$("#ta-"+t.dataset.post),v=ta.value.trim();if(v)postComment(t.dataset.post,v,"comment");return}\n if(t.id==="adm-go"){adminLogin();return}\n if(t.id==="adm-out"){adminTok="";isOwner=false;localStorage.removeItem("sfdh-admin");route();return}\n if(t.dataset.hidecm){api("/admin/comment",{body:{id:t.dataset.hidecm,status:"hidden"}}).then(loadQueue).then(route).catch(()=>{});return}\n if(t.dataset.showcm){api("/admin/comment",{body:{id:t.dataset.showcm,status:"ok"}}).then(loadQueue).then(route).catch(()=>{});return}')
rep('if(t.dataset.unpub){db.collection("approved").doc(t.dataset.unpub).delete().catch(()=>{});return}',
    'if(t.dataset.unpub){api("/admin/unpublish",{body:{id:t.dataset.unpub}}).then(loadApproved).then(route).catch(()=>{});return}')

# backend layer
old_db = s[s.index('async function initDb(){'):s.rindex('}\n</script>')]
new_db = r'''async function api(path,opt={}){
 const h={"content-type":"application/json"};if(adminTok)h["x-admin-token"]=adminTok;
 const r=await fetch("/api"+path,{method:opt.body?"POST":"GET",headers:h,body:opt.body?JSON.stringify(opt.body):undefined});
 const j=await r.json().catch(()=>({}));if(!r.ok){const e=new Error(j.error||String(r.status));e.status=r.status;throw e}return j;
}
const toEntry=x=>({id:"c-"+x.id,community:true,cat:"",countries:(x.countries&&x.countries.length?x.countries:["GL"]).slice(),score:5,batch:0,vars:[],name:x.name,url:x.url,desc:x.desc,files:x.files,paper:x.paper,author:x.author});
async function loadApproved(){const j=await api("/approved");approved=(j.items||[]).map(toEntry).filter(a=>!checkUrl(a.url))}
async function loadQueue(){
 if(!adminTok)return;
 try{const j=await api("/admin/queue");isOwner=true;queue=j.subs||[];reports=j.reports||[];recentCm=j.comments||[]}
 catch(e){if(e.status===401||e.status===403){isOwner=false;adminTok="";localStorage.removeItem("sfdh-admin")}}
}
async function adminLogin(){
 const pw=$("#adm-pw").value.trim();if(!pw)return;adminTok=pw;await loadQueue();
 if(isOwner){localStorage.setItem("sfdh-admin",pw);route()}else{const m=$("#adm-msg");if(m)m.textContent=T("密码不对，或后台未配置。","Wrong password, or the backend is not set up.")}
}
async function initDb(){
 try{const p=JSON.parse(localStorage.getItem("sfdh-prefs")||"{}");prefs={watch:[...(p.watch||[])],seen:p.seen||""}}catch(e){}
 try{mySubs=JSON.parse(localStorage.getItem("sfdh-subs")||"[]")}catch(e){mySubs=[]}
 try{await loadApproved();db=true}catch(e){db=false}
 if(db&&mySubs.length){try{const j=await api("/status?k="+encodeURIComponent(mySubs.map(s=>s.k).join(",")));Object.assign(decisions,j.s||{})}catch(e){}}
 if(db)await loadQueue();
 route();
}
function savePrefs(){localStorage.setItem("sfdh-prefs",JSON.stringify({watch:prefs.watch,seen:prefs.seen}))}
function toggleWatch(id,btn){const i=prefs.watch.indexOf(id);i<0?prefs.watch.push(id):prefs.watch.splice(i,1);savePrefs();route()}
async function subComments(id){
 if(!db)return;
 try{const j=await api("/comments?e="+encodeURIComponent(id));comments[id]=j.items||[];
  const el=document.getElementById("cm-"+id);if(el){const keep=document.getElementById("ta-"+id)?.value||"";el.innerHTML=cmHtml(id);const ta=document.getElementById("ta-"+id);if(ta)ta.value=keep}}catch(e){}
}
async function postComment(id,text,k){
 const name=(document.getElementById("nm-"+id)?.value||"").trim(),hp=document.getElementById("hp-"+id)?.value||"";
 const m=()=>document.getElementById("cmm-"+id);
 try{const j=await api("/comment",{body:{e:id,t:text.slice(0,1000),k,name,hp}});
  if(k==="comment"){const ta=document.getElementById("ta-"+id);if(ta)ta.value="";if(j.held){if(m())m().textContent=T("含链接，审核后显示。","Contains a link; it will appear after review.")}else await subComments(id)}}
 catch(e){if(m())m().textContent=e.message==="rate"?T("今天留言太多，请明天再试。","Too many posts today. Please try tomorrow."):T("发表失败，请稍后再试。","Could not post. Please try later.");throw e}
}
'''
s = s.replace(old_db, new_db)
# no leftover artifact API
for bad in ["window.claude", "db.collection", "user.id", " me)", "me.slice"]:
    if bad in s:
        sys.exit("leftover: " + bad)
open(p, "w", encoding="utf-8").write(s)
print("ok")
