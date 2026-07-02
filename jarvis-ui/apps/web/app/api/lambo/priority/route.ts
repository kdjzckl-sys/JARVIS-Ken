import { NextResponse } from "next/server";
import { setPriority } from "@/lib/deals";
import { isPipelineKey, coercePriority } from "@/config/pipelines";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

interface PriorityBody {
  pipeline?: string;
  id?: string;
  priority?: unknown; // "red" | "yellow" | "green" | null — coerced server-side
}

/**
 * Set one deal's manual R/Y/G priority from the board's traffic-light control.
 * Patches `deals.json` only (priority is a work-order flag, not a stage event,
 * so nothing is written to `log.csv`). `{ pipeline, id, priority }`.
 */
export async function POST(req: Request) {
  // CSRF: mutates deals.json (priority flag). [Ultron audit] Guard first.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let body: PriorityBody;
  try {
    body = (await req.json()) as PriorityBody;
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON body" }, { status: 400 });
  }

  const { pipeline, id } = body;
  if (!pipeline || !isPipelineKey(pipeline)) {
    return NextResponse.json({ ok: false, error: `unknown pipeline "${pipeline}"` }, { status: 400 });
  }
  if (!id) {
    return NextResponse.json({ ok: false, error: "id is required" }, { status: 400 });
  }

  const deal = await setPriority(pipeline, id, coercePriority(body.priority));
  if (!deal) return NextResponse.json({ ok: false, error: `no deal "${id}"` }, { status: 404 });
  return NextResponse.json({ ok: true, deal });
}
