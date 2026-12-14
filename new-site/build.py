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
DEMO = "mailto:info@auctrail.com?subject=Auctrail%20demo"

NAV = [("Product", "/"), ("How it works", "/how-it-works/"), ("Security", "/security/"), ("Contact", "/contact/")]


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
<link rel="stylesheet" href="/site.css">
</head>
<body>
  <header class="top">
    <a class="logo" href="/" aria-label="Auctrail home">auctrail<span>.</span></a>
    <nav class="pills" aria-label="Main">
      {links}
    </nav>
    <a class="btn btn-green btn-pill" href="{DEMO}">Get a demo</a>
  </header>
{body}
  <footer class="foot">
    <a class="logo small" href="/">auctrail<span>.</span></a>
    <nav aria-label="Footer">
      <a href="/">Product</a><a href="/how-it-works/">How it works</a><a href="/security/">Security</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a>
    </nav>
    <span>© 2026 Auctrail LLC</span>
  </footer>
</body>
</html>
"""
    target = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        f.write(html)


CTA = f"""
  <section class="wrap">
    <div class="cta">
      <h2>Ready to retire the surplus spreadsheet?</h2>
      <a class="btn btn-ink" href="{DEMO}">Get a demo</a>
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
      <a class="btn btn-green" href="{DEMO}">Get a demo</a>
      <a class="btn btn-dark" href="/how-it-works/">See how it works</a>
    </div>
  </section>

  <section class="wrap">
    <div class="app">
      <div class="side">
        <span class="on">Home</span><span>Intake</span><span>Approvals</span><span>Assets</span><span>Reports</span>
      </div>
      <div class="main">
        <div class="stats">
          <div><p>Submitted</p><b>12</b></div>
          <div><p>Pending</p><b>10</b></div>
          <div><p>Approved</p><b>10</b></div>
          <div><p>Closed</p><b>1</b></div>
        </div>
        <p class="label">Waiting on approval</p>
        <div class="rowtbl"><span class="mono">26-00033</span><span>2015 Ford Taurus Police Interceptor</span><span class="dim">Police</span></div>
        <div class="rowtbl"><span class="mono">26-00036</span><span>2006 Pierce Dash pumper engine</span><span class="dim">Fire</span></div>
        <div class="rowtbl"><span class="mono">26-00050</span><span>Motorola APX 6000 portable radios</span><span class="dim">Police</span></div>
      </div>
    </div>
    <p class="note">Sample data shown.</p>
  </section>

  <section class="wrap">
    <div class="next">
      <a href="/how-it-works/"><h3>How it works</h3><p>Four stages, your approval rule, and council memos in one click.</p><span class="go">How it works →</span></a>
      <a href="/security/"><h3>Security</h3><p>Department walls, a full audit trail and encrypted nightly backups.</p><span class="go">Security →</span></a>
      <a href="/contact/"><h3>Contact</h3><p>Ask a question or set up a demo for your agency.</p><span class="go">Contact →</span></a>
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
      <div class="card"><h3>Scan the tag, open the record</h3><p>QR asset tags link straight to the item from any phone.</p></div>
      <div class="card"><h3>Alerts that don’t flood</h3><p>Managers hear about new items, staff hear when theirs move. Grouped every few minutes, and anyone can switch them off.</p></div>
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
{CTA}""")

# ---------- Contact ----------
page("contact/index.html", "Contact | Auctrail",
     "Contact Auctrail about a demo, pricing or your agency's surplus process.",
     "Contact", f"""
  <section class="pagehead">
    <h1>Let’s talk about your surplus process.</h1>
    <p class="lede">Ask a question or set up a demo. Please don’t send confidential records by email.</p>
  </section>

  <section class="wrap contact">
    <div class="card"><h3>Demo or questions</h3><p>Email <a href="mailto:info@auctrail.com">info@auctrail.com</a> and say a little about your agency.</p><p><a class="btn btn-green" href="{DEMO}">Get a demo</a></p></div>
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
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#071827"/>'
            '<text x="27" y="47" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-weight="800" font-size="44" fill="#FFFFFF">a</text>'
            '<circle cx="48" cy="44" r="5" fill="#009A5C"/></svg>\n')
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write("User-agent: *\nAllow: /\n")
print("built:", sorted(os.path.relpath(os.path.join(r, n), OUT) for r, _, fs in os.walk(OUT) for n in fs))
