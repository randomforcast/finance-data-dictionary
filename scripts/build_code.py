#!/usr/bin/env python3
"""Publish the download-and-clean code in code/ to the site.

Reads code/manifest.json, code/python/<id>.py and code/r/<id>.R and writes
  public/code.json            {id: {py, r, py_file, r_file, status, tested, note_en, note_zh}}
  public/code/python/<id>.py  raw files, so users can download them
  public/code/r/<id>.R
The single-page app reads code.json; scripts/build_pages.py embeds the same code in /d/<id>/.
Run after editing anything in code/:   python3 scripts/build_code.py
public/code/ is wiped and rebuilt each run, so never edit it by hand.
"""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CODE = ROOT / "code"
PUB = ROOT / "public"


def main():
    man = json.loads((CODE / "manifest.json").read_text(encoding="utf-8"))
    ids = {e["id"] for e in json.loads((PUB / "data.json").read_text(encoding="utf-8"))["entries"]}
    out_dir = PUB / "code"
    if out_dir.exists():
        shutil.rmtree(out_dir)
    (out_dir / "python").mkdir(parents=True)
    (out_dir / "r").mkdir(parents=True)
    out = {}
    for did, m in man["datasets"].items():
        if did not in ids:
            raise SystemExit(f"manifest id {did!r} is not in data.json")
        rec = {k: m.get(k) for k in ("status", "tested", "note_en", "note_zh")}
        for lang, sub, ext in (("py", "python", ".py"), ("r", "r", ".R")):
            src = CODE / sub / (did + ext)
            if src.exists():
                txt = src.read_text(encoding="utf-8")
                rec[lang] = txt
                rec[lang + "_file"] = f"/code/{sub}/{did}{ext}"
                (out_dir / sub / (did + ext)).write_text(txt, encoding="utf-8")
        out[did] = rec
    (PUB / "code.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"code.json: {len(out)} datasets")


if __name__ == "__main__":
    main()
