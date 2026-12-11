"""Build the fast-loading copy of the catalogue that the main page (public/index.html) reads.

public/data.json stays the full, public catalogue (llms.txt, /d/ pages, Zenodo and scripts read it).
The page itself first loads a smaller list file, draws the list, then fetches the details:

    public/app/list.json    every entry with the fields the list, filters and search need
    public/app/detail.json  the rest (files, uses, identifiers, version notes, format, citation, code), by id

Both are minified. The version (a hash of data.json) is written into index.html at the
APPV marker so browsers can cache the files for a long time and still get new ones.

Run from the repo root after any change to data.json (build_llms.py also runs it):
    python3 scripts/build_app_data.py
"""
import hashlib, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
APP = os.path.join(PUB, "app")
DETAIL_TOP = ("snip", "mkt")
DETAIL_LANG = ("files", "uses", "ids", "ver", "fmt", "cite")


def dump(o):
    return json.dumps(o, ensure_ascii=False, separators=(",", ":"))


def main():
    raw = open(os.path.join(PUB, "data.json"), "rb").read()
    d = json.loads(raw)
    lst = {k: v for k, v in d.items() if k != "entries"}
    lst["entries"] = []
    det = {}
    for e in d["entries"]:
        a = {k: v for k, v in e.items() if k not in DETAIL_TOP and k not in ("zh", "en")}
        b = {k: e[k] for k in DETAIL_TOP if k in e}
        for lg in ("zh", "en"):
            x = e.get(lg) or {}
            a[lg] = {k: v for k, v in x.items() if k not in DETAIL_LANG}
            b[lg] = {k: v for k, v in x.items() if k in DETAIL_LANG}
        lst["entries"].append(a)
        det[e["id"]] = b
    ver = hashlib.sha1(raw).hexdigest()[:10]
    lst["v"] = ver
    os.makedirs(APP, exist_ok=True)
    open(os.path.join(APP, "list.json"), "w", encoding="utf-8").write(dump(lst))
    open(os.path.join(APP, "detail.json"), "w", encoding="utf-8").write(dump({"v": ver, "entries": det}))
    p = os.path.join(PUB, "index.html")
    s = open(p, encoding="utf-8").read()
    s2, n = re.subn(r'/\*APPV\*/"[0-9a-f]*"', f'/*APPV*/"{ver}"', s)
    if n != 1:
        raise SystemExit("APPV marker not found exactly once in public/index.html")
    if s2 != s:
        open(p, "w", encoding="utf-8").write(s2)
    print("app data", ver, len(lst["entries"]), "entries")


if __name__ == "__main__":
    main()
