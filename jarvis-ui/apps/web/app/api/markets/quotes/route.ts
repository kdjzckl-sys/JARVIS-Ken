import { NextResponse } from "next/server";
import { getQuotes } from "@/lib/markets";
import type { Quote } from "@/config/markets";

export const dynamic = "force-dynamic";

/**
 * GET /api/markets/quotes — the full watchlist for one tick.
 *
 * In-memory cache (15s) shields the upstream providers from the client's poll
 * cadence: many tabs / fast polls still collapse to one fan-out per window. The
 * route takes NO input — symbols come from config — so there is no injection
 * surface and the key material stays inside the server-only data layer.
 */
const TTL_MS = 15_000;
let cache: { at: number; quotes: Quote[] } | null = null;
let inflight: Promise<Quote[]> | null = null;

async function load(): Promise<Quote[]> {
  if (cache && Date.now() - cache.at < TTL_MS) return cache.quotes;
  if (inflight) return inflight;
  inflight = (async () => {
    try {
      const quotes = await getQuotes();
      cache = { at: Date.now(), quotes };
      return quotes;
    } finally {
      inflight = null;
    }
  })();
  return inflight;
}

export async function GET() {
  const quotes = await load();
  return NextResponse.json({ quotes, asOf: new Date().toISOString() });
}
