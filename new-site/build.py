#!/usr/bin/env python3
"""Builds the static surtrail.com pages from one shared header and footer (Dec 13, 2026)."""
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
# Pictures made for the site, app screenshots included (made Dec 24, 2026; no longer taken from the demo on each build).
shutil.copytree(os.path.join(HERE, "img"), os.path.join(OUT, "img"), dirs_exist_ok=True)
VER = time.strftime("%Y%m%d%H%M", time.gmtime())  # new on every build, so browsers always fetch the latest styles and pictures
DEMO = "https://demo.surtrail.com"
# Where the pricing button goes: the app's sign-up, with what was picked (?departments=9&storage=2). It ends in Stripe's card form.
SIGNUP = "https://app.surtrail.com/signup"
# Change to True when v2 and live Stripe payments are on at app.surtrail.com. Until then the buttons can't be used.
# Opened Dec 30, 2026 (Brian). False closes the plan buttons and puts the "Under development" bar on every page.
# The live signup page is closed separately: router "surtrail-signup-closed" in customer.yaml on Customer, and a Cloudflare rule for app.auctrail.com/signup.
SIGNUP_OPEN = True
DEV_BAR = "" if SIGNUP_OPEN else """  <div class="devbar" role="status"><b>Under development</b> Surtrail isn’t open for new agencies yet. Features and prices may change before launch.</div>
"""

SITE = "https://surtrail.com"
# IndexNow (Bing, DuckDuckGo's source, Yandex and others): this key only proves we own the site, and it is public by design.
INDEXNOW_KEY = "e510063958366dfb23623a6b170cd362"
# Visit counts come from Cloudflare Web Analytics, turned on for surtrail.com in the Cloudflare dashboard
# (Brian, Dec 18, 2026; replaced Google Analytics after Coalition's privacy scan). It sets no cookies and
# Cloudflare adds its small script itself, so nothing is needed in these pages for it.
# Umami (Brian, Dec 21, 2026) also counts visits: our own copy on the Coolify server, no cookies.
# The website ID is public by design (surtrail.com's own since Dec 29; auctrail.com's was c7e38eaa-…). data-domains keeps previews and test copies out of the counts.
ANALYTICS = ('<script defer src="https://stats.alderbrim.net/script.js" '
             'data-website-id="973ab550-d1f9-4ba5-ac27-b848583e11e0" '
             'data-domains="surtrail.com,www.surtrail.com"></script>')
# Google Search Console now verifies surtrail.com by this public meta tag (it used to verify through Google Analytics).
INDEXED = []  # every page that belongs in the sitemap
# Tells search engines who we are and what the product is. Only says what the pages say.
ABOUT = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "Organization", "@id": SITE + "/#org", "name": "Surtrail", "legalName": "Auctrail LLC", "url": SITE + "/", "email": "info@surtrail.com",
     "address": {"@type": "PostalAddress", "postOfficeBoxNumber": "1111", "addressLocality": "Choctaw", "addressRegion": "OK", "postalCode": "73020", "addressCountry": "US"}},
    {"@type": "WebSite", "@id": SITE + "/#site", "name": "Surtrail", "url": SITE + "/", "publisher": {"@id": SITE + "/#org"}},
    {"@type": "SoftwareApplication", "name": "Surtrail", "url": SITE + "/", "applicationCategory": "BusinessApplication", "operatingSystem": "Web browser",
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
<meta property="og:site_name" content="Surtrail">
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
<meta name="theme-color" content="#7FBFD6">
<meta name="google-site-verification" content="O4OH2WnlyhIwresO0TkXfWNyAHOzNuceaw2ZlAQ61A0">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/site.css?v={VER}">
{ANALYTICS}
</head>
<body{' class="home"' if path == "index.html" else ''}>
{DEV_BAR}{bar}  <header class="top">
    <a class="logo" href="/" aria-label="Surtrail home"><img src="/img/surtrail-logo-navy.svg?v={VER}" alt="Surtrail™" width="134" height="26"></a>
    <nav class="pills" id="mainnav" aria-label="Main">
      {links}
    </nav>
    <button class="menu" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mainnav"><span></span><span></span><span></span></button>
  </header>
{body}
  <div class="treeline" aria-hidden="true"></div>
  <div class="ground"><footer class="foot">
    <a class="logo small" href="/"><img src="/img/surtrail-logo.svg?v={VER}" alt="Surtrail™" width="134" height="26"></a>
    <nav aria-label="Footer">
      <a href="/">Product</a><a href="/how-it-works/">How it works</a><a href="/security/">Security</a><a href="/hardware/">Hardware</a><a href="/pricing/">Pricing</a><a href="/surplus-property-disposal-form/">Free form</a><a href="/guides/">Guides</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a>
    </nav>
    <span>© 2026 Auctrail LLC. Surtrail is a product of Auctrail LLC</span>
  </footer></div>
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
    """A real app screenshot with the sample city from the training videos (new-site/img/)."""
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
page("index.html", "Surplus Property Management Software for Government | Surtrail",
     "Track surplus property from intake to council approval to disposal. Built for cities, counties and school districts, with approval memos and a full audit trail.",
     "Product", f"""
  <section class="hero">
    <p class="chip mono">Ticket 26-00031 · Submitted → Sold</p>
    <h1>Surplus property, from first photo to final sign-off.</h1>
    <p class="lede">Surplus property management software for cities, counties and school districts. Log, approve and dispose of everything you no longer need, with council-ready memos included.</p>
    <div class="row">
      <a class="btn btn-green" href="{DEMO}" target="_blank" rel="noopener">Try the demo</a>
      <a class="btn btn-dark" href="/how-it-works/">See how it works</a>
    </div>
    <img class="herologo" src="/img/surtrail-logo-large.svg?v={VER}" alt="" width="460" height="84">
  </section>

  <section class="wrap offerwrap">
    <div class="offer">
      <div>
        <p class="mono green">Two spots</p>
        <h2>Get Surtrail free for a year.</h2>
        <p>We’re choosing two organizations to use Surtrail free for 12 months. All we ask is your honest feedback along the way.</p>
      </div>
      <a class="btn btn-green" href="/free-year/">Apply for a free year</a>
    </div>
  </section>

  <section class="wrap">
<!-- Front-page animation: real Surtrail screens of one truck, through all six stages (Dec 30, 2026, app 2.92.1). Silent. -->
<figure class="tour">
<video id="tour" autoplay muted loop playsinline preload="metadata" width="1600" height="1010" poster="/img/front-page.jpg?v={VER}" aria-label="Animation of real Surtrail screens: a truck is submitted, reviewed, signed for by the Approval Officer, received, sold at auction and released to the purchaser"><source src="/img/front-page.mp4?v={VER}" type="video/mp4"></video>
<figcaption>One truck, from first entry to final sale. Real Surtrail screens with a sample city.</figcaption>
</figure>
<script>
(function(){{var v=document.getElementById("tour");if(matchMedia("(prefers-reduced-motion: reduce)").matches){{v.removeAttribute("autoplay");v.controls=true;v.pause();}}}})();
</script>
  </section>

  <section class="wrap">
    <h2>See it in action</h2>
    <p class="sub">Real screens with a sample city. <a href="{DEMO}" target="_blank" rel="noopener">Open the demo yourself</a>: it’s already filled in.</p>
    <div class="shots2" style="margin-top:32px">
      {shot("assets", "Overview: every asset, filtered by stage, with ticket numbers and departments.", "Surtrail Overview page")}
      {shot("item", "An asset’s page: its stage, its disposition record and the full audit trail.", "Surtrail item page with history")}
      {shot("sign", "Your Approval Officer looks over each asset and signs, with no account needed.", "Surtrail approval memo page with item photos and Approve buttons")}
      {shot("dashboard", "Home: how many assets are in each stage, and what’s waiting on you.", "Surtrail Home page")}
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
      <a href="/how-it-works/"><h3>How it works</h3><p>Six stages, your approval rule, and approval memos in one click.</p><span class="go">How it works →</span></a>
      <a href="/security/"><h3>Security</h3><p>Department walls, a full audit trail and encrypted nightly backups.</p><span class="go">Security →</span></a>
      <a href="/contact/"><h3>Contact</h3><p>Ask a question about Surtrail for your agency.</p><span class="go">Contact →</span></a>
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
page("how-it-works/index.html", "Surplus Property Disposal: From Approval to Pickup | Surtrail",
     "Replace paper disposal forms. Departments submit surplus items, one memo approves them, and each record shows how the item was sold, donated or scrapped.",
     "How it works", f"""
  <section class="pagehead">
    <h1>Built around how councils actually approve surplus.</h1>
    <p class="lede">Set your rule once: a memo for every item, a memo only above a dollar amount, or internal approval. Surtrail does the paperwork from there.</p>
  </section>

  <section class="wrap split">
    <div>
      <h2>Six stages. One ticket number.</h2>
      <p class="sub">Every item gets a permanent ticket number the moment it’s logged, and keeps it until the day it leaves.</p>
      <ol class="stages">
        <li><b>Submitted</b> A department logs the item with photos, condition, location and why it’s surplus.</li>
        <li><b>Pending</b> The Surplus Manager reviews it and puts it on an approval memo.</li>
        <li><b>Approved</b> Your Approval Officer signs, digitally or on paper, and the memo stays attached to the item.</li>
        <li><b>Disposal</b> The item is received at surplus, and you choose how it leaves: auction, sealed bid, transfer, donation and more.</li>
        <li><b>Pickup</b> A sold item waits here until the buyer has it. Anything that isn’t sold skips this step.</li>
        <li><b>Sold/Closed</b> It’s gone, and the record shows how it left and what it brought in.</li>
      </ol>
    </div>
    <div class="cards">
      <div class="card">{MEMO}<h3>Memo in one click</h3><p>Surtrail writes the letter with your seal and wording. Email it, print it or save the PDF.</p></div>
      <div class="card">{SIGN}<h3>One signature, many items</h3><p>Your Approval Officer approves or turns down each item, then signs with a typed name and an emailed code. No account needed.</p></div>
      <div class="card">{SCAN}<h3>Scan the tag, open the record</h3><p>QR asset tags link straight to the item on an iPad or iPhone. See our <a href="/hardware/">recommended hardware</a>.</p></div>
      <div class="card">{BELL}<h3>Alerts that don’t flood</h3><p>The Surplus Manager hears about new items, and departments hear when theirs move. Alerts are grouped every few minutes.</p></div>
    </div>
  </section>

  <section class="wrap">
    <div class="shots2">
      {shot("intake", "Intake: log an asset. The VIN fills in a vehicle’s year, make and model.", "Surtrail new item form with a truck filled in")}
      {shot("approvals", "Approvals: review what departments submitted, then send it to the Approval Officer.", "Surtrail approvals page")}
      {shot("received", "Receiving: mark assets received when they arrive.", "Surtrail Receiving page")}
      {shot("disposal", "Disposal: choose how each asset leaves, then record the sale or transfer.", "Surtrail Disposal page")}
      {shot("pickup", "Pickup: sold assets wait here until they’re released to the purchaser.", "Surtrail Pickup page")}
      {shot("dispositions", "Closed: the disposal method, the recipient and the net proceeds.", "Surtrail Closed page")}
      {shot("reports", "Reports: funds, sales, closed assets and audit history, in Excel or PDF.", "Surtrail Reports page")}
      {shot("item", "An asset’s page: every step, with who did it and when.", "Surtrail asset page with its audit trail")}
    </div>
  </section>

  <section class="wrap">
    <h2>Common questions</h2>
    <div class="cards two" style="margin-top:28px">
      <div class="card"><h3>What is surplus property?</h3><p>Equipment, vehicles, furniture and other things a public agency owns and no longer needs. Many agencies must have it declared surplus before it can be sold, donated or thrown away.</p></div>
      <div class="card"><h3>Does every item need council approval?</h3><p>That depends on your state law and local policy. Surtrail follows the rule you set: every item, only items above a dollar amount, or approval by your Surplus Manager.</p></div>
      <div class="card"><h3>Does Surtrail sell the items?</h3><p>No. You sell them wherever you do now, such as GovDeals, Public Surplus or Municibid. Surtrail keeps the approval and the record of the sale.</p></div>
      <div class="card"><h3>Can it replace our asset disposal form?</h3><p>Yes. Departments enter the same details on a screen, with photos, and the approval memo is made for you. Only have one or two items? Use our <a href="/surplus-property-disposal-form/">free disposal form</a>.</p></div>
      <div class="card"><h3>How do we declare property surplus?</h3><p>Most agencies do it by a resolution or recorded vote. See our <a href="/guides/how-to-declare-surplus-property/">step-by-step guide</a> and <a href="/guides/surplus-resolution-template/">sample resolution</a>.</p></div>
    </div>
  </section>
{CTA}""")

# ---------- Security ----------
page("security/index.html", "Security, Audit Trail and Backups | Surtrail",
     "How Surtrail protects government surplus property records: access by department, a full audit trail of every change, and encrypted nightly backups.",
     "Security", f"""
  <section class="pagehead">
    <h1>Your records, kept separate, traceable and safe.</h1>
    <p class="lede">Surplus records are public business. Surtrail keeps them organized, limited to the right people, and recoverable.</p>
  </section>

  <section class="wrap four">
    <div><p class="mono green">01</p><h3>Department walls</h3><p>Department Managers see only their own departments. The Surplus Manager sees everything.</p></div>
    <div><p class="mono green">02</p><h3>Full audit trail</h3><p>Every step saved with who and when, ready for audits and records requests.</p></div>
    <div><p class="mono green">03</p><h3>Encrypted nightly backups</h3><p>Off-site copies, checked every night.</p></div>
    <div><p class="mono green">04</p><h3>Excel import</h3><p>Bring your current spreadsheet in on day one, with nothing retyped.</p></div>
  </section>

  <section class="wrap">
    <div class="shots2">
      {shot("item", "Every asset keeps its audit trail: who entered, approved and closed it, and when.", "Surtrail item history")}
      {shot("reports", "Reports for meetings, budget season and auditors, in Excel or PDF.", "Surtrail reports page")}
    </div>
  </section>
{CTA}""")

# The iPad app is in the App Store (Jan 2, 2027). The badge is Apple's own file, black, unchanged: don't recolor, crop or redraw it.
APP_STORE = "https://apps.apple.com/app/surtrail/id6853465234"
IPAD_NEEDS = "iPadOS 18.6 or later"
BADGE = (f'<a class="appstore" href="{APP_STORE}" target="_blank" rel="noopener">'
         f'<img src="/img/app-store-badge.svg?v={VER}" width="180" height="60" alt="Download on the App Store"></a>')

# ---------- Hardware ----------
def art(name, alt):
    """A picture made for this site (new-site/img/). Not a photo of the real product."""
    return f'<img class="hw-art" src="/img/{name}.jpg?v={VER}" width="1200" height="900" alt="{alt}">'


IPAD_ART = art("hardware-ipad", "Illustration of a tablet showing an item in Surtrail right after its tag was scanned")
PRINTER_ART = art("hardware-label-printer", "Illustration of a desktop label printer printing a Surtrail asset tag, beside a roll of labels")
def ipad(name, step, caption, alt):
    """A real screen of the iPad app with a sample item (new-site/img/)."""
    return (f'<figure class="shot ipad"><img src="/img/{name}.jpg?v={VER}" width="1700" height="1242" loading="lazy" alt="{alt}">'
            f'<figcaption><b>{step}</b>{caption}</figcaption></figure>')


page("hardware/index.html", "Asset Tag Printer and iPad for Surplus Property | Surtrail",
     "The hardware we recommend for Surtrail: an Apple iPad and a Brother QL-820NWBc label printer, which labels hold up outdoors, and why there is no Android version.",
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
        <li>Any iPad with {IPAD_NEEDS}. The standard model is plenty.</li>
        <li>The built-in camera takes the photos and reads the tags. No separate scanner.</li>
        <li>The Surtrail iPad app is free in the <a href="{APP_STORE}" target="_blank" rel="noopener">App Store</a>.</li>
        <li>Surtrail needs an internet connection, so choose a cellular iPad if your yard has no Wi-Fi.</li>
      </ul>
      <p class="small">An iPhone works too, <a href="/ipad/#home-screen">from its Home Screen</a>. The app is only for iPad.</p>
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
      <p class="small">Tags print on the Brother label roll (62 × 29 mm, DK-1209) or its larger one (62 × 100 mm, DK-1202), or on letter-size sheets of 30 labels (Avery 5160 size) from a regular printer.</p>
    </div>
  </section>

  <section class="wrap" id="ipad-app">
    <h2>Surtrail on the iPad</h2>
    <p class="sub">Log an item where it sits, and scan its tag later to pull it back up. The app is free to download. Sign in with your Surtrail account.</p>
    {BADGE}
    <p class="needs">Requires {IPAD_NEEDS}. Older iPad? <a href="/ipad/#home-screen">Use Surtrail from the Home Screen</a>.</p>
    <div class="shots2 ipads">
      {ipad("ipad-scan", "Scan the tag", "Point the camera at the tag. If it won’t scan, type the number.", "Surtrail iPad app scanning the QR tag on a truck door")}
      {ipad("ipad-item", "See the asset right away", "Its photos, where it is in the process, and what you can do next.", "Surtrail iPad app showing a pickup truck with its photo, stage and buttons")}
      {ipad("ipad-add-photos", "Add an asset: photos", "Take them on the spot, or pick them from the photo library.", "Surtrail iPad app, adding an item: a Take a photo button beside two photos of a truck")}
      {ipad("ipad-add-details", "Add an asset: what it is", "The VIN fills in the year, make and model. One step at a time.", "Surtrail iPad app, adding an item: category, VIN, year, make, model and tag")}
      {ipad("ipad-check-in", "Mark what arrives as received", "Select what was brought in, right in the yard.", "Surtrail iPad app, Receiving page with two assets selected")}
      {ipad("ipad-release", "Release it to the purchaser", "Record how a sold asset left and who received it. The sale itself is recorded on a computer.", "Surtrail iPad app, Pickup page with two sold assets waiting to be released")}
    </div>
  </section>

  <section class="wrap" id="outdoor">
    <h2>Labels for sun and rain</h2>
    <p class="sub">Pick the label by where the item sits. If a tag ever fades, you can reprint it from the item’s page.</p>
    <div class="where">
      <div class="card"><p class="mono green">Indoors</p><h3>Brother DK-1209 paper labels</h3><p>2.4 × 1.1 inches, for the QL-820NWBc. Good for offices, storerooms and shops. Paper labels fade in sunlight and don’t hold up in rain.</p><p class="small">Want a tag that’s easier to see, like on the side of a box? The larger DK-1202 label, 2.4 × 3.9 inches, fits the same printer.</p></div>
      <div class="card"><p class="mono green">Vehicles</p><h3>The same label, out of the weather</h3><p>Put it inside the cab or the door frame, where sun and rain can’t reach it. No extra hardware needed.</p></div>
      <div class="card"><p class="mono green">Left outside</p><h3>Brother TZe laminated tape</h3><p>Made to resist water, scuffs and fading from the sun. Choose the extra-strength adhesive, like TZeS261, for painted metal and rough surfaces.</p><p class="small">Needs a different printer, the Brother PT-P950NW. Surtrail doesn’t have a tag size for this tape yet. <a href="/contact/">Tell us</a> if you need it.</p></div>
    </div>
  </section>

  <section class="wrap split">
    <div>
      <h2>Why there’s no Android version</h2>
      <p class="sub">We chose this on purpose. Surplus records have to hold up in an audit, so we build Surtrail for proven hardware and keep the list short.</p>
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
      <div><h3>Do I have to buy anything?</h3><p>No. Surtrail works in a web browser on a Mac or Windows computer. The iPad and printer make work away from the desk faster.</p></div>
      <div><h3>We already have Android tablets.</h3><p>We don’t test or support Surtrail on Android. Use a computer, an iPad or an iPhone instead.</p></div>
      <div><h3>Where do we buy them?</h3><p>From the store or vendor your agency already uses. Surtrail doesn’t sell hardware.</p></div>
    </div>
    <p class="tm">Product pictures are illustrations; the actual products look different. The iPad screens show a sample item. Apple, the Apple logo, iPad, iPadOS, iPhone, Mac and AirPrint are trademarks of Apple Inc. App Store is a service mark of Apple Inc. Brother is a trademark of Brother Industries, Ltd. Android is a trademark of Google LLC. Windows is a trademark of Microsoft. Surtrail isn’t affiliated with or endorsed by these companies.</p>
  </section>
{CTA}""")

# ---------- Pricing ----------
# One plan, and the buyer adds what they need (Brian, Dec 31, 2026). The app's signup must use the same numbers.
# key (also the name in the signup link), label, what it is, dollars a month for each, most you can pick, unit
START = 25
PICKS = [
    ("departments", "Department Managers", "Add assets and see only their own departments.", 5, 99, "each"),
    ("managers", "Extra Surplus Managers", "Run everything and see every department. One is included.", 10, 20, "each"),
    ("storage", "Extra photo storage", "Sold in 25 GB blocks. 5 GB is included.", 10, 20, "per 25 GB"),
]
pick_rows = "\n".join(
    f'''        <div class="pick" data-key="{k}" data-price="{pr}" data-max="{mx}">
          <div><h3 id="pick-{k}">{n}</h3><p>{d}</p><p class="each"><b>${pr}</b>/month {u}</p></div>
          <div class="stepper" role="group" aria-labelledby="pick-{k}"><button type="button" data-step="-1" aria-label="Fewer: {n}" disabled>&minus;</button><output>{"0 GB" if k == "storage" else "0"}</output><button type="button" data-step="1" aria-label="More: {n}">+</button></div>
        </div>''' for k, n, d, pr, mx, u in PICKS)
pick_button = (f'<a class="btn btn-green" id="pick-go" href="{SIGNUP}">Get started</a>' if SIGNUP_OPEN
               else '<span class="btn btn-off">Available at launch</span>')
PICK_SCRIPT = """<script>
  (function () {
    var box = document.getElementById("picker"), rows = [].slice.call(box.querySelectorAll(".pick[data-key]")), go = document.getElementById("pick-go");
    var n = {}, base = go && go.getAttribute("href");
    function money(v) { return "$" + v.toLocaleString("en-US"); }
    function draw() {
      var total = START_PRICE, lines = "", q = [];
      rows.forEach(function (r) {
        var k = r.dataset.key, c = n[k] || 0, cost = c * r.dataset.price, b = r.querySelectorAll("button");
        r.querySelector("output").textContent = k === "storage" ? c * 25 + " GB" : c;
        b[0].disabled = c === 0; b[1].disabled = c >= +r.dataset.max;
        total += cost;
        if (c) {
          var what = k === "storage" ? c * 25 + " GB more storage" : c + " " + (k === "managers" ? "extra Surplus Manager" : "Department Manager") + (c > 1 ? "s" : "");
          lines += "<li><span>" + what + "</span><b>" + money(cost) + "</b></li>";
          q.push(k + "=" + c);
        }
      });
      document.getElementById("pick-lines").innerHTML = lines;
      document.getElementById("pick-month").textContent = money(total);
      document.getElementById("pick-year").textContent = money(total * 12);
      if (go) go.href = base + (q.length ? "?" + q.join("&") : "");
    }
    box.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-step]"); if (!b) return;
      var r = b.closest(".pick"), k = r.dataset.key;
      n[k] = Math.min(+r.dataset.max, Math.max(0, (n[k] || 0) + +b.dataset.step));
      draw();
    });
    draw();
  })();
</script>""".replace("START_PRICE", str(START))

page("pricing/index.html", f"Surplus Property Software Pricing from ${START} a Month | Surtrail",
     f"Published prices for public agencies. Start at ${START} a month and add only the users and space you need. Every feature is included.",
     "Pricing", f"""
  <section class="pagehead">
    <h1>Start at ${START} a month. Add only the users and space you need.</h1>
    <p class="lede">Every feature is included, whatever size you are. Billed monthly, cancel anytime.</p>
  </section>

  <section class="wrap plans">
    <div class="picker" id="picker">
      <div class="picks">
        <div class="pick start">
          <div><h3>To start</h3><p>1 Surplus Manager, 5 GB of photo storage and every feature.</p></div>
          <p class="amount"><b>${START}</b>/month</p>
        </div>
{pick_rows}
      </div>
      <div class="total">
        <h2>Your price</h2>
        <ul><li><span>To start</span><b>${START}</b></li></ul><ul id="pick-lines" aria-live="off"></ul>
        <p class="price" aria-live="polite"><b id="pick-month">${START}</b>/month</p>
        <p class="year"><b id="pick-year">${START * 12}</b> a year, for your budget</p>
        {pick_button}
        <p class="small">Change it anytime in Settings.</p>
      </div>
    </div>
    <div class="vps">
      <div><h3>Dedicated VPS</h3><p>A server of your own. We set it up for you.</p><p class="price"><b>$299</b>/month</p></div>
      <ul><li>Unlimited users</li><li>100 GB Storage</li><li>1000 Mbps Connection</li><li>Photo storage included</li><li>10 daily backups</li><li>iPad app</li><li>Private Server</li><li>Every feature included</li></ul>
      <a class="btn btn-dark" href="/contact/">Contact us</a>
    </div>
    <p class="pay">Card payments are handled by Stripe. Your card number never reaches Surtrail.</p>
    <p class="pay">Need to pay by purchase order or check? <a href="/contact/#po">Contact us</a>. Need a signed agreement? Ours for government agencies is <a href="/contact/">available on request</a>.</p>
  </section>

  <section class="wrap">
    <h2>What every account gets</h2>
    <ul class="feats">
      <li>Item intake with photos, condition and location</li>
      <li>Permanent ticket numbers for every item</li>
      <li>Every stage tracked: Submitted, Pending, Approved, Disposal, Pickup, Sold/Closed</li>
      <li>Your own approval rule: memo for every item, only above a dollar amount, or internal approval</li>
      <li>Council-ready PDF approval memos: email, print or save</li>
      <li>QR asset tags that open the item record</li>
      <li>Department walls: Department Managers see only their own departments</li>
      <li>Email alerts for Surplus Managers and Department Managers, grouped and easy to turn off</li>
      <li>Disposal records: how each item left, buyer, sale price and fees</li>
      <li>Pickup records: who took each sold item, and when</li>
      <li>Reports and a full audit trail of every step</li>
      <li>Excel import of your current spreadsheet</li>
      <li>Encrypted nightly backups, stored off-site. The last 10 days are kept</li>
      <li>iPad app</li>
      <li>Email support</li>
    </ul>
  </section>
{PICK_SCRIPT}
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
        "error-callback": function () { token = ""; b.disabled = true; say("The spam check couldn’t load. Reload the page, or email beta@surtrail.com.", "bad"); } });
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
          say(r && r.message && "ok" in r ? r.message : "We couldn’t confirm it was sent. Please email beta@surtrail.com.", "bad");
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
page("free-year/index.html", "Free Surplus Property Software for a Year: Apply | Surtrail",
     "Surtrail is choosing two organizations to use Surtrail free for 12 months in return for feedback. Apply in a minute.",
     "", """
  <section class="pagehead">
    <h1>Use Surtrail free for a year.</h1>
    <p class="lede">We’re choosing two organizations to use Surtrail free for 12 months. In return, you tell us what works and what doesn’t.</p>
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
      <noscript><p class="formnote">This form needs JavaScript. You can email <a href="mailto:beta@surtrail.com">beta@surtrail.com</a> instead.</p></noscript>
    </form>
    <div class="cards">
      <div class="card"><h3>What you get</h3><p>12 months for 1 Surplus Manager and 1 Department Manager, with 5 GB of photo storage, 10 daily backups and every feature. That’s normally <a href="/pricing/">$30 a month</a>. Need more users or space? You pay only for what you add.</p></div>
      <div class="card"><h3>What we ask</h3><p>Use it for your real surplus property, and give us your feedback as you go.</p></div>
      <div class="card"><h3>How we choose</h3><p>We read every application and pick the two that are the best match for Surtrail. It isn’t a drawing, and it isn’t first come, first served.</p></div>
      <div class="card"><h3>If you’re chosen</h3><p>We’ll email you a code. Sign up with one Department Manager, enter the code, and your first 12 months are free. No card needed unless you add more. Two weeks before the year is up, we’ll email you to add a card if you want to keep going at $30 a month.</p></div>
      <div class="card"><h3>Questions?</h3><p>Email <a href="mailto:beta@surtrail.com">beta@surtrail.com</a>.</p></div>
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
page("surplus-property-disposal-form/index.html", "Free Surplus Property Disposal Form to Fill In and Print | Surtrail",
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
      <p class="formnote" id="formstatus" role="status">Surtrail keeps a copy of what you enter and may email you about it. Please don’t enter confidential information. See our <a href="/privacy/">privacy policy</a>.</p>
      <noscript><p class="formnote">This form needs JavaScript.</p></noscript>
    </form>
    <div class="cards">
      <div class="card"><h3>What you get</h3><p>A one-page form with everything you typed, ready for a signature from your department head and your council or board.</p></div>
      <div class="card"><h3>Check your own rules</h3><p>State law and local policy decide who has to approve. Some places need their own form. Oklahoma counties, for example, use the state’s Declaration of Surplus (SA&amp;I Form 397A).</p></div>
      <div class="card"><h3>More than a few items?</h3><p>Surtrail does this for every item, with photos, one approval memo for the whole batch, and a record of how each one left. <a href="/how-it-works/">See how it works</a>.</p></div>
    </div>
  </section>

  <section class="sheet" id="sheet" hidden>
    <h2>Surplus Property Disposal Form</h2>
    <table>{rows}</table>
    <div class="signs"><p>Department head</p><p>Date</p><p>Approved by (council, board or manager)</p><p>Date</p></div>
    <p class="small">Free form from surtrail.com</p>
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
page("contact/index.html", "Contact Surtrail | Surplus Property Software",
     "Contact Surtrail about a demo, pricing or your agency's surplus process.",
     "Contact", f"""
  <section class="pagehead">
    <h1>Let’s talk about your surplus process.</h1>
    <p class="lede">Ask a question about Surtrail for your agency. Please don’t send confidential records by email.</p>
  </section>

  <section class="wrap contact">
    <div class="card"><h3>Questions</h3><p>Email <a href="mailto:info@surtrail.com">info@surtrail.com</a> and say a little about your agency.</p><p>Or look around first: the <a href="{DEMO}" target="_blank" rel="noopener">live demo</a> opens with a sample city already filled in.</p><p><a class="btn btn-green" href="{DEMO}" target="_blank" rel="noopener">Try the demo</a></p></div>
    <div class="card" id="po"><h3>Purchase orders and checks</h3><p>Need to pay by purchase order or check? Email <a href="mailto:info@surtrail.com">info@surtrail.com</a> with your agency’s name and the users and storage you want. We’ll send a quote for your PO, then an invoice you can pay by check or bank transfer.</p><p>Need our W-9? Ask and we’ll email it with your quote.</p></div>
    <div class="card"><h3>Mailing address</h3><p>For physical mail, invoices, mail-in payments and legal notices only:</p><p>Auctrail LLC (Surtrail)<br>P.O. Box 1111<br>Choctaw, OK 73020</p></div>
    <div class="card"><h3>Office</h3><p>We’re a fully remote company and don’t host visitors or walk-ins at this address. Please reach out by email.</p></div>
  </section>
""")

# ---------- Privacy ----------
page("privacy/index.html", "Privacy Policy | Surtrail",
     "How Surtrail handles information on its website, in the web app and in the iPad app.",
     "", """
  <section class="pagehead">
    <h1>Privacy, explained clearly.</h1>
    <p class="lede">Effective December 30, 2026. This policy covers the Surtrail website, the Surtrail web app and the Surtrail iPad app.</p>
  </section>

  <section class="wrap legal">
    <h2>The Surtrail web app and iPad app</h2>
    <p>When your agency uses Surtrail, we keep what’s needed to run it: each person’s name, email address, role and departments, and the records your agency enters, such as asset details, photos, documents, approvals, signatures, sales and who picked an asset up. We also keep a history of who changed what, and technical records used for sign-in, security and fixing errors.</p>
    <p>This information belongs to your agency. We use it only to provide Surtrail and to help when you ask for support. We don’t sell it, use it for advertising or track you across other apps and websites. Card payments go straight to Stripe, and we never see the full card number.</p>
    <p>The iPad app uses the camera only when you scan a tag or take a photo of an asset. Photos you add are saved to your agency’s records. The app doesn’t use your location or contacts, and it has no ads.</p>
    <p>Service providers host the app and its database, store photos, keep encrypted backups and deliver email for us. We delete an agency’s data from Surtrail 30 days after its account closes. Encrypted backup copies can be kept longer, and we use them only to recover from a problem. To have your own account removed or corrected, ask your agency’s Surplus Manager or email <a href="mailto:privacy@surtrail.com">privacy@surtrail.com</a>.</p>
    <h2>Support chat</h2>
    <p>When you use the support chat in Surtrail, an AI assistant may answer first. It tells you it’s an AI. To write its replies, we send your chat messages and your role (Surplus Manager or Department Manager) to Anthropic, the company that provides the AI. The assistant can’t see your agency’s records, and we don’t send Anthropic any files you attach.</p>
    <p>You can ask for a person at any time, and our support team will take over the chat. Please don’t share passwords, codes or card numbers in the chat.</p>
    <h2>Information you provide on this website or by email</h2>
    <p>When you email Surtrail, we receive the information you choose to send, such as your name, organization, email address and message. When you apply for a free year, the form sends us your name, email address, city or business name, and type of organization. When you fill in the surplus property disposal form, it sends us what you enter about yourself and the item, and we keep a copy.</p>
    <h2>How information is used</h2>
    <p>We use it to answer questions, arrange demos, choose organizations for the free year, follow up on forms you send us, understand product interest, and communicate about Surtrail. Please don’t send confidential records or account information by email.</p>
    <h2>Service providers</h2>
    <p>Surtrail uses service providers to host the website, deliver email, keep business records, count website visits and block spam. Our forms use Cloudflare Turnstile to check that they aren’t being filled in by a bot. Anthropic provides the AI assistant in our support chat. They process information only as needed to provide those services.</p>
    <h2>Website analytics and cookies</h2>
    <p>We count website visits with two tools: Cloudflare Web Analytics, and Umami, which we run on our own server. Neither one uses cookies, follows you across other websites or collects what you type into our forms. They tell us things like which pages are read, which website or search a visit came from, the type of device and browser, and roughly where visits come from, such as the city or region. Umami uses your IP address to work out that rough location, but doesn’t store it. We don’t use advertising trackers or tracking pixels, and this website sets no tracking cookies.</p>
    <h2>Sharing and retention</h2>
    <p>We do not sell or share personal information for advertising. Information may be kept as long as reasonably needed to respond to a request, maintain business records, meet legal obligations, or protect the service.</p>
    <h2>Your choices</h2>
    <p>You can ask a privacy question, or ask us to tell you what information we have about you, correct it or delete it, by emailing <a href="mailto:privacy@surtrail.com">privacy@surtrail.com</a>.</p>
    <h2>Children</h2>
    <p>Surtrail is a service for government agencies and businesses. It isn’t meant for children, and we don’t knowingly collect information from anyone under 16. If you believe a child has sent us information, email <a href="mailto:privacy@surtrail.com">privacy@surtrail.com</a> and we’ll delete it.</p>
    <h2>Policy updates</h2>
    <p>If this policy changes, the updated version and effective date will be published on this page.</p>
  </section>
""")

# ---------- Terms ----------
# Terms of Service (Brian, Dec 18, 2026). Source: the "Surtrail Terms of Service" doc. The app's signup links here.
page("terms/index.html", "Terms of Service | Surtrail",
     "The terms for using Surtrail, the surplus property software for public agencies.",
     "", """
  <section class="pagehead">
    <h1>Terms of Service</h1>
    <p class="lede">Effective December 30, 2026.</p>
  </section>

  <section class="wrap legal">
    <p>These terms are the agreement between Auctrail LLC, which provides Surtrail (“Surtrail”, “we”), and the agency or organization that signs up (“you”). By creating an account or using Surtrail, you agree to them. If you sign up for an organization, you confirm you’re allowed to agree for it.</p>
    <h2>1. The service</h2>
    <p>Surtrail is online software for tracking surplus property, from intake to approval to disposal. We may improve and change it over time.</p>
    <h2>2. Your account</h2>
    <ul>
      <li>Each person needs their own sign-in. Keep passwords private.</li>
      <li>You’re responsible for what happens in your account and for removing users who leave.</li>
      <li>Tell us at <a href="mailto:info@surtrail.com">info@surtrail.com</a> if you think your account has been misused.</li>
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
      <li><b>Your data belongs to you.</b> We use it only to run Surtrail for you and to help when you ask for support.</li>
      <li>We don’t sell your data or use it for advertising.</li>
      <li>You can export your records while your account is active.</li>
      <li>We delete your data 30 days after your account closes. Encrypted backup copies can be kept longer, and we use them only to recover from a problem.</li>
      <li>Please don’t store Social Security numbers, card numbers or health records in Surtrail.</li>
      <li>Your agency is still responsible for its own public records and retention rules, and for following its own approval and disposal rules.</li>
    </ul>
    <h2>7. Fair use</h2>
    <p>Don’t use Surtrail to break the law, try to get into other accounts, attack or overload the service, copy or resell it, or upload harmful files. We may suspend accounts that do.</p>
    <h2>8. Security and uptime</h2>
    <p>We protect your data with reasonable safeguards, including encrypted connections and nightly encrypted backups. We’ll tell you if a security problem affects your data. We work to keep Surtrail running, but we can’t promise it will never be down or have errors.</p>
    <h2>9. No warranties</h2>
    <p>Surtrail is provided “as is” and “as available,” without warranties of any kind, to the extent the law allows.</p>
    <h2>10. Limit of liability</h2>
    <p>To the extent the law allows, Surtrail isn’t liable for indirect or consequential damages, lost profits or lost data. Our total liability is limited to what you paid us in the 12 months before the claim.</p>
    <h2>11. Government agencies</h2>
    <p>If a law that applies to your agency doesn’t allow one of these terms, that term applies only as far as the law allows, and the rest still apply.</p>
    <h2>12. Ending the agreement</h2>
    <p>You can end this agreement by cancelling. We can end it with 30 days’ notice, or right away if these terms are seriously broken.</p>
    <h2>13. Changes to these terms</h2>
    <p>If we make an important change, we’ll email account admins at least 30 days before it takes effect. The current terms are always on this page.</p>
    <h2>14. Governing law</h2>
    <p>These terms are governed by Oklahoma law.</p>
    <h2>15. Contact</h2>
    <p>Auctrail LLC (Surtrail)<br>P.O. Box 1111<br>Choctaw, OK 73020<br><a href="mailto:info@surtrail.com">info@surtrail.com</a></p>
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
      <a class="btn btn-ink" href="/how-it-works/">See how Surtrail handles it</a>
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
page("guides/how-to-declare-surplus-property/index.html", "How to Declare Surplus Property: Step-by-Step Guide | Surtrail",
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
page("guides/surplus-resolution-template/index.html", "Sample Surplus Property Resolution (Free Template) | Surtrail",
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
page("guides/oklahoma-surplus-property/index.html", "Oklahoma Surplus Property Rules: Counties, Cities, Schools | Surtrail",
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
      <li><a href="https://extension.okstate.edu/programs/county-government-training-program/purchasing-handbook-for-oklahoma-counties/chapter-three/chapter-three-declaration-of-surplus-form-397a">OSU County Training Program: Form 397A, Declaration of Surplus</a></li>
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
page("guides/index.html", "Surplus Property Guides for Public Agencies | Surtrail",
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
      <div class="card"><h3><a href="/ipad/">Use Surtrail on an iPad</a></h3><p>Get the free iPad app from the App Store, or use Surtrail from the Home Screen on an older iPad or an iPhone.</p></div>
      <div class="card"><h3><a href="/surplus-property-disposal-form/">Free disposal form</a></h3><p>Fill in a surplus property disposal form online, then print it or save it as a PDF for approval.</p></div>
    </div>
  </section>
""")

# ---------- iPad how-to (Dec 20, 2026) ----------
# The App Store app comes first (Jan 2, 2027). The Home Screen steps stay for iPads older than iPadOS 18.6 and for iPhones.
IPAD_STEPS = [
    ("Open Surtrail in Safari", "On the iPad, open <b>app.surtrail.com</b> in Safari and sign in. Then tap the <b>Share</b> button at the top (the square with an arrow)."),
    ("Tap Add to Home Screen", "Scroll the Share menu if you need to, and tap <b>Add to Home Screen</b>."),
    ("Keep Open as Web App on, then tap Add", "Leave the name as Surtrail. On iPadOS 26 and later, make sure <b>Open as Web App</b> is on (it is by default). Tap <b>Add</b>."),
    ("Open Surtrail from its new icon", "Surtrail now has its own icon on the Home Screen. Always open it from there: it runs full screen, like an app."),
    ("Tap Scan", "<b>Scan</b> is in the menu when Surtrail is opened from its icon. Allow the camera the first time, then point it at a Surtrail tag to open the item. After each item, <b>Scan next</b> takes you straight to the next tag."),
]
ipad_steps = "\n".join(
    f'''    <div class="step"><img src="/img/ipad-step-{n}.svg?v={VER}" width="960" height="680" loading="lazy" alt="Simplified drawing of step {n}: {t}">
      <div><p class="mono green">Step {n}</p><h3>{t}</h3><p>{d}</p></div></div>'''
    for n, (t, d) in enumerate(IPAD_STEPS, 1))
IPAD_FAQ = [
    ("What do I need to sign in?", "The same sign-in you use for Surtrail on the web. The app is free to download, and it’s included with every Surtrail account."),
    ("Which iPads can run the app?", f"Any iPad with {IPAD_NEEDS}. To check yours, open Settings, then General, then About."),
    ("Does the app do everything the website does?", "No. The app is for work away from the desk: adding assets, scanning tags, receiving and pickup. Reviews, approval memos and recording a sale are done in Surtrail on a computer."),
    ("Is there an iPhone app?", "No, the app is only for iPad. On an iPhone, <a href=\"#home-screen\">add Surtrail to the Home Screen</a>. The steps are the same."),
    ("I added Surtrail to my Home Screen. Why don’t I see Scan?", "Scan only shows when Surtrail is opened from its Home Screen icon, not in a normal Safari tab. Close Safari and open Surtrail from the icon."),
    ("Which printer makes the tags?", "Tags print on letter-size label sheets from any printer, or on a Brother label printer. See our <a href=\"/hardware/\">recommended hardware</a>."),
]
IPAD_DESC = f"Get the free Surtrail iPad app from the App Store and scan surplus property tags with the camera. Requires {IPAD_NEEDS}. Steps for older iPads and iPhones too."
page("ipad/index.html", "Surtrail iPad App for Surplus Property | Surtrail", IPAD_DESC, "", f"""
  <section class="pagehead">
    <h1>Surtrail is on the App Store.</h1>
    <p class="lede">Take photos, add assets and scan tags where the property is. The iPad app is free to download. Sign in with your Surtrail account.</p>
    {BADGE}
    <p class="needs">Requires {IPAD_NEEDS}.</p>
  </section>

  <section class="wrap">
    <div class="shots2 ipads" style="margin-top:0">
      {ipad("ipad-scan", "Scan the tag", "Point the camera at the tag. If it won’t scan, type the number.", "Surtrail iPad app scanning the QR tag on a truck door")}
      {ipad("ipad-item", "See the asset right away", "Its photos, where it is in the process, and what you can do next.", "Surtrail iPad app showing a pickup truck with its photo, stage and buttons")}
    </div>
    <p class="needs"><a href="/hardware/#ipad-app">See more of the iPad app</a></p>
  </section>

  <section class="wrap" id="home-screen">
    <h2>Older iPad, or an iPhone?</h2>
    <p class="sub" style="margin-bottom:36px">Add Surtrail to the Home Screen instead. It opens full screen like an app, and you can scan tags with the camera.</p>
    <div class="steps">
{ipad_steps}
    </div>
    <p class="note" style="text-align:left">Pictures are simplified drawings. Your screens may look a little different.</p>
  </section>

  <section class="wrap legal">
    <h2>Common questions</h2>
{faq_html(IPAD_FAQ)}
    <p class="tm">The iPad screens show a sample item. Apple, the Apple logo, iPad, iPadOS and iPhone are trademarks of Apple Inc. App Store is a service mark of Apple Inc.</p>
  </section>
{CTA}""", ld=None)

# ---------- 404 ----------
page("404.html", "Page not found | Surtrail", "This page doesn't exist.", "", """
  <section class="pagehead">
    <h1>That page isn’t here.</h1>
    <p class="lede">The Surtrail website was rebuilt and some old pages are gone.</p>
    <div class="row" style="justify-content:flex-start"><a class="btn btn-green" href="/">Go to the home page</a></div>
  </section>
""")

with open(os.path.join(OUT, "favicon.svg"), "w") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#071827"/><path fill="#FFFFFF" d="M25.8 45.5Q22.1 45.5 19.6 44.3Q17 43.1 15 40.9L19.3 36.5Q20.6 38.1 22.3 38.9Q24 39.8 26.1 39.8Q28.2 39.8 29.1 39.2Q29.9 38.5 29.9 37.4Q29.9 36.4 29.3 35.9Q28.7 35.4 27.3 35.2L24.5 34.9Q21.6 34.5 19.7 33.5Q17.7 32.5 16.8 30.9Q15.8 29.2 15.8 26.9Q15.8 23.2 18.5 20.9Q21.2 18.5 25.8 18.5Q28.5 18.5 30.4 19Q32.3 19.5 33.7 20.4Q35.1 21.3 36.3 22.6L32.2 26.8Q30.9 25.6 29.4 24.9Q27.9 24.2 26.2 24.2Q24.4 24.2 23.6 24.8Q22.8 25.4 22.8 26.3Q22.8 27.4 23.4 27.9Q23.9 28.5 25.5 28.7L28.4 29.1Q32.6 29.7 34.7 31.6Q36.9 33.5 36.9 36.9Q36.9 39.3 35.5 41.3Q34.1 43.3 31.7 44.4Q29.2 45.5 25.8 45.5Z"/><path fill="#009A5C" d="M44.7 45.4Q42.5 45.4 41.4 44.3Q40.4 43.2 40.4 41.5V40.5Q40.4 38.8 41.4 37.7Q42.5 36.6 44.7 36.6Q46.9 36.6 47.9 37.7Q49 38.8 49 40.5V41.5Q49 43.2 47.9 44.3Q46.9 45.4 44.7 45.4Z"/></svg>')
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"<url><loc>{u}</loc></url>\n" for u in INDEXED) + "</urlset>\n")
# Google Search Console proves surtrail.com is ours with this file (brianensey@me.com). Keep it.
with open(os.path.join(OUT, "google18e46b25516d1fdb.html"), "w") as f:
    f.write("google-site-verification: google18e46b25516d1fdb.html")
with open(os.path.join(OUT, INDEXNOW_KEY + ".txt"), "w") as f:
    f.write(INDEXNOW_KEY)
print("built:", sorted(os.path.relpath(os.path.join(r, n), OUT) for r, _, fs in os.walk(OUT) for n in fs))
