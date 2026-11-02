import type { NextRequest } from "next/server";
import { z } from "zod";
import { sessionFromRequest } from "@/lib/auth/request";
import { getDb } from "@/lib/db";
import { forbidden, isSameOrigin, json, readJson, unauthorized } from "@/lib/http/guard";
import { holdDecision, killDecision } from "@/lib/queue/repo";
import { sendDepsFromEnv } from "@/lib/runtime";
import { approveDecision } from "@/lib/send/executor";
import type { DecideResponse } from "@/lib/types";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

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
