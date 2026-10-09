import { NextResponse } from "next/server";
import { safeId, updateReelStatus, type ReelStatus } from "@/lib/reels";
import { requireCockpitRequest } from "@/lib/cockpitGuard";
import { logPostedReel, resolvePostedPlatform } from "@/lib/performance";

export const dynamic = "force-dynamic";

/**
 * Reel review actions. POST body: { action }.
 *   approve          → status = "approved"
 *   request_changes  → status = "changes_requested", body { feedback: string }
 *   mark_posted      → status = "posted"  (also opens the [GT] ground-truth row)
 *                      body { platform: string } REQUIRED - where it was actually
 *                      posted. Refused (400, nothing written) without it: the spec's
 *                      planned platforms are a plan, not evidence.
 *
 * Publishing is semi-manual by design — these only persist review state; no
 * external posting happens here. status.json is written atomically by the lib.
 *
 * mark_posted additionally writes the ground-truth row that bin/loops/reflect-gt.ps1
 * learns from. That capture used to require a separate manual `log-post.ps1 register`
 * from a terminal and was never once run, so every lesson in every ledger is
 * judge-taste with no market signal behind it. Logging here makes the capture a
 * side effect of the click that already means "this went live"; the only manual
 * step left is the outcome days later (`log-post.ps1 outcome -Id <id> -Calls <n>`).
 */
type Body = { action?: string; feedback?: unknown; platform?: unknown };

const ACTION_TO_STATUS: Record<string, ReelStatus> = {
  approve: "approved",
  request_changes: "changes_requested",
  mark_posted: "posted",
};

export async function POST(req: Request, { params }: { params: Promise<{ id: string }> }) {
  // CSRF: this POST mutates reel review status. [Ultron audit P2] Same class as
  // /api/dispatch — guard before doing anything.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  const { id } = await params;
  const clean = safeId(id);
  if (!clean) {
    return NextResponse.json({ ok: false, error: "invalid id" }, { status: 400 });
  }

  let body: Body;
  try {
    body = (await req.json()) as Body;
  } catch {
    return NextResponse.json({ ok: false, error: "bad request" }, { status: 400 });
  }

  const status = ACTION_TO_STATUS[body.action ?? ""];
  if (!status) {
    return NextResponse.json({ ok: false, error: "unknown action" }, { status: 400 });
  }

  if (status === "changes_requested") {
    const feedback = typeof body.feedback === "string" ? body.feedback.trim() : "";
    if (!feedback) {
      return NextResponse.json({ ok: false, error: "feedback required" }, { status: 400 });
    }
    const reel = await updateReelStatus(clean, { status, feedback });
    if (!reel) return NextResponse.json({ ok: false, error: "not found" }, { status: 404 });
    return NextResponse.json({ ok: true, reel });
  }

  // Platform is checked BEFORE the status write: a reel marked posted with no
  // ground-truth row can't be re-marked (the button disappears once posted), so
  // refusing first is the only way to keep status.json and the store in step.
  let postedPlatform = "";
  if (status === "posted") {
    const p = resolvePostedPlatform(body.platform);
    if ("error" in p) {
      return NextResponse.json({ ok: false, error: p.error }, { status: 400 });
    }
    postedPlatform = p.platform;
  }

  const reel = await updateReelStatus(clean, { status });
  if (!reel) return NextResponse.json({ ok: false, error: "not found" }, { status: 404 });

  // Ground-truth capture. Only on the posted transition, and only after the
  // status write succeeded — we never claim a post is live before it is. The
  // helper is idempotent by reel id and never throws, so a logging fault
  // degrades to a reported flag instead of failing the review action.
  if (status === "posted") {
    const gt = await logPostedReel(reel, postedPlatform);
    return NextResponse.json({ ok: true, reel, groundTruth: gt });
  }

  return NextResponse.json({ ok: true, reel });
}
