import { NextResponse } from "next/server";
import { getFundamentals } from "@/lib/markets";
import type { Fundamentals } from "@/config/markets";

export const dynamic = "force-dynamic";

/**
 * GET /api/markets/fundamentals?symbol=AAPL — a mini research card for one
 * ticker (Yahoo quoteSummary): valuation, margins, 52w range, analyst target,
 * next earnings date, and the last four quarters' actual-vs-estimate.
 *
 * `symbol` is the only user input; it is hard-sanitized in the data layer to a
 * real-ticker charset before it touches the fixed-host upstream URL, so there
 * is no injection surface. Per-symbol results are cached 5min so reopening a
 * card or polling doesn't re-handshake Yahoo each time.
 */
const TTL_MS = 5 * 60_000;
const cache = new Map<string, { at: number; data: Fundamentals }>();

export async function GET(req: Request) {
  const raw = new URL(req.url).searchParams.get("symbol") ?? "";
  const symbol = raw.toUpperCase().replace(/[^A-Z0-9.\-^=]/g, "").slice(0, 12);
  if (!symbol) {
    return NextResponse.json({ error: "missing symbol" }, { status: 400 });
  }

  const hit = cache.get(symbol);
  if (hit && Date.now() - hit.at < TTL_MS) {
    return NextResponse.json({ fundamentals: hit.data, asOf: new Date(hit.at).toISOString() });
  }

  const data = await getFundamentals(symbol);
  // Only cache real answers — a transient outage shouldn't pin an empty card.
  if (!data.error) cache.set(symbol, { at: Date.now(), data });
  return NextResponse.json({ fundamentals: data, asOf: new Date().toISOString() });
}
