"""Tell Bing (and the other IndexNow engines: Yandex, Seznam, Naver, Yep) which pages changed.

Usage:
  python3 scripts/indexnow.py --all                 # every URL in public/sitemap.xml
  python3 scripts/indexnow.py --since <git-rev>     # only pages changed since that commit
  add --dry-run to print the list without sending

The key file public/<KEY>.txt must stay in place: the engines fetch it to check that the
submission really comes from the site owner. GitHub Actions (.github/workflows/indexnow.yml)
runs this after every push to main that changes public/, so nothing has to be done by hand.
Google does not use IndexNow; it reads sitemap.xml (submitted in Search Console).
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

SITE = "https://finance-data-dictionary.pages.dev"
HOST = "finance-data-dictionary.pages.dev"
KEY = "895c60dae08a28a2f2aba9aa36ba649b"
ENDPOINT = "https://api.indexnow.org/indexnow"
# Cloudflare refuses Python's default "Python-urllib" user agent, so send a named one.
UA = {"User-Agent": "finance-data-dictionary-indexnow/1.0 (+https://finance-data-dictionary.pages.dev/)"}
ROOT = pathlib.Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"


def sitemap_urls():
    text = (PUBLIC / "sitemap.xml").read_text(encoding="utf-8")
    return re.findall(r"<loc>([^<]+)</loc>", text)


def changed_urls(since):
    """Map public/<path>/index.html files changed since `since` to their page URLs."""
    out = subprocess.run(
        ["git", "diff", "--name-only", f"{since}..HEAD", "--", "public/"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.split()
    urls = set()
    for f in out:
        rel = f[len("public/"):]
        if rel == "index.html":
            urls.add(SITE + "/")
        elif rel.endswith("/index.html"):
            urls.add(f"{SITE}/{rel[:-len('index.html')]}")
        elif rel in ("data.json", "reports.json"):
            urls.add(SITE + "/")  # the main page shows these catalogues
    # Pages that were added or changed are in the sitemap; removed pages are sent too,
    # so the engines learn that they are gone.
    return sorted(urls)


def wait_until_live(url, tries=20, pause=15):
    for _ in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
                if r.status == 200 and r.read().decode().strip() == KEY:
                    print("Key file is live.")
                    return True
                print(f"Key file: HTTP {r.status}, content does not match yet")
        except urllib.error.HTTPError as e:
            print(f"Key file: HTTP {e.code}")
        except (urllib.error.URLError, TimeoutError) as e:
            print(f"Key file: {e}")
        time.sleep(pause)
    return False


def submit(urls):
    for i in range(0, len(urls), 10000):
        body = json.dumps({
            "host": HOST,
            "key": KEY,
            "keyLocation": f"{SITE}/{KEY}.txt",
            "urlList": urls[i:i + 10000],
        }).encode()
        req = urllib.request.Request(
            ENDPOINT, data=body, method="POST",
            headers={"Content-Type": "application/json; charset=utf-8", **UA},
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                print(f"IndexNow: HTTP {r.status}, {len(urls[i:i + 10000])} URLs accepted")
        except urllib.error.HTTPError as e:
            print(f"IndexNow: HTTP {e.code} {e.read().decode(errors='replace')[:300]}")
            return False
    return True


def main():
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--all", action="store_true")
    g.add_argument("--since")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()

    urls = sitemap_urls() if a.all else changed_urls(a.since)
    print(f"{len(urls)} URLs to submit")
    for u in urls[:20]:
        print("  " + u)
    if len(urls) > 20:
        print(f"  ... and {len(urls) - 20} more")
    if not urls or a.dry_run:
        return 0
    if not wait_until_live(f"{SITE}/{KEY}.txt"):
        print("Key file is not live yet; nothing sent.")
        return 1
    time.sleep(60)  # give Cloudflare Pages time to finish publishing the new pages
    return 0 if submit(urls) else 1


if __name__ == "__main__":
    sys.exit(main())
