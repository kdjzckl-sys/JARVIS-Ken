import { type NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { PassRunningError, deleteEverything } from "@/lib/account/delete";
import { clearSessionCookie, sessionFromRequest } from "@/lib/auth/request";
import { getDb } from "@/lib/db";
import { forbidden, isSameOrigin, json, readJson, unauthorized } from "@/lib/http/guard";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

const Confirm = z.strictObject({ confirm: z.literal("delete everything") });

/**
 * Delete everything: revoke the Google grant, wipe the user's data under RLS, end every session
 * (lib/account/delete.ts). The typed confirm is the user's, not a click-through.
 */
export async function POST(req: NextRequest) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  if (!Confirm.safeParse(await readJson(req)).success) {
    return json({ ok: false, code: "bad_request", message: 'Type "delete everything" to confirm.' }, 400);
  }
  let r: Awaited<ReturnType<typeof deleteEverything>>;
  try {
    r = await deleteEverything(await getDb(), session.userId, { env: process.env, fetch });
  } catch (err) {
    // A pass holds the user's run slot (V11-4): nothing was revoked or wiped. The session stays.
    if (err instanceof PassRunningError) return json({ ok: false, code: "busy", message: err.message }, 409);
    throw err;
  }
  const res = NextResponse.json(
    { ok: true, revoked: r.revoked },
    { headers: { "Cache-Control": "no-store", "Clear-Site-Data": '"cache", "storage"' } },
  );
  clearSessionCookie(res);
  return res;
}
