import { NextResponse } from "next/server";
import { recordDecision, type DecisionInput } from "@/lib/network";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

interface DecisionBody {
  slug?: string;
  draftIndex?: number;
  decision?: DecisionInput;
  note?: string;
}

/**
 * Record Kenneth's Yes / No / Hold on one parsed draft.
 *
 * The ONLY write path on this surface. It touches exactly two files —
 * `decisions.json` (rewritten atomically) and `draft-queue.jsonl` (appended, on
 * `yes` only). It never writes `contacts/*.md` or `alumni/*.md`: those are
 * agent-owned and a write there would collide with a daily extro/pirate pass.
 *
 * Note what this body CANNOT carry: message text. The queued draft body and
 * subject are read from the markdown server-side (see recordDecision), because
 * the queue feeds a flow that drafts into Kenneth's Gmail — a client-supplied
 * body would turn this route into an injection path into his outbound mail.
 *
 * A `yes` QUEUES A DRAFT. Nothing on this surface sends anything, ever, and
 * LinkedIn is never automated.
 */
export async function POST(req: Request) {
  // CSRF: mutates decisions.json + appends to the outbound draft queue.
  // [Ultron audit] Guard first, before any parsing.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let body: DecisionBody;
  try {
    body = (await req.json()) as DecisionBody;
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON body" }, { status: 400 });
  }

  const result = await recordDecision(
    String(body.slug ?? ""),
    Number(body.draftIndex ?? -1),
    (body.decision ?? null) as DecisionInput,
    String(body.note ?? ""),
  );

  if (!result.ok) {
    return NextResponse.json({ ok: false, error: result.error }, { status: result.status });
  }
  return NextResponse.json({ ok: true, queued: result.queued, snapshot: result.snapshot });
}
