import { type NextRequest, NextResponse } from "next/server";
import { setSessionCookie } from "@/lib/auth/request";
import { createSession, ensureFixtureUser } from "@/lib/auth/session";
import { devToolsEnabled } from "@/lib/config";
import { FIXTURE_USER } from "@/lib/connectors/fixture";
import { getDb } from "@/lib/db";
import { forbidden, isSameOrigin, notFound } from "@/lib/http/guard";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// Local testing only: signs in the FICTIONAL fixture user (rae@example.com), who only ever has
// fixture data. 404 unless KEEL_DEV_LOGIN=true, and always 404 on Vercel.
export async function POST(req: NextRequest) {
  if (!devToolsEnabled()) return notFound();
  if (!isSameOrigin(req)) return forbidden();
  const db = await getDb();
  const userId = await ensureFixtureUser(db, FIXTURE_USER);
  const s = await createSession(db, userId, req.headers.get("user-agent"));
  const res = NextResponse.json({ ok: true }, { headers: { "Cache-Control": "no-store" } });
  setSessionCookie(res, s.token, s.expiresAt);
  return res;
}
