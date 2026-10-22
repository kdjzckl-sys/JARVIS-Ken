import type { Metadata, Viewport } from "next";
import { Atkinson_Hyperlegible, Big_Shoulders_Display } from "next/font/google";
import "./globals.css";

// Self-hosted at build time by next/font: no third-party request at runtime,
// which the CSP (font-src 'self') requires.
const display = Big_Shoulders_Display({ subsets: ["latin"], weight: ["500", "700", "800"], variable: "--font-display" });
const text = Atkinson_Hyperlegible({ subsets: ["latin"], weight: ["400", "700"], variable: "--font-text" });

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
