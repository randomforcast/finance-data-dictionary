#!/usr/bin/env python3
"""Run every download-and-clean snippet in code/ against the live sources and report which break.

  python3 scripts/check_code.py            # Python and R (R needs Rscript on PATH)
  python3 scripts/check_code.py --py       # Python only
  python3 scripts/check_code.py french jkp # only these datasets

Writes code/check_report.json and code/check_report.md (a table for the monthly maintenance
run and the GitHub Actions summary). Always exits 0 so the workflow stays green and GitHub sends
no failure e-mail; broken snippets are listed in the report instead. --strict exits 1 on a failure.
Datasets with "ci_blocked" in code/manifest.json are sources that refuse cloud servers such as
GitHub's (FRED, SEC): a failure there is shown as "blocked (expected)", not as a broken snippet.
Runs in GitHub Actions (.github/workflows/code-check.yml) on the 1st of each month and whenever
code/ changes; the monthly maintenance run reads the latest run's summary and fixes broken snippets.
"""
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CODE = ROOT / "code"
# The SEC asks for a contact in the User-Agent; the check uses the repository as the contact.
SEC_UA = "Finance Research Data Dictionary code check https://github.com/randomforcast/finance-data-dictionary"
PLACEHOLDER = "Your Name your.email@university.edu"


def run(cmd, src, workdir, timeout):
    text = src.read_text(encoding="utf-8").replace(PLACEHOLDER, SEC_UA)
    tmp = Path(workdir) / src.name
    tmp.write_text(text, encoding="utf-8")
    t0 = time.time()
    try:
        p = subprocess.run(cmd + [str(tmp)], cwd=workdir, capture_output=True, text=True, timeout=timeout)
        ok, out, err = p.returncode == 0, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        ok, out, err = False, "", "timed out after %ds" % timeout
    # stdout holds the printed values; stderr holds warnings and, on failure, the error
    return {"ok": ok, "seconds": round(time.time() - t0, 1), "output": out.strip()[-1500:], "errors": err.strip()[-1500:]}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    only_py = "--py" in sys.argv
    man = json.loads((CODE / "manifest.json").read_text(encoding="utf-8"))["datasets"]
    ids = args or list(man)
    have_r = shutil.which("Rscript") and not only_py
    report = {"run": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "results": {}}
    with tempfile.TemporaryDirectory() as wd:
        for did in ids:
            res = {}
            py = CODE / "python" / (did + ".py")
            if py.exists():
                res["python"] = run([sys.executable], py, wd, 1500)
            r = CODE / "r" / (did + ".R")
            if r.exists() and have_r:
                res["r"] = run(["Rscript"], r, wd, 1500)
            blocked = man.get(did, {}).get("ci_blocked")
            for v in res.values():
                v["state"] = "ok" if v["ok"] else ("blocked" if blocked else "FAIL")
            report["results"][did] = res
            print(did, {k: v["state"] for k, v in res.items()}, flush=True)
            for k, v in res.items():  # output in the log, folded, so a reviewer can check the values
                print("::group::%s %s output" % (did, k))
                print(v["output"][-1200:])
                if v["errors"] and not v["ok"]:
                    print("--- errors ---\n" + v["errors"][-1200:])
                print("::endgroup::", flush=True)
    (CODE / "check_report.json").write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    lines = ["# Code check " + report["run"], "", "| dataset | Python | R |", "|---|---|---|"]
    bad = []
    for did, res in report["results"].items():
        labels = {"ok": "ok (%ss)", "blocked": "blocked (expected)", "FAIL": "**FAIL**"}
        cell = lambda k: (labels[res[k]["state"]].replace("%ss", "%ss" % res[k]["seconds"])) if k in res else "-"
        lines.append("| %s | %s | %s |" % (did, cell("python"), cell("r")))
        bad += ["%s (%s)" % (did, k) for k, v in res.items() if v["state"] == "FAIL"]
    blocked = [d for d, res in report["results"].items() if any(v["state"] == "blocked" for v in res.values())]
    if blocked:
        lines += ["", "Blocked (expected): %s refuse requests from cloud servers. Their code was checked "
                  "in a browser instead; recheck by hand when the source changes." % ", ".join(blocked)]
    if bad:
        lines += ["", "## Failures", ""]
        for did, res in report["results"].items():
            for k, v in res.items():
                if v["state"] == "FAIL":
                    lines += ["### %s, %s" % (did, k), "```", (v["errors"] or v["output"])[-800:], "```"]
    md = "\n".join(lines) + "\n"
    (CODE / "check_report.md").write_text(md, encoding="utf-8")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(md)
    print("FAILED: " + ", ".join(bad) if bad else "all snippets ran (apart from expected blocks)")
    sys.exit(1 if bad and "--strict" in sys.argv else 0)


if __name__ == "__main__":
    main()
