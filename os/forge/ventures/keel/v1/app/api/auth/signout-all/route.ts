import { type NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { clearSessionCookie, sessionFromRequest } from "@/lib/auth/request";
import { revokeAllSessions } from "@/lib/auth/session";
import { getDb } from "@/lib/db";
import { forbidden, isSameOrigin, json, readJson, unauthorized } from "@/lib/http/guard";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

const Confirm = z.strictObject({ confirm: z.literal("everywhere") });

/**
 * Sign out everywhere (ultron 2026-11-07 P3-2): end every live session of the signed-in user, this one
 * included, then clear this browser's cookie. Same-origin only, a live session, an explicit JSON confirm
 * (a cross-site form can't send one). The user id comes from the session, never from the request, so no
 * request can end another account's sessions. Push subscriptions are left alone: Settings > Devices
 * removes those, and a signed-out device can't re-register one.
 */
export async function POST(req: NextRequest) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  if (!Confirm.safeParse(await readJson(req)).success) {
    return json({ ok: false, code: "bad_request", message: "Confirm signing out everywhere." }, 400);
  }
  const ended = await revokeAllSessions(await getDb(), session.userId);
  const res = NextResponse.json({ ok: true, ended }, { headers: { "Cache-Control": "no-store", "Clear-Site-Data": '"cache"' } });
  clearSessionCookie(res);
  return res;
}
