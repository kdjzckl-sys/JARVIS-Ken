import { NextResponse } from "next/server";
import { upsertDeal, deleteDeal, readDeals } from "@/lib/deals";
import { isPipelineKey, type Deal } from "@/config/pipelines";
import { requireCockpitRequest } from "@/lib/cockpitGuard";
import { startEmailDraft, wantsEmailDraft } from "@/lib/emailThem";
import { runNoteActions } from "@/lib/noteActionsServer";

export const dynamic = "force-dynamic";

interface DealBody {
  pipeline?: string;
  deal?: Partial<Deal>;
  delete?: boolean;
  id?: string;
}

/**
 * Create / edit / delete a single deal from the board's editor drawer.
 * `{ pipeline, deal }` upserts (score/band recomputed server-side from
 * fit+intent); `{ pipeline, delete: true, id }` removes it.
 */
export async function POST(req: Request) {
  // CSRF: create/edit/delete a deal (writes deals.json). [Ultron audit] Guard first.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let body: DealBody;
  try {
    body = (await req.json()) as DealBody;
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON body" }, { status: 400 });
  }

  const { pipeline } = body;
  if (!pipeline || !isPipelineKey(pipeline)) {
    return NextResponse.json({ ok: false, error: `unknown pipeline "${pipeline}"` }, { status: 400 });
  }

  if (body.delete) {
    if (!body.id) {
      return NextResponse.json({ ok: false, error: "id is required to delete" }, { status: 400 });
    }
    const ok = await deleteDeal(pipeline, body.id);
    if (!ok) return NextResponse.json({ ok: false, error: `no deal "${body.id}"` }, { status: 404 });
    return NextResponse.json({ ok: true, deleted: body.id });
  }

  if (!body.deal || !body.deal.title?.trim()) {
    return NextResponse.json({ ok: false, error: "deal.title is required" }, { status: 400 });
  }
  // The notes BEFORE this save: text that isn't in them is what he just typed (lib/noteActions.mjs).
  const priorNotes =
    pipeline === "auctus" && body.deal.id
      ? (await readDeals(pipeline)).deals.find((d) => d.id === body.deal!.id)?.notes ?? ""
      : "";
  const deal = await upsertDeal(pipeline, body.deal);
  if (!deal) return NextResponse.json({ ok: false, error: "could not save deal" }, { status: 400 });
  // A note that says to email the lead drafts that email in SHU Outlook, in the background, after the
  // save has landed. Draft only, never a send. See lib/emailThem.ts.
  const drafting = pipeline === "auctus" && wantsEmailDraft(deal.notes) ? startEmailDraft(deal.id) : false;
  // Kenneth 2026-11-16: "other than that, you should be taking care of other things". The rest of
  // what the note says (callback day/time, not interested, bad number) is applied here, once per
  // instruction, after the save. It never fails the save. See lib/noteActionsServer.ts.
  const actions = await runNoteActions(pipeline, { id: deal.id, priorNotes, trigger: "save" });
  const patch = actions[0]?.patch;
  const saved = patch ? { ...deal, ...(patch.stage ? { stage: patch.stage } : {}), ...(patch.next_touch !== undefined ? { next_touch: patch.next_touch } : {}) } : deal;
  return NextResponse.json({ ok: true, deal: saved, drafting, noteActions: actions[0]?.summary ?? [] });
}
