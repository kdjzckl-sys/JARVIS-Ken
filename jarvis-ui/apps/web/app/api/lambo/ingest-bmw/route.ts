import { NextResponse } from "next/server";
import { ingestBmwLeads } from "@/lib/bmwIngest";
import { reconcileStagesFromLog } from "@/lib/deals";

export const dynamic = "force-dynamic";

/**
 * Explicit BMW → Lambo intake trigger. POST forces a re-scan of all BMW CSVs and
 * enters net-new companies into Auctus `sourced` (idempotent, non-destructive).
 * The GET poll paths already ingest lazily; this is for a scheduled tick or a
 * manual "sync now" — `{ force: true }` bypasses the mtime cache.
 */
export async function POST(req: Request) {
  let force = false;
  try {
    const body = (await req.json()) as { force?: boolean };
    force = Boolean(body?.force);
  } catch {
    // no body → default (cache-respecting) ingest
  }
  const result = await ingestBmwLeads(force);
  const restored = await reconcileStagesFromLog("auctus", force).catch(() => ({ moved: 0 }));
  return NextResponse.json({ ok: true, ...result, stagesRestored: restored.moved });
}
