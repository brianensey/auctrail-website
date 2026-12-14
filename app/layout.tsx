import type { Metadata } from "next";
import "./globals.css";
import "./site.css";

const siteUrl = "https://www.auctrail.com";

// Google Analytics removed Dec 13, 2026 (kept off, as on the holding page).

export const metadata: Metadata = {
  metadataBase: new URL(siteUrl),
  title: {
    default: "Surplus Property Tracking for Public Agencies | Auctrail",
    template: "%s | Auctrail",
  },
  description:
    "Auctrail tracks surplus property from intake through council approval to its final disposition, with a permanent record of every step.",
  applicationName: "Auctrail",
  alternates: { canonical: "/" },
  robots: { index: true, follow: true },
  icons: {
    icon: [{ url: "/auctrail-logo-mark.png", type: "image/png", sizes: "512x512" }],
    apple: [{ url: "/auctrail-logo-mark.png", type: "image/png", sizes: "512x512" }],
  },
  openGraph: {
    title: "Surplus Property Tracking for Public Agencies | Auctrail",
    description:
      "One clear, accountable trail for surplus property: submitted, pending, approved and closed.",
    url: siteUrl,
    siteName: "Auctrail",
    locale: "en_US",
    type: "website",
    images: [{ url: "/auctrail-logo-mark.png", width: 512, height: 512, alt: "Auctrail" }],
  },
  twitter: {
    card: "summary",
    title: "Surplus Property Tracking for Public Agencies | Auctrail",
    description: "One clear, accountable trail for surplus property, from intake to final disposition.",
    images: ["/auctrail-logo-mark.png"],
  },
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
