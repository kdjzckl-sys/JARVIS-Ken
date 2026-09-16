/**
 * POST /api/dial/disposition — record one completed call.
 *
 * STATE-CHANGING: appends to the append-only log and patches deals.json. Guarded
 * first thing with requireCockpitRequest (Ultron's rule: guard before any work),
 * because this route both writes the pipeline and can disqualify a lead — a
 * hostile page that could reach it could quietly kill the deal list.
 *
 * Body: { pipeline?, id, disposition, note?, seconds? }
 */
import { NextResponse } from "next/server";
import { requireCockpitRequest } from "@/lib/cockpitGuard";
import { logCall } from "@/lib/deals";
import { DISPOSITION_BY_KEY, GK_OUTCOME_KEYS, pipelineKeyOrDefault } from "@/lib/dialer";

export const dynamic = "force-dynamic";

interface Body {
  pipeline?: string;
  id?: string;
  disposition?: string;
  note?: string;
  seconds?: number;
  /** Gatekeeper second axis — see GK_OUTCOMES in lib/dialer.ts. */
  gkOutcome?: string;
}

const MAX_NOTE = 2000;

export async function POST(req: Request) {
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let body: Body;
  try {
    body = (await req.json()) as Body;
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON body" }, { status: 400 });
  }

  const key = pipelineKeyOrDefault(body.pipeline ?? null);
  const id = typeof body.id === "string" ? body.id.trim() : "";
  if (!id) {
    return NextResponse.json({ ok: false, error: "id is required" }, { status: 400 });
  }

  const disp = DISPOSITION_BY_KEY.get(String(body.disposition || ""));
  if (!disp) {
    return NextResponse.json(
      { ok: false, error: `unknown disposition "${body.disposition}"` },
      { status: 400 },
    );
  }

  // The note is Kenneth's own words from a live call — the single most valuable
  // text in the pipeline. Trim, never silently drop.
  let note = typeof body.note === "string" ? body.note.trim() : "";
  if (note.length > MAX_NOTE) note = note.slice(0, MAX_NOTE);

  const secs = Number(body.seconds);
  const duration = Number.isFinite(secs) && secs > 0 ? ` (${Math.round(secs)}s)` : "";

  // The gatekeeper second axis. Only meaningful on a `gatekeeper` disposition —
  // accepting it on any other would write a field that reads as data and means
  // nothing, which is worse than not capturing it. An unrecognised key degrades
  // to "unknown" rather than 400ing: losing the axis is survivable, losing the
  // whole call record because of a stale client is not.
  const gkRaw = typeof body.gkOutcome === "string" ? body.gkOutcome.trim() : "";
  const gkOutcome =
    disp.key === "gatekeeper" && GK_OUTCOME_KEYS.has(gkRaw) ? gkRaw : undefined;

  try {
    const deal = await logCall(
      key,
      id,
      { ...disp, dispositionKey: disp.key, gkOutcome },
      note + duration,
    );
    if (!deal) {
      return NextResponse.json({ ok: false, error: `no deal "${id}"` }, { status: 404 });
    }
    return NextResponse.json({
      ok: true,
      id: deal.id,
      stage: deal.stage,
      next_touch: deal.next_touch,
      disqualified: deal.qual.disqualified,
      logged: disp.key,
    });
  } catch (err) {
    return NextResponse.json(
      { ok: false, error: `could not record the call: ${(err as Error).message}` },
      { status: 500 },
    );
  }
}
