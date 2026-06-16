import { NextResponse } from "next/server";
import { getIpos } from "@/lib/markets";
import type { IpoItem } from "@/config/markets";

export const dynamic = "force-dynamic";

/**
 * GET /api/markets/ipos — upcoming IPO calendar (Finnhub). Cached 30min; the
 * calendar barely moves intraday. Returns hasKey:false (and an empty list) when
 * FINNHUB_API_KEY is unset, so the UI can show a "connect a key" hint rather
 * than a confusing empty panel.
 */
const TTL_MS = 30 * 60_000;
let cache: { at: number; ipos: IpoItem[]; hasKey: boolean } | null = null;

export async function GET() {
  if (!cache || Date.now() - cache.at >= TTL_MS) {
    const { ipos, hasKey } = await getIpos();
    cache = { at: Date.now(), ipos, hasKey };
  }
  return NextResponse.json({ ipos: cache.ipos, hasKey: cache.hasKey, asOf: new Date().toISOString() });
}
