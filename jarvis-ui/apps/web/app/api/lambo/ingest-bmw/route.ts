import { NextResponse } from "next/server";
import { ingestBmwLeads } from "@/lib/bmwIngest";
import { reconcileStagesFromLog, reconcilePhoneVerifiedFromLog } from "@/lib/deals";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

/**
 * Explicit BMW → Lambo intake trigger. POST forces a re-scan of all BMW CSVs and
 * enters net-new companies into Auctus `sourced` (idempotent, non-destructive).
 * The GET poll paths already ingest lazily; this is for a scheduled tick or a
 * manual "sync now" — `{ force: true }` bypasses the mtime cache.
 */
export async function POST(req: Request) {
  // CSRF: writes net-new leads into the Auctus store. [Ultron audit] Guard first.
  // NOTE: no in-repo browser caller today; if a scheduled/server-side task ever
  // triggers this, that caller must send `x-jarvis-cockpit: 1` or it will 403.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let force = false;
  try {
    const body = (await req.json()) as { force?: boolean };
    force = Boolean(body?.force);
  } catch {
    // no body → default (cache-respecting) ingest
  }
  const result = await ingestBmwLeads(force);
  const restored = await reconcileStagesFromLog("auctus", force).catch(() => ({ moved: 0 }));
  const verified = await reconcilePhoneVerifiedFromLog("auctus", force).catch(() => ({ applied: 0 }));
  return NextResponse.json({
    ok: true,
    ...result,
    stagesRestored: restored.moved,
    phoneVerifiedRestored: verified.applied,
  });
}
