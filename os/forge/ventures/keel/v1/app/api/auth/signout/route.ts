import { type NextRequest, NextResponse } from "next/server";
import { clearSessionCookie, sessionFromRequest } from "@/lib/auth/request";
import { revokeSession } from "@/lib/auth/session";
import { getDb } from "@/lib/db";
import { forbidden, isSameOrigin } from "@/lib/http/guard";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function POST(req: NextRequest) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (session) await revokeSession(await getDb(), session.sessionId);
  const res = NextResponse.json({ ok: true }, { headers: { "Cache-Control": "no-store", "Clear-Site-Data": '"cache"' } });
  clearSessionCookie(res);
  return res;
}
