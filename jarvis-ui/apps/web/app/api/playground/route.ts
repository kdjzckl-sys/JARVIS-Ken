import { NextResponse } from "next/server";
import { getPlaygroundState } from "@/lib/playground";

export const dynamic = "force-dynamic";

/**
 * Serves the learning playground state (tracks, skill-tree, due cards, weak
 * spots, streak) to /learn. Pass `?track=<key>` to focus a specific track
 * without changing the overnight loop's target.
 */
export async function GET(req: Request) {
  try {
    const track = new URL(req.url).searchParams.get("track") ?? undefined;
    return NextResponse.json({ ok: true, ...(await getPlaygroundState(track)) });
  } catch {
    return NextResponse.json({ ok: false });
  }
}
