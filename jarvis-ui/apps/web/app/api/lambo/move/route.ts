import { NextResponse } from "next/server";
import { moveDeal } from "@/lib/deals";
import { isPipelineKey } from "@/config/pipelines";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

interface MoveBody {
  pipeline?: string;
  id?: string;
  toStage?: string;
}

/**
 * Drag-and-drop endpoint: move a deal to a new stage. Patches `deals.json` and,
 * for Auctus, appends a `stage-change` row to Lambo's `log.csv` so the funnel
 * counts stay derivable from the append-only log.
 */
export async function POST(req: Request) {
  // CSRF: mutates deals.json + log.csv. [Ultron audit] Guard first.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let body: MoveBody;
  try {
    body = (await req.json()) as MoveBody;
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON body" }, { status: 400 });
  }

  const { pipeline, id, toStage } = body;
  if (!pipeline || !isPipelineKey(pipeline)) {
    return NextResponse.json({ ok: false, error: `unknown pipeline "${pipeline}"` }, { status: 400 });
  }
  if (!id || !toStage) {
    return NextResponse.json({ ok: false, error: "id and toStage are required" }, { status: 400 });
  }

  const deal = await moveDeal(pipeline, id, toStage);
  if (!deal) {
    return NextResponse.json(
      { ok: false, error: `no deal "${id}" in ${pipeline}, or invalid stage "${toStage}"` },
      { status: 404 },
    );
  }
  return NextResponse.json({ ok: true, deal });
}
