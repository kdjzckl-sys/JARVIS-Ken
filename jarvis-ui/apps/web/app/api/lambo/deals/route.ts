import { NextResponse } from "next/server";
import {
  readDealsWithActivity,
  readAllDeals,
  reconcileStagesFromLog,
  reconcilePhoneVerifiedFromLog,
  reconcileNotesFromLog,
} from "@/lib/deals";
import { ingestBmwLeads } from "@/lib/bmwIngest";
import { isPipelineKey } from "@/config/pipelines";

export const dynamic = "force-dynamic";

/**
 * Lambo's live deal store for the interactive pipeline board. `?pipeline=auctus`
 * scopes to one funnel; omitted returns both. Polled by PipelineClient.
 *
 * Deterministic intake steps run before the read (all idempotent + mtime-cached,
 * so they no-op once in sync): (1) ingest new BMW leads into Auctus `sourced`;
 * then restore each deal's (2) stage, (3) phone_verified flag, and (4) notes from
 * the append-only log.csv — so the funnel, dyno's verifications, and every note
 * survive a re-source / rebuild instead of resetting.
 *
 * The reconciles run SEQUENTIALLY, not in parallel: each does a read-modify-write
 * of deals.json, so running them concurrently would let two writers clobber each
 * other (last-write-wins would drop a restore) — precisely in the post-rebuild
 * moment when all three need to apply at once. Serial keeps every restore.
 */
export async function GET(req: Request) {
  await ingestBmwLeads().catch(() => {}); // never let intake break the read
  for (const p of ["auctus", "internships"] as const) {
    await reconcileStagesFromLog(p).catch(() => {});
    await reconcilePhoneVerifiedFromLog(p).catch(() => {});
    await reconcileNotesFromLog(p).catch(() => {});
  }
  const pipeline = new URL(req.url).searchParams.get("pipeline");
  if (pipeline) {
    if (!isPipelineKey(pipeline)) {
      return NextResponse.json({ ok: false, error: `unknown pipeline "${pipeline}"` }, { status: 400 });
    }
    return NextResponse.json({ ok: true, pipelines: { [pipeline]: await readDealsWithActivity(pipeline) } });
  }
  return NextResponse.json({ ok: true, pipelines: await readAllDeals() });
}
