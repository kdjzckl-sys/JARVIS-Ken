import { NextResponse } from "next/server";
import { getEarningsCalendar } from "@/lib/markets";
import type { EarningsEvent } from "@/config/markets";

export const dynamic = "force-dynamic";

/**
 * GET /api/markets/earnings — forward earnings calendar (Nasdaq public API, no
 * key): the next ~10 trading days of large-cap + watchlist reports. Cached 1h;
 * the schedule and consensus barely move intraday. Takes NO input — the date
 * window and filters are server-side — so there is no injection surface.
 */
const TTL_MS = 60 * 60_000;
let cache: { at: number; events: EarningsEvent[] } | null = null;
let inflight: Promise<EarningsEvent[]> | null = null;

async function load(): Promise<EarningsEvent[]> {
  if (cache && Date.now() - cache.at < TTL_MS) return cache.events;
  if (inflight) return inflight;
  inflight = (async () => {
    try {
      const events = await getEarningsCalendar();
      // Only cache a non-empty pull — a transient Nasdaq miss shouldn't pin an
      // empty calendar for an hour.
      if (events.length) cache = { at: Date.now(), events };
      return events;
    } finally {
      inflight = null;
    }
  })();
  return inflight;
}

export async function GET() {
  const events = await load();
  return NextResponse.json({ events, asOf: new Date().toISOString() });
}
