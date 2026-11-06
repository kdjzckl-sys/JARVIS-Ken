import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { FingerprintKeyError, fingerprintKeyFromEnv } from "@/lib/crypto/tokens";
import { getDb } from "@/lib/db";
import { forbidden, isSameOrigin, json, readJson, unauthorized } from "@/lib/http/guard";
import { deleteFact, editFact } from "@/lib/profile/repo";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

/** Replace a fact's text with the user's own words. Per-kind strict schema (lib/profile/repo.ts). */
export async function PATCH(req: NextRequest, { params }: { params: Promise<{ id: string }> }) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const { id } = await params;
  const r = await editFact(await getDb(), session.userId, id, await readJson(req));
  if (r.ok) return json({ ok: true, fact: r.fact });
  return json({ ok: false, code: r.code, message: r.code === "not_found" ? "That fact is gone." : "Check the fields and try again." }, r.code === "not_found" ? 404 : 400);
}

/** Delete a fact. Keel keeps only a hash of its key, so it isn't learned back. */
export async function DELETE(req: NextRequest, { params }: { params: Promise<{ id: string }> }) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const { id } = await params;
  // Key first: with no fingerprint secret nothing is deleted (fails closed, V11-9), and the answer
  // is a 503, not an unhandled 500 (ultron R-2).
  let fpKey: Buffer;
  try {
    fpKey = fingerprintKeyFromEnv(process.env);
  } catch (err) {
    if (err instanceof FingerprintKeyError) {
      return json({ ok: false, code: "not_configured", message: "Keel can't delete facts right now. Try again later." }, 503);
    }
    throw err;
  }
  const gone = await deleteFact(await getDb(), session.userId, id, fpKey);
  return gone ? json({ ok: true }) : json({ ok: false, code: "not_found", message: "That fact is gone." }, 404);
}
