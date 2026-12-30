#!/usr/bin/env python3
"""Last step of a website update: checks the pictures are there and tells the search engines the pages changed.

    python3 shots.py <output folder>
Until Dec 24, 2026 this also took the app screenshots from the live demo. They are now in new-site/img/ and build.py copies them.
"""
import os
import sys

OUT = os.path.join(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "out"), "img")
need = ["dashboard", "assets", "item", "sign", "intake", "approvals", "received", "disposal", "pickup", "dispositions", "reports", "front-page"]
missing = [n for n in need if not os.path.exists(os.path.join(OUT, n + ".jpg"))]
if missing or not os.path.exists(os.path.join(OUT, "front-page.mp4")):
    sys.exit("STOP: pictures missing: " + ", ".join(missing or ["front-page.mp4"]))
print("SHOTS_OK", len(os.listdir(OUT)), "pictures")

# Tell Bing and the other IndexNow search engines that the pages changed. Google has no such service: it reads sitemap.xml.
try:
    import json
    import re
    import urllib.request
    site = os.path.dirname(OUT)
    urls = re.findall(r"<loc>(.*?)</loc>", open(os.path.join(site, "sitemap.xml")).read())
    key = next(n[:-4] for n in os.listdir(site) if re.fullmatch(r"[0-9a-f]{32}[.]txt", n))
    body = json.dumps({"host": "surtrail.com", "key": key, "urlList": urls}).encode()
    request = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    print("SEARCH_ENGINES_TOLD", urllib.request.urlopen(request, timeout=20).status, len(urls), "pages")
except Exception as error:
    print("SEARCH_ENGINES_NOT_TOLD", error)
