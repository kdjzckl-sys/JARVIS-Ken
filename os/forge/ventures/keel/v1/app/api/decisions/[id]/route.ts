import type { NextRequest } from "next/server";
import { z } from "zod";
import { sessionFromRequest } from "@/lib/auth/request";
import { getDb } from "@/lib/db";
import { forbidden, isSameOrigin, json, readJson, unauthorized } from "@/lib/http/guard";
import { MAX_BODY_EDIT, editDraftBody } from "@/lib/queue/repo";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

const EditInput = z.strictObject({
  body: z.string().min(1).max(MAX_BODY_EDIT),
  draftVersion: z.number().int().positive(),
});

/** Edit the draft body. Recipients and subject are fixed by Keel in phase 1. */
export async function PATCH(req: NextRequest, { params }: { params: Promise<{ id: string }> }) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const parsed = EditInput.safeParse(await readJson(req));
  if (!parsed.success) return json({ ok: false, code: "bad_request", message: "Send { body, draftVersion }." }, 400);
  const { id } = await params;
  const r = await editDraftBody(await getDb(), session.userId, id, parsed.data.draftVersion, parsed.data.body);
  return r.ok ? json({ ok: true, status: r.status, draftVersion: r.draftVersion }) : json({ ...r }, 409);
}
