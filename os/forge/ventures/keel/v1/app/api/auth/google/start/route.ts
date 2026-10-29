import { NextResponse } from "next/server";
import { OAUTH_COOKIE, buildAuthStart } from "@/lib/auth/google";
import { googleOAuthEnabled } from "@/lib/config";
import { notFound } from "@/lib/http/guard";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET() {
  if (!googleOAuthEnabled()) return notFound();
  const { url, cookie } = buildAuthStart(process.env);
  const res = NextResponse.redirect(url, 302);
  res.headers.set("Cache-Control", "no-store");
  res.cookies.set({
    name: OAUTH_COOKIE,
    value: cookie,
    httpOnly: true,
    secure: process.env.NODE_ENV === "production",
    sameSite: "lax",
    path: "/api/auth/google",
    maxAge: 600,
  });
  return res;
}
