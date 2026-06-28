import { NextResponse } from "next/server";
import { listReels } from "@/lib/reels";

export const dynamic = "force-dynamic";

/**
 * Serves the reel review queue to /reels. Read-only — file IO stays server-side;
 * never exposes a filesystem path. Ordered needs-review first.
 */
export async function GET() {
  try {
    return NextResponse.json({ ok: true, reels: await listReels() });
  } catch {
    return NextResponse.json({ ok: false, reels: [] }, { status: 500 });
  }
}
