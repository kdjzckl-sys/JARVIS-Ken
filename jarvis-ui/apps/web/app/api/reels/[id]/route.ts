import { NextResponse } from "next/server";
import { safeId, updateReelStatus, type ReelStatus } from "@/lib/reels";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

/**
 * Reel review actions. POST body: { action }.
 *   approve          → status = "approved"
 *   request_changes  → status = "changes_requested", body { feedback: string }
 *   mark_posted      → status = "posted"
 *
 * Publishing is semi-manual by design — these only persist review state; no
 * external posting happens here. status.json is written atomically by the lib.
 */
type Body = { action?: string; feedback?: unknown };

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

  const reel = await updateReelStatus(clean, { status });
  if (!reel) return NextResponse.json({ ok: false, error: "not found" }, { status: 404 });
  return NextResponse.json({ ok: true, reel });
}
