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
# Downloads such as the signed W-9 (Brian, Dec 18, 2026). Served from /files/.
shutil.copytree(os.path.join(HERE, "files"), os.path.join(OUT, "files"), dirs_exist_ok=True)
VER = time.strftime("%Y%m%d%H%M", time.gmtime())  # new on every build, so browsers always fetch the latest styles and pictures
DEMO = "https://demo.auctrail.com"
# Where the plan buttons go: the app's sign-up, with the plan picked. It ends in Stripe's card form.
SIGNUP = "https://app.auctrail.com/signup?plan="
# Change to True when v2 and live Stripe payments are on at app.auctrail.com. Until then the buttons can't be used.
SIGNUP_OPEN = False

SITE = "https://auctrail.com"
# IndexNow (Bing, DuckDuckGo's source, Yandex and others): this key only proves we own the site, and it is public by design.
INDEXNOW_KEY = "e510063958366dfb23623a6b170cd362"
# Visit counts come from Cloudflare Web Analytics, turned on for auctrail.com in the Cloudflare dashboard
# (Brian, Dec 18, 2026; replaced Google Analytics after Coalition's privacy scan). It sets no cookies and
# Cloudflare adds its small script itself, so nothing is needed in these pages.
ANALYTICS = ""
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


def page(path, title, desc, active, body):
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
  <div class="devbar" role="status"><b>Under development</b> Auctrail isn’t open for new agencies yet. Features and prices may change before launch.</div>
  <header class="top">
    <a class="logo" href="/" aria-label="Auctrail home">auctrail<span>.</span></a>
    <nav class="pills" id="mainnav" aria-label="Main">
      {links}
    </nav>
    <button class="menu" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mainnav"><span></span><span></span><span></span></button>
  </header>
{body}
  <footer class="foot">
    <a class="logo small" href="/">auctrail<span>.</span></a>
    <nav aria-label="Footer">
      <a href="/">Product</a><a href="/how-it-works/">How it works</a><a href="/security/">Security</a><a href="/hardware/">Hardware</a><a href="/pricing/">Pricing</a><a href="/surplus-property-disposal-form/">Free form</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a>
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
    {shot("dashboard", "The home screen: every item by stage, and what’s waiting on approval. Sample city from the live demo.", "Auctrail home screen with item counts by stage")}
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
    <p class="highlight"><b>Note</b> The iPad and printer are not required. They’re just an option available for use.</p>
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
      <p class="small">Tags in the Brother label size arrive with our launch. Today, tags print on letter-size sheets of 30 labels (Avery 5160 size) from a regular printer.</p>
    </div>
  </section>

  <section class="wrap" id="ipad-app">
    <h2>Auctrail on the iPad</h2>
    <p class="sub">Log an item where it sits, and scan its tag later to pull it back up. These are screens from the iPad app we’re building now. Until it’s ready, Auctrail runs in the iPad’s browser.</p>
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
{CTA}""")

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
    return '<span class="btn btn-off">Opens at launch</span>'


cards = "\n".join(
    f'      <div class="plan{" best" if n == "Team" else ""}"><h3>{n}</h3><p class="price"><b>${pr}</b>/month</p>'
    f'<p class="for">{fo}</p><ul><li>{u}</li><li>{st}</li><li>10 daily backups</li><li>Every feature included</li></ul>{plan_button(n)}</div>'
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
      <ul class="two"><li>Unlimited users</li><li>4 cores</li><li>8 GB RAM</li><li>100 GB MaxIOPS high-performance storage</li><li>1000 Mbps internet and IPv4 included</li><li>Photo storage included</li><li>10 daily backups</li><li>A server just for your agency</li><li>Every feature included</li></ul>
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
    <div class="card" id="po"><h3>Purchase orders and checks</h3><p>Need to pay by purchase order or check? Email <a href="mailto:info@auctrail.com">info@auctrail.com</a> with your agency’s name and the plan you want. We’ll send a quote for your PO, then an invoice you can pay by check or bank transfer.</p><p><a href="/files/Auctrail-LLC-W9.pdf" target="_blank" rel="noopener">Download our W-9 (PDF)</a></p></div>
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
    <p class="lede">Effective December 18, 2026. This policy covers the public Auctrail website.</p>
  </section>

  <section class="wrap legal">
    <h2>Information you provide</h2>
    <p>When you email Auctrail, we receive the information you choose to send, such as your name, organization, email address and message. When you apply for a free year, the form sends us your name, email address, city or business name, and type of organization. When you fill in the surplus property disposal form, it sends us what you enter about yourself and the item, and we keep a copy.</p>
    <h2>How information is used</h2>
    <p>We use it to answer questions, arrange demos, choose organizations for the free year, follow up on forms you send us, understand product interest, and communicate about Auctrail. Please don’t send confidential records or account information by email.</p>
    <h2>Service providers</h2>
    <p>Auctrail uses service providers to host the website, deliver email, keep business records, count website visits and block spam. Our forms use Cloudflare Turnstile to check that they aren’t being filled in by a bot. They process information only as needed to provide those services.</p>
    <h2>Website analytics and cookies</h2>
    <p>We count website visits with Cloudflare Web Analytics, which doesn’t use cookies, doesn’t follow you across other websites and doesn’t collect what you type into our forms. It tells us things like which pages are read and roughly where visits come from. We don’t use advertising trackers or tracking pixels, and this website sets no tracking cookies.</p>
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
    <p class="lede">Effective December 30, 2026.</p>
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
