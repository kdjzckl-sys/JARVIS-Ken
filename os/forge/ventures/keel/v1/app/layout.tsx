import type { Metadata, Viewport } from "next";
import type { ReactNode } from "react";
import { InstallPrompt } from "@/components/InstallPrompt";
import { ServiceWorkerRegistrar } from "@/components/ServiceWorker";
import { BRAND, iconUrl } from "@/lib/brand/icons";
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
  themeColor: BRAND.bg,
  colorScheme: "dark",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        {children}
        <InstallPrompt />
        <ServiceWorkerRegistrar />
      </body>
    </html>
  );
}
