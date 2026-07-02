import { NextResponse } from "next/server";
import { getPlaygroundState, setCurrentTrack } from "@/lib/playground";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

/**
 * Switch the active track. Body: { track }. Repoints `current_track` in
 * goals/ultralearning.md so tonight's overnight loop preps the same subject the
 * HUD is now showing. Returns the new state for that track.
 */
export async function POST(req: Request) {
  // CSRF: repoints current_track in goals/ultralearning.md. [Ultron audit] Guard first.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  try {
    const { track } = (await req.json()) as { track?: string };
    if (!track) {
      return NextResponse.json({ ok: false, error: "track required" }, { status: 400 });
    }
    const ok = await setCurrentTrack(track);
    if (!ok) return NextResponse.json({ ok: false, error: "could not set track" }, { status: 500 });
    return NextResponse.json({ ok: true, ...(await getPlaygroundState(track)) });
  } catch {
    return NextResponse.json({ ok: false, error: "switch failed" }, { status: 500 });
  }
}
