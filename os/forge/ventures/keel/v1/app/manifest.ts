import type { MetadataRoute } from "next";

// Installable on iPhone/iPad (Safari, Add to Home Screen; Web Push needs iOS 16.4+ and the
// home-screen install), Android and desktop (Chrome / Edge install prompt).
export default function manifest(): MetadataRoute.Manifest {
  return {
    id: "/",
    name: "Keel",
    short_name: "Keel",
    description: "Decisions drafted while you were away. Approve, hold or kill each one. Nothing goes out until you approve it.",
    start_url: "/",
    scope: "/",
    display: "standalone",
    orientation: "any",
    background_color: "#0F1F22",
    theme_color: "#0F1F22",
    categories: ["productivity", "business"],
    icons: [
      { src: "/icons/icon-192.png", sizes: "192x192", type: "image/png", purpose: "any" },
      { src: "/icons/icon-512.png", sizes: "512x512", type: "image/png", purpose: "any" },
      { src: "/icons/icon-maskable-512.png", sizes: "512x512", type: "image/png", purpose: "maskable" },
      { src: "/icons/icon.svg", sizes: "any", type: "image/svg+xml", purpose: "any" },
    ],
  };
}
