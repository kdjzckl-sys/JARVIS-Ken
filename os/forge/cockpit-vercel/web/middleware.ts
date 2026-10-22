// Gate 1 of 2 (the other is requireSession() inside every data-loading server
// component and route). Runs on every request except Next's static assets.
//  - Missing/malformed auth env: 503 on EVERY path, login included (fail closed).
//  - No valid session: pages redirect to /login, /api/* get 401. No data path
//    is reachable, including RSC (`RSC: 1`) fetches, which take the same branch.
//  - Every response carries a nonce CSP, frame-ancestors 'none' and noindex.

import { NextResponse, type NextRequest } from "next/server";
import { authEnv } from "./lib/env";
import { SESSION_COOKIE, verifySession } from "./lib/session";

const PUBLIC = new Set([
  "/login",
  "/enroll",
  "/api/auth/options",
  "/api/auth/verify",
  "/api/auth/logout",
  "/api/enroll/options",
  "/api/enroll/verify",
]);

function csp(nonce: string): string {
  const dev = process.env.NODE_ENV === "development";
  return [
    "default-src 'self'",
    `script-src 'self' 'nonce-${nonce}' 'strict-dynamic'${dev ? " 'unsafe-eval'" : ""}`,
    "style-src 'self' 'unsafe-inline'",
    "img-src 'self' data:",
    "font-src 'self'",
    `connect-src 'self'${dev ? " ws:" : ""}`,
    "object-src 'none'",
    "base-uri 'none'",
    "form-action 'none'",
    "frame-ancestors 'none'",
  ].join("; ");
}

function finish(res: NextResponse, policy: string): NextResponse {
  res.headers.set("Content-Security-Policy", policy);
  res.headers.set("X-Robots-Tag", "noindex, nofollow, noarchive");
  res.headers.set("Cache-Control", "no-store");
  return res;
}

export async function middleware(req: NextRequest) {
  const bytes = new Uint8Array(16);
  crypto.getRandomValues(bytes);
  const nonce = btoa(String.fromCharCode(...bytes));
  const policy = csp(nonce);

  // GET and HEAD only, everywhere. There is no write path to reach.
  if (req.method !== "GET" && req.method !== "HEAD") {
    return finish(new NextResponse("Method not allowed", { status: 405, headers: { Allow: "GET, HEAD" } }), policy);
  }

  const env = authEnv();
  if (!env) {
    return finish(new NextResponse("Not configured", { status: 503, headers: { "Content-Type": "text/plain" } }), policy);
  }

  const path = req.nextUrl.pathname;
  const requestHeaders = new Headers(req.headers);
  requestHeaders.set("x-nonce", nonce);
  requestHeaders.set("Content-Security-Policy", policy);

  if (!PUBLIC.has(path)) {
    const ok = await verifySession(env, req.cookies.get(SESSION_COOKIE)?.value);
    if (!ok) {
      if (path.startsWith("/api/")) {
        return finish(NextResponse.json({ error: "unauthorized" }, { status: 401 }), policy);
      }
      const url = req.nextUrl.clone();
      url.pathname = "/login";
      url.search = "";
      return finish(NextResponse.redirect(url, 307), policy);
    }
  }
  return finish(NextResponse.next({ request: { headers: requestHeaders } }), policy);
}

export const config = {
  matcher: ["/((?!_next/static|_next/image|favicon.ico|icon.svg).*)"],
};
