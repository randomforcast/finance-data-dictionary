"""Draft the monthly "new this month" email from the catalogue.

Compares public/data.json and public/reports.json now with the versions at the commit
recorded in newsletter/last_issue.txt (the commit the previous issue was built from),
and writes a bilingual Markdown draft to newsletter/drafts/<YYYY-MM>.md.

Run from the repo root during the monthly maintenance run:
    python3 scripts/build_newsletter.py            # since the last issue
    python3 scripts/build_newsletter.py --since <git-ref>

Nothing is sent from here. The owner reads the draft and approves it; only then is it pasted
into Kit (Broadcasts) and sent. After sending, record the commit:
    git rev-parse HEAD > newsletter/last_issue.txt
"""
import argparse, datetime, json, os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://finance-data-dictionary.pages.dev"
LAST = os.path.join(ROOT, "newsletter", "last_issue.txt")


def load_at(ref, path):
    if ref is None:
        return json.load(open(os.path.join(ROOT, path), encoding="utf-8"))
    try:
        out = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=ROOT, check=True, capture_output=True).stdout
        return json.loads(out)
    except subprocess.CalledProcessError:
        return {"entries": [], "changes": []}


def ref_date(ref):
    out = subprocess.run(["git", "show", "-s", "--format=%cs", ref], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return out or "0000-00-00"


def one(s):
    return " ".join(str(s or "").split())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", help="git ref of the previous issue (default: newsletter/last_issue.txt)")
    ap.add_argument("--month", help="issue month YYYY-MM (default: this month)")
    a = ap.parse_args()
    since = a.since or (open(LAST).read().strip() if os.path.exists(LAST) else None)
    if not since:
        raise SystemExit("No previous issue recorded: pass --since <git-ref> for the first issue.")
    month = a.month or datetime.date.today().strftime("%Y-%m")
    d0, d1 = load_at(since, "public/data.json"), load_at(None, "public/data.json")
    r0, r1 = load_at(since, "public/reports.json"), load_at(None, "public/reports.json")
    old_d, old_r = {e["id"] for e in d0["entries"]}, {e["id"] for e in r0["entries"]}
    new_d = sorted([e for e in d1["entries"] if e["id"] not in old_d], key=lambda e: -e.get("score", 0))
    new_r = sorted([e for e in r1["entries"] if e["id"] not in old_r], key=lambda e: (-e.get("score", 0), e.get("date", "")))
    cur_d = {e["id"] for e in d1["entries"]}
    gone = [e for e in d0["entries"] if e["id"] not in cur_d]
    start = ref_date(since)
    changes = [c for c in d1.get("changes", []) if c[0] > start]

    L = []
    L.append(f"Subject: New this month / 本月新增 ({month}): {len(new_d)} datasets, {len(new_r)} reports")
    L.append("")
    L.append(f"Finance Research Data Dictionary · {month}")
    L.append("")
    L.append(f"This month we added {len(new_d)} free datasets and {len(new_r)} reports. Every link was opened and checked before listing.")
    L.append(f"本月新收录 {len(new_d)} 个免费数据集、{len(new_r)} 份报告，所有链接收录前都打开核对过。")
    L.append("")
    if new_d:
        L.append("## New datasets / 新增数据集")
        L.append("")
        for e in new_d:
            L.append(f"**[{one(e['en']['name'])}]({SITE}/d/{e['id']}/)** · {one(e['zh']['name'])}  ")
            L.append(f"{one(e['en']['what'])}  ")
            L.append(f"{one(e['zh']['what'])}")
            L.append("")
    if new_r:
        L.append("## New reports / 新增报告")
        L.append("")
        for r in new_r:
            L.append(f"**[{one(r['en']['name'])}]({SITE}/r/{r['id']}/)** · {one(r.get('prov'))}, {one(r.get('date'))}  ")
            L.append(f"{one(r['en']['what'])}  ")
            L.append(f"{one(r['zh']['what'])}")
            L.append("")
    if changes or gone:
        L.append("## Updates and link changes / 更新与链接变动")
        L.append("")
        for c in changes:
            L.append(f"- {c[0]}: {one(c[2])} / {one(c[1])}")
        for e in gone:
            L.append(f"- Removed / 已移除: {one(e['en']['name'])} (link no longer works or data no longer free / 链接失效或不再免费)")
        L.append("")
    L.append("## Know a free dataset we are missing? / 有遗漏的免费数据？")
    L.append("")
    L.append(f"Submit it on the site: {SITE}/#submit · 欢迎在网站提交：{SITE}/#submit")
    L.append("")
    L.append("---")
    L.append(f"You get this because you subscribed at {SITE}/#news . Unsubscribe with the link below; one click. "
             "你收到这封邮件是因为你在本站订阅了每月邮件，点下方链接即可一键退订。")
    L.append("Finance Research Data Dictionary is an independent project, not an official project of any university. "
             "本站是个人独立项目，不代表任何大学。")
    L.append("")

    os.makedirs(os.path.join(ROOT, "newsletter", "drafts"), exist_ok=True)
    out = os.path.join(ROOT, "newsletter", "drafts", f"{month}.md")
    open(out, "w", encoding="utf-8").write("\n".join(L))
    print(f"{out}: {len(new_d)} datasets, {len(new_r)} reports, {len(changes)} changelog lines, {len(gone)} removed (since {since[:10]}, {start})")


if __name__ == "__main__":
    main()
