import type { MetadataRoute } from "next";
import { BRAND, iconUrl } from "@/lib/brand/icons";

// Installable on iPhone/iPad (Safari > Share > Add to Home Screen; Web Push needs iOS 16.4+ and the
// home-screen install), Android and desktop (Chrome / Edge install prompt). Colors and icons from the
// brand kit (brand/BRAND.md sections 6-7): the night page #091d1f is the splash and the theme.
export default function manifest(): MetadataRoute.Manifest {
  return {
    id: "/",
    name: "Keel",
    short_name: "Keel",
    description: "Reads and drafts. Cannot send.",
    start_url: "/",
    scope: "/",
    display: "standalone",
    display_override: ["standalone", "minimal-ui"],
    orientation: "any",
    background_color: BRAND.bg,
    theme_color: BRAND.bg,
    categories: ["productivity", "business"],
    lang: "en",
    dir: "ltr",
    prefer_related_applications: false,
    icons: [
      { src: iconUrl("any-192.png"), sizes: "192x192", type: "image/png", purpose: "any" },
      { src: iconUrl("any-512.png"), sizes: "512x512", type: "image/png", purpose: "any" },
      { src: iconUrl("maskable-192.png"), sizes: "192x192", type: "image/png", purpose: "maskable" },
      { src: iconUrl("maskable-512.png"), sizes: "512x512", type: "image/png", purpose: "maskable" },
      { src: iconUrl("icon.svg"), sizes: "any", type: "image/svg+xml", purpose: "any" },
    ],
    shortcuts: [
      { name: "Queue", url: "/", icons: [{ src: iconUrl("any-192.png"), sizes: "192x192", type: "image/png" }] },
      { name: "Connections", url: "/connections", icons: [{ src: iconUrl("any-192.png"), sizes: "192x192", type: "image/png" }] },
      { name: "Notifications", url: "/settings", icons: [{ src: iconUrl("any-192.png"), sizes: "192x192", type: "image/png" }] },
    ],
  };
}
