#!/usr/bin/env python3
"""Builds the static auctrail.com pages from one shared header and footer (Dec 13, 2026)."""
import os
import shutil
import sys

# Usage: python3 build.py <output folder>   (site.css sits next to this script)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out"))
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "site.css"), os.path.join(OUT, "site.css"))
VER = "20261215a"  # change when site.css changes so browsers fetch the new one
DEMO = "https://demo.auctrail.com"

NAV = [("Product", "/"), ("How it works", "/how-it-works/"), ("Security", "/security/"), ("Hardware", "/hardware/"), ("Pricing", "/pricing/"), ("Contact", "/contact/")]


def page(path, title, desc, active, body):
    on = ' class="on" aria-current="page"'
    links = "\n      ".join(
        '<a' + (on if label == active else '') + ' href="' + href + '">' + label + '</a>' for label, href in NAV
    )
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#071827">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/site.css?v={VER}">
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
      <a href="/">Product</a><a href="/how-it-works/">How it works</a><a href="/security/">Security</a><a href="/hardware/">Hardware</a><a href="/pricing/">Pricing</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a>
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

# ---------- Product (home) ----------
page("index.html", "Auctrail | Surplus property tracking for public agencies",
     "One place for public agencies to log, approve and close out surplus property, with council-ready approval memos and a permanent record of every step.",
     "Product", f"""
  <section class="hero">
    <p class="chip mono">Ticket 26-00062 · Submitted → Approved</p>
    <h1>Surplus property, from first photo to final sign-off.</h1>
    <p class="lede">One place for your agency to log, approve and close out everything it no longer needs. Council-ready memos included.</p>
    <div class="row">
      <a class="btn btn-green" href="{DEMO}" target="_blank" rel="noopener">Try the demo</a>
      <a class="btn btn-dark" href="/how-it-works/">See how it works</a>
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
    <div class="next">
      <a href="/how-it-works/"><h3>How it works</h3><p>Four stages, your approval rule, and council memos in one click.</p><span class="go">How it works →</span></a>
      <a href="/security/"><h3>Security</h3><p>Department walls, a full audit trail and encrypted nightly backups.</p><span class="go">Security →</span></a>
      <a href="/contact/"><h3>Contact</h3><p>Ask a question about Auctrail for your agency.</p><span class="go">Contact →</span></a>
    </div>
  </section>
{CTA}""")

# ---------- How it works ----------
page("how-it-works/index.html", "How it works | Auctrail",
     "Submitted, Pending, Approved, Closed: how Auctrail moves surplus property through council approval.",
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
        <li><b>Approved</b> Council says yes, and the memo stays attached to the item.</li>
        <li><b>Closed</b> It’s gone, and the record shows exactly how it left.</li>
      </ol>
    </div>
    <div class="cards">
      <div class="card"><h3>Memo in one click</h3><p>Print it, save a PDF, email it, or sign it digitally.</p></div>
      <div class="card"><h3>One sign-off approves the batch</h3><p>A signed memo approves every item on it and tells the right people.</p></div>
      <div class="card"><h3>Scan the tag, open the record</h3><p>QR asset tags link straight to the item on an iPad or iPhone. See our <a href="/hardware/">recommended hardware</a>.</p></div>
      <div class="card"><h3>Alerts that don’t flood</h3><p>Managers hear about new items, staff hear when theirs move. Grouped every few minutes, and anyone can switch them off.</p></div>
    </div>
  </section>

  <section class="wrap">
    <div class="shots2">
      {shot("intake", "Log an item in a minute: photos, condition, location and why it’s surplus.", "Auctrail new item form")}
      {shot("dispositions", "Close it out: how each item left, who got it and what it brought in.", "Auctrail dispositions page")}
    </div>
  </section>
{CTA}""")

# ---------- Security ----------
page("security/index.html", "Security | Auctrail",
     "How Auctrail keeps surplus property records separate, traceable and backed up.",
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
IPAD_ART = """<svg class="hw-art" viewBox="0 0 320 200" role="img" aria-label="Drawing of an iPad scanning an asset tag">
  <rect x="92" y="10" width="136" height="180" rx="14" fill="#10273A" stroke="#2F5878" stroke-width="2"/>
  <rect x="102" y="22" width="116" height="156" rx="5" fill="#071827"/>
  <path d="M122 62v-12h12M198 62v-12h-12M122 114v12h12M198 114v12h-12" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="134" y="62" width="52" height="52" rx="3" fill="#FFFFFF"/>
  <path fill="#071827" d="M139 67h15v15h-15zM166 67h15v15h-15zM139 94h15v15h-15zM160 88h6v6h-6zM170 92h11v5h-11zM164 101h6v8h-6zM175 103h6v6h-6zM158 70h4v8h-4z"/>
  <path fill="#FFFFFF" d="M143 71h7v7h-7zM170 71h7v7h-7zM143 98h7v7h-7z"/>
  <rect x="118" y="140" width="84" height="22" rx="6" fill="#009A5C"/>
  <path d="M130 151h60" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
</svg>"""
PRINTER_ART = """<svg class="hw-art" viewBox="0 0 320 200" role="img" aria-label="Drawing of a label printer printing an asset tag">
  <rect x="86" y="30" width="148" height="104" rx="16" fill="#10273A" stroke="#2F5878" stroke-width="2"/>
  <rect x="104" y="48" width="60" height="26" rx="4" fill="#071827" stroke="#2F5878"/>
  <path d="M112 61h34" stroke="#7FE0B5" stroke-width="3" stroke-linecap="round"/>
  <circle cx="190" cy="61" r="6" fill="#009A5C"/><circle cx="212" cy="61" r="6" fill="#2F5878"/>
  <rect x="100" y="112" width="120" height="8" rx="4" fill="#071827"/>
  <rect x="108" y="116" width="104" height="62" rx="3" fill="#FFFFFF"/>
  <path fill="#071827" d="M116 126h13v13h-13zM138 126h13v13h-13zM116 148h13v13h-13zM134 144h6v6h-6zM143 148h8v5h-8zM137 155h6v6h-6z"/>
  <path fill="#FFFFFF" d="M120 130h5v5h-5zM142 130h5v5h-5zM120 152h5v5h-5z"/>
  <path d="M162 131h40M162 143h30M162 155h36" stroke="#071827" stroke-width="4" stroke-linecap="round"/>
</svg>"""
page("hardware/index.html", "Recommended hardware | Auctrail",
     "The hardware we recommend for Auctrail: an Apple iPad and a Brother QL-820NWBc label printer, and why there is no Android version.",
     "Hardware", f"""
  <section class="pagehead">
    <h1>Two pieces of hardware. That’s the whole list.</h1>
    <p class="lede">An iPad to log and scan items, and a Brother label printer for the tags. Office work runs in the web browser on the computers you already have.</p>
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
        <li>Thermal labels can fade in sun and heat. For outdoor items, put the tag somewhere shaded, like inside the cab.</li>
      </ul>
      <p class="small">Tags in the Brother label size arrive with our launch. Today, tags print on letter-size sheets of 30 labels (Avery 5160 size) from a regular printer.</p>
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
    <p class="tm">Apple, iPad, iPhone, Mac and AirPrint are trademarks of Apple Inc. Brother is a trademark of Brother Industries, Ltd. Android is a trademark of Google LLC. Windows is a trademark of Microsoft. Auctrail isn’t affiliated with or endorsed by these companies.</p>
  </section>
{CTA}""")

# ---------- Pricing ----------
PLANS = [
    ("Starter", "19", "1 user", "5 GB photo storage", "A one-person surplus office."),
    ("Basic", "39", "2 users", "10 GB photo storage", "A small office with a backup."),
    ("Team", "79", "3 users", "25 GB photo storage", "Several people logging items."),
    ("Department", "149", "10 users", "50 GB photo storage", "Larger agencies. Add users at $5 a month each."),
]
cards = "\n".join(
    f'      <div class="plan{" best" if n == "Team" else ""}"><h3>{n}</h3><p class="price"><b>${pr}</b>/month</p>'
    f'<p class="for">{fo}</p><ul><li>{u}</li><li>{st}</li><li>Every feature included</li></ul></div>'
    for n, pr, u, st, fo in PLANS
)
page("pricing/index.html", "Pricing | Auctrail",
     "Auctrail plans for public agencies: Starter $19, Basic $39, Team $79 and Department $149 a month. Every plan includes every feature.",
     "Pricing", f"""
  <section class="pagehead">
    <h1>Simple monthly pricing. Every feature on every plan.</h1>
    <p class="lede">Plans differ only in how many people sign in and how much photo storage you get. Billed monthly, cancel anytime.</p>
  </section>

  <section class="wrap plans">
{cards}
  </section>

  <section class="wrap split">
    <div>
      <h2>Add-ons</h2>
      <p class="sub">Grow without changing plans.</p>
    </div>
    <div class="cards">
      <div class="card"><h3>25 GB storage pack · $5/month</h3><p>More room for photos, on any plan. Add as many as you need.</p></div>
      <div class="card"><h3>Extra user · $5/month</h3><p>On the Department plan, beyond its 10 users.</p></div>
      <div class="card"><h3>Your own server</h3><p>Need Auctrail on a dedicated server? <a href="/contact/">Contact us</a> for a quote.</p></div>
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

# ---------- Contact ----------
page("contact/index.html", "Contact | Auctrail",
     "Contact Auctrail about a demo, pricing or your agency's surplus process.",
     "Contact", f"""
  <section class="pagehead">
    <h1>Let’s talk about your surplus process.</h1>
    <p class="lede">Ask a question about Auctrail for your agency. Please don’t send confidential records by email.</p>
  </section>

  <section class="wrap contact">
    <div class="card"><h3>Questions</h3><p>Email <a href="mailto:info@auctrail.com">info@auctrail.com</a> and say a little about your agency.</p><p>Or look around first: the <a href="{DEMO}" target="_blank" rel="noopener">live demo</a> opens with a sample city already filled in.</p><p><a class="btn btn-green" href="{DEMO}" target="_blank" rel="noopener">Try the demo</a></p></div>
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
    <p class="lede">Effective December 13, 2026. This policy covers the public Auctrail website.</p>
  </section>

  <section class="wrap legal">
    <h2>Information you provide</h2>
    <p>When you email Auctrail, we receive the information you choose to send, such as your name, organization, email address and message.</p>
    <h2>How information is used</h2>
    <p>We use it to answer questions, arrange demos, understand product interest, and communicate about Auctrail. Please don’t send confidential records or account information by email.</p>
    <h2>Service providers</h2>
    <p>Auctrail uses service providers to host the website, deliver email and keep business records. They process information only as needed to provide those services.</p>
    <h2>Website analytics and cookies</h2>
    <p>This website does not use analytics or advertising trackers and does not set cookies.</p>
    <h2>Sharing and retention</h2>
    <p>We do not sell personal information. Information may be kept as long as reasonably needed to respond to a request, maintain business records, meet legal obligations, or protect the service.</p>
    <h2>Your choices</h2>
    <p>You can ask a privacy question or ask us to correct or delete information you sent by emailing <a href="mailto:info@auctrail.com">info@auctrail.com</a>.</p>
    <h2>Policy updates</h2>
    <p>If this policy changes, the updated version and effective date will be published on this page.</p>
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
    f.write("User-agent: *\nAllow: /\n")
print("built:", sorted(os.path.relpath(os.path.join(r, n), OUT) for r, _, fs in os.walk(OUT) for n in fs))
