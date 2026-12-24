#!/usr/bin/env python3
"""Builds the static auctrail.com pages from one shared header and footer (Dec 13, 2026)."""
import json
import os
import shutil
import sys
import time

# Usage: python3 build.py <output folder>   (site.css sits next to this script)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out"))
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "site.css"), os.path.join(OUT, "site.css"))
# Pictures made for the site. The demo screenshots (shots.py) go in the same folder.
shutil.copytree(os.path.join(HERE, "img"), os.path.join(OUT, "img"), dirs_exist_ok=True)
VER = time.strftime("%Y%m%d%H%M", time.gmtime())  # new on every build, so browsers always fetch the latest styles and pictures
DEMO = "https://demo.auctrail.com"
# Where the plan buttons go: the app's sign-up, with the plan picked. It ends in Stripe's card form.
SIGNUP = "https://app.auctrail.com/signup?plan="
# Change to True when v2 and live Stripe payments are on at app.auctrail.com. Until then the buttons can't be used.
# Closed again Dec 23, 2026 while the new flow is built (Brian). True opens the plan buttons and takes the bar off every page.
# The live signup page is closed separately: Cloudflare redirect rule "Signup closed until launch" on app.auctrail.com/signup.
SIGNUP_OPEN = False
DEV_BAR = "" if SIGNUP_OPEN else """  <div class="devbar" role="status"><b>Under development</b> Auctrail isn’t open for new agencies yet. Features and prices may change before launch.</div>
"""

SITE = "https://auctrail.com"
# IndexNow (Bing, DuckDuckGo's source, Yandex and others): this key only proves we own the site, and it is public by design.
INDEXNOW_KEY = "e510063958366dfb23623a6b170cd362"
# Visit counts come from Cloudflare Web Analytics, turned on for auctrail.com in the Cloudflare dashboard
# (Brian, Dec 18, 2026; replaced Google Analytics after Coalition's privacy scan). It sets no cookies and
# Cloudflare adds its small script itself, so nothing is needed in these pages for it.
# Umami (Brian, Dec 21, 2026) also counts visits: our own copy on the Coolify server, no cookies.
# The website ID is public by design. data-domains keeps previews and test copies out of the counts.
ANALYTICS = ('<script defer src="https://stats.alderbrim.net/script.js" '
             'data-website-id="c7e38eaa-1c17-49bf-903d-04aaf5028f1f" '
             'data-domains="auctrail.com,www.auctrail.com"></script>')
# Google Search Console now verifies auctrail.com by this public meta tag (it used to verify through Google Analytics).
INDEXED = []  # every page that belongs in the sitemap
# Tells search engines who we are and what the product is. Only says what the pages say.
ABOUT = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "Organization", "@id": SITE + "/#org", "name": "Auctrail", "legalName": "Auctrail LLC", "url": SITE + "/", "email": "info@auctrail.com",
     "address": {"@type": "PostalAddress", "postOfficeBoxNumber": "1111", "addressLocality": "Choctaw", "addressRegion": "OK", "postalCode": "73020", "addressCountry": "US"}},
    {"@type": "WebSite", "@id": SITE + "/#site", "name": "Auctrail", "url": SITE + "/", "publisher": {"@id": SITE + "/#org"}},
    {"@type": "SoftwareApplication", "name": "Auctrail", "url": SITE + "/", "applicationCategory": "BusinessApplication", "operatingSystem": "Web browser",
     "description": "Surplus property management software for cities, counties, school districts and other public agencies.", "publisher": {"@id": SITE + "/#org"}},
]})

NAV = [("Product", "/"), ("How it works", "/how-it-works/"), ("Security", "/security/"), ("Hardware", "/hardware/"), ("Pricing", "/pricing/"), ("Contact", "/contact/")]


def page(path, title, desc, active, body, ld=None, bar=""):
    on = ' class="on" aria-current="page"'
    links = "\n      ".join(
        '<a' + (on if label == active else '') + ' href="' + href + '">' + label + '</a>' for label, href in NAV
    )
    url = SITE + "/" + path.removesuffix("index.html")
    if path == "404.html":
        seo = '<meta name="robots" content="noindex">'
    else:
        INDEXED.append(url)
        seo = f'''<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Auctrail">
<meta property="og:image" content="{SITE}/img/dashboard.jpg">
<meta name="twitter:card" content="summary_large_image">'''
        if path == "index.html":
            seo += f'\n<script type="application/ld+json">{ABOUT}</script>'
        if ld:  # extra search-engine data for one page (guides: article + questions)
            seo += f'\n<script type="application/ld+json">{json.dumps(ld)}</script>'
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
{seo}
<meta name="theme-color" content="#070C12">
<meta name="google-site-verification" content="O4OH2WnlyhIwresO0TkXfWNyAHOzNuceaw2ZlAQ61A0">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/site.css?v={VER}">
{ANALYTICS}
</head>
<body>
{DEV_BAR}{bar}  <header class="top">
    <a class="logo" href="/" aria-label="Auctrail home">auctrail<span>.</span><sup>TM</sup></a>
    <nav class="pills" id="mainnav" aria-label="Main">
      {links}
    </nav>
    <button class="menu" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mainnav"><span></span><span></span><span></span></button>
  </header>
{body}
  <footer class="foot">
    <a class="logo small" href="/">auctrail<span>.</span><sup>TM</sup></a>
    <nav aria-label="Footer">
      <a href="/">Product</a><a href="/how-it-works/">How it works</a><a href="/security/">Security</a><a href="/hardware/">Hardware</a><a href="/pricing/">Pricing</a><a href="/surplus-property-disposal-form/">Free form</a><a href="/guides/">Guides</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a>
    </nav>
    <span>© 2026 Auctrail LLC</span>
  </footer>
<script>
  (function () {{
    var b = document.querySelector(".menu"), h = document.querySelector(".top");
    b.addEventListener("click", function () {{
      var open = h.classList.toggle("open");
      b.setAttribute("aria-expanded", open);
      b.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    }});
  }})();
</script>
</body>
</html>
"""
    target = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        f.write(html)


def shot(name, caption, alt):
    """A screenshot from the live demo (made by shots.py into /img/)."""
    return (f'<figure class="shot"><img src="/img/{name}.jpg?v={VER}" width="1440" height="900" loading="lazy" alt="{alt}">'
            f'<figcaption>{caption}</figcaption></figure>')


CTA = f"""
  <section class="wrap">
    <div class="cta">
      <h2>Ready to retire the surplus spreadsheet?</h2>
      <a class="btn btn-ink" href="{DEMO}" target="_blank" rel="noopener">Try the demo</a>
    </div>
  </section>
"""

# Faint white line icons for the cards on the home page and How it works. Decoration only, so screen readers skip them.
def icon(shapes):
    return f'<svg class="agency" viewBox="0 0 64 64" aria-hidden="true">{shapes}</svg>'


# A round city seal with a domed city hall
SEAL = icon('<path d="M32.0 2.0L35.6 4.6L39.8 3.0L42.6 6.5L47.0 6.0L48.8 10.1L53.2 10.8L53.9 15.2L58.0 17.0L57.5 21.4L61.0 24.2L59.4 28.4L62.0 32.0L59.4 35.6L61.0 39.8L57.5 42.6L58.0 47.0L53.9 48.8L53.2 53.2L48.8 53.9L47.0 58.0L42.6 57.5L39.8 61.0L35.6 59.4L32.0 62.0L28.4 59.4L24.2 61.0L21.4 57.5L17.0 58.0L15.2 53.9L10.8 53.2L10.1 48.8L6.0 47.0L6.5 42.6L3.0 39.8L4.6 35.6L2.0 32.0L4.6 28.4L3.0 24.2L6.5 21.4L6.0 17.0L10.1 15.2L10.8 10.8L15.2 10.1L17.0 6.0L21.4 6.5L24.2 3.0L28.4 4.6Z"/><circle cx="32" cy="32" r="23"/><path d="M32 14v5M25 27a7 8 0 0 1 14 0M20 27h24v4H20zM23 31v11M29 31v11M35 31v11M41 31v11M19 42h26v4H19z"/>')
# Two books standing, one leaning, on a shelf
BOOKS = icon('<g transform="translate(-3)"><path d="M8 10h12v44H8zM8 18h12M8 46h12M20 16h11v38H20zM20 23h11M20 47h11M34.5 17.5l10.6-2.8 9.9 36.6-10.6 2.8zM36.4 24.500l10.600-2.800M42.500 47.200l10.600-2.800M4 54h56"/></g>')
# A shield badge with a star
BADGE = icon('<g transform="translate(-7)"><path d="M32 4c5 4 11 5.500 17 4l6 9c-3 5-3 9-1 15 2 13-8 22-22 28C18 54 8 45 10 32c2-6 2-10-1-15l6-9c6 1.500 12 0 17-4z"/><path d="M32 19l3.500 7.700 8.400.9-6.300 5.600 1.800 8.300L32 37.300l-7.400 4.200 1.800-8.300-6.300-5.600 8.400-.9z"/></g>')

# ---------- Product (home) ----------
page("index.html", "Surplus Property Management Software for Government | Auctrail",
     "Track surplus property from intake to council approval to disposal. Built for cities, counties and school districts, with approval memos and a full audit trail.",
     "Product", f"""
  <section class="hero">
    <p class="chip mono">Ticket 26-00062 · Submitted → Approved</p>
    <h1>Surplus property, from first photo to final sign-off.</h1>
    <p class="lede">Surplus property management software for cities, counties and school districts. Log, approve and close out everything you no longer need, with council-ready memos included.</p>
    <div class="row">
      <a class="btn btn-green" href="{DEMO}" target="_blank" rel="noopener">Try the demo</a>
      <a class="btn btn-dark" href="/how-it-works/">See how it works</a>
    </div>
  </section>

  <section class="wrap offerwrap">
    <div class="offer">
      <div>
        <p class="mono green">Two spots</p>
        <h2>Get Auctrail free for a year.</h2>
        <p>We’re choosing two organizations to use the Basic plan free for 12 months. All we ask is your honest feedback along the way.</p>
      </div>
      <a class="btn btn-green" href="/free-year/">Apply for a free year</a>
    </div>
  </section>

  <section class="wrap">
<!-- ===== Auctrail app animation (drop-in block for the front page) ===== -->
<style>
.atw{{max-width:1000px;margin:0 auto;padding:0}}
.atw svg{{display:block;width:100%;height:auto;border-radius:14px;border:1px solid #22415A;box-shadow:0 24px 60px rgba(0,0,0,.45);font-family:"Inter Tight",system-ui,sans-serif}}
.atw svg *{{transform-box:fill-box}}
.atw .a{{animation-duration:20s;animation-iteration-count:infinite;animation-fill-mode:both;animation-timing-function:ease-in-out}}
.atw .steps{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:14px}}
.atw .steps span{{padding:9px 6px;border-radius:999px;border:1px solid #22415A;color:#7F8F9C;font-size:14px;font-weight:500;text-align:center;animation:20s infinite both}}
.atw .steps b{{color:inherit;font-weight:700;margin-right:4px}}
.atw .steps span:nth-child(1){{animation-name:p1}}.atw .steps span:nth-child(2){{animation-name:p2}}.atw .steps span:nth-child(3){{animation-name:p3}}.atw .steps span:nth-child(4){{animation-name:p4}}
@keyframes sA{{0%,24.00%{{opacity:1}}25.25%,100%{{opacity:0}}}}
.sA{{animation-name:sA}}
@keyframes sB{{0%,22.75%{{opacity:0}}24.00%,33.00%{{opacity:1}}34.25%,100%{{opacity:0}}}}
.sB{{animation-name:sB}}
@keyframes sC{{0%,31.75%{{opacity:0}}33.00%,46.00%{{opacity:1}}47.25%,100%{{opacity:0}}}}
.sC{{animation-name:sC}}
@keyframes sD{{0%,44.75%{{opacity:0}}46.00%,60.00%{{opacity:1}}61.25%,100%{{opacity:0}}}}
.sD{{animation-name:sD}}
@keyframes sE{{0%,58.75%{{opacity:0}}60.00%,97.00%{{opacity:1}}98.25%,100%{{opacity:0}}}}
.sE{{animation-name:sE}}
@keyframes e1{{0%,59.25%{{opacity:0}}60.00%,74.00%{{opacity:1}}74.75%,100%{{opacity:0}}}}
.e1{{animation-name:e1}}
@keyframes e2{{0%,73.25%{{opacity:0}}74.00%,97.00%{{opacity:1}}97.75%,100%{{opacity:0}}}}
.e2{{animation-name:e2}}
@keyframes ty1{{0%,4.00%{{transform:translateX(0)}}8.00%,100%{{transform:translateX(150px)}}}}
.ty1{{animation-name:ty1;animation-timing-function:steps(8,end)}}
@keyframes ty2{{0%,9.00%{{transform:translateX(0)}}14.50%,100%{{transform:translateX(250px)}}}}
.ty2{{animation-name:ty2;animation-timing-function:steps(22,end)}}
@keyframes ty3{{0%,49.50%{{transform:translateX(0)}}54.00%,100%{{transform:translateX(120px)}}}}
.ty3{{animation-name:ty3;animation-timing-function:steps(12,end)}}
@keyframes fairOn{{0%,16.25%{{opacity:0}}16.50%,24.00%{{opacity:1}}24.25%,100%{{opacity:0}}}}
.fairOn{{animation-name:fairOn}}
@keyframes tickC{{0%,37.25%{{opacity:0}}37.50%,46.00%{{opacity:1}}46.25%,100%{{opacity:0}}}}
.tickC{{animation-name:tickC}}
@keyframes cnt0{{0%,37.50%{{opacity:1}}37.55%,100%{{opacity:0}}}}
.cnt0{{animation-name:cnt0}}
@keyframes cnt1{{0%,37.45%{{opacity:0}}37.50%,46.00%{{opacity:1}}46.05%,100%{{opacity:0}}}}
.cnt1{{animation-name:cnt1}}
@keyframes st1{{0%,23.75%{{opacity:0}}24.00%,33.00%{{opacity:1}}33.25%,100%{{opacity:0}}}}
.st1{{animation-name:st1}}
@keyframes st3{{0%,59.75%{{opacity:0}}60.00%,74.00%{{opacity:1}}74.25%,100%{{opacity:0}}}}
.st3{{animation-name:st3}}
@keyframes st4{{0%,73.75%{{opacity:0}}74.00%,97.00%{{opacity:1}}97.25%,100%{{opacity:0}}}}
.st4{{animation-name:st4}}
@keyframes p1{{0%,33.00%{{background:#009A5C;color:#fff;border-color:#009A5C}}34.00%,100%{{background:transparent;color:#7F8F9C;border-color:#22415A}}}}
@keyframes p2{{0%,32.50%{{background:transparent;color:#7F8F9C;border-color:#22415A}}33.00%,60.00%{{background:#009A5C;color:#fff;border-color:#009A5C}}61.00%,100%{{background:transparent;color:#7F8F9C;border-color:#22415A}}}}
@keyframes p3{{0%,59.50%{{background:transparent;color:#7F8F9C;border-color:#22415A}}60.00%,74.00%{{background:#009A5C;color:#fff;border-color:#009A5C}}75.00%,100%{{background:transparent;color:#7F8F9C;border-color:#22415A}}}}
@keyframes p4{{0%,73.50%{{background:transparent;color:#7F8F9C;border-color:#22415A}}74.00%,97.00%{{background:#009A5C;color:#fff;border-color:#009A5C}}98.00%,100%{{background:transparent;color:#7F8F9C;border-color:#22415A}}}}
@keyframes nav{{0.00%,31.50%{{transform:translateY(0px)}}32.50%,60.00%{{transform:translateY(40px)}}61.00%,100.00%{{transform:translateY(80px)}}}}
.nav{{animation-name:nav}}
@keyframes cur{{0.00%{{transform:translate(640px,420px)}}3.50%,8.00%{{transform:translate(420px,206px)}}8.75%,14.50%{{transform:translate(640px,206px)}}16.00%,16.75%{{transform:translate(478px,341px)}}20.50%,22.50%{{transform:translate(636px,430px)}}31.00%,32.50%{{transform:translate(78px,196px)}}36.50%,38.00%{{transform:translate(244px,214px)}}42.00%,43.75%{{transform:translate(844px,470px)}}49.00%,54.00%{{transform:translate(520px,404px)}}56.50%,58.00%{{transform:translate(836px,452px)}}69.50%,71.50%{{transform:translate(866px,96px)}}82.50%,100.00%{{transform:translate(700px,470px)}}}}
.cur{{animation-name:cur}}
.cur{{animation-timing-function:cubic-bezier(.45,0,.25,1)}}
@keyframes clk{{0%{{opacity:0;transform:scale(.3)}}4.90%{{opacity:0;transform:scale(.3)}}5.00%{{opacity:.85;transform:scale(.5)}}6.75%{{opacity:0;transform:scale(1.5)}}6.80%{{opacity:0;transform:scale(.3)}}9.90%{{opacity:0;transform:scale(.3)}}10.00%{{opacity:.85;transform:scale(.5)}}11.75%{{opacity:0;transform:scale(1.5)}}11.80%{{opacity:0;transform:scale(.3)}}16.40%{{opacity:0;transform:scale(.3)}}16.50%{{opacity:.85;transform:scale(.5)}}18.25%{{opacity:0;transform:scale(1.5)}}18.30%{{opacity:0;transform:scale(.3)}}21.90%{{opacity:0;transform:scale(.3)}}22.00%{{opacity:.85;transform:scale(.5)}}23.75%{{opacity:0;transform:scale(1.5)}}23.80%{{opacity:0;transform:scale(.3)}}31.90%{{opacity:0;transform:scale(.3)}}32.00%{{opacity:.85;transform:scale(.5)}}33.75%{{opacity:0;transform:scale(1.5)}}33.80%{{opacity:0;transform:scale(.3)}}37.40%{{opacity:0;transform:scale(.3)}}37.50%{{opacity:.85;transform:scale(.5)}}39.25%{{opacity:0;transform:scale(1.5)}}39.30%{{opacity:0;transform:scale(.3)}}42.90%{{opacity:0;transform:scale(.3)}}43.00%{{opacity:.85;transform:scale(.5)}}44.75%{{opacity:0;transform:scale(1.5)}}44.80%{{opacity:0;transform:scale(.3)}}49.90%{{opacity:0;transform:scale(.3)}}50.00%{{opacity:.85;transform:scale(.5)}}51.75%{{opacity:0;transform:scale(1.5)}}51.80%{{opacity:0;transform:scale(.3)}}57.40%{{opacity:0;transform:scale(.3)}}57.50%{{opacity:.85;transform:scale(.5)}}59.25%{{opacity:0;transform:scale(1.5)}}59.30%{{opacity:0;transform:scale(.3)}}70.90%{{opacity:0;transform:scale(.3)}}71.00%{{opacity:.85;transform:scale(.5)}}72.75%{{opacity:0;transform:scale(1.5)}}72.80%{{opacity:0;transform:scale(.3)}}100%{{opacity:0}}}}.clk{{animation-name:clk;transform-origin:50% 50%}}
@media(max-width:600px){{.atw{{padding:0}}.atw .steps{{grid-template-columns:repeat(2,minmax(0,1fr))}}.atw .steps span{{font-size:13px}}}}
@media (prefers-reduced-motion:reduce){{.atw .sA,.atw .sB,.atw .sC,.atw .sD,.atw .e1,.atw .cur{{opacity:0}}.atw .sE,.atw .e2{{opacity:1}}}}
</style>
<figure class="atw" aria-label="Animation: an item is entered in Auctrail, put on an approval memo, approved by council and closed out at auction">
<svg viewBox="0 0 960 560" role="img" aria-hidden="true">
<style>
.lb{{font-size:10.5px;fill:#A9B6C1;font-weight:500}} .val{{font-size:12px;fill:#E8EEF3}} .in{{fill:#0B1824;stroke:#2A4258}}
.card{{fill:#111F2C;stroke:#22384C}} .ct{{font-size:13px;font-weight:600;fill:#2FBF7F}} .h1{{font-size:22px;font-weight:700;fill:#A9CBEF}}
.sm{{font-size:11px;fill:#8FA0AE}} .crumb{{font-size:10.5px;fill:#8FA0AE}} .th text{{font-size:10px;fill:#8FA0AE;font-weight:600}}
.td{{font-size:11.5px;fill:#E8EEF3}} .ln{{stroke:#1C3043}}
</style>
<rect width="960" height="560" fill="#0B141D"/>
<rect width="960" height="34" fill="#13212E"/><circle cx="18" cy="17" r="4.5" fill="#35566F"/><circle cx="33" cy="17" r="4.5" fill="#35566F"/><circle cx="48" cy="17" r="4.5" fill="#35566F"/><rect x="330" y="9" width="300" height="16" rx="8" fill="#0B1824"/><text x="480" y="21" fill="#7F8F9C" font-size="9.5" text-anchor="middle">app.auctrail.com</text><rect x="196" y="40" width="240" height="0" /><rect y="34" width="176" height="526" fill="#0E1A26"/><line x1="176" y1="34" x2="176" y2="560" stroke="#1A2E40"/><text x="20" y="72" fill="#fff" font-family="Plus Jakarta Sans,system-ui,sans-serif" font-weight="800" font-size="21">auctrail<tspan fill="#009A5C">.</tspan></text><g class="a nav"><rect x="10" y="140" width="156" height="32" rx="7" fill="#12283A"/><rect x="10" y="140" width="3" height="32" fill="#009A5C"/></g><rect x="26" y="109" width="13" height="13" rx="3" fill="none" stroke="#8FA0AE" stroke-width="1.4"/><text x="50" y="120" font-size="13" font-weight="500" fill="#C9D4DD">Home</text><rect x="26" y="149" width="13" height="13" rx="3" fill="none" stroke="#8FA0AE" stroke-width="1.4"/><text x="50" y="160" font-size="13" font-weight="500" fill="#C9D4DD">Intake</text><rect x="26" y="189" width="13" height="13" rx="3" fill="none" stroke="#8FA0AE" stroke-width="1.4"/><text x="50" y="200" font-size="13" font-weight="500" fill="#C9D4DD">Approvals</text><rect x="26" y="229" width="13" height="13" rx="3" fill="none" stroke="#8FA0AE" stroke-width="1.4"/><text x="50" y="240" font-size="13" font-weight="500" fill="#C9D4DD">Assets</text><rect x="26" y="269" width="13" height="13" rx="3" fill="none" stroke="#8FA0AE" stroke-width="1.4"/><text x="50" y="280" font-size="13" font-weight="500" fill="#C9D4DD">Close out</text><rect x="26" y="309" width="13" height="13" rx="3" fill="none" stroke="#8FA0AE" stroke-width="1.4"/><text x="50" y="320" font-size="13" font-weight="500" fill="#C9D4DD">Reports</text><rect x="26" y="349" width="13" height="13" rx="3" fill="none" stroke="#8FA0AE" stroke-width="1.4"/><text x="50" y="360" font-size="13" font-weight="500" fill="#C9D4DD">Settings</text><rect x="12" y="508" width="152" height="40" rx="8" fill="#0B1824" stroke="#1F3548"/><circle cx="32" cy="528" r="10" fill="#1E4A7A"/><text x="32" y="531.5" font-size="8" font-weight="700" fill="#fff" text-anchor="middle">BE</text><text x="48" y="525" font-size="11" font-weight="600" fill="#E8EEF3">Brian Ensey</text><text x="48" y="538" font-size="9.5" fill="#7F8F9C">Tryon City</text>
<g class="a sA"><text x="228" y="62" class="crumb">← Home</text>
<text x="228" y="92" class="h1">New item</text>
<text x="228" y="112" class="sm">Log an item a department no longer needs. Required fields are marked *.</text>
<rect x="806" y="72" width="106" height="26" rx="6" fill="#1D3247"/><text x="859" y="89" font-size="10" fill="#E8EEF3" text-anchor="middle">Import from Excel</text>
<line x1="228" y1="124" x2="912" y2="124" stroke="#4E7FA8" stroke-width="1.5"/>
<rect x="228" y="138" width="456" height="350" rx="10" class="card"/>
<text x="244" y="164" class="ct">The item</text>
<text x="244" y="182" class="lb">Asset tag number *</text><rect x="244" y="190" width="206" height="34" rx="7" class="in"/><clipPath id="c244190"><rect x="245" y="191" width="204" height="32" rx="7"/></clipPath><g clip-path="url(#c244190)"><text x="256" y="212" class="val">PW-01482</text><rect class="a ty1" x="254" y="195" width="206" height="24" fill="#0B1824"/></g>
<text x="462" y="182" class="lb">Item name *</text><rect x="462" y="190" width="206" height="34" rx="7" class="in"/><clipPath id="c462190"><rect x="463" y="191" width="204" height="32" rx="7"/></clipPath><g clip-path="url(#c462190)"><text x="474" y="212" class="val">2014 Ford F-250 pickup</text><rect class="a ty2" x="472" y="195" width="206" height="24" fill="#0B1824"/></g>
<text x="244" y="240" font-size="9.5" fill="#7F8F9C">A ticket number (like 26-00001) is added when you save.</text>
<text x="244" y="266" class="lb">Category *</text><rect x="244" y="274" width="140" height="34" rx="7" class="in"/><clipPath id="c244274"><rect x="245" y="275" width="138" height="32" rx="7"/></clipPath><g clip-path="url(#c244274)"><text x="256" y="296" class="val">Vehicles</text></g>
<text x="396" y="266" class="lb">Quantity *</text><rect x="396" y="274" width="120" height="34" rx="7" class="in"/><clipPath id="c396274"><rect x="397" y="275" width="118" height="32" rx="7"/></clipPath><g clip-path="url(#c396274)"><text x="408" y="296" class="val">1</text></g>
<text x="528" y="266" class="lb">Serial number or VIN</text><rect x="528" y="274" width="140" height="34" rx="7" class="in"/>
<text x="244" y="328" class="lb">Condition *</text>
<g font-size="10.5" text-anchor="middle">
<rect x="244" y="334" width="46" height="24" rx="5" fill="#1D3247"/><text x="267" y="350" fill="#E8EEF3">Good</text>
<rect x="296" y="334" width="40" height="24" rx="5" fill="#1D3247"/><text x="316" y="350" fill="#E8EEF3">Fair</text>
<rect x="342" y="334" width="42" height="24" rx="5" fill="#1D3247"/><text x="363" y="350" fill="#E8EEF3">Poor</text>
<rect x="390" y="334" width="54" height="24" rx="5" fill="#1D3247"/><text x="417" y="350" fill="#E8EEF3">Broken</text>
<g class="a fairOn"><rect x="296" y="334" width="40" height="24" rx="5" fill="#2A5D8F"/><text x="316" y="350" fill="#fff" font-weight="600">Fair</text></g>
</g>
<text x="244" y="384" class="lb">Department *</text><rect x="244" y="392" width="206" height="34" rx="7" class="in"/><clipPath id="c244392"><rect x="245" y="393" width="204" height="32" rx="7"/></clipPath><g clip-path="url(#c244392)"><text x="256" y="414" class="val">Public Works</text></g>
<text x="462" y="384" class="lb">Current location *</text><rect x="462" y="392" width="206" height="34" rx="7" class="in"/><clipPath id="c462392"><rect x="463" y="393" width="204" height="32" rx="7"/></clipPath><g clip-path="url(#c462392)"><text x="474" y="414" class="val">City yard</text></g>
<rect x="586" y="442" width="82" height="30" rx="6" fill="#009A5C"/><text x="627" y="461" font-size="11.5" font-weight="600" fill="#fff" text-anchor="middle">Save item</text>
<rect x="700" y="138" width="212" height="196" rx="10" class="card"/>
<text x="716" y="164" class="ct">What happens next</text>
<g font-size="10.5" fill="#C9D4DD">
<circle cx="724" cy="190" r="8" fill="#2A5D8F"/><text x="724" y="193.5" font-size="9" fill="#fff" text-anchor="middle">1</text><text x="740" y="194"><tspan font-weight="700" fill="#E8EEF3">Submitted</tspan> – you’re here</text>
<circle cx="724" cy="222" r="8" fill="none" stroke="#4E6A82"/><text x="724" y="225.5" font-size="9" text-anchor="middle">2</text><text x="740" y="219"><tspan font-weight="700" fill="#E8EEF3">Pending</tspan> – a manager puts</text><text x="740" y="232">it on a memo sent to council</text>
<circle cx="724" cy="258" r="8" fill="none" stroke="#4E6A82"/><text x="724" y="261.5" font-size="9" text-anchor="middle">3</text><text x="740" y="255"><tspan font-weight="700" fill="#E8EEF3">Approved</tspan> – council said yes;</text><text x="740" y="268">the memo is attached</text>
<circle cx="724" cy="294" r="8" fill="none" stroke="#4E6A82"/><text x="724" y="297.5" font-size="9" text-anchor="middle">4</text><text x="740" y="291"><tspan font-weight="700" fill="#E8EEF3">Closed</tspan> – it’s gone; the item</text><text x="740" y="304">shows how it left</text>
</g></g>
<g class="a sB"><text x="228" y="62" class="crumb">← Assets</text>
<text x="228" y="92" class="h1">2014 Ford F-250 pickup</text><rect x="500" y="76" width="66" height="18" rx="4" fill="#1D3A5C"/><text x="533" y="89" font-size="10.5" font-weight="600" fill="#9CC6F0" text-anchor="middle">Submitted</text>
<text x="228" y="112" class="sm">Ticket 26-00063 · tag PW-01482 · Public Works · added by Brian Ensey</text>
<line x1="228" y1="124" x2="912" y2="124" stroke="#4E7FA8" stroke-width="1.5"/>
<rect x="228" y="136" width="684" height="62" rx="10" class="card"/><line x1="312" y1="158" x2="468" y2="158" stroke="#35566F" stroke-width="2"/><circle cx="300" cy="158" r="11" fill="#009A5C"/><text x="300" y="162" font-size="10" font-weight="700" fill="#fff" text-anchor="middle">1</text><text x="300" y="186" font-size="10.5" fill="#E8EEF3" font-weight="600" text-anchor="middle">Submitted</text><line x1="492" y1="158" x2="648" y2="158" stroke="#35566F" stroke-width="2"/><circle cx="480" cy="158" r="10" fill="none" stroke="#35566F" stroke-width="1.5"/><text x="480" y="162" font-size="10" fill="#7F8F9C" text-anchor="middle">2</text><text x="480" y="186" font-size="10.5" fill="#7F8F9C" font-weight="400" text-anchor="middle">Pending</text><line x1="672" y1="158" x2="828" y2="158" stroke="#35566F" stroke-width="2"/><circle cx="660" cy="158" r="10" fill="none" stroke="#35566F" stroke-width="1.5"/><text x="660" y="162" font-size="10" fill="#7F8F9C" text-anchor="middle">3</text><text x="660" y="186" font-size="10.5" fill="#7F8F9C" font-weight="400" text-anchor="middle">Approved</text><circle cx="840" cy="158" r="10" fill="none" stroke="#35566F" stroke-width="1.5"/><text x="840" y="162" font-size="10" fill="#7F8F9C" text-anchor="middle">4</text><text x="840" y="186" font-size="10.5" fill="#7F8F9C" font-weight="400" text-anchor="middle">Closed</text><rect x="228" y="210" width="440" height="130" rx="10" class="card"/>
<text x="244" y="236" class="ct">Details</text>
<text x="244" y="262" class="lb">Category</text><text x="244" y="278" class="val">Vehicles</text>
<text x="390" y="262" class="lb">Condition</text><text x="390" y="278" class="val">Fair</text>
<text x="520" y="262" class="lb">Quantity</text><text x="520" y="278" class="val">1</text>
<text x="244" y="306" class="lb">Department</text><text x="244" y="322" class="val">Public Works</text>
<text x="390" y="306" class="lb">Location</text><text x="390" y="322" class="val">City yard</text><rect x="684" y="210" width="228" height="74" rx="10" class="card"/><text x="700" y="236" class="ct">History</text><circle cx="710" cy="262" r="9" fill="#1E4A7A"/><text x="710" y="265.5" font-size="7.5" font-weight="700" fill="#fff" text-anchor="middle">BE</text><text x="726" y="261" font-size="10.5" font-weight="600" fill="#E8EEF3">Submitted</text><text x="726" y="274" font-size="9.5" fill="#7F8F9C">Brian Ensey · Dec 20</text></g>
<g class="a sC"><text x="228" y="62" class="crumb">← Approvals</text>
<text x="228" y="92" class="h1">New approval memo</text>
<text x="228" y="112" class="sm">Tick the items to put before council or your approval department.</text>
<line x1="228" y1="124" x2="912" y2="124" stroke="#4E7FA8" stroke-width="1.5"/>
<rect x="228" y="140" width="684" height="300" rx="10" class="card"/>
<g class="th"><text x="270" y="164">Qty</text><text x="306" y="164">Item</text><text x="560" y="164">Ticket · tag</text><text x="660" y="164">Department</text><text x="760" y="164">Condition</text><text x="840" y="164">Status</text></g>
<line x1="228" y1="174" x2="912" y2="174" class="ln"/><rect x="238" y="193" width="13" height="13" rx="3" fill="#0B1824" stroke="#4E6A82"/>
<text x="270" y="204" class="td">1</text><text x="306" y="204" class="td">2009 International 7400 dump truck</text>
<text x="560" y="199" class="td">26-00035</text><text x="560" y="213" font-size="9.5" fill="#7F8F9C">PW-00961</text>
<text x="660" y="204" class="td">Public Works</text><text x="760" y="204" class="td">Poor</text><rect x="840" y="191" width="66" height="18" rx="4" fill="#1D3A5C"/><text x="873" y="204" font-size="10.5" font-weight="600" fill="#9CC6F0" text-anchor="middle">Submitted</text>
<line x1="228" y1="226" x2="912" y2="226" class="ln"/><rect x="238" y="245" width="13" height="13" rx="3" fill="#0B1824" stroke="#4E6A82"/>
<text x="270" y="256" class="td">1</text><text x="306" y="256" class="td">Bobcat S650 skid steer loader</text>
<text x="560" y="251" class="td">26-00040</text><text x="560" y="265" font-size="9.5" fill="#7F8F9C">PW-01290</text>
<text x="660" y="256" class="td">Public Works</text><text x="760" y="256" class="td">Good</text><rect x="840" y="243" width="66" height="18" rx="4" fill="#1D3A5C"/><text x="873" y="256" font-size="10.5" font-weight="600" fill="#9CC6F0" text-anchor="middle">Submitted</text>
<line x1="228" y1="278" x2="912" y2="278" class="ln"/><rect x="238" y="297" width="13" height="13" rx="3" fill="#0B1824" stroke="#4E6A82"/>
<text x="270" y="308" class="td">1</text><text x="306" y="308" class="td">2014 Ford F-250 pickup</text>
<text x="560" y="303" class="td">26-00063</text><text x="560" y="317" font-size="9.5" fill="#7F8F9C">PW-01482</text>
<text x="660" y="308" class="td">Public Works</text><text x="760" y="308" class="td">Fair</text><rect x="840" y="295" width="66" height="18" rx="4" fill="#1D3A5C"/><text x="873" y="308" font-size="10.5" font-weight="600" fill="#9CC6F0" text-anchor="middle">Submitted</text>
<line x1="228" y1="330" x2="912" y2="330" class="ln"/><g class="a tickC"><rect x="228" y="279" width="684" height="50" fill="#2F7BEA" opacity=".10"/><rect x="238" y="297" width="13" height="13" rx="3" fill="#2F7BEA"/><path d="M241 303.5l2.5 2.5 4.5-5" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round"/></g><rect x="238" y="349" width="13" height="13" rx="3" fill="#0B1824" stroke="#4E6A82"/>
<text x="270" y="360" class="td">1</text><text x="306" y="360" class="td">HON 4-drawer file cabinets</text>
<text x="560" y="355" class="td">26-00053</text><text x="560" y="369" font-size="9.5" fill="#7F8F9C">PW-01351</text>
<text x="660" y="360" class="td">Public Works</text><text x="760" y="360" class="td">Good</text><rect x="840" y="347" width="66" height="18" rx="4" fill="#1D3A5C"/><text x="873" y="360" font-size="10.5" font-weight="600" fill="#9CC6F0" text-anchor="middle">Submitted</text>
<line x1="228" y1="382" x2="912" y2="382" class="ln"/><rect x="238" y="401" width="13" height="13" rx="3" fill="#0B1824" stroke="#4E6A82"/>
<text x="270" y="412" class="td">1</text><text x="306" y="412" class="td">Steelcase Leap office chairs</text>
<text x="560" y="407" class="td">26-00052</text><text x="560" y="421" font-size="9.5" fill="#7F8F9C">PW-01350</text>
<text x="660" y="412" class="td">Public Works</text><text x="760" y="412" class="td">Fair</text><rect x="840" y="399" width="66" height="18" rx="4" fill="#1D3A5C"/><text x="873" y="412" font-size="10.5" font-weight="600" fill="#9CC6F0" text-anchor="middle">Submitted</text>
<line x1="228" y1="434" x2="912" y2="434" class="ln"/><g class="a cnt0"><text x="228" y="474" class="sm">0 of 24 items selected</text></g>
<g class="a cnt1"><text x="228" y="474" class="sm" fill="#E8EEF3">1 of 24 items selected</text></g>
<rect x="804" y="456" width="108" height="30" rx="6" fill="#2A5D8F"/><text x="858" y="475" font-size="11.5" font-weight="600" fill="#fff" text-anchor="middle">Create memo</text></g>
<g class="a sD"><text x="228" y="62" class="crumb">← Approvals</text>
<text x="228" y="92" class="h1">Memo 2026-03</text><rect x="398" y="76" width="53" height="18" rx="4" fill="#3A2E12"/><text x="424" y="89" font-size="10.5" font-weight="600" fill="#F2C35E" text-anchor="middle">Pending</text>
<text x="228" y="112" class="sm">1 item · created Dec 20, 2026 by Brian Ensey</text>
<line x1="228" y1="124" x2="912" y2="124" stroke="#4E7FA8" stroke-width="1.5"/>
<rect x="228" y="138" width="684" height="52" rx="10" class="card"/>
<rect x="244" y="150" width="90" height="28" rx="6" fill="#2A5D8F"/><text x="289" y="168" font-size="11" font-weight="600" fill="#fff" text-anchor="middle">Email Sign</text>
<rect x="342" y="150" width="58" height="28" rx="6" fill="#1D3247"/><text x="371" y="168" font-size="11" fill="#E8EEF3" text-anchor="middle">Print</text>
<rect x="408" y="150" width="80" height="28" rx="6" fill="#1D3247"/><text x="448" y="168" font-size="11" fill="#E8EEF3" text-anchor="middle">Save PDF</text>
<rect x="228" y="204" width="684" height="282" rx="10" class="card"/>
<text x="244" y="230" class="ct">Record council’s decision</text>
<text x="244" y="250" class="sm">Ticked items move to Approved, with this memo attached to each.</text>
<g class="th"><text x="244" y="280">Approved</text><text x="330" y="280">Item</text><text x="640" y="280">Department</text></g>
<line x1="228" y1="290" x2="912" y2="290" class="ln"/>
<rect x="264" y="306" width="13" height="13" rx="3" fill="#2F7BEA"/><path d="M267 312.5l2.5 2.5 4.5-5" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round"/>
<text x="330" y="312" class="td">2014 Ford F-250 pickup</text><text x="330" y="326" font-size="9.5" fill="#7F8F9C">Ticket 26-00063 · tag PW-01482</text>
<text x="640" y="318" class="td">Public Works</text>
<line x1="228" y1="340" x2="912" y2="340" class="ln"/>
<text x="244" y="372" class="lb">Approved by *</text><rect x="244" y="380" width="340" height="34" rx="7" class="in"/><clipPath id="c244380"><rect x="245" y="381" width="338" height="32" rx="7"/></clipPath><g clip-path="url(#c244380)"><text x="256" y="402" class="val">City Council</text><rect class="a ty3" x="254" y="385" width="340" height="24" fill="#0B1824"/></g>
<rect x="770" y="438" width="126" height="30" rx="6" fill="#009A5C"/><text x="833" y="457" font-size="11.5" font-weight="600" fill="#fff" text-anchor="middle">Record decision</text></g>
<g class="a sE"><g class="a e1"><text x="228" y="62" class="crumb">← Assets</text>
<text x="228" y="92" class="h1">2014 Ford F-250 pickup</text><rect x="500" y="76" width="59" height="18" rx="4" fill="#0E3B2A"/><text x="530" y="89" font-size="10.5" font-weight="600" fill="#4FD39A" text-anchor="middle">Approved</text>
<text x="228" y="112" class="sm">Ticket 26-00063 · tag PW-01482 · Public Works · added by Brian Ensey</text>
<line x1="228" y1="124" x2="912" y2="124" stroke="#4E7FA8" stroke-width="1.5"/>
<rect x="228" y="136" width="684" height="62" rx="10" class="card"/><line x1="312" y1="158" x2="468" y2="158" stroke="#009A5C" stroke-width="2"/><circle cx="300" cy="158" r="11" fill="#009A5C"/><path d="M295 158l3.5 3.5 6.5-7" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/><text x="300" y="186" font-size="10.5" fill="#7F8F9C" font-weight="400" text-anchor="middle">Submitted</text><line x1="492" y1="158" x2="648" y2="158" stroke="#009A5C" stroke-width="2"/><circle cx="480" cy="158" r="11" fill="#009A5C"/><path d="M475 158l3.5 3.5 6.5-7" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/><text x="480" y="186" font-size="10.5" fill="#7F8F9C" font-weight="400" text-anchor="middle">Pending</text><line x1="672" y1="158" x2="828" y2="158" stroke="#35566F" stroke-width="2"/><circle cx="660" cy="158" r="11" fill="#009A5C"/><text x="660" y="162" font-size="10" font-weight="700" fill="#fff" text-anchor="middle">3</text><text x="660" y="186" font-size="10.5" fill="#E8EEF3" font-weight="600" text-anchor="middle">Approved</text><circle cx="840" cy="158" r="10" fill="none" stroke="#35566F" stroke-width="1.5"/><text x="840" y="162" font-size="10" fill="#7F8F9C" text-anchor="middle">4</text><text x="840" y="186" font-size="10.5" fill="#7F8F9C" font-weight="400" text-anchor="middle">Closed</text><rect x="808" y="80" width="104" height="28" rx="6" fill="#2A5D8F"/><text x="860" y="98" font-size="11.5" font-weight="600" fill="#fff" text-anchor="middle">Close item</text><rect x="228" y="210" width="440" height="32" rx="8" fill="#0E3B2A"/><text x="244" y="230" font-size="11.5" fill="#4FD39A">Approved for surplus on <tspan font-weight="700" text-decoration="underline">memo 2026-03</tspan> · City Council</text><rect x="228" y="256" width="440" height="130" rx="10" class="card"/>
<text x="244" y="282" class="ct">Details</text>
<text x="244" y="308" class="lb">Category</text><text x="244" y="324" class="val">Vehicles</text>
<text x="390" y="308" class="lb">Condition</text><text x="390" y="324" class="val">Fair</text>
<text x="520" y="308" class="lb">Quantity</text><text x="520" y="324" class="val">1</text>
<text x="244" y="352" class="lb">Department</text><text x="244" y="368" class="val">Public Works</text>
<text x="390" y="352" class="lb">Location</text><text x="390" y="368" class="val">City yard</text><rect x="684" y="210" width="228" height="142" rx="10" class="card"/><text x="700" y="236" class="ct">History</text><circle cx="710" cy="262" r="9" fill="#1E4A7A"/><text x="710" y="265.5" font-size="7.5" font-weight="700" fill="#fff" text-anchor="middle">BE</text><text x="726" y="261" font-size="10.5" font-weight="600" fill="#E8EEF3">Approved for surplus</text><text x="726" y="274" font-size="9.5" fill="#7F8F9C">Brian Ensey · Dec 20</text><circle cx="710" cy="296" r="9" fill="#1E4A7A"/><text x="710" y="299.5" font-size="7.5" font-weight="700" fill="#fff" text-anchor="middle">BE</text><text x="726" y="295" font-size="10.5" font-weight="600" fill="#E8EEF3">Added to approval memo 2026-03</text><text x="726" y="308" font-size="9.5" fill="#7F8F9C">Brian Ensey · Dec 20</text><circle cx="710" cy="330" r="9" fill="#1E4A7A"/><text x="710" y="333.5" font-size="7.5" font-weight="700" fill="#fff" text-anchor="middle">BE</text><text x="726" y="329" font-size="10.5" font-weight="600" fill="#E8EEF3">Submitted</text><text x="726" y="342" font-size="9.5" fill="#7F8F9C">Brian Ensey · Dec 20</text></g><g class="a e2"><text x="228" y="62" class="crumb">← Assets</text>
<text x="228" y="92" class="h1">2014 Ford F-250 pickup</text><rect x="500" y="76" width="46" height="18" rx="4" fill="#2E343A"/><text x="523" y="89" font-size="10.5" font-weight="600" fill="#D5DCE2" text-anchor="middle">Closed</text>
<text x="228" y="112" class="sm">Ticket 26-00063 · tag PW-01482 · Public Works · added by Brian Ensey</text>
<line x1="228" y1="124" x2="912" y2="124" stroke="#4E7FA8" stroke-width="1.5"/>
<rect x="228" y="136" width="684" height="62" rx="10" class="card"/><line x1="312" y1="158" x2="468" y2="158" stroke="#009A5C" stroke-width="2"/><circle cx="300" cy="158" r="11" fill="#009A5C"/><path d="M295 158l3.5 3.5 6.5-7" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/><text x="300" y="186" font-size="10.5" fill="#7F8F9C" font-weight="400" text-anchor="middle">Submitted</text><line x1="492" y1="158" x2="648" y2="158" stroke="#009A5C" stroke-width="2"/><circle cx="480" cy="158" r="11" fill="#009A5C"/><path d="M475 158l3.5 3.5 6.5-7" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/><text x="480" y="186" font-size="10.5" fill="#7F8F9C" font-weight="400" text-anchor="middle">Pending</text><line x1="672" y1="158" x2="828" y2="158" stroke="#009A5C" stroke-width="2"/><circle cx="660" cy="158" r="11" fill="#009A5C"/><path d="M655 158l3.5 3.5 6.5-7" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/><text x="660" y="186" font-size="10.5" fill="#7F8F9C" font-weight="400" text-anchor="middle">Approved</text><circle cx="840" cy="158" r="11" fill="#009A5C"/><path d="M835 158l3.5 3.5 6.5-7" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/><text x="840" y="186" font-size="10.5" fill="#7F8F9C" font-weight="400" text-anchor="middle">Closed</text><rect x="228" y="210" width="440" height="96" rx="10" class="card"/>
<text x="244" y="234" class="ct">Closed · how it left</text><rect x="610" y="221" width="53" height="18" rx="4" fill="#0E3B2A"/><text x="636" y="234" font-size="10.5" font-weight="600" fill="#4FD39A" text-anchor="middle">Auction</text>
<text x="244" y="258" class="lb">Date left</text><text x="244" y="276" class="val">Dec 20, 2026</text>
<text x="390" y="258" class="lb">Sale price</text><text x="390" y="276" class="val">$8,450.00</text>
<text x="520" y="258" class="lb">Recorded by</text><text x="520" y="276" class="val">Brian Ensey</text><rect x="684" y="210" width="228" height="176" rx="10" class="card"/><text x="700" y="236" class="ct">History</text><circle cx="710" cy="262" r="9" fill="#1E4A7A"/><text x="710" y="265.5" font-size="7.5" font-weight="700" fill="#fff" text-anchor="middle">BE</text><text x="726" y="261" font-size="10.5" font-weight="600" fill="#E8EEF3">Closed: Auction</text><text x="726" y="274" font-size="9.5" fill="#7F8F9C">Brian Ensey · Dec 20</text><circle cx="710" cy="296" r="9" fill="#1E4A7A"/><text x="710" y="299.5" font-size="7.5" font-weight="700" fill="#fff" text-anchor="middle">BE</text><text x="726" y="295" font-size="10.5" font-weight="600" fill="#E8EEF3">Approved for surplus</text><text x="726" y="308" font-size="9.5" fill="#7F8F9C">Brian Ensey · Dec 20</text><circle cx="710" cy="330" r="9" fill="#1E4A7A"/><text x="710" y="333.5" font-size="7.5" font-weight="700" fill="#fff" text-anchor="middle">BE</text><text x="726" y="329" font-size="10.5" font-weight="600" fill="#E8EEF3">Added to approval memo 2026-03</text><text x="726" y="342" font-size="9.5" fill="#7F8F9C">Brian Ensey · Dec 20</text><circle cx="710" cy="364" r="9" fill="#1E4A7A"/><text x="710" y="367.5" font-size="7.5" font-weight="700" fill="#fff" text-anchor="middle">BE</text><text x="726" y="363" font-size="10.5" font-weight="600" fill="#E8EEF3">Submitted</text><text x="726" y="376" font-size="9.5" fill="#7F8F9C">Brian Ensey · Dec 20</text></g></g>
<g class="a cur"><circle class="a clk" cx="0" cy="0" r="15" fill="#009A5C"/><path d="M0 0v19l4.6-4.4 3.8 8.4 3.6-1.6-3.8-8.3H14z" fill="#fff" stroke="#0A2239" stroke-width="1.4" stroke-linejoin="round"/></g>
</svg>
<div class="steps"><span><b>1</b>Enter it</span><span><b>2</b>Memo to council</span><span><b>3</b>Approved</span><span><b>4</b>Closed out</span></div>
<figcaption style="margin-top:12px;font-size:14px;line-height:1.5;color:#A9B6C1;text-align:center">An item from entry to close-out: entered, put on a memo, approved by council, sold at auction. Sample city.</figcaption>
</figure>
<!-- ===== end of animation block ===== -->
  </section>

  <section class="wrap">
    <h2>See it in action</h2>
    <p class="sub">Real screens from the demo. <a href="{DEMO}" target="_blank" rel="noopener">Open it yourself</a>: the sample city is already filled in.</p>
    <div class="shots2" style="margin-top:32px">
      {shot("assets", "Assets: every item, filtered by stage, with ticket numbers and departments.", "Auctrail assets list")}
      {shot("item", "An item’s page: details, approval, how it left and its full history.", "Auctrail item page with history")}
    </div>
  </section>

  <section class="wrap">
    <h2>For every agency with surplus to dispose of</h2>
    <div class="cards three" style="margin-top:28px">
      <div class="card">{SEAL}<h3>Cities and counties</h3><p>Departments submit surplus equipment, vehicles and furniture. Your council or commission gets one clean list to approve.</p></div>
      <div class="card">{BOOKS}<h3>School districts</h3><p>Replace the paper asset disposal form. Schools log items with photos, and the board approves them in a batch.</p></div>
      <div class="card">{BADGE}<h3>Police, fire and public works</h3><p>Each department sees only its own items, and every change is kept in the audit trail.</p></div>
    </div>
  </section>

  <section class="wrap">
    <div class="next">
      <a href="/how-it-works/"><h3>How it works</h3><p>Four stages, your approval rule, and council memos in one click.</p><span class="go">How it works →</span></a>
      <a href="/security/"><h3>Security</h3><p>Department walls, a full audit trail and encrypted nightly backups.</p><span class="go">Security →</span></a>
      <a href="/contact/"><h3>Contact</h3><p>Ask a question about Auctrail for your agency.</p><span class="go">Contact →</span></a>
    </div>
  </section>
{CTA}""")

# A memo page with a folded corner
MEMO = icon('<g transform="translate(-9)"><path d="M10 5h29l13 13v41H10zM39 5v13h13M18 18h12M18 28h26M18 36h26M18 44h16"/></g>')
# A signature on a line, with a pen
SIGN = icon('<g transform="translate(-2)"><path d="M3 56h58M5 46c5-12 11-17 13-13s-7 14-3 14 6-9 9-9 0 8 3 8 3-3 6-3M33 43l3-11L54 7l8 6-18 25zM36 32l8 6M50 12.500l8 6"/></g>')
# A QR tag inside scanner corners
SCAN = icon('<g transform="translate(-3)"><path d="M4 16V4h12M48 4h12v12M60 48v12H48M16 60H4V48M14 14h14v14H14zM36 14h14v14H36zM14 36h14v14H14zM20 20h2v2h-2zM42 20h2v2h-2zM20 42h2v2h-2zM36 36h6v6h-6zM50 36v6M44 50h6v-3M36 48v2"/></g>')
# A bell
BELL = icon('<g transform="translate(-6)"><path d="M32 5v5M14 46c4-4 5-9 5-18a13 18 0 0 1 26 0c0 9 1 14 5 18zM26 51a6 6 0 0 0 12 0M10 17c-2 3-3 7-3 11M54 17c2 3 3 7 3 11"/></g>')

# ---------- How it works ----------
page("how-it-works/index.html", "Surplus Property Disposal: Approval to Closeout | Auctrail",
     "Replace paper disposal forms. Staff submit surplus items, council approves them on one memo, and each record shows how the item was sold, donated or scrapped.",
     "How it works", f"""
  <section class="pagehead">
    <h1>Built around how councils actually approve surplus.</h1>
    <p class="lede">Set your rule once: a memo for every item, a memo only above a dollar amount, or direct approval. Auctrail does the paperwork from there.</p>
  </section>

  <section class="wrap split">
    <div>
      <h2>Four stages. One ticket number.</h2>
      <p class="sub">Every item gets a permanent ticket number the moment it’s logged, and keeps it until the day it leaves.</p>
      <ol class="stages">
        <li><b>Submitted</b> Staff log the item with photos, condition, location and why it’s surplus.</li>
        <li><b>Pending</b> A manager adds it to an approval memo for council.</li>
        <li><b>Approved</b> Council declares it surplus, and the memo stays attached to the item.</li>
        <li><b>Closed</b> It’s gone, and the disposal record shows exactly how it left.</li>
      </ol>
    </div>
    <div class="cards">
      <div class="card">{MEMO}<h3>Memo in one click</h3><p>Print it, save a PDF, email it, or sign it digitally.</p></div>
      <div class="card">{SIGN}<h3>One sign-off approves the batch</h3><p>A signed memo approves every item on it and tells the right people.</p></div>
      <div class="card">{SCAN}<h3>Scan the tag, open the record</h3><p>QR asset tags link straight to the item on an iPad or iPhone. See our <a href="/hardware/">recommended hardware</a>.</p></div>
      <div class="card">{BELL}<h3>Alerts that don’t flood</h3><p>Managers hear about new items, staff hear when theirs move. Grouped every few minutes, and anyone can switch them off.</p></div>
    </div>
  </section>

  <section class="wrap">
    <div class="shots2">
      {shot("intake", "Log an item in a minute: photos, condition, location and why it’s surplus.", "Auctrail new item form")}
      {shot("dispositions", "Close it out: how each item left, who got it and what it brought in.", "Auctrail dispositions page")}
    </div>
  </section>

  <section class="wrap">
    <h2>Common questions</h2>
    <div class="cards two" style="margin-top:28px">
      <div class="card"><h3>What is surplus property?</h3><p>Equipment, vehicles, furniture and other things a public agency owns and no longer needs. Many agencies must have it declared surplus before it can be sold, donated or thrown away.</p></div>
      <div class="card"><h3>Does every item need council approval?</h3><p>That depends on your state law and local policy. Auctrail follows the rule you set: every item, only items above a dollar amount, or approval by a manager.</p></div>
      <div class="card"><h3>Does Auctrail sell the items?</h3><p>No. You sell them wherever you do now, such as GovDeals, Public Surplus or Municibid. Auctrail keeps the approval and the record of the sale.</p></div>
      <div class="card"><h3>Can it replace our asset disposal form?</h3><p>Yes. Staff enter the same details on a screen, with photos, and the approval memo is made for you. Only have one or two items? Use our <a href="/surplus-property-disposal-form/">free disposal form</a>.</p></div>
      <div class="card"><h3>How do we declare property surplus?</h3><p>Most agencies do it by a resolution or recorded vote. See our <a href="/guides/how-to-declare-surplus-property/">step-by-step guide</a> and <a href="/guides/surplus-resolution-template/">sample resolution</a>.</p></div>
    </div>
  </section>
{CTA}""")

# ---------- Security ----------
page("security/index.html", "Security, Audit Trail and Backups | Auctrail",
     "How Auctrail protects government surplus property records: access by department, a full audit trail of every change, and encrypted nightly backups.",
     "Security", f"""
  <section class="pagehead">
    <h1>Your records, kept separate, traceable and safe.</h1>
    <p class="lede">Surplus records are public business. Auctrail keeps them organized, limited to the right people, and recoverable.</p>
  </section>

  <section class="wrap four">
    <div><p class="mono green">01</p><h3>Department walls</h3><p>Staff and managers see only their own departments. Admins see everything.</p></div>
    <div><p class="mono green">02</p><h3>Full audit trail</h3><p>Every step saved with who and when, ready for audits and records requests.</p></div>
    <div><p class="mono green">03</p><h3>Encrypted nightly backups</h3><p>Off-site copies, checked every night.</p></div>
    <div><p class="mono green">04</p><h3>Excel import</h3><p>Bring your current spreadsheet in on day one, with nothing retyped.</p></div>
  </section>

  <section class="wrap">
    <div class="shots2">
      {shot("item", "Every item keeps its history: who entered, approved and closed it, and when.", "Auctrail item history")}
      {shot("reports", "Reports for council, budget season and auditors, in Excel or PDF.", "Auctrail reports page")}
    </div>
  </section>
{CTA}""")

# ---------- Hardware ----------
def art(name, alt):
    """A picture made for this site (new-site/img/). Not a photo of the real product."""
    return f'<img class="hw-art" src="/img/{name}.jpg?v={VER}" width="1200" height="900" alt="{alt}">'


IPAD_BAR = """  <div class="devbar" role="status"><b>iPad app in development</b> Our Apple iPad app is on its way. You can use Auctrail on an iPad today, scanning included. <a href="/ipad/">See how to add it to your iPad</a>.</div>
"""
IPAD_ART = art("hardware-ipad", "Illustration of a tablet showing an item in Auctrail right after its tag was scanned")
PRINTER_ART = art("hardware-label-printer", "Illustration of a desktop label printer printing an Auctrail asset tag, beside a roll of labels")
def ipad(name, step, caption, alt):
    """A real screen of the iPad app with a sample item (new-site/img/)."""
    return (f'<figure class="shot ipad"><img src="/img/{name}.jpg?v={VER}" width="1400" height="935" loading="lazy" alt="{alt}">'
            f'<figcaption><b>{step}</b>{caption}</figcaption></figure>')


page("hardware/index.html", "Asset Tag Printer and iPad for Surplus Property | Auctrail",
     "The hardware we recommend for Auctrail: an Apple iPad and a Brother QL-820NWBc label printer, which labels hold up outdoors, and why there is no Android version.",
     "Hardware", f"""
  <section class="pagehead">
    <h1>Two pieces of hardware. That’s all most agencies need.</h1>
    <p class="lede">An iPad to log and scan items, and a Brother label printer for the tags. Office work runs in the web browser on the computers you already have.</p>
  </section>

  <section class="wrap hwnote">
    <p class="highlight"><b>Note</b> The iPad and printer are only required if you plan to scan items.</p>
  </section>

  <section class="wrap hw">
    <div class="card">
      {IPAD_ART}
      <p class="mono green">For the yard and the storeroom</p>
      <h2>Apple iPad</h2>
      <p>Take photos, log items and scan tags where the property is.</p>
      <ul class="ticks">
        <li>Any iPad that still gets updates from Apple. The standard model is plenty.</li>
        <li>The built-in camera takes the photos and reads the tags. No separate scanner.</li>
        <li>Add Auctrail to the Home Screen and it opens full screen, like an app.</li>
        <li>Auctrail needs an internet connection, so choose a cellular iPad if your yard has no Wi-Fi.</li>
      </ul>
      <p class="small">An iPhone works too.</p>
    </div>
    <div class="card">
      {PRINTER_ART}
      <p class="mono green">For the tags</p>
      <h2>Brother QL-820NWBc</h2>
      <p>A thermal label printer that prints straight from an iPad with Apple AirPrint.</p>
      <ul class="ticks">
        <li>No ink or toner. It only needs a roll of labels.</li>
        <li>Connects by Wi-Fi or network cable, so one printer can serve the whole office.</li>
        <li>Labels up to 2.4 inches wide, cut for you as they print.</li>
        <li>Best for items kept indoors. For anything left outside, see <a href="#outdoor">labels for sun and rain</a>.</li>
      </ul>
      <p class="small">Tags print on the Brother label roll (62 × 29 mm, DK-1209), or on letter-size sheets of 30 labels (Avery 5160 size) from a regular printer.</p>
    </div>
  </section>

  <section class="wrap" id="ipad-app">
    <h2>Auctrail on the iPad</h2>
    <p class="sub">Log an item where it sits, and scan its tag later to pull it back up. These are screens from the iPad app we’re building now. Until it’s ready, <a href="/ipad/">add Auctrail to your iPad’s Home Screen</a> and scan from there.</p>
    <div class="shots2 ipads">
      {ipad("ipad-add-photos", "Add an item: photos", "Take them on the spot, or pick them from the photo library.", "Auctrail iPad app, adding an item: a Take a photo button beside two photos of file cabinets")}
      {ipad("ipad-add-details", "Add an item: name and tag", "A few big fields, one step at a time. Condition is one tap.", "Auctrail iPad app, adding an item: name, asset tag, category, quantity and condition")}
      {ipad("ipad-scan", "Scan the tag", "Point the camera at the tag. If it won’t scan, type the number.", "Auctrail iPad app scanning the QR tag on a file cabinet drawer")}
      {ipad("ipad-item", "See the item right away", "Its photos, where it is in the process, and what you can do next.", "Auctrail iPad app showing the scanned item with its photo, stage and buttons")}
    </div>
  </section>

  <section class="wrap" id="outdoor">
    <h2>Labels for sun and rain</h2>
    <p class="sub">Pick the label by where the item sits. If a tag ever fades, you can reprint it from the item’s page.</p>
    <div class="where">
      <div class="card"><p class="mono green">Indoors</p><h3>Brother DK-1209 paper labels</h3><p>2.4 × 1.1 inches, for the QL-820NWBc. Good for offices, storerooms and shops. Paper labels fade in sunlight and don’t hold up in rain.</p></div>
      <div class="card"><p class="mono green">Vehicles</p><h3>The same label, out of the weather</h3><p>Put it inside the cab or the door frame, where sun and rain can’t reach it. No extra hardware needed.</p></div>
      <div class="card"><p class="mono green">Left outside</p><h3>Brother TZe laminated tape</h3><p>Made to resist water, scuffs and fading from the sun. Choose the extra-strength adhesive, like TZeS261, for painted metal and rough surfaces.</p><p class="small">Needs a different printer, the Brother PT-P950NW. Auctrail doesn’t have a tag size for this tape yet. <a href="/contact/">Tell us</a> if you need it.</p></div>
    </div>
  </section>

  <section class="wrap split">
    <div>
      <h2>Why there’s no Android version</h2>
      <p class="sub">We chose this on purpose. Surplus records have to hold up in an audit, so we build Auctrail for proven hardware and keep the list short.</p>
    </div>
    <div class="cards">
      <div class="card"><h3>Android runs on almost anything</h3><p>Any company can put Android on a device, including very low-cost hardware. Cameras, screens and speed vary widely, and we can’t test them all.</p></div>
      <div class="card"><h3>Apple makes the whole iPad</h3><p>The hardware and the software come from one company and are built to work together. That leaves fewer places for something to go wrong.</p></div>
      <div class="card"><h3>Fewer errors in your records</h3><p>A blurry photo or a tag that won’t scan turns into a mistake in the record. Dependable hardware lowers that risk.</p></div>
      <div class="card"><h3>Faster help</h3><p>With one kind of device to support, we can get to the answer sooner when you email us.</p></div>
    </div>
  </section>

  <section class="wrap">
    <h2>Good to know</h2>
    <div class="four" style="margin-top:28px">
      <div><h3>Do I have to buy anything?</h3><p>No. Auctrail works in a web browser on a Mac or Windows computer. The iPad and printer make work away from the desk faster.</p></div>
      <div><h3>We already have Android tablets.</h3><p>We don’t test or support Auctrail on Android. Use a computer, an iPad or an iPhone instead.</p></div>
      <div><h3>Where do we buy them?</h3><p>From the store or vendor your agency already uses. Auctrail doesn’t sell hardware.</p></div>
    </div>
    <p class="tm">Product pictures are illustrations; the actual products look different. The iPad screens show a sample item. Apple, iPad, iPhone, Mac and AirPrint are trademarks of Apple Inc. Brother is a trademark of Brother Industries, Ltd. Android is a trademark of Google LLC. Windows is a trademark of Microsoft. Auctrail isn’t affiliated with or endorsed by these companies.</p>
  </section>
{CTA}""", bar=IPAD_BAR)

# ---------- Pricing ----------
PLANS = [
    ("Starter", "19", "1 user", "5 GB photo storage", "A one-person surplus office."),
    ("Basic", "39", "2 users", "10 GB photo storage", "A small office with a backup."),
    ("Team", "79", "3 users", "25 GB photo storage", "Several people logging items."),
    ("Department", "149", "10 users", "50 GB photo storage", "Larger agencies. Add users at $5 a month each."),
]
def plan_button(name):
    if SIGNUP_OPEN:
        return f'<a class="btn {"btn-green" if name == "Team" else "btn-dark"}" href="{SIGNUP}{name.lower()}">Choose {name}</a>'
    return '<span class="btn btn-off">Available at launch</span>'


cards = "\n".join(
    f'      <div class="plan{" best" if n == "Team" else ""}"><h3>{n}</h3><p class="price"><b>${pr}</b>/month</p>'
    f'<p class="for">{fo}</p><ul><li>{u}</li><li>{st}</li><li>10 daily backups</li><li>iPad app</li><li>Every feature included</li></ul>{plan_button(n)}</div>'
    for n, pr, u, st, fo in PLANS
)
page("pricing/index.html", "Surplus Property Software Pricing from $19 a Month | Auctrail",
     "Published prices for public agencies: $19, $39, $79 or $149 a month, or a dedicated VPS for $299. Every plan includes every feature.",
     "Pricing", f"""
  <section class="pagehead">
    <h1>Simple monthly pricing. Every feature on every plan.</h1>
    <p class="lede">Plans differ only in how many people sign in and how much room you get. Billed monthly, cancel anytime.</p>
  </section>

  <section class="wrap plans">
{cards}
    <div class="plan wide">
      <div><h3>Dedicated VPS</h3><p class="price"><b>$299</b>/month</p><p class="for">Auctrail on a virtual private server (VPS) of your own.</p></div>
      <ul class="two"><li>Unlimited users</li><li>4 cores</li><li>8 GB RAM</li><li>100 GB MaxIOPS high-performance storage</li><li>1000 Mbps internet and IPv4 included</li><li>Photo storage included</li><li>10 daily backups</li><li>iPad app</li><li>A server just for your agency</li><li>Every feature included</li></ul>
      <div class="go"><a class="btn btn-dark" href="/contact/">Contact us</a><p class="small">We set up each server for you, so this one starts with an email.</p></div>
    </div>
    <p class="pay">Card payments are handled by Stripe. Your card number never reaches Auctrail.</p>
    <p class="pay">Need to pay by purchase order or check? <a href="/contact/#po">Contact us</a>.</p>
  </section>

  <section class="wrap split">
    <div>
      <h2>Add-ons</h2>
      <p class="sub">Grow without changing plans.</p>
    </div>
    <div class="cards">
      <div class="card"><h3>25 GB storage pack · $5/month</h3><p>More room for photos, on any plan. Add as many as you need.</p></div>
      <div class="card"><h3>Extra user · $5/month</h3><p>On the Department plan, beyond its 10 users.</p></div>
    </div>
  </section>

  <section class="wrap">
    <h2>What every account gets</h2>
    <ul class="feats">
      <li>Item intake with photos, condition and location</li>
      <li>Permanent ticket numbers for every item</li>
      <li>Submitted, Pending, Approved, Closed tracking</li>
      <li>Your own approval rule: memo for every item, above a dollar amount, or direct</li>
      <li>Council-ready PDF approval memos: email, print or save</li>
      <li>QR asset tags that open the item record</li>
      <li>Department walls: staff and managers see only their departments</li>
      <li>Email alerts for managers and staff, grouped and easy to switch off</li>
      <li>Closing records: how each item left, buyer, sale price and fees</li>
      <li>Reports and a full audit trail of every step</li>
      <li>Excel import of your current spreadsheet</li>
      <li>Encrypted nightly backups, stored off-site</li>
      <li>Email support</li>
    </ul>
  </section>
{{CTA}}""".replace("{CTA}", CTA))

# ---------- Forms ----------
def form_script(action, done):
    """Sends the page's #apply form to the Worker after Cloudflare's spam check. `done` runs once it's saved (f = the form, d = the answers)."""
    return """<script>
  (function () {
    var f = document.getElementById("apply"), b = f.querySelector("button"), s = document.getElementById("formstatus"), label = b.textContent, id, token = "";
    function say(text, kind) { s.textContent = text; s.className = "formnote " + kind; }
    window.auctrailCheck = function () {
      id = turnstile.render("#check", { sitekey: "0x4AAAAAAEvd7BG-w1BMGrHJ", action: "{action}", theme: "dark",
        callback: function (t) { token = t; b.disabled = false; },
        "expired-callback": function () { token = ""; b.disabled = true; },
        "error-callback": function () { token = ""; b.disabled = true; say("The spam check couldn’t load. Reload the page, or email beta@auctrail.com.", "bad"); } });
    };
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!token) return;
      var d = new FormData(f);
      d.set("cf-turnstile-response", token);
      b.disabled = true; b.textContent = "Sending…";
      fetch(f.action, { method: "POST", body: d }).then(function (r) { return r.json().then(function (j) { return { ok: r.ok && j.success, message: j.message }; }); })
        .then(function (r) {
          if (!r.ok) throw r;{done}
        })
        .catch(function (r) {
          say(r && r.message && "ok" in r ? r.message : "We couldn’t confirm it was sent. Please email beta@auctrail.com.", "bad");
          b.textContent = label; token = "";
          if (window.turnstile) turnstile.reset(id);
        });
    });
  })();
</script>
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=auctrailCheck" async defer></script>""".replace("{action}", action).replace("{done}", done)


# ---------- Free year ----------
# The form goes to the auctrail-website-email Worker (workers/website-email), which puts it in Chatwoot, inbox "Free year applications".
ORG_TYPES = ["City or town", "County", "School or college", "Police, fire or public safety", "State or other government", "Nonprofit", "Business", "Something else"]
page("free-year/index.html", "Free Surplus Property Software for a Year: Apply | Auctrail",
     "Auctrail is choosing two organizations to use the Basic plan free for 12 months in return for feedback. Apply in a minute.",
     "", """
  <section class="pagehead">
    <h1>Use Auctrail free for a year.</h1>
    <p class="lede">We’re choosing two organizations to use the Basic plan free for 12 months. In return, you tell us what works and what doesn’t.</p>
  </section>

  <section class="wrap split apply">
    <form class="card form" id="apply" action="https://auctrail-website-email.brianensey.workers.dev/api/free-year" method="post">
      <h2>Apply</h2>
      <label>Your name<input name="name" autocomplete="name" maxlength="150" required></label>
      <label>Email<input name="email" type="email" autocomplete="email" maxlength="254" required></label>
      <label>City or business name<input name="organization" autocomplete="organization" maxlength="200" required></label>
      <label>Type of organization or business
        <select name="type" required><option value="">Choose one</option>{types}</select>
      </label>
      <label class="trap" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
      <div id="check"></div>
      <button class="btn btn-green" type="submit" disabled>Send application</button>
      <p class="formnote" id="formstatus" role="status">We only use this to choose the two organizations and to reply to you. See our <a href="/privacy/">privacy policy</a>.</p>
      <noscript><p class="formnote">This form needs JavaScript. You can email <a href="mailto:beta@auctrail.com">beta@auctrail.com</a> instead.</p></noscript>
    </form>
    <div class="cards">
      <div class="card"><h3>What you get</h3><p>The <a href="/pricing/">Basic plan</a> for 12 months: 2 users, 10 GB of photo storage, 10 daily backups and every feature. It’s normally $39 a month.</p></div>
      <div class="card"><h3>What we ask</h3><p>Use it for your real surplus property, and give us your feedback as you go.</p></div>
      <div class="card"><h3>How we choose</h3><p>We read every application and pick the two that are the best match for Auctrail. It isn’t a drawing, and it isn’t first come, first served.</p></div>
      <div class="card"><h3>If you’re chosen</h3><p>We’ll email you a code. Sign up for Basic, enter the code, and your first 12 months are free. No card needed. Two weeks before the year is up, we’ll email you to add a card if you want to keep going at $39 a month.</p></div>
      <div class="card"><h3>Questions?</h3><p>Email <a href="mailto:beta@auctrail.com">beta@auctrail.com</a>.</p></div>
    </div>
  </section>
{script}
""".replace("{types}", "".join(f"<option>{t}</option>" for t in ORG_TYPES)).replace("{script}", form_script("free-year", """
          f.innerHTML = '<h2 tabindex="-1">Thank you. We have your application.</h2><p>If you’re chosen, we’ll email you at the address you gave. In the meantime, the <a href="{demo}" target="_blank" rel="noopener">live demo</a> is open.</p>';
          f.querySelector("h2").focus();""")).replace("{demo}", DEMO))

# ---------- Surplus property disposal form ----------
# Goes to the same Worker (/api/surplus-form) and lands in Chatwoot, inbox "Surplus forms". The visitor then gets a filled-in copy to print and sign.
def options(*names):
    return '<option value="">Choose one</option>' + "".join(f"<option>{n}</option>" for n in names)


SHEET_ROWS = [("organization", "City or business"), ("department", "Department"), ("name", "Submitted by"), ("email", "Email"), ("item", "Item"), ("tag", "Asset tag or serial number"),
              ("condition", "Condition"), ("value", "Estimated value"), ("reason", "Why it’s surplus"), ("method", "How it should leave")]
page("surplus-property-disposal-form/index.html", "Free Surplus Property Disposal Form to Fill In and Print | Auctrail",
     "Fill in a surplus property disposal form online, then print it or save it as a PDF for approval. Free for cities, counties and schools, or print it blank.",
     "", """
  <section class="pagehead">
    <h1>Free surplus property disposal form.</h1>
    <p class="lede">Fill it in once and get a clean copy to print, or save as a PDF, with signature lines for approval. For cities, counties, schools and other public agencies.</p>
    <div class="row" style="justify-content:flex-start"><button class="btn btn-dark" type="button" id="blank">Print it blank</button></div>
  </section>

  <section class="wrap split apply">
    <form class="card form" id="apply" action="https://auctrail-website-email.brianensey.workers.dev/api/surplus-form" method="post">
      <h2>Fill in the form</h2>
      <label>Your name<input name="name" autocomplete="name" maxlength="150" required></label>
      <label>Email<input name="email" type="email" autocomplete="email" maxlength="254" required></label>
      <label>City or business name<input name="organization" autocomplete="organization" maxlength="200" required></label>
      <label>Department (optional)<input name="department" maxlength="150"></label>
      <label>Item<input name="item" maxlength="300" placeholder="2009 Ford F-150, white" required></label>
      <label>Asset tag or serial number (optional)<input name="tag" maxlength="100"></label>
      <label>Condition<select name="condition" required>{conditions}</select></label>
      <label>Estimated value (optional)<input name="value" maxlength="50" placeholder="$2,500"></label>
      <label>Why is it surplus?<textarea name="reason" rows="3" maxlength="1000" required></textarea></label>
      <label>How should it leave?<select name="method" required>{methods}</select></label>
      <label class="trap" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
      <div id="check"></div>
      <button class="btn btn-green" type="submit" disabled>Get my form</button>
      <p class="formnote" id="formstatus" role="status">Auctrail keeps a copy of what you enter and may email you about it. Please don’t enter confidential information. See our <a href="/privacy/">privacy policy</a>.</p>
      <noscript><p class="formnote">This form needs JavaScript.</p></noscript>
    </form>
    <div class="cards">
      <div class="card"><h3>What you get</h3><p>A one-page form with everything you typed, ready for a signature from your department head and your council or board.</p></div>
      <div class="card"><h3>Check your own rules</h3><p>State law and local policy decide who has to approve. Some places need their own form. Oklahoma counties, for example, use the state’s Declaration of Surplus (SA&amp;I Form 397A).</p></div>
      <div class="card"><h3>More than a few items?</h3><p>Auctrail does this for every item, with photos, one approval memo for the whole batch, and a record of how each one left. <a href="/how-it-works/">See how it works</a>.</p></div>
    </div>
  </section>

  <section class="sheet" id="sheet" hidden>
    <h2>Surplus Property Disposal Form</h2>
    <table>{rows}</table>
    <div class="signs"><p>Department head</p><p>Date</p><p>Approved by (council, board or manager)</p><p>Date</p></div>
    <p class="small">Free form from auctrail.com</p>
  </section>
<script>
  (function () {
    var sheet = document.getElementById("sheet"), cells = sheet.querySelectorAll("td[data-k]");
    window.auctrailSheet = function (d) {
      cells.forEach(function (c) { c.textContent = d ? d.get(c.dataset.k) || "" : ""; });
      sheet.hidden = false;
    };
    document.getElementById("blank").addEventListener("click", function () {
      var was = [].map.call(cells, function (c) { return c.textContent; }), hid = sheet.hidden;
      auctrailSheet(null); window.print();
      cells.forEach(function (c, i) { c.textContent = was[i]; }); sheet.hidden = hid;
    });
  })();
</script>
{script}
""".replace("{conditions}", options("Good", "Fair", "Poor", "Doesn’t work"))
   .replace("{methods}", options("Sell at auction", "Donate", "Transfer to another department or agency", "Trade in", "Recycle or scrap", "Not decided yet"))
   .replace("{rows}", "".join(f'<tr><th>{label}</th><td data-k="{key}"></td></tr>' for key, label in SHEET_ROWS))
   .replace("{script}", form_script("surplus-form", """
          auctrailSheet(d);
          f.innerHTML = '<h2 tabindex="-1">Your form is ready.</h2><p>Print it, or choose “Save as PDF” in the print window.</p><button class="btn btn-green" type="button">Print or save as PDF</button>';
          f.querySelector("button").addEventListener("click", function () { window.print(); });
          f.querySelector("h2").focus();""")))

# ---------- Contact ----------
page("contact/index.html", "Contact Auctrail | Surplus Property Software",
     "Contact Auctrail about a demo, pricing or your agency's surplus process.",
     "Contact", f"""
  <section class="pagehead">
    <h1>Let’s talk about your surplus process.</h1>
    <p class="lede">Ask a question about Auctrail for your agency. Please don’t send confidential records by email.</p>
  </section>

  <section class="wrap contact">
    <div class="card"><h3>Questions</h3><p>Email <a href="mailto:info@auctrail.com">info@auctrail.com</a> and say a little about your agency.</p><p>Or look around first: the <a href="{DEMO}" target="_blank" rel="noopener">live demo</a> opens with a sample city already filled in.</p><p><a class="btn btn-green" href="{DEMO}" target="_blank" rel="noopener">Try the demo</a></p></div>
    <div class="card" id="po"><h3>Purchase orders and checks</h3><p>Need to pay by purchase order or check? Email <a href="mailto:info@auctrail.com">info@auctrail.com</a> with your agency’s name and the plan you want. We’ll send a quote for your PO, then an invoice you can pay by check or bank transfer.</p><p>Need our W-9? Ask and we’ll email it with your quote.</p></div>
    <div class="card"><h3>Mailing address</h3><p>For physical mail, invoices, mail-in payments and legal notices only:</p><p>Auctrail LLC<br>P.O. Box 1111<br>Choctaw, OK 73020</p></div>
    <div class="card"><h3>Office</h3><p>We’re a fully remote company and don’t host visitors or walk-ins at this address. Please reach out by email.</p></div>
  </section>
""")

# ---------- Privacy ----------
page("privacy/index.html", "Privacy Policy | Auctrail",
     "How Auctrail handles information on its public website.",
     "", """
  <section class="pagehead">
    <h1>Privacy, explained clearly.</h1>
    <p class="lede">Effective December 22, 2026. This policy covers the public Auctrail website.</p>
  </section>

  <section class="wrap legal">
    <h2>Information you provide</h2>
    <p>When you email Auctrail, we receive the information you choose to send, such as your name, organization, email address and message. When you apply for a free year, the form sends us your name, email address, city or business name, and type of organization. When you fill in the surplus property disposal form, it sends us what you enter about yourself and the item, and we keep a copy.</p>
    <h2>How information is used</h2>
    <p>We use it to answer questions, arrange demos, choose organizations for the free year, follow up on forms you send us, understand product interest, and communicate about Auctrail. Please don’t send confidential records or account information by email.</p>
    <h2>Service providers</h2>
    <p>Auctrail uses service providers to host the website, deliver email, keep business records, count website visits and block spam. Our forms use Cloudflare Turnstile to check that they aren’t being filled in by a bot. They process information only as needed to provide those services.</p>
    <h2>Website analytics and cookies</h2>
    <p>We count website visits with two tools: Cloudflare Web Analytics, and Umami, which we run on our own server. Neither one uses cookies, follows you across other websites or collects what you type into our forms. They tell us things like which pages are read, which website or search a visit came from, the type of device and browser, and roughly where visits come from, such as the city or region. Umami uses your IP address to work out that rough location, but doesn’t store it. We don’t use advertising trackers or tracking pixels, and this website sets no tracking cookies.</p>
    <h2>Sharing and retention</h2>
    <p>We do not sell or share personal information for advertising. Information may be kept as long as reasonably needed to respond to a request, maintain business records, meet legal obligations, or protect the service.</p>
    <h2>Your choices</h2>
    <p>You can ask a privacy question, or ask us to tell you what information we have about you, correct it or delete it, by emailing <a href="mailto:privacy@auctrail.com">privacy@auctrail.com</a>.</p>
    <h2>Children</h2>
    <p>Auctrail is a service for government agencies and businesses. It isn’t meant for children, and we don’t knowingly collect information from anyone under 16. If you believe a child has sent us information, email <a href="mailto:privacy@auctrail.com">privacy@auctrail.com</a> and we’ll delete it.</p>
    <h2>Policy updates</h2>
    <p>If this policy changes, the updated version and effective date will be published on this page.</p>
  </section>
""")

# ---------- Terms ----------
# Terms of Service (Brian, Dec 18, 2026). Source: the "Auctrail Terms of Service" doc. The app's signup links here.
page("terms/index.html", "Terms of Service | Auctrail",
     "The terms for using Auctrail, the surplus property software for public agencies.",
     "", """
  <section class="pagehead">
    <h1>Terms of Service</h1>
    <p class="lede">Effective December 20, 2026.</p>
  </section>

  <section class="wrap legal">
    <p>These terms are the agreement between Auctrail LLC (“Auctrail”, “we”) and the agency or organization that signs up (“you”). By creating an account or using Auctrail, you agree to them. If you sign up for an organization, you confirm you’re allowed to agree for it.</p>
    <h2>1. The service</h2>
    <p>Auctrail is online software for tracking surplus property, from intake to approval to disposal. We may improve and change it over time.</p>
    <h2>2. Your account</h2>
    <ul>
      <li>Each person needs their own sign-in. Keep passwords private.</li>
      <li>You’re responsible for what happens in your account and for removing users who leave.</li>
      <li>Tell us at <a href="mailto:info@auctrail.com">info@auctrail.com</a> if you think your account has been misused.</li>
    </ul>
    <h2>3. Plans and payment</h2>
    <ul>
      <li>Plans are billed monthly in advance and renew automatically until you cancel. Prices are on the <a href="/pricing/">pricing page</a>.</li>
      <li>Card payments are processed by Stripe. Purchase orders and checks are invoiced and due within 30 days.</li>
      <li>If a payment fails and isn’t fixed within 14 days, we may lock the account until it is. Your data stays safe while it’s locked.</li>
      <li>We’ll email you at least 30 days before any price change.</li>
      <li>Prices don’t include taxes. Tax-exempt agencies can send us their certificate.</li>
    </ul>
    <h2>4. Free periods and promo codes</h2>
    <p>Free periods and promo codes work only as described in the offer, are one-time use, and have no cash value. Before a free period ends, we’ll ask if you want to continue on a paid plan. If you don’t, the account closes at the end of the free period.</p>
    <h2>5. Cancelling and refunds</h2>
    <p>You can cancel anytime in Settings. Your plan stays active until the end of the month you’ve paid for, and then it won’t renew. We don’t give refunds for partial months.</p>
    <h2>6. Your data</h2>
    <ul>
      <li><b>Your data belongs to you.</b> We use it only to run Auctrail for you and to help when you ask for support.</li>
      <li>We don’t sell your data or use it for advertising.</li>
      <li>You can export your records while your account is active.</li>
      <li>We delete your data 30 days after your account closes. Backup copies are removed on their normal schedule after that.</li>
      <li>Please don’t store Social Security numbers, card numbers or health records in Auctrail.</li>
      <li>Your agency is still responsible for its own public records and retention rules, and for following its own approval and disposal rules.</li>
    </ul>
    <h2>7. Fair use</h2>
    <p>Don’t use Auctrail to break the law, try to get into other accounts, attack or overload the service, copy or resell it, or upload harmful files. We may suspend accounts that do.</p>
    <h2>8. Security and uptime</h2>
    <p>We protect your data with reasonable safeguards, including encrypted connections and nightly encrypted backups. We’ll tell you if a security problem affects your data. We work to keep Auctrail running, but we can’t promise it will never be down or have errors.</p>
    <h2>9. No warranties</h2>
    <p>Auctrail is provided “as is” and “as available,” without warranties of any kind, to the extent the law allows.</p>
    <h2>10. Limit of liability</h2>
    <p>To the extent the law allows, Auctrail isn’t liable for indirect or consequential damages, lost profits or lost data. Our total liability is limited to what you paid us in the 12 months before the claim.</p>
    <h2>11. Government agencies</h2>
    <p>If a law that applies to your agency doesn’t allow one of these terms, that term applies only as far as the law allows, and the rest still apply.</p>
    <h2>12. Ending the agreement</h2>
    <p>You can end this agreement by cancelling. We can end it with 30 days’ notice, or right away if these terms are seriously broken.</p>
    <h2>13. Changes to these terms</h2>
    <p>If we make an important change, we’ll email account admins at least 30 days before it takes effect. The current terms are always on this page.</p>
    <h2>14. Governing law</h2>
    <p>These terms are governed by Oklahoma law.</p>
    <h2>15. Contact</h2>
    <p>Auctrail LLC<br>P.O. Box 1111<br>Choctaw, OK 73020<br><a href="mailto:info@auctrail.com">info@auctrail.com</a></p>
  </section>
""")

# ---------- Guides (Dec 20, 2026) ----------
# Plain-language help pages that answer what agencies search for. Facts only from the sources listed on each page.
GUIDE_DATE = "2026-12-20"
GUIDE_DATE_TEXT = "Updated December 20, 2026"


def guide_ld(url_path, headline, desc, faqs=()):
    """Article data for one guide, plus its questions so search engines can show them as answers."""
    import html as _h
    desc = _h.unescape(desc)
    faqs = [(_h.unescape(q), _h.unescape(a)) for q, a in faqs]
    graph = [{"@type": "Article", "headline": headline, "description": desc, "datePublished": GUIDE_DATE, "dateModified": GUIDE_DATE,
              "mainEntityOfPage": SITE + url_path, "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"},
              "image": SITE + "/img/dashboard.jpg"}]
    if faqs:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    return {"@context": "https://schema.org", "@graph": graph}


def faq_html(faqs):
    return "\n".join(f"    <h3>{q}</h3>\n    <p>{a}</p>" for q, a in faqs)


NOT_LEGAL = ('<p class="tip">This guide is general information, not legal advice. Rules differ by state and by your own charter, '
             'ordinances and policies. Check with your attorney, auditor or clerk before you rely on it.</p>')

GUIDE_CTA = """
  <section class="wrap">
    <div class="cta">
      <h2>Tired of chasing paper for every surplus item?</h2>
      <a class="btn btn-ink" href="/how-it-works/">See how Auctrail handles it</a>
    </div>
  </section>
"""

# --- Guide 1: how to declare surplus property ---
HOW_FAQ = [
    ("What does it mean to declare property surplus?",
     "It is the formal decision by your governing body, or someone it has authorized, that the agency no longer needs an item. "
     "Once that decision is recorded, the item can be sold, traded, transferred, recycled or thrown away under your rules."),
    ("Can we give surplus property away?",
     "Often not. Many states do not let public agencies give away public property, so a sale or a trade for fair value is usually required. "
     "Transfers to other public agencies are allowed in some states. Check your state law before you donate anything."),
    ("Can employees buy surplus property?",
     "It depends on your state and policy. Many agencies allow it only when the item is offered to the public first, and many bar the officials "
     "who approved the sale from buying. Write your rule down and follow it every time."),
    ("Do small items need council approval?",
     "Not always. Many cities set a dollar amount: items below it can be disposed of by a manager, and items above it go to council. "
     "Your purchasing policy or ordinance should say where that line is."),
]
HOW_DESC = ("How cities, counties and school districts declare surplus property: list the items, approve them by resolution, "
            "dispose of them and keep the record.")
page("guides/how-to-declare-surplus-property/index.html", "How to Declare Surplus Property: Step-by-Step Guide | Auctrail",
     HOW_DESC, "", f"""
  <section class="pagehead">
    <p class="mono green">Guide</p>
    <h1>How to declare surplus property.</h1>
    <p class="lede">The usual steps a city, county or school district follows to get rid of things it no longer needs, and the mistakes that cause trouble in an audit.</p>
  </section>

  <section class="wrap legal">
    <p class="meta">{GUIDE_DATE_TEXT}</p>
    <h2>What surplus property is</h2>
    <p>Surplus property is anything a public agency owns and no longer needs: vehicles, mowers, computers, furniture, radios, tools, even buildings and land. It may still work and still have value. “Surplus” only means the agency has no further use for it.</p>
    <p>Because it was bought with public money, most agencies can’t simply throw it out or hand it to someone. It has to be formally declared surplus first, and then disposed of in a way the law and your policy allow.</p>

    <h2>The six usual steps</h2>
    <h3>1. List the items</h3>
    <p>The department that has the item writes it up: what it is, the asset tag or serial number, its condition, roughly what it’s worth, why it’s no longer needed, and a photo. Our <a href="/surplus-property-disposal-form/">free disposal form</a> covers these details.</p>
    <h3>2. Get the right approval</h3>
    <p>Most agencies declare property surplus by a resolution or a vote recorded in the minutes of a public meeting: the city council, county commission or school board. Many policies let a manager approve low-value items without a vote. Group items onto one list or memo so the board approves them in one action.</p>
    <h3>3. Wipe and remove what shouldn’t leave</h3>
    <p>Erase computers, phones and copiers. Take off agency decals, radios, light bars and license plates where your rules require it.</p>
    <h3>4. Choose how it leaves</h3>
    <ul>
      <li><b>Public auction</b>, in person or online (GovDeals, Public Surplus, Municibid and others).</li>
      <li><b>Sealed bids.</b></li>
      <li><b>Trade-in</b> toward a replacement.</li>
      <li><b>Transfer or sale to another public agency</b>, where your state allows it.</li>
      <li><b>Scrap, recycling or disposal</b> for items with no resale value.</li>
    </ul>
    <h3>5. Handle the money</h3>
    <p>Deposit sale proceeds the way your rules say. Some states require the money to go back to the fund that bought the item.</p>
    <h3>6. Close the record</h3>
    <p>Record how each item left, the date, who got it and what it brought in, and take it off the inventory. Keep the approval with it. This is what auditors and public records requests ask for.</p>

    <h2>Mistakes that cause trouble</h2>
    <ul>
      <li><b>Giving it away.</b> Many state constitutions forbid gifts of public property, even to a good cause.</li>
      <li><b>Selling to insiders</b> without a public offer first.</li>
      <li><b>Disposing before approval</b>, then trying to approve it after the fact.</li>
      <li><b>No paper trail</b> showing who approved it and how it left.</li>
      <li><b>Forgetting grant rules.</b> Items bought with federal or state grant money can carry their own disposal rules.</li>
      <li><b>Leaving data on devices.</b></li>
    </ul>
    {NOT_LEGAL}

    <h2>Common questions</h2>
{faq_html(HOW_FAQ)}

    <h2>More help</h2>
    <ul>
      <li><a href="/guides/surplus-resolution-template/">Sample resolution declaring property surplus</a></li>
      <li><a href="/guides/oklahoma-surplus-property/">Oklahoma surplus property rules for counties, cities and schools</a></li>
      <li><a href="/surplus-property-disposal-form/">Free surplus property disposal form</a></li>
    </ul>
  </section>
{GUIDE_CTA}""", ld=guide_ld("/guides/how-to-declare-surplus-property/", "How to declare surplus property", HOW_DESC, HOW_FAQ))

# --- Guide 2: sample resolution ---
RES_FAQ = [
    ("What goes in a surplus resolution?",
     "The name of the governing body, a statement that the listed property is no longer needed, a list of the items with tag or serial numbers, "
     "how the items will be disposed of, who is authorized to carry it out, and where the proceeds go."),
    ("Do we need a new resolution for every item?",
     "No. Most agencies list many items on one resolution, often as an attached list, and approve them in one vote."),
    ("Is a resolution the same as a disposal form?",
     "No. The disposal form is the request from the department. The resolution is the governing body’s decision that approves it."),
]
RES_DESC = ("A free sample resolution declaring property surplus for a city council, county commission or school board. "
            "Copy it, fill in the blanks and attach your list of items.")
page("guides/surplus-resolution-template/index.html", "Sample Surplus Property Resolution (Free Template) | Auctrail",
     RES_DESC, "", f"""
  <section class="pagehead">
    <p class="mono green">Guide</p>
    <h1>Sample resolution declaring property surplus.</h1>
    <p class="lede">A plain starting point for a council, commission or board. Fill in the blanks, attach your list of items, and have your attorney check it against your state law and policy.</p>
    <div class="row" style="justify-content:flex-start"><button class="btn btn-dark" type="button" onclick="window.print()">Print the sample</button></div>
  </section>

  <section class="wrap legal">
    <p class="meta">{GUIDE_DATE_TEXT}</p>
    <div class="tmpl">
      <h3>RESOLUTION NO. ________</h3>
      <p class="c">A RESOLUTION OF THE ____________________ [CITY COUNCIL / BOARD OF COUNTY COMMISSIONERS / BOARD OF EDUCATION] OF ____________________ DECLARING CERTAIN PROPERTY SURPLUS AND AUTHORIZING ITS DISPOSAL</p>
      <p>WHEREAS, the ____________________ [agency] owns the property listed below, which is no longer needed for public use; and</p>
      <p>WHEREAS, the department responsible for the property has requested that it be declared surplus; and</p>
      <p>WHEREAS, disposing of the property as provided below is in the best interest of the ____________________ [agency] and follows applicable law and the ____________________ [name of your surplus or purchasing policy];</p>
      <p>NOW, THEREFORE, BE IT RESOLVED BY THE ____________________ [GOVERNING BODY]:</p>
      <p><b>Section 1.</b> The following property is declared surplus:</p>
      <table>
        <tr><th>Tag / serial no.</th><th>Description</th><th>Condition</th><th>Est. value</th><th>Method of disposal</th></tr>
        <tr><td>&nbsp;</td><td></td><td></td><td></td><td></td></tr>
        <tr><td>&nbsp;</td><td></td><td></td><td></td><td></td></tr>
        <tr><td>&nbsp;</td><td></td><td></td><td></td><td></td></tr>
      </table>
      <p><b>Section 2.</b> The ____________________ [title of official] is authorized to dispose of the property by the method shown above, or by another method allowed by law and policy, and to sign any documents needed to transfer title.</p>
      <p><b>Section 3.</b> Proceeds from the disposal shall be deposited into the ____________________ fund.</p>
      <p><b>Section 4.</b> A record of each item’s final disposition shall be kept with this resolution and reported to the ____________________ [governing body / clerk] within ____ days.</p>
      <p>PASSED AND APPROVED in a public meeting on the ____ day of ____________, 20____.</p>
      <div class="sig"><div>Mayor / Chair</div><div>Attest: Clerk</div></div>
    </div>
    {NOT_LEGAL}

    <h2>Tips for using it</h2>
    <ul>
      <li>For a long list, write “the property listed on the attached Exhibit A” in Section 1 and attach the list.</li>
      <li>Use the wording your state requires. Some states have their own official form (Oklahoma counties use SA&amp;I Form 397A, for example; see our <a href="/guides/oklahoma-surplus-property/">Oklahoma guide</a>).</li>
      <li>Keep the signed copy with each item’s record, so anyone can see who approved it and when.</li>
    </ul>

    <h2>Common questions</h2>
{faq_html(RES_FAQ)}

    <h2>More help</h2>
    <ul>
      <li><a href="/guides/how-to-declare-surplus-property/">How to declare surplus property, step by step</a></li>
      <li><a href="/surplus-property-disposal-form/">Free surplus property disposal form</a></li>
    </ul>
  </section>
{GUIDE_CTA}""", ld=guide_ld("/guides/surplus-resolution-template/", "Sample resolution declaring property surplus", RES_DESC, RES_FAQ))

# --- Guide 3: Oklahoma ---
OK_FAQ = [
    ("What form do Oklahoma counties use to declare property surplus?",
     "SA&amp;I Form 397A, Declaration of Surplus, from the State Auditor and Inspector. It goes to the board of county commissioners for approval "
     "before the item is disposed of. After disposal, SA&amp;I Form 397, Resolution for Disposing of Equipment, records how it left."),
    ("Can an Oklahoma county declare property surplus during an election?",
     "There are limits. When two county commissioners are up for election at the same time, the board may not declare property surplus "
     "starting 30 days before the filing period, under 19 O.S. § 421.2. The State Auditor also recommends holding off in other reelection situations."),
    ("Can an Oklahoma city donate surplus property?",
     "The Oklahoma Municipal League says no: the Oklahoma Constitution (Article 10, Section 17) does not allow a city or town to give property away, "
     "even to another public body. A trade or deal of equal value is different. Ask your city attorney."),
    ("Do Oklahoma school districts need board approval to dispose of surplus?",
     "Boards of education have the power to dispose of district property under 70 O.S. § 5-117. Most districts set the details in a board policy, "
     "such as who declares items surplus and how they are sold."),
]
OK_DESC = ("Oklahoma surplus property rules for counties (SA&amp;I Form 397A and 397), cities and towns, and school districts, "
           "with the statutes and official sources.")
page("guides/oklahoma-surplus-property/index.html", "Oklahoma Surplus Property Rules: Counties, Cities, Schools | Auctrail",
     OK_DESC, "", f"""
  <section class="pagehead">
    <p class="mono green">Guide · Oklahoma</p>
    <h1>Oklahoma surplus property rules.</h1>
    <p class="lede">What Oklahoma counties, cities and towns, and school districts do before surplus property can leave, with links to the official sources.</p>
  </section>

  <section class="wrap legal">
    <p class="meta">{GUIDE_DATE_TEXT}</p>

    <h2>Counties</h2>
    <p>County rules are the most detailed. The <a href="https://extension.okstate.edu/programs/county-government-training-program/purchasing-handbook-for-oklahoma-counties/chapter-fourteen/chapter-fourteen-disposing-of-surplus-property">OSU County Training Program purchasing handbook</a> lays them out. In short:</p>
    <ol>
      <li><b>Tell the board in writing.</b> The board of county commissioners must be notified in writing of any property that becomes surplus (19 O.S. § 178.1).</li>
      <li><b>Declaration of Surplus (SA&amp;I Form 397A).</b> The county officer fills it in and submits it to the board for approval before any fixed asset is disposed of. The board declares the property surplus by resolution and enters it in the minutes of a meeting.</li>
      <li><b>Dispose of it by an allowed method.</b> The handbook lists sealed bid, public or internet auction (including ODOT and Circuit Engineering District auctions), trade-in, sale to a tribal government or state agency, sale or transfer to another county or political subdivision, transfer to a political subdivision (19 O.S. § 421.2), and junking.</li>
      <li><b>Resolution for Disposing of Equipment (SA&amp;I Form 397).</b> Within 30 days after disposal, the board approves this form and the disposition is entered in the minutes and the inventory record.</li>
      <li><b>Proceeds.</b> Form 397A directs that the money go back into the fund the property was bought from (62 O.S. § 335).</li>
    </ol>
    <h3>Election-year limits</h3>
    <p>When two county commissioners are up for election at the same time, the board may not declare property surplus starting 30 days before the filing period, until the outcome is settled (19 O.S. § 421.2). The State Auditor also recommends holding off on surplus for an elected official who is running for reelection, even where the statute doesn’t forbid it.</p>

    <h2>Cities and towns</h2>
    <p>State law says less about personal property for cities and towns, so local ordinances and purchasing policies do most of the work. Points from the <a href="https://www.oml.org/surplus-property-faq">Oklahoma Municipal League’s surplus property FAQ</a>:</p>
    <ul>
      <li>A municipality can find that property is surplus when it has no further use for it, even if it still has value, then follow its own sale procedure.</li>
      <li>There is no general state bidding requirement for selling surplus personal property.</li>
      <li>A city or town can’t give property away, even to another city, school or county (Oklahoma Constitution, Article 10, Section 17). Trades of equal value can be allowed.</li>
      <li>An employee may buy surplus property only if it is offered to the public after notice of the sale is published (11 O.S. § 8-113(C)).</li>
      <li>Real property and utilities have extra rules, and some need a vote of the people. Talk to your city attorney.</li>
    </ul>
    <p>In council-manager cities, the city manager may sell surplus supplies and equipment, subject to rules the council sets (11 O.S. § 10-116). Many cities set a dollar line: for example, Skiatook lets the city manager dispose of items up to $1,000 and needs council approval above that.</p>

    <h2>School districts</h2>
    <p>The board of education has the power to manage and dispose of district property (70 O.S. § 5-117). District board policies usually fill in the steps. Common points in Oklahoma district policies:</p>
    <ul>
      <li>The board declares items surplus, and the policy names who carries out the sale.</li>
      <li>Because of the constitution’s ban on gifts of public funds, the district must get reasonable payment for surplus with resale value.</li>
      <li>Board members and their close relatives are often barred from buying district surplus.</li>
      <li>Computers are wiped before they leave.</li>
    </ul>

    <h2>State agencies</h2>
    <p>State agencies report surplus to OMES State Surplus on its Surplus Property Transfer forms (SS001A for most items, SS001V for vehicles, SS001T for trailers). See <a href="https://oklahoma.gov/omes/services/surplus/state-surplus.html">OMES State Surplus</a>.</p>
    {NOT_LEGAL}

    <h2>Common questions</h2>
{faq_html(OK_FAQ)}

    <h2>Sources</h2>
    <ul class="sources">
      <li><a href="https://extension.okstate.edu/programs/county-government-training-program/purchasing-handbook-for-oklahoma-counties/chapter-fourteen/chapter-fourteen-disposing-of-surplus-property">OSU County Training Program: Disposing of Surplus Property</a></li>
      <li><a href="https://extension.okstate.edu/programs/county-government-training-program/purchasing-handbook-for-oklahoma-counties/chapter-fourteen/chapter-fourteen-resolution-of-disposition">OSU County Training Program: Resolution of Disposition</a></li>
      <li><a href="https://www.sai.ok.gov/Search%20FormsPubs/database/397A%20(2).pdf">State Auditor and Inspector: Form 397A, Declaration of Surplus</a></li>
      <li><a href="https://law.justia.com/codes/oklahoma/title-19/section-19-421-2/">19 O.S. § 421.2</a></li>
      <li><a href="https://www.oml.org/surplus-property-faq">Oklahoma Municipal League: Surplus Property FAQ</a></li>
      <li><a href="https://law.justia.com/codes/oklahoma/2022/title-11/section-11-10-116/">11 O.S. § 10-116</a></li>
      <li><a href="https://law.justia.com/codes/oklahoma/title-70/section-70-5-117/">70 O.S. § 5-117</a></li>
      <li><a href="https://oklahoma.gov/omes/services/surplus/state-surplus.html">OMES State Surplus</a></li>
    </ul>

    <h2>More help</h2>
    <ul>
      <li><a href="/guides/how-to-declare-surplus-property/">How to declare surplus property, step by step</a></li>
      <li><a href="/guides/surplus-resolution-template/">Sample resolution declaring property surplus</a></li>
      <li><a href="/surplus-property-disposal-form/">Free surplus property disposal form</a></li>
    </ul>
  </section>
{GUIDE_CTA}""", ld=guide_ld("/guides/oklahoma-surplus-property/", "Oklahoma surplus property rules", OK_DESC, OK_FAQ))

# --- Guides index ---
page("guides/index.html", "Surplus Property Guides for Public Agencies | Auctrail",
     "Free guides for cities, counties and school districts: how to declare surplus property, a sample surplus resolution, Oklahoma rules and a disposal form.",
     "", """
  <section class="pagehead">
    <h1>Surplus property guides.</h1>
    <p class="lede">Free help for the people who handle surplus at cities, counties and school districts.</p>
  </section>

  <section class="wrap guides">
    <div class="cards two">
      <div class="card"><h3><a href="/guides/how-to-declare-surplus-property/">How to declare surplus property</a></h3><p>The six usual steps from listing an item to closing its record, and the mistakes that cause audit trouble.</p></div>
      <div class="card"><h3><a href="/guides/surplus-resolution-template/">Sample surplus resolution</a></h3><p>A fill-in-the-blanks resolution for a council, commission or school board, ready to print.</p></div>
      <div class="card"><h3><a href="/guides/oklahoma-surplus-property/">Oklahoma surplus property rules</a></h3><p>Counties (Forms 397A and 397), cities and towns, school districts and state agencies, with sources.</p></div>
      <div class="card"><h3><a href="/ipad/">Use Auctrail on an iPad</a></h3><p>Add Auctrail to your iPad’s Home Screen in four taps and scan tags with the camera.</p></div>
      <div class="card"><h3><a href="/surplus-property-disposal-form/">Free disposal form</a></h3><p>Fill in a surplus property disposal form online, then print it or save it as a PDF for approval.</p></div>
    </div>
  </section>
""")

# ---------- iPad how-to (Dec 20, 2026) ----------
# Until the App Store app is out, the website app on the Home Screen is how agencies scan on an iPad.
IPAD_STEPS = [
    ("Open Auctrail in Safari", "On the iPad, open <b>app.auctrail.com</b> in Safari and sign in. Then tap the <b>Share</b> button at the top (the square with an arrow)."),
    ("Tap Add to Home Screen", "Scroll the Share menu if you need to, and tap <b>Add to Home Screen</b>."),
    ("Keep Open as Web App on, then tap Add", "Leave the name as Auctrail. On iPadOS 26 and later, make sure <b>Open as Web App</b> is on (it is by default). Tap <b>Add</b>."),
    ("Open Auctrail from its new icon", "Auctrail now has its own icon on the Home Screen. Always open it from there: it runs full screen, like an app."),
    ("Tap Scan", "<b>Scan</b> is in the menu when Auctrail is opened from its icon. Allow the camera the first time, then point it at an Auctrail tag to open the item. After each item, <b>Scan next</b> takes you straight to the next tag."),
]
ipad_steps = "\n".join(
    f'''    <div class="step"><img src="/img/ipad-step-{n}.svg?v={VER}" width="960" height="680" loading="lazy" alt="Simplified drawing of step {n}: {t}">
      <div><p class="mono green">Step {n}</p><h3>{t}</h3><p>{d}</p></div></div>'''
    for n, (t, d) in enumerate(IPAD_STEPS, 1))
IPAD_FAQ = [
    ("Why don't I see Scan?", "Scan only shows when Auctrail is opened from its Home Screen icon, not in a normal Safari tab. Close Safari and open Auctrail from the icon."),
    ("Is this the iPad app?", "Not yet. Our Apple iPad app is in development. Until it's in the App Store, the Home Screen version gives you the same Auctrail with scanning."),
    ("Does it work on an iPhone?", "Yes. The steps are the same on an iPhone."),
    ("Which printer makes the tags?", "Tags print on letter-size label sheets from any printer, or on a Brother label printer. See our <a href=\"/hardware/\">recommended hardware</a>."),
]
IPAD_DESC = "How to add Auctrail to your iPad's Home Screen in four taps and scan surplus property tags with the camera, while our App Store app is in development."
page("ipad/index.html", "Use Auctrail on an iPad, Scanning Included | Auctrail", IPAD_DESC, "", f"""
  <section class="pagehead">
    <h1>Use Auctrail on your iPad today.</h1>
    <p class="lede">Our Apple iPad app is in development. Until it’s in the App Store, add Auctrail to your iPad’s Home Screen. It opens full screen like an app, and you can scan tags with the camera.</p>
  </section>

  <section class="wrap">
    <div class="steps">
{ipad_steps}
    </div>
    <p class="note" style="text-align:left">Pictures are simplified drawings. Your iPad’s screens may look a little different.</p>
  </section>

  <section class="wrap legal">
    <h2>Common questions</h2>
{faq_html(IPAD_FAQ)}
  </section>
{CTA}""", ld=None)

# ---------- 404 ----------
page("404.html", "Page not found | Auctrail", "This page doesn't exist.", "", """
  <section class="pagehead">
    <h1>That page isn’t here.</h1>
    <p class="lede">The Auctrail website was rebuilt and some old pages are gone.</p>
    <div class="row" style="justify-content:flex-start"><a class="btn btn-green" href="/">Go to the home page</a></div>
  </section>
""")

with open(os.path.join(OUT, "favicon.svg"), "w") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#071827"/><path fill="#FFFFFF" d="M24.02 46.0Q20.92 46.0 18.65 45.0Q16.39 44.0 15.18 42.13Q13.97 40.26 13.97 37.68Q13.97 35.26 15.07 33.39Q16.18 31.52 18.47 30.26Q20.76 29.00 24.18 28.47L32.97 27.05V32.84L25.60 34.15Q23.92 34.47 23.02 35.23Q22.13 36.0 22.13 37.42Q22.13 38.73 23.13 39.47Q24.13 40.21 25.60 40.21Q27.55 40.21 29.02 39.36Q30.5 38.52 31.31 37.07Q32.13 35.63 32.13 33.89V26.42Q32.13 24.78 30.84 23.68Q29.55 22.57 27.34 22.57Q25.23 22.57 23.63 23.73Q22.02 24.89 21.28 26.78L14.97 23.78Q15.81 21.36 17.65 19.63Q19.5 17.89 22.07 16.94Q24.65 16.00 27.71 16.00Q31.34 16.00 34.13 17.31Q36.92 18.63 38.47 20.97Q40.02 23.31 40.02 26.42V45.36H32.65V40.73L34.44 40.42Q33.18 42.31 31.65 43.55Q30.13 44.78 28.23 45.39Q26.34 46.0 24.02 46.0Z"/><circle cx="47" cy="43" r="4.5" fill="#009A5C"/></svg>\n')
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"<url><loc>{u}</loc></url>\n" for u in INDEXED) + "</urlset>\n")
with open(os.path.join(OUT, INDEXNOW_KEY + ".txt"), "w") as f:
    f.write(INDEXNOW_KEY)
print("built:", sorted(os.path.relpath(os.path.join(r, n), OUT) for r, _, fs in os.walk(OUT) for n in fs))
