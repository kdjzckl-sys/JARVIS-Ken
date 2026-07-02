import { NextResponse } from "next/server";
import {
  readDealsWithActivity,
  readAllDeals,
  reconcileStagesFromLog,
  reconcilePhoneVerifiedFromLog,
} from "@/lib/deals";
import { ingestBmwLeads } from "@/lib/bmwIngest";
import { isPipelineKey } from "@/config/pipelines";

export const dynamic = "force-dynamic";

/**
 * Lambo's live deal store for the interactive pipeline board. `?pipeline=auctus`
 * scopes to one funnel; omitted returns both. Polled by PipelineClient.
 *
 * Two deterministic intake steps run before the read (both idempotent + mtime-
 * cached, so they no-op once in sync): (1) ingest new BMW leads into Auctus
 * `sourced`; (2) restore each deal's stage from the append-only log.csv, so the
 * funnel reflects the leads already contacted/advanced instead of dumping
 * everything back in Sourced after a re-source.
 */
export async function GET(req: Request) {
  await ingestBmwLeads().catch(() => {}); // never let intake break the read
  await Promise.all([
    reconcileStagesFromLog("auctus").catch(() => {}),
    reconcileStagesFromLog("internships").catch(() => {}),
    reconcilePhoneVerifiedFromLog("auctus").catch(() => {}),
    reconcilePhoneVerifiedFromLog("internships").catch(() => {}),
  ]);
  const pipeline = new URL(req.url).searchParams.get("pipeline");
  if (pipeline) {
    if (!isPipelineKey(pipeline)) {
      return NextResponse.json({ ok: false, error: `unknown pipeline "${pipeline}"` }, { status: 400 });
    }
    return NextResponse.json({ ok: true, pipelines: { [pipeline]: await readDealsWithActivity(pipeline) } });
  }
  return NextResponse.json({ ok: true, pipelines: await readAllDeals() });
}
