import type { NextRequest } from "next/server";
import { z } from "zod";
import { sessionFromRequest } from "@/lib/auth/request";
import { getDb } from "@/lib/db";
import { forbidden, isSameOrigin, json, readJson, unauthorized } from "@/lib/http/guard";
import { holdDecision, killDecision } from "@/lib/queue/repo";
import { alreadyDecidedMessage } from "@/lib/copy";
import { decidedStatus } from "@/lib/queue/sync";
import { sendDepsFromEnv } from "@/lib/runtime";
import { approveDecision } from "@/lib/send/executor";
import type { DecideResponse } from "@/lib/types";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

/**
 * Two devices (or two windows) on one account can tap at once. The loser gets the result that already
 * exists, as a 409 with code already_decided and no hand-off links, so it never opens Gmail a second
 * time. Only after the real write was refused, so this never decides anything itself.
 */
async function alreadyDecided(userId: string, id: string, now: Date): Promise<DecideResponse | null> {
  const status = await decidedStatus(await getDb(), userId, id, now);
  return status ? { ok: false, status, code: "already_decided", message: alreadyDecidedMessage(status), handoff: null } : null;
}

const DecideInput = z.strictObject({
  action: z.enum(["approve", "hold", "kill"]),
  draftVersion: z.number().int().positive(),
});

export async function POST(req: NextRequest, { params }: { params: Promise<{ id: string }> }) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const parsed = DecideInput.safeParse(await readJson(req));
  if (!parsed.success) return json({ ok: false, status: null, code: "bad_request", message: "Send { action, draftVersion }." }, 400);
  const { id } = await params;
  const now = new Date();

  if (parsed.data.action === "approve") {
    // The only route that can reach the executor, and only through approveDecision(). A decision
    // from the user's own Gmail or Calendar never does: it comes back as hand-off links that the
    // console opens, and the user sends from Gmail.
    const r = await approveDecision(await sendDepsFromEnv(), session, id, parsed.data.draftVersion);
    // Only a refusal for "not open any more" can be a lost race; send_disabled leaves the decision
    // blocked by this very request and must keep its own answer.
    if (!r.ok && (r.code === "decision_invalid" || r.code === "approval_invalid")) {
      const settled = await alreadyDecided(session.userId, id, now);
      if (settled) return json(settled, 409);
    }
    const body: DecideResponse = {
      ok: r.ok,
      status: r.status,
      code: r.ok ? null : r.code,
      message: r.message,
      handoff: r.ok && r.status === "handed_off" ? r.handoff : null,
    };
    return json(body, r.ok || r.code === "send_disabled" ? 200 : 409);
  }

  const db = await getDb();
  const r = parsed.data.action === "hold" ? await holdDecision(db, session.userId, id, now) : await killDecision(db, session.userId, id, now);
  if (!r.ok && r.code === "decision_invalid") {
    const settled = await alreadyDecided(session.userId, id, now);
    if (settled) return json(settled, 409);
  }
  const body: DecideResponse = r.ok
    ? {
        ok: true,
        status: r.status,
        code: null,
        message: r.status === "held" ? "Held. Nothing sent." : "Killed. Nothing sent.",
      }
    : { ok: false, status: null, code: r.code, message: r.message };
  return json(body, r.ok ? 200 : 409);
}
