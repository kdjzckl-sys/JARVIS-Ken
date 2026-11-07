import type { NextConfig } from "next";
import path from "node:path";

// Static security headers. The CSP carries a per-request nonce, so it is set in
// middleware.ts, not here.
const securityHeaders = [
  { key: "Referrer-Policy", value: "no-referrer" },
  { key: "X-Content-Type-Options", value: "nosniff" },
  { key: "X-Frame-Options", value: "DENY" },
  { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains" },
  { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=(), payment=(), usb=()" },
  { key: "X-Robots-Tag", value: "noindex, nofollow, noarchive" },
];

const config: NextConfig = {
  poweredByHeader: false,
  reactStrictMode: true,
  // This app sits inside a larger repo; trace files from here, not the repo root.
  outputFileTracingRoot: path.join(__dirname),
  // PGlite ships a WASM Postgres; bundling it breaks its asset loading.
  serverExternalPackages: ["@electric-sql/pglite"],
  eslint: { ignoreDuringBuilds: true },
  // No next/image in this app. Turning the optimizer off removes the /_next/image endpoint, so the
  // optional sharp/libvips dependency is never reachable at runtime.
  images: { unoptimized: true },
  experimental: {
    // The one stylesheet (~47 KB raw) goes into the page's <head> instead of a separate request. On a
    // phone on slow 4G that request was a full round trip in front of the first paint, which the async
    // framework scripts then raced (measured 2026-11-07, 4x CPU + 562 ms RTT: FCP 2.4-3.2 s with the
    // HTML in at 0.94 s). The CSP already allows inline styles (style-src 'unsafe-inline').
    inlineCss: true,
  },
  async headers() {
    return [
      { source: "/:path*", headers: securityHeaders },
      {
        // The service worker must never be served stale, or a fix can't reach devices.
        source: "/sw.js",
        headers: [
          { key: "Cache-Control", value: "no-cache, no-store, must-revalidate" },
          { key: "Content-Type", value: "application/javascript; charset=utf-8" },
          { key: "Content-Security-Policy", value: "default-src 'self'; script-src 'self'" },
        ],
      },
    ];
  },
};

export default config;
