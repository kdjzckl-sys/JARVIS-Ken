import { NextResponse } from "next/server";
import { getLiveTv } from "@/lib/markets";

export const dynamic = "force-dynamic";

/**
 * GET /api/markets/tv — resolve each TV channel's CURRENT live video id so the
 * client can embed the live broadcast directly (the channel-live embed form is
 * deprecated and shows "video unavailable"). Caching + stale-on-error fallback
 * live in lib/markets getLiveTv, shared with the SSR paint, so re-resolving
 * never hammers YouTube and a transient hiccup never blanks a live channel.
 */
export async function GET() {
  const channels = await getLiveTv().catch(() => []);
  return NextResponse.json({ channels, asOf: new Date().toISOString() });
}
