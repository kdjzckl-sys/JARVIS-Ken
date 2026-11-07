import type { Metadata, Viewport } from "next";
import type { ReactNode } from "react";
import { InstallPrompt } from "@/components/InstallPrompt";
import { PhoneShell } from "@/components/PhoneShell";
import { ServiceWorkerRegistrar } from "@/components/ServiceWorker";
import { BRAND, iconUrl } from "@/lib/brand/icons";
// Brand tokens first (a byte copy of brand/tokens.css, pinned by tests/brand-ui.test.ts), then the app sheet.
import "./brand-tokens.css";
import "./globals.css";

export const metadata: Metadata = {
  title: "Keel",
  description: "Reads and drafts. Cannot send.",
  applicationName: "Keel",
  robots: { index: false, follow: false },
  // iOS: home-screen launches open standalone (no Safari chrome), the status bar draws over the
  // page (viewport-fit=cover below, insets handled in globals.css), and the icon is titled Keel.
  appleWebApp: { capable: true, title: "Keel", statusBarStyle: "black-translucent" },
  formatDetection: { telephone: false, email: false, address: false },
  icons: {
    icon: [
      { url: iconUrl("favicon-16.png"), sizes: "16x16", type: "image/png" },
      { url: iconUrl("favicon-32.png"), sizes: "32x32", type: "image/png" },
      { url: iconUrl("icon.svg"), type: "image/svg+xml" },
    ],
    apple: [{ url: iconUrl("apple-180.png"), sizes: "180x180", type: "image/png" }],
  },
  // Next 15 emits mobile-web-app-capable for appleWebApp.capable; iOS before 17 reads only the
  // apple- prefixed name, so it is set explicitly too.
  other: { "apple-mobile-web-app-capable": "yes" },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  viewportFit: "cover",
  // The night page in both themes: the browser chrome and the installed app's status band keep the
  // waterline's color (BRAND.md section 6); the page itself follows the system below it.
  themeColor: BRAND.bg,
  colorScheme: "light dark",
  // Android Chrome: the keyboard resizes the layout viewport, so the sticky action bar rides above
  // it with no script. iOS ignores this; components/PhoneShell.tsx measures the visual viewport there.
  interactiveWidget: "resizes-content",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className="statusbar-scrim" aria-hidden="true" />
        {children}
        <InstallPrompt />
        <ServiceWorkerRegistrar />
        <PhoneShell />
      </body>
    </html>
  );
}
