import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";
import SiteFooter from "./site-footer";
import SiteHeader from "./site-header";

export const metadata: Metadata = {
  title: { absolute: "Surplus Property Tracking for Public Agencies | Auctrail" },
  description: "Auctrail tracks surplus property from intake through council approval to its final disposition, with a permanent record of every step.",
  alternates: { canonical: "/" },
  openGraph: { url: "/", title: "Surplus Property Tracking for Public Agencies | Auctrail", images: [{ url: "/auctrail-logo-mark.png", width: 512, height: 512, alt: "Auctrail" }] },
};

const structuredData = [
  {
    "@context": "https://schema.org",
    "@type": "Organization",
    name: "Auctrail",
    url: "https://www.auctrail.com/",
    logo: "https://www.auctrail.com/auctrail-logo-mark.png",
    description: "Surplus property tracking software for public agencies.",
    contactPoint: {
      "@type": "ContactPoint",
      contactType: "product information",
      email: "info@auctrail.com",
      url: "https://www.auctrail.com/contact/",
    },
  },
  {
    "@context": "https://schema.org",
    "@type": "WebSite",
    name: "Auctrail",
    url: "https://www.auctrail.com/",
  },
];

const stages = [
  ["01", "Submitted", "Staff log the item with photos, condition, location and why it’s surplus. It gets a permanent ticket number."],
  ["02", "Pending", "A manager adds it to an approval memo and sends it to council."],
  ["03", "Approved", "Council says yes, and the memo stays attached to the item."],
  ["04", "Closed", "The item is gone, and the record shows exactly how it left."],
];

export default function HomePage() {
  return (
    <main className="new-site editorial-site">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(structuredData) }} />
      <div className="dark-stage">
        <SiteHeader />
        <section className="editorial-hero">
          <div className="site-shell hero-editorial-grid">
            <div className="hero-index" aria-hidden="true">01</div>
            <div className="hero-editorial-copy">
              <p className="signal"><span /> Surplus property tracking for public agencies</p>
              <h1>Surplus moves.<br /><em>Your records follow.</em></h1>
              <p className="hero-lede">Auctrail keeps surplus property, approval memos, and every next step—from first intake to final sign-off—on one clear, accountable trail.</p>
              <div className="button-row">
                <Link className="site-button" href="/contact">Contact Auctrail</Link>
                <Link className="dark-text-link" href="/contact">Ask a product question <span aria-hidden="true">↗</span></Link>
              </div>
            </div>
            <div className="hero-product">
              <div className="product-stamp">Live product view</div>
              <div className="raw-screen">
                <Image src="/product-screenshots/dashboard.webp" alt="Auctrail surplus property dashboard" width={700} height={438} priority />
              </div>
            </div>
          </div>
          <div className="site-shell build-line"><span>Currently in active development</span><span>Web + iPad</span><span>Hosted and supported</span></div>
        </section>
      </div>

      <section className="manifesto">
        <div className="site-shell manifesto-grid">
          <p className="vertical-label">THE PROBLEM</p>
          <div>
            <h2>Property should not disappear into spreadsheets, inboxes, and shared drives.</h2>
            <p>Auctrail replaces disconnected surplus-property spreadsheets, inboxes, and shared drives with a common record, a visible next step, and a disposition history that stays intact.</p>
          </div>
        </div>
      </section>

      <section className="trail-section">
        <div className="site-shell trail-grid" id="auction-workflow">
          <div className="trail-intro">
            <p className="signal green-signal"><span /> The Auctrail workflow</p>
            <h2>One trail.<br />Four clear stages.</h2>
            <p>Every item carries the same ticket number from the day it’s logged to the day it leaves.</p>
          </div>
          <div className="stage-list">
            {stages.map(([number, title, copy]) => (
              <article key={number}>
                <span>{number}</span><h3>{title}</h3><p>{copy}</p>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="product-band web-band">
        <div className="site-shell band-grid">
          <div className="band-copy">
            <p className="band-number">02 / WEB</p>
            <h2>See the work.<br />Move the work.</h2>
            <p>Items, photos, documents, approval memos, reports, and completed history stay connected for the whole team.</p>
            <ul><li>Each department sees its own items</li><li>Council-ready approval memos</li><li>Reports, QR tags, and Excel import</li></ul>
          </div>
          <div className="offset-screen"><Image src="/product-screenshots/cases.png" alt="Auctrail surplus property records" width={560} height={350} /></div>
        </div>
      </section>

      <section className="product-band ipad-band">
        <div className="site-shell band-grid ipad-grid">
          <div className="ipad-device"><div className="ipad-camera" /><Image src="/screenshots/iPad/dashboard.webp" alt="Auctrail iPad dashboard" width={1536} height={1152} /></div>
          <div className="band-copy">
            <p className="band-number">03 / IPAD</p>
            <h2>Take the trail into the field.</h2>
            <p>A wide, touch-friendly workspace brings items and actions to the property—not the other way around.</p>

          </div>
        </div>
      </section>

      <section className="who-section">
        <div className="site-shell who-grid">
          <p className="vertical-label">BUILT FOR</p>
          <div className="who-list"><span>Cities</span><span>Counties</span><span>School districts</span><span>Public institutions</span></div>
          <p>For agencies responsible for turning no-longer-needed property into a documented, approved outcome.</p>
        </div>
      </section>

      <section className="editorial-cta">
        <div className="site-shell editorial-cta-grid">
          <span className="cta-mark" aria-hidden="true">A</span>
          <div><p className="signal green-signal"><span /> Take the next step</p><h2>See where Auctrail could take your process.</h2></div>
          <div className="cta-actions"><Link className="site-button" href="/contact">Contact Auctrail</Link></div>
        </div>
      </section>

      <SiteFooter />
    </main>
  );
}
