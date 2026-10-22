import type { Metadata, Viewport } from "next";
import { Atkinson_Hyperlegible, Big_Shoulders } from "next/font/google";
import "./globals.css";

// Self-hosted at build time by next/font: no third-party request at runtime,
// which the CSP (font-src 'self') requires.
// next/font has no fallback metrics for Big Shoulders; without this it warns on every build.
const display = Big_Shoulders({ subsets: ["latin"], variable: "--font-display", adjustFontFallback: false });
const text = Atkinson_Hyperlegible({ subsets: ["latin"], weight: ["400", "700"], variable: "--font-text" });

// Every page renders per request: the CSP nonce from middleware.ts only reaches
// Next's inline scripts on a dynamic render (a prerendered /login would be
// blocked by its own CSP), and no response may be served from a shared cache.
export const dynamic = "force-dynamic";

export const metadata: Metadata = {
  title: "Signal",
  robots: { index: false, follow: false, nocache: true },
  referrer: "no-referrer",
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  viewportFit: "cover",
  themeColor: "#131726",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${display.variable} ${text.variable}`}>
      <body className="min-h-dvh">{children}</body>
    </html>
  );
}
