import { type NextRequest, NextResponse } from "next/server";
import { OAUTH_COOKIE, completeCallback } from "@/lib/auth/google";
import { setSessionCookie } from "@/lib/auth/request";
import { googleOAuthEnabled } from "@/lib/config";
import { getDb } from "@/lib/db";
import { notFound } from "@/lib/http/guard";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET(req: NextRequest) {
  if (!googleOAuthEnabled()) return notFound();
  const sp = req.nextUrl.searchParams;
  const result = await completeCallback(
    { db: await getDb(), env: process.env, fetch, userAgent: req.headers.get("user-agent") },
    { code: sp.get("code"), state: sp.get("state"), error: sp.get("error") },
    req.cookies.get(OAUTH_COOKIE)?.value,
  );
  // Redirect to the configured origin, never to one derived from the Host header.
  const base = process.env.KEEL_APP_URL as string;
  const res = NextResponse.redirect(new URL(result.ok ? "/" : `/?signin=${result.code}`, base), 303);
  res.headers.set("Cache-Control", "no-store");
  res.cookies.set({ name: OAUTH_COOKIE, value: "", path: "/api/auth/google", maxAge: 0 });
  if (result.ok) setSessionCookie(res, result.sessionToken, result.expiresAt);
  return res;
}
