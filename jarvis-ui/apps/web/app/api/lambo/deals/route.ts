import { NextResponse } from "next/server";
import { readDealsWithActivity, readAllDeals } from "@/lib/deals";
import { ingestBmwLeads } from "@/lib/bmwIngest";
import { isPipelineKey } from "@/config/pipelines";

export const dynamic = "force-dynamic";

/**
 * Lambo's live deal store for the interactive pipeline board. `?pipeline=auctus`
 * scopes to one funnel; omitted returns both. Polled by PipelineClient.
 *
 * Auto-ingests new BMW leads into Auctus `sourced` before reading (idempotent,
 * mtime-cached), so a fresh BMW run appears in the board within one poll without
 * the daemon — the UI-side half of the BMW → Lambo intake.
 */
export async function GET(req: Request) {
  await ingestBmwLeads().catch(() => {}); // never let intake break the read
  const pipeline = new URL(req.url).searchParams.get("pipeline");
  if (pipeline) {
    if (!isPipelineKey(pipeline)) {
      return NextResponse.json({ ok: false, error: `unknown pipeline "${pipeline}"` }, { status: 400 });
    }
    return NextResponse.json({ ok: true, pipelines: { [pipeline]: await readDealsWithActivity(pipeline) } });
  }
  return NextResponse.json({ ok: true, pipelines: await readAllDeals() });
}
