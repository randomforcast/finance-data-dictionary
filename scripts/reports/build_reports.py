import json,glob,re,sys
R=[]
def E(*a): R.append(a)
for f in sorted(glob.glob('/mnt/project-files/finance-data-index/scripts/reports/gen/c*.py'), key=lambda x:int(re.findall(r'c(\d+)',x)[0])):
    exec(open(f).read())
R=[r for r in R if r[0] and r[8]]
urls={}; notes={}
for l in open('/mnt/project-files/finance-data-index/scripts/reports/ok.txt'):
    l=l.strip()
    if not l: continue
    i,u,n=l.split('|',2); urls[i]=u; notes[i]=n
alt={}
import os
if os.path.exists('/mnt/project-files/finance-data-index/scripts/reports/alt_en.txt'):
    for l in open('/mnt/project-files/finance-data-index/scripts/reports/alt_en.txt'):
        l=l.strip()
        if l: i,u=l.split('|',1); alt[i]=u
ids=[r[0] for r in R]
dup=[i for i in set(ids) if ids.count(i)>1]
missing=[i for i in ids if i not in urls]; unused=[i for i in urls if i not in ids]
print('entries',len(R),'dup',dup,'missing',missing,'unused',unused)
data=json.load(open('/mnt/project-files/finance-data-index/data.json'))
dmap={e['id']:e for e in data['entries']}
freq={'A':['年度','Annual'],'S':['半年度','Semiannual'],'Q':['季度','Quarterly'],'8':['每年8期','8 issues a year'],'O':['单篇/不定期','One-off']}
topics=[['finstab','金融稳定','Financial stability'],['macro','宏观与国际经济','Macro and international'],['mp','货币政策与央行','Monetary policy and central banks'],['bank','银行业','Banking'],['nbfi','非银金融与私募信贷','Non-banks and private credit'],['inst','资本市场与资管','Capital markets and asset management'],['bond','债券与主权债务','Bonds and sovereign debt'],['digital','支付、加密与代币化','Payments, crypto and tokenisation'],['ai','人工智能','Artificial intelligence'],['esg','气候与可持续金融','Climate and sustainable finance'],['household','家庭金融与金融包容','Household finance and inclusion'],['insur','保险与养老金','Insurance and pensions'],['reg','监管与合规','Regulation and supervision'],['corp','公司金融与治理','Corporate finance and governance'],['risk','风险与压力测试','Risk and stress testing'],['china','中国','China']]
tids={t[0] for t in topics}
countries=[c for c in data['countries']]+[['SG','新加坡','Singapore']]
cids={c[0] for c in countries}
out=[]
for (i,date,prov,cs,ts,ds,score,fq,en_n,zh_n,en_w,zh_w,en_u,zh_u) in R:
    bad=[t for t in ts if t not in tids]+[c for c in cs if c not in cids]+[d for d in ds if d not in dmap]
    if bad: print('BAD',i,bad)
    dsets=[{'id':d,'name':dmap[d]['en']['name'],'url':dmap[d]['url']} for d in ds]
    out.append({'id':i,'type':'report','url':urls[i],'prov':prov,'date':date,
      'freq':freq[fq],'countries':cs,'topics':ts,'cat':ts[0],'ai':'ai' in ts,'china':'china' in ts or 'CN' in cs,
      'score':score,'datasets':dsets,'check':['已核实链接（2026-12-10）','Link verified (2026-12-10)'],
      'zh':{'name':zh_n,'what':zh_w,'uses':zh_u},'en':{'name':en_n,'what':en_w,'uses':en_u}})
    if i in alt: out[-1]['url_en']=alt[i]
out.sort(key=lambda e:(-e['score'], e['date'] and -int(e['date'][:4]) or 0))
doc={'updated':'2026-12-10','type':'reports','note':{'zh':'免费、权威、近 1-5 年（2022-2026）的金融相关报告。每条链接已在 2026-12-10 打开核实；"date" 为最新一期或发布日期（仅年份表示月份未核实，空值表示系列页面）。datasets 字段中的 id 对应 data.json 条目。','en':'Free, authoritative finance reports from the last 1-5 years (2022-2026). Every link was opened and checked on 2026-12-10. "date" is the publication or latest-edition date (year only when the month was not confirmed; empty for series pages). Dataset ids in "datasets" match entries in data.json.'},
 'topics':topics,'countries':countries,'freq_labels':freq,'entries':out}
json.dump(doc,open('/mnt/project-files/finance-data-index/reports.json','w'),ensure_ascii=False,indent=1)
import collections
print('topics',collections.Counter(t for e in out for t in e['topics']))
print('countries',collections.Counter(c for e in out for c in e['countries']))
print('ai',sum(e['ai'] for e in out),'china',sum(e['china'] for e in out))
print('years',collections.Counter(e['date'][:4] for e in out))
