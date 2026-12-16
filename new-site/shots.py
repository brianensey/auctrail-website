#!/usr/bin/env python3
"""Takes the website screenshots from the live demo (demo.auctrail.com) into <output folder>/img/.

Run inside the Playwright image (it has Python, Playwright and Chromium):
    python3 shots.py <output folder>
The demo signs in with its public demo account (filled in on its sign-in page).
"""
import os
import sys

from playwright.sync_api import sync_playwright

BASE = "https://demo.auctrail.com"
OUT = os.path.join(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "out"), "img")
os.makedirs(OUT, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)

    def settle():
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(800)

    def shot(name, path=None):
        if path:
            page.goto(BASE + path)
        settle()
        page.screenshot(path=os.path.join(OUT, name + ".jpg"), type="jpeg", quality=82)
        print("saved", name)

    # Sign in with the demo account the sign-in page fills in.
    page.goto(BASE + "/login")
    page.click("button[type=submit]")
    page.wait_for_url(BASE + "/")
    shot("dashboard")
    shot("assets", "/assets")
    shot("intake", "/intake")
    shot("dispositions", "/dispositions")
    shot("reports", "/reports")

    # A closed item: shows approval, how it left and its history.
    page.goto(BASE + "/assets?status=closed")
    settle()
    page.click("a:has-text('Lenovo ThinkPad T470 laptops')")
    page.wait_for_url(BASE + "/assets/**")
    shot("item")

    browser.close()

print("SHOTS_OK", sorted(os.listdir(OUT)))

# Tell Bing and the other IndexNow search engines that the pages changed. Google has no such service: it reads sitemap.xml.
try:
    import json
    import re
    import urllib.request
    site = os.path.dirname(OUT)
    urls = re.findall(r"<loc>(.*?)</loc>", open(os.path.join(site, "sitemap.xml")).read())
    key = next(n[:-4] for n in os.listdir(site) if re.fullmatch(r"[0-9a-f]{32}[.]txt", n))
    body = json.dumps({"host": "auctrail.com", "key": key, "urlList": urls}).encode()
    request = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    print("SEARCH_ENGINES_TOLD", urllib.request.urlopen(request, timeout=20).status, len(urls), "pages")
except Exception as error:
    print("SEARCH_ENGINES_NOT_TOLD", error)
