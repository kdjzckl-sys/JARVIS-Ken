import { NextResponse } from "next/server";
import { getNews } from "@/lib/markets";
import type { NewsItem } from "@/config/markets";

export const dynamic = "force-dynamic";

/**
 * GET /api/markets/news — merged, deduped market headlines + a deals/IPO subset.
 * Cached 60s; news doesn't move second-to-second and the feeds are external.
 */
const TTL_MS = 60_000;
let cache: { at: number; items: NewsItem[]; deals: NewsItem[] } | null = null;
let inflight: Promise<{ items: NewsItem[]; deals: NewsItem[] }> | null = null;

async function load() {
  if (cache && Date.now() - cache.at < TTL_MS) return cache;
  if (inflight) return inflight;
  inflight = (async () => {
    try {
      const { items, deals } = await getNews();
      cache = { at: Date.now(), items, deals };
      return { items, deals };
    } finally {
      inflight = null;
    }
  })();
  return inflight;
}

export async function GET() {
  const { items, deals } = await load();
  return NextResponse.json({ items, deals, asOf: new Date().toISOString() });
}
