/**
 * /api/lambo/note-actions: what Kenneth's call notes told JARVIS to do.
 *
 *   GET   today's callbacks with their live status, and the most recent actions. Read-only.
 *   POST  sweep the Auctus book now (guarded). Same code, same once-per-instruction ledger as the save
 *         and dial hooks; it exists for whatever those missed. Called by os/auctus/dial/morning.ps1
 *         (daily 07:20, 12:20, 17:20 ET).
 *
 * See lib/noteActions.mjs for what counts as an instruction and lib/noteActionsServer.ts for the store.
 */
import { NextResponse } from "next/server";
import { requireCockpitRequest } from "@/lib/cockpitGuard";
import { readLiveCallbacks, readNoteActions, runNoteActions } from "@/lib/noteActionsServer";
import { readDeals } from "@/lib/deals";
import { etToday } from "@/lib/day.mjs";
import { addDays } from "@/lib/noteActions.mjs";

export const dynamic = "force-dynamic";

export async function GET() {
  const store = await readNoteActions();
  const live = await readLiveCallbacks();
  const recent = Object.entries(store.applied)
    .map(([key, v]) => ({ key, ...v }))
    .filter((v) => v.did.length > 0)
    .sort((a, b) => (a.at < b.at ? 1 : -1))
    .slice(0, 50);
  return NextResponse.json({
    ok: true,
    updated: store.updated,
    callbacksToday: Object.fromEntries(live),
    recent,
    instructionsRecorded: Object.keys(store.applied).length,
  });
}

export async function POST(req: Request) {
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;
  const results = await runNoteActions("auctus", { trigger: "sweep" });
  // A lead parked as Lost with a revisit date ("possible ... next year") comes back on that date:
  // Lost is out of the dial queue, so without this list the revisit would never surface.
  const today = etToday();
  const revisitDue = (await readDeals("auctus")).deals
    .filter((d) => d.stage === "lost" && d.next_touch && d.next_touch <= today && d.next_touch >= addDays(today, -7))
    .map((d) => ({ id: d.id, title: d.title, revisit: d.next_touch }));
  return NextResponse.json({
    ok: true,
    leads: results.length,
    acted: results.filter((r) => r.summary.length > 0),
    revisitDue,
  });
}
