"""Tell Bing (and other IndexNow search engines) which pages changed.

  python3 -B tools/seo/indexnow.py --all              # every URL in sitemap.xml
  python3 -B tools/seo/indexnow.py --since HEAD~1     # pages changed since a commit
  python3 -B tools/seo/indexnow.py /topeka/ /pricing/ # specific paths

The key file (<KEY>.txt at the site root) proves we own aroodog.com. The
GitHub Action in .github/workflows/indexnow.yml runs this with --since after
every Pages deploy. Only URLs listed in sitemap.xml are ever sent.
"""
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HOST = "aroodog.com"
BASE = "https://" + HOST
KEY = "fa8fc736eaa4c815e8452e2321feedf9"
ENDPOINT = "https://api.indexnow.org/indexnow"


def sitemap_urls():
    return re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text())


def changed_since(rev):
    out = subprocess.run(["git", "diff", "--name-only", rev, "HEAD"], cwd=ROOT,
                         capture_output=True, text=True, check=True).stdout.split()
    urls = []
    for f in out:
        if f == "index.html":
            urls.append(BASE + "/")
        elif f.endswith("/index.html"):
            urls.append(BASE + "/" + f[: -len("index.html")])
    return urls


def submit(urls):
    allowed = set(sitemap_urls())
    urls = sorted(u for u in set(urls) if u in allowed)
    if not urls:
        print("nothing to submit")
        return
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": BASE + "/" + KEY + ".txt",
                       "urlList": urls}).encode()
    req = urllib.request.Request(ENDPOINT, data=body, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("IndexNow", r.status, "for", len(urls), "URL(s)")
    except urllib.error.HTTPError as e:
        # 200/202 = accepted. 403 = key file not reachable yet. 422 = URL not on this host.
        print("IndexNow error", e.code, e.read().decode()[:300])
        sys.exit(1)
    for u in urls:
        print(" ", u)


def main(args):
    if args == ["--all"]:
        submit(sitemap_urls())
    elif len(args) == 2 and args[0] == "--since":
        submit(changed_since(args[1]))
    elif args:
        submit([BASE + "/" + a.lstrip("/") for a in args])
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
