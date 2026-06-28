import { NextResponse } from "next/server";
import { getPlaygroundState, requestNewTrack } from "@/lib/playground";

export const dynamic = "force-dynamic";

/**
 * Spin up a brand-new subject. Body: { subject }. Registers a `seeding` track and
 * points the overnight loop at it — the deck + skill map get built by morning.
 * Until then the HUD shows the track as "building". Returns the new state.
 */
export async function POST(req: Request) {
  try {
    const { subject } = (await req.json()) as { subject?: string };
    if (!subject || !subject.trim()) {
      return NextResponse.json({ ok: false, error: "subject required" }, { status: 400 });
    }
    const key = await requestNewTrack(subject);
    if (!key) return NextResponse.json({ ok: false, error: "could not create track" }, { status: 400 });
    return NextResponse.json({ ok: true, track: key, ...(await getPlaygroundState(key)) });
  } catch {
    return NextResponse.json({ ok: false, error: "create failed" }, { status: 500 });
  }
}
