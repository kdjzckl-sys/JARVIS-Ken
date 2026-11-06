import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { getDb } from "@/lib/db";
import { forbidden, isSameOrigin, json, readJson, unauthorized } from "@/lib/http/guard";
import { PrefsInput, readPrefs, writePrefs } from "@/lib/push/notify";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// The user's notification switches and quiet hours. Their own row only (RLS).

export async function GET(req: NextRequest) {
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  return json({ ok: true, prefs: await readPrefs(await getDb(), session.userId) });
}

export async function PUT(req: NextRequest) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const parsed = PrefsInput.safeParse(await readJson(req));
  if (!parsed.success) {
    return json({ ok: false, code: "bad_request", message: parsed.error.issues[0]?.message ?? "Those settings aren't valid." }, 400);
  }
  const db = await getDb();
  await writePrefs(db, session.userId, parsed.data);
  return json({ ok: true, prefs: await readPrefs(db, session.userId) });
}
