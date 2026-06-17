import { NextResponse } from "next/server";
import { getLiveTv } from "@/lib/markets";
import type { LiveChannel } from "@/config/markets";

export const dynamic = "force-dynamic";

/**
 * GET /api/markets/tv — resolve each TV channel's CURRENT live video id so the
 * client can embed the live broadcast directly (the channel-live embed form is
 * deprecated and shows "video unavailable"). Cached 5min: live ids are stable
 * within a stream session, and re-resolving fetches a ~1MB page per channel.
 */
const TTL_MS = 5 * 60_000;
let cache: { at: number; channels: LiveChannel[] } | null = null;
let inflight: Promise<LiveChannel[]> | null = null;

async function load(): Promise<LiveChannel[]> {
  if (cache && Date.now() - cache.at < TTL_MS) return cache.channels;
  if (inflight) return inflight;
  inflight = (async () => {
    try {
      const channels = await getLiveTv();
      cache = { at: Date.now(), channels };
      return channels;
    } finally {
      inflight = null;
    }
  })();
  return inflight;
}

export async function GET() {
  const channels = await load();
  return NextResponse.json({ channels, asOf: new Date().toISOString() });
}
