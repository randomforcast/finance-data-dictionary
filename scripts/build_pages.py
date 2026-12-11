#!/usr/bin/env python3
"""Build one static, indexable HTML page per entry, plus sitemap.xml.

Reads public/data.json and public/reports.json and writes:
  public/d/<id>/index.html   one page per dataset (English first, Chinese below)
  public/d/index.html        plain list of every dataset, grouped by category
  public/r/<id>/index.html   one page per report
  public/r/index.html        plain list of every report, grouped by topic
  public/sitemap.xml         homepage + list pages + every entry page

The single-page app at / stays the main site; these pages exist so search
engines can index each entry (the app uses #hash routes, which they skip).
Run after any change to data.json or reports.json:
  python3 scripts/build_pages.py
public/d/ and public/r/ are wiped and regenerated each run, so never edit them by hand.
"""
import json, html, re, shutil, os
from pathlib import Path

SITE = "https://finance-data-dictionary.pages.dev"
NAME_EN = "Finance Research Data Dictionary"
NAME_ZH = "金融研究数据索引"
DOI = "https://doi.org/10.5281/zenodo.25074701"
ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"

D = json.loads((PUB / "data.json").read_text(encoding="utf-8"))
R = json.loads((PUB / "reports.json").read_text(encoding="utf-8"))
SAFE = re.compile(r"^[A-Za-z0-9_.-]+$")

CAT = {c[0]: (c[1], c[2]) for c in D["cats"]}
CTRY = {c[0]: (c[1], c[2]) for c in D["countries"]}
for c in R["countries"]:
    CTRY.setdefault(c[0], (c[1], c[2]))
PIT = {p[0]: p[1:] for p in D["pits"]}  # id -> (zh name, en name, zh text, en text)
TOPIC = {t[0]: (t[1], t[2]) for t in R["topics"]}
DATA_IDS = {e["id"]: e for e in D["entries"]}
# Download-and-clean code (built from code/ by scripts/build_code.py; run that first)
CODE = json.loads((PUB / "code.json").read_text(encoding="utf-8")) if (PUB / "code.json").exists() else {}
COPY_JS = """<script>document.addEventListener("click",function(e){var b=e.target.closest("button[data-copy]");if(!b)return;var p=document.getElementById(b.dataset.copy);navigator.clipboard&&navigator.clipboard.writeText(p.textContent).then(function(){b.textContent=b.dataset.done})})</script>"""

def esc(s):
    return html.escape(str(s or ""), quote=True)

def clip(s, n=158):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    if len(s) <= n:
        return s
    cut = s[: n - 1].rsplit(" ", 1)[0].rstrip(",;:.")
    return cut + "…"

def ldjson(obj):
    # keep "</script>" out of the JSON block
    return json.dumps(obj, ensure_ascii=False, indent=1).replace("</", "<\\/")

CSS = """:root{color-scheme:light dark;--bg:light-dark(#ffffff,#121417);--ink:light-dark(#16181d,#e7e9ee);--mute:light-dark(#5b6170,#a0a6b4);--line:light-dark(#e3e5ea,#2a2e36);--soft:light-dark(#f5f6f8,#1a1d22);--blue:light-dark(#1f56c4,#7aa7ff);--ok:light-dark(#1d7a3a,#6fcf8f)}
*{box-sizing:border-box;min-width:0}html,body{margin:0}
body{background:var(--bg);color:var(--ink);font:15px/1.6 -apple-system,"Segoe UI","PingFang SC","Noto Sans SC","Microsoft YaHei",sans-serif}
a{color:var(--blue);text-decoration:none;overflow-wrap:anywhere}a:hover{text-decoration:underline}
header,main,footer{max-width:860px;margin:0 auto;padding:0 max(4vw,16px)}
header{padding-top:14px;padding-bottom:10px;border-bottom:1px solid var(--line);display:flex;flex-wrap:wrap;gap:4px 16px;align-items:baseline}
header .site{font-weight:600;font-size:17px;color:var(--ink)}header .sp{flex:1}header a.o{font-size:13.5px}
main{padding-top:14px;padding-bottom:40px}
.crumb{font-size:13px;color:var(--mute);margin:0 0 6px}
h1{font-size:23px;line-height:1.3;margin:0 0 6px;letter-spacing:-.01em}
h2{font-size:17px;margin:26px 0 6px;padding-top:10px;border-top:1px solid var(--line)}
h3{font-size:14px;margin:16px 0 4px;color:var(--mute);text-transform:uppercase;letter-spacing:.04em}
.meta{color:var(--mute);font-size:13.5px;margin:0 0 10px}
.ok{color:var(--ok)}
.acts{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 4px}
.btn{display:inline-block;border:1px solid var(--line);border-radius:6px;padding:6px 12px;font-size:14px;background:var(--bg)}
.btn.p{background:var(--blue);border-color:var(--blue);color:light-dark(#fff,#0c0e12)}
dl{display:grid;grid-template-columns:150px minmax(0,1fr);gap:4px 14px;margin:8px 0}dt{color:var(--mute);font-size:14px}dd{margin:0}
@media (max-width:600px){dl{grid-template-columns:minmax(0,1fr)}dd{margin-bottom:6px}}
ul{padding-left:20px;margin:6px 0}li{margin:2px 0}
pre{background:var(--soft);border:1px solid var(--line);border-radius:6px;padding:10px 12px;overflow-x:auto;font-size:13px;white-space:pre-wrap;overflow-wrap:anywhere}
.tags span{display:inline-block;background:var(--soft);border:1px solid var(--line);border-radius:4px;padding:0 6px;margin:2px 4px 2px 0;font-size:13px}
.list li{margin:4px 0}.list .m{color:var(--mute);font-size:13px}
pre.code{white-space:pre;overflow-wrap:normal;max-height:32em;overflow:auto}
.cbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0 4px}.cbar b{font-size:14px}.cbar .btn{padding:3px 10px;font-size:13px;cursor:pointer;color:var(--ink)}
footer{color:var(--mute);font-size:12.5px;border-top:1px solid var(--line);padding-top:14px;padding-bottom:40px}
#totop{position:fixed;right:max(16px,env(safe-area-inset-right));bottom:max(16px,env(safe-area-inset-bottom));width:40px;height:40px;padding:0;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--mute);font-family:inherit;font-size:18px;line-height:1;cursor:pointer;box-shadow:0 1px 3px light-dark(rgba(0,0,0,.08),rgba(0,0,0,.4))}#totop:hover{color:var(--blue);border-color:var(--blue)}@media print{#totop{display:none}}"""

# back-to-top button: appears after about one and a half screens of scrolling
TOTOP = """<button type="button" id="totop" title="Back to top · 返回顶部" aria-label="Back to top · 返回顶部" hidden>↑</button>
<script>(()=>{const b=document.getElementById("totop"),v=()=>{b.hidden=scrollY<innerHeight*1.5};v();addEventListener("scroll",v,{passive:true});addEventListener("resize",v);b.onclick=()=>scrollTo({top:0,behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"})})();</script>"""

def page(path, title, desc, body, ld=None, lang="en"):
    canon = SITE + path
    ld_html = f'<script type="application/ld+json">\n{ldjson(ld)}\n</script>\n' if ld else ""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME_EN}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<style>{CSS}</style>
{ld_html}</head>
<body>
<header><a class="site" href="/">{NAME_EN} · {NAME_ZH}</a><span class="sp"></span><a class="o" href="/d/">All datasets</a><a class="o" href="/r/">All reports</a><a class="o" href="/#about">About</a></header>
<main>
{body}
</main>
<footer>This site is an academic index. It only links to and describes external sources; it stores no data. Copyright and terms belong to the original sources.<br>
本站只提供外部链接与说明，不存储任何数据；版权与使用条款以原始来源为准。<br>
Cite this catalogue: Sun, Yuanchi (2026). <i>{NAME_EN}</i>. Zenodo. <a href="{DOI}">{DOI}</a> · Catalogue updated {esc(D["updated"])}</footer>
{TOTOP}
</body>
</html>
"""

def ul(items):
    items = [i for i in (items or []) if i]
    return "<ul>" + "".join(f"<li>{esc(i)}</li>" for i in items) + "</ul>" if items else ""

def countries(codes, k):
    return [CTRY.get(c, (c, c))[k] for c in codes or []]

def dataset_block(e, L):
    """L = 'en' or 'zh'. Returns the descriptive sections for one language."""
    k = 1 if L == "en" else 0
    t = e[L]
    lab = (lambda en, zh: en if L == "en" else zh)
    out = [f"<p>{esc(t['what'])}</p>"]
    if t.get("files"):
        out.append(f"<h3>{lab('Files and series', '文件与序列')}</h3>{ul(t['files'])}")
    if e.get("vars"):
        out.append(f"<h3>{lab('Key variables', '主要变量')}</h3><p class=\"tags\">" +
                   "".join(f"<span>{esc(v[k])}</span>" for v in e["vars"]) + "</p>")
    if t.get("uses"):
        out.append(f"<h3>{lab('Research uses', '研究用途')}</h3>{ul(t['uses'])}")
    rows = [(lab("Coverage", "覆盖范围"), t.get("cov")), (lab("Frequency", "频率"), t.get("freq")),
            (lab("Format", "格式"), t.get("fmt")), (lab("Identifiers and merging", "标识符与合并"), t.get("ids")),
            (lab("Versions", "版本说明"), t.get("ver")), (lab("How to cite", "引用方式"), t.get("cite"))]
    out.append("<dl>" + "".join(f"<dt>{a}</dt><dd>{esc(b)}</dd>" for a, b in rows if b) + "</dl>")
    pits = [PIT[p] for p in e.get("pit") or [] if p in PIT]
    if pits:
        i = 1 if L == "en" else 0
        out.append(f"<h3>{lab('Pitfalls', '常见陷阱')}</h3><ul>" +
                   "".join(f"<li><b>{esc(p[i])}</b>: {esc(p[i + 2])}</li>" for p in pits) + "</ul>")
    if e.get("freealt"):
        out.append(f"<h3>{lab('Free alternative to', '可替代的付费数据')}</h3><p>{esc(e['freealt'][k])}</p>")
    return "\n".join(out)

def code_block(did, lang):
    """Python and R download-and-clean code for one dataset (full code in English part, links in Chinese part)."""
    c = CODE[did]
    t = c.get("tested") or ""
    if lang == "zh":
        st = {"live": f"已从官方链接完整运行测试（{t}）", "file": f"已用官方链接当天下载的真实文件运行测试（{t}）"}.get(c.get("status"), f"按官方文件结构测试（{t}）")
        links = " · ".join(f'<a href="{esc(c[k + "_file"])}">{n} 代码文件</a>' for k, n in (("py", "Python"), ("r", "R")) if c.get(k))
        return f'<h3>下载与清洗代码</h3><p>{links}（代码见上方英文部分）。{esc(st)}。代码直接从官方来源下载数据，本站不存储数据；请遵守来源的使用条款。{esc(c.get("note_zh") or "")}</p>'
    st = {"live": f"Tested {t}: ran end to end against the official link", "file": f"Tested {t} on the real file from the official link"}.get(c.get("status"), f"Checked {t} against the official file layout")
    parts = [f'<h2 id="code">Download and clean the data (Python and R)</h2><p class="meta">{esc(st)}. The code downloads from the official source; this site stores no data. Follow the source\'s terms of use. {esc(c.get("note_en") or "")}</p>']
    for k, n in (("py", "Python"), ("r", "R")):
        if c.get(k):
            pid = f"code-{k}"
            parts.append(f'<div class="cbar"><b>{n}</b><button class="btn" data-copy="{pid}" data-done="Copied · 已复制">Copy · 复制</button><a class="btn" href="{esc(c[k + "_file"])}" download>Download .{"py" if k == "py" else "R"}</a></div><pre class="code" id="{pid}">{esc(c[k])}</pre>')
    return "".join(parts) + COPY_JS

def build_dataset(e, related):
    en, zh = e["en"], e["zh"]
    cat = CAT.get(e["cat"], (e["cat"], e["cat"]))
    path = f"/d/{e['id']}/"
    ctry_en = countries(e.get("countries"), 1)
    verified = e.get("verified")
    checks = []
    if verified:
        checks.append(f"Link checked {esc(verified)}")
    if e.get("hand"):
        checks.append(f'<span class="ok">Hand-checked against source {esc(e["hand"])}</span>')
    meta = " · ".join(x for x in [esc(e.get("prov")), esc(cat[1]), esc(", ".join(ctry_en)),
                                    esc(en.get("freq")), "Free"] if x)
    rel = "".join(f'<li><a href="/d/{r["id"]}/">{esc(r["en"]["name"])}</a> <span class="m">· {esc(r.get("prov"))}</span></li>' for r in related)
    body = f"""<p class="crumb"><a href="/">Home</a> › <a href="/d/">Datasets</a> › <a href="/d/#{esc(e['cat'])}">{esc(cat[1])}</a></p>
<h1>{esc(en['name'])}</h1>
<p class="meta">{meta}</p>
<p class="meta">{" · ".join(checks)}</p>
<div class="acts"><a class="btn p" href="{esc(e['url'])}" rel="noopener">Open the source ↗</a><a class="btn" href="/#d/{esc(e['id'])}">Open in the dictionary (comments, watch)</a><a class="btn" href="#zh" lang="zh-CN">中文说明</a></div>
{dataset_block(e, "en")}
{f'<h3>Source papers</h3><p>{esc(e["papers"])}</p>' if e.get("papers") else ""}
{code_block(e["id"], "en") if e["id"] in CODE else (f'<h3>Code to load it</h3><pre>{esc(e["snip"])}</pre>' if e.get("snip") else "")}
<section id="zh" lang="zh-CN">
<h2>中文说明：{esc(zh['name'])}</h2>
<p class="meta">{esc(e.get("prov"))} · {esc(cat[0])} · {esc("、".join(countries(e.get("countries"), 0)))} · 免费</p>
{dataset_block(e, "zh")}
{code_block(e["id"], "zh") if e["id"] in CODE else ""}
</section>
{f'<h2>Related datasets · 相关数据</h2><ul class="list">{rel}</ul>' if rel else ""}"""
    desc = clip(f"{en['name']}: {en['what']}")
    ld_desc = (en["what"] + " Files: " + "; ".join(en.get("files") or []) + ". Uses: " + "; ".join(en.get("uses") or []))[:4900]
    if len(ld_desc) < 60:
        ld_desc += " Free data listed in the Finance Research Data Dictionary."
    ld = {
        "@context": "https://schema.org", "@type": "Dataset", "@id": SITE + path,
        "name": en["name"], "alternateName": zh["name"] if zh["name"] != en["name"] else None,
        "description": ld_desc, "url": SITE + path, "sameAs": e["url"],
        "isAccessibleForFree": True,
        "keywords": [v[1] for v in e.get("vars") or []] + [cat[1], "finance research data"],
        "creator": {"@type": "Organization", "name": e.get("prov")} if e.get("prov") else None,
        "spatialCoverage": ", ".join(ctry_en) or None,
        "temporalCoverage": f"{e['start']}/.." if isinstance(e.get("start"), int) else None,
        "citation": e.get("papers") or None,
        "includedInDataCatalog": {"@type": "DataCatalog", "name": NAME_EN, "url": SITE + "/"},
        "dateModified": e.get("hand") or verified or D["updated"],
    }
    ld = {k: v for k, v in ld.items() if v not in (None, "", [])}
    return path, page(path, f"{en['name']} · free data guide | {NAME_EN}", desc, body, ld)

def build_report(e):
    en, zh = e["en"], e["zh"]
    path = f"/r/{e['id']}/"
    tops = [TOPIC[t] for t in e.get("topics") or [] if t in TOPIC]
    freq = e.get("freq") or ["", ""]
    ctry = countries(e.get("countries"), 1)
    ds = []
    for x in e.get("datasets") or []:
        if x.get("id") in DATA_IDS:
            ds.append(f'<li><a href="/d/{x["id"]}/">{esc(DATA_IDS[x["id"]]["en"]["name"])}</a></li>')
        elif x.get("url"):
            ds.append(f'<li><a href="{esc(x["url"])}" rel="noopener">{esc(x.get("name"))} ↗</a></li>')
    url_en = e.get("url_en")
    body = f"""<p class="crumb"><a href="/">Home</a> › <a href="/r/">Reports</a>{f' › <a href="/r/#{esc(e["topics"][0])}">{esc(tops[0][1])}</a>' if tops else ""}</p>
<h1>{esc(en['name'])}</h1>
<p class="meta">{" · ".join(esc(x) for x in [e.get("prov"), e.get("date"), freq[1], ", ".join(ctry), "Free"] if x)}</p>
<div class="acts"><a class="btn p" href="{esc(e['url'])}" rel="noopener">Open the report ↗</a>{f'<a class="btn" href="{esc(url_en)}" rel="noopener">English version ↗</a>' if url_en else ""}<a class="btn" href="/#reports">Browse reports in the dictionary</a><a class="btn" href="#zh" lang="zh-CN">中文说明</a></div>
<p>{esc(en['what'])}</p>
{f"<h3>How researchers can use it</h3>{ul(en.get('uses'))}" if en.get("uses") else ""}
{f'<h3>Topics</h3><p class="tags">' + "".join(f"<span>{esc(t[1])}</span>" for t in tops) + "</p>" if tops else ""}
{f'<h3>Data behind it</h3><ul>{"".join(ds)}</ul>' if ds else ""}
<p class="meta">{esc(e["check"][1]) if e.get("check") else ""}</p>
<section id="zh" lang="zh-CN">
<h2>中文说明：{esc(zh['name'])}</h2>
<p class="meta">{" · ".join(esc(x) for x in [e.get("prov"), e.get("date"), freq[0], "、".join(t[0] for t in tops)] if x)}</p>
<p>{esc(zh['what'])}</p>
{f"<h3>研究用途</h3>{ul(zh.get('uses'))}" if zh.get("uses") else ""}
</section>"""
    desc = clip(f"{en['name']} ({e.get('prov')}, {e.get('date')}): {en['what']}")
    ld = {
        "@context": "https://schema.org", "@type": "Report", "@id": SITE + path,
        "name": en["name"], "alternateName": zh["name"] if zh["name"] != en["name"] else None,
        "description": en["what"], "url": SITE + path, "sameAs": e["url"],
        "datePublished": e.get("date"), "isAccessibleForFree": True,
        "publisher": {"@type": "Organization", "name": e.get("prov")} if e.get("prov") else None,
        "about": [t[1] for t in tops] or None,
    }
    ld = {k: v for k, v in ld.items() if v not in (None, "", [])}
    return path, page(path, f"{en['name']} · {e.get('prov')} | {NAME_EN}", desc, body, ld)

def build_dataset_list(entries):
    groups = []
    for cid, zh_n, en_n in D["cats"]:
        es = [e for e in entries if e["cat"] == cid]
        if not es:
            continue
        lis = "".join(f'<li><a href="/d/{e["id"]}/">{esc(e["en"]["name"])}</a> <span class="m">· {esc(e.get("prov"))} · {esc(clip(e["en"]["what"], 110))}</span></li>' for e in es)
        groups.append(f'<h2 id="{esc(cid)}">{esc(en_n)} · <span lang="zh-CN">{esc(zh_n)}</span> <span class="meta">({len(es)})</span></h2><ul class="list">{lis}</ul>')
    body = f"""<p class="crumb"><a href="/">Home</a> › Datasets</p>
<h1>All {len(entries)} free finance research datasets</h1>
<p class="meta">Every dataset in the dictionary, grouped by topic, best first. For search, filters and comments use the <a href="/">main site</a>. 本站全部数据条目，按主题分组。</p>
{"".join(groups)}"""
    ld = {"@context": "https://schema.org", "@type": "DataCatalog", "name": NAME_EN, "alternateName": NAME_ZH,
          "url": SITE + "/", "description": "A bilingual index of free academic finance datasets and research reports.",
          "citation": DOI, "dataset": [{"@type": "Dataset", "name": e["en"]["name"], "url": f"{SITE}/d/{e['id']}/"} for e in entries]}
    return "/d/", page("/d/", f"All free finance research datasets | {NAME_EN}",
                        f"List of all {len(entries)} free academic finance datasets in the {NAME_EN}: factors, anomalies, bonds, text, corporate, banking, macro, China, official statistics and AI.", body, ld)

def build_report_list(entries):
    groups = []
    for tid, zh_n, en_n in R["topics"]:
        es = [e for e in entries if e["cat"] == tid]
        if not es:
            continue
        lis = "".join(f'<li><a href="/r/{e["id"]}/">{esc(e["en"]["name"])}</a> <span class="m">· {esc(e.get("prov"))} · {esc(e.get("date"))}</span></li>' for e in es)
        groups.append(f'<h2 id="{esc(tid)}">{esc(en_n)} · <span lang="zh-CN">{esc(zh_n)}</span> <span class="meta">({len(es)})</span></h2><ul class="list">{lis}</ul>')
    body = f"""<p class="crumb"><a href="/">Home</a> › Reports</p>
<h1>All {len(entries)} free finance research reports</h1>
<p class="meta">Free reports from central banks, international organisations and research institutes, grouped by topic. Browse with filters on the <a href="/#reports">main site</a>. 本站全部报告条目，按主题分组。</p>
{"".join(groups)}"""
    return "/r/", page("/r/", f"All free finance research reports | {NAME_EN}",
                        f"List of all {len(entries)} free finance reports in the {NAME_EN}: financial stability, monetary policy, banking, AI, climate, China and more.", body)

def related_for(e, entries, n=6):
    same = [x for x in entries if x["cat"] == e["cat"] and x["id"] != e["id"]]
    return sorted(same, key=lambda x: -(x.get("score") or 0))[:n]

def main():
    entries = sorted([e for e in D["entries"] if SAFE.match(e["id"])], key=lambda x: -(x.get("score") or 0))
    reports = sorted([e for e in R["entries"] if SAFE.match(e["id"])], key=lambda x: x.get("date") or "", reverse=True)
    reports.sort(key=lambda x: -(x.get("score") or 0))
    for sub in ("d", "r"):
        shutil.rmtree(PUB / sub, ignore_errors=True)
    out = []  # (path, lastmod)
    def write(path, text, lastmod):
        f = PUB / path.strip("/") / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text, encoding="utf-8")
        out.append((path, lastmod))
    for e in entries:
        p, t = build_dataset(e, related_for(e, entries))
        write(p, t, e.get("hand") or e.get("verified") or D["updated"])
    for e in reports:
        p, t = build_report(e)
        lm = re.search(r"\d{4}-\d{2}-\d{2}", (e.get("check") or ["", ""])[1])
        write(p, t, lm.group(0) if lm else R["updated"])
    p, t = build_dataset_list(entries); write(p, t, D["updated"])
    p, t = build_report_list(reports); write(p, t, R["updated"])

    latest = max(D["updated"], R["updated"])
    urls = [("/", latest, "1.0")] + [(p, lm, "0.8" if p in ("/d/", "/r/") else "0.6") for p, lm in sorted(out)]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p, lm, pr in urls:
        sm.append(f"  <url><loc>{SITE}{p}</loc><lastmod>{lm}</lastmod><priority>{pr}</priority></url>")
    sm.append("</urlset>")
    (PUB / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
    print(f"{len(entries)} dataset pages, {len(reports)} report pages, {len(urls)} URLs in sitemap.xml")

if __name__ == "__main__":
    main()
