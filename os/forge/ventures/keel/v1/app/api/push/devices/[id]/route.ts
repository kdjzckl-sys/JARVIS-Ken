import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { getDb } from "@/lib/db";
import { forbidden, isSameOrigin, json, unauthorized } from "@/lib/http/guard";
import { removeDevice } from "@/lib/push/devices";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

/**
 * Remove one of the user's push devices: Keel stops pushing to it. Same-origin only, a live session,
 * and the delete runs under RLS with the user named in the WHERE, so another user's id removes nothing
 * and answers exactly like a missing one.
 */
export async function DELETE(req: NextRequest, { params }: { params: Promise<{ id: string }> }) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const { id } = await params;
  const removed = await removeDevice(await getDb(), session.userId, id);
  return removed
    ? json({ ok: true, message: "Removed. Keel no longer pushes to that device." })
    : json({ ok: false, code: "not_found", message: "That device isn't on this account any more." }, 404);
}
