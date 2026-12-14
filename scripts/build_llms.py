"""Build public/llms.txt and public/llms-full.txt from public/data.json and public/reports.json.

Run from the repo root after data.json or reports.json changes (it also rebuilds public/app/ via build_app_data.py):
    python3 scripts/build_llms.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
SITE = "https://finance-data-dictionary.pages.dev"
DOI = "10.5281/zenodo.25074701"

D = json.load(open(os.path.join(PUB, "data.json"), encoding="utf-8"))
R = json.load(open(os.path.join(PUB, "reports.json"), encoding="utf-8"))
CATS = {c[0]: c[2] for c in D["cats"]}
CTRY = {c[0]: c[2] for c in D["countries"]}
PITS = {p[0]: p[2] for p in D["pits"]}
RTOP = {t[0]: t[2] for t in R["topics"]}

ents = sorted(D["entries"], key=lambda e: -e.get("score", 0))
reps = sorted(R["entries"], key=lambda e: e.get("date", ""), reverse=True)


def one(s):
    return " ".join(str(s).split())


HEAD = f"""# Finance Research Data Dictionary (金融研究数据索引)

> A bilingual (English / Chinese), link-verified catalogue of free data sources and research reports for academic finance research: professor data libraries (Kenneth French, Stambaugh, global-q, Open Asset Pricing, AQR, Hoberg-Phillips and more), journal replication packages, central-bank and statistics-office sources for the top world markets, a China section and an AI topic. Subscription databases are excluded. Each entry states which files and variables the source has, what research it supports, how to merge it (identifiers), version notes and common pitfalls. The site links to sources only and rehosts no data.

- Website: {SITE}/
- Catalogue updated: {D['updated']} (datasets), {R['updated']} (reports). Updated monthly.
- Size: {len(ents)} datasets, {len(reps)} reports.
- Licence: catalogue text (descriptions, summaries, notes) is CC BY 4.0. The datasets and reports listed belong to their owners and keep their own terms.
- Cite as: Sun, Yuanchi (2026). Finance Research Data Dictionary (catalogue release, v1.0). Zenodo. https://doi.org/{DOI}
- Link to one dataset entry: {SITE}/#d/<id> (ids are listed below and in data.json).
- Listed in the University of Bristol Library's reading list "Economics, finance and management open access statistical and data sources" (Global Economics and Finance section): https://rl.talis.com/3/bristol/lists/90A9E914-D4C4-B337-A17C-D7471F13F209.html . This is an independent project, not an official University of Bristol project.
- Monthly "new this month" email (free, double opt-in, one-click unsubscribe): {SITE}/#news

## Machine-readable files

Plain static files, no key, no rate limit beyond normal hosting, CORS open (Access-Control-Allow-Origin: *). Please cache them rather than fetching on every request.

- [data.json]({SITE}/data.json): all dataset entries. Per entry: `id`, `cat` (topic), `url` (original source), `prov` (provider), `papers` (source papers), `vars` (key variables, [zh, en] pairs), `countries` (ISO-like codes), `en` / `zh` objects with `name`, `what`, `files`, `uses`, `ids` (identifiers and merge notes), `ver` (version notes), `cov` (coverage), `freq`, `fmt`, `cite`; plus `pit` (pitfall codes), `freealt` (free alternative to a paid database), `teach`, `ai`, `score` (ranking), `verified` (date link last checked), `hand` (date hand-checked, or null). Top-level keys: `cats`, `countries`, `pits`, `factors`, `starter`, `journals`, `deadlines`, `changes`.
- [reports.json]({SITE}/reports.json): all report entries. Per entry: `id`, `url`, `prov`, `date`, `countries`, `topics`, `en` / `zh` with `name`, `what`, `uses`; `datasets` cross-links to data.json ids.
- [tools.json]({SITE}/tools.json): curated free research code (toolboxes and packages). Per entry: `id`, `group`, `name`, `author`, `url`, `lang`, `en` / `zh` with `what`, `uses`, `needs`; `data` cross-links to data.json ids; `verified`. Top-level `tasks`: common research tasks, each with recommended `tools` (entry ids) and short code examples `ex` ([language, code]). Built by scripts/tools.py.
- [llms-full.txt]({SITE}/llms-full.txt): every entry in English as plain text, for reading in one pass.
- Archived release with DOI: https://doi.org/{DOI}

"""


def short_line(e):
    en = e["en"]
    return f"- [{one(en['name'])}]({SITE}/#d/{e['id']}): {one(en['what'])} Source: {e['url']}"


def llms_txt():
    out = [HEAD, "## Datasets by topic (best-ranked first)\n"]
    for cid, cname in CATS.items():
        g = [e for e in ents if e["cat"] == cid]
        if not g:
            continue
        out.append(f"\n### {cname}\n")
        out += [short_line(e) for e in g]
    out.append("\n\n## Optional\n")
    out.append(f"- [Research reports, 2022-2026]({SITE}/#reports): {len(reps)} free reports from central banks, international organisations, regulators and research institutes; full list in reports.json and llms-full.txt.")
    out.append(f"- [Free research code]({SITE}/#tools): curated free toolboxes and packages (MATLAB, Python, R, Stata) for time series, volatility, regression and standard errors, causal inference, asset pricing, machine learning, high-frequency data, options, event studies, China, text and spatial econometrics, plus a find-by-task view with short code examples; full list in tools.json.")
    out.append(f"- [Factor comparison]({SITE}/#factors), [Starter paths]({SITE}/#starter), [Pitfalls]({SITE}/#pit), [Free alternatives to paid databases]({SITE}/#freealt), [Variable lookup]({SITE}/#vars), [Replication packages by journal]({SITE}/#journals)")
    return "\n".join(out) + "\n"


def full_entry(e):
    en, zh = e["en"], e["zh"]
    title = one(en['name']) if one(zh['name']) == one(en['name']) else f"{one(en['name'])} ({one(zh['name'])})"
    L = [f"### {title}", "",
         f"- id: {e['id']}",
         f"- Entry: {SITE}/#d/{e['id']}",
         f"- Source: {e['url']}",
         f"- Provider: {one(e['prov'])}",
         f"- Topic: {CATS.get(e['cat'], e['cat'])}",
         f"- Countries: {', '.join(CTRY.get(c, c) for c in e.get('countries', []))}",
         f"- Coverage: {one(en.get('cov', ''))}; frequency: {one(en.get('freq', ''))}; format: {one(en.get('fmt', ''))}",
         f"- Source papers: {one(e.get('papers', ''))}",
         f"- Link verified: {e.get('verified')}" + (f"; hand-checked: {e['hand']}" if e.get("hand") else ""),
         "", one(en["what"]), ""]
    if en.get("files"):
        L.append("Files:")
        L += [f"- {one(x)}" for x in en["files"]]
    if e.get("vars"):
        L.append("Key variables: " + "; ".join(one(v[1]) for v in e["vars"]))
    if en.get("uses"):
        L.append("Research uses:")
        L += [f"- {one(x)}" for x in en["uses"]]
    for k, lab in (("ids", "Identifiers and merging"), ("ver", "Versions"), ("cite", "How to cite the data")):
        if en.get(k):
            L.append(f"{lab}: {one(en[k])}")
    if e.get("pit"):
        L.append("Pitfalls: " + "; ".join(PITS.get(p, p) for p in e["pit"]))
    if e.get("freealt"):
        L.append(f"Free alternative to: {one(e['freealt'][1])}")
    return "\n".join(L) + "\n"


def full_report(r):
    en = r["en"]
    L = [f"### {one(en['name'])}", "",
         f"- id: {r['id']}",
         f"- Source: {r.get('url_en') or r['url']}",
         f"- Publisher: {one(r['prov'])}; date: {r['date']}",
         f"- Topics: {', '.join(RTOP.get(t, t) for t in r.get('topics', []))}",
         f"- Countries: {', '.join(CTRY.get(c, c) for c in r.get('countries', []))}",
         "", one(en["what"])]
    if en.get("uses"):
        L.append("Research uses:")
        L += [f"- {one(x)}" for x in en["uses"]]
    if r.get("datasets"):
        L.append("Related datasets: " + "; ".join(f"{one(x['name'])} ({SITE}/#d/{x['id']})" for x in r["datasets"]))
    return "\n".join(L) + "\n"


def llms_full():
    out = [HEAD, "## Datasets\n"]
    for cid, cname in CATS.items():
        g = [e for e in ents if e["cat"] == cid]
        if g:
            out.append(f"\n## {cname}\n")
            out += [full_entry(e) for e in g]
    out.append("\n## Research reports (newest first)\n")
    out += [full_report(r) for r in reps]
    return "\n".join(out)


open(os.path.join(PUB, "llms.txt"), "w", encoding="utf-8").write(llms_txt())
open(os.path.join(PUB, "llms-full.txt"), "w", encoding="utf-8").write(llms_full())
print("ok", len(ents), len(reps))

# The main page loads a faster split copy of data.json (public/app/); keep it in step.
import runpy
runpy.run_path(os.path.join(ROOT, "scripts", "build_app_data.py"), run_name="__main__")
