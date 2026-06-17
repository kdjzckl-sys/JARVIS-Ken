import { NextResponse } from "next/server";
import { getIpos } from "@/lib/markets";
import type { IpoItem } from "@/config/markets";

export const dynamic = "force-dynamic";

/**
 * GET /api/markets/ipos — upcoming IPO calendar (Nasdaq public API, no key).
 * Cached 30min; the calendar barely moves intraday.
 */
const TTL_MS = 30 * 60_000;
let cache: { at: number; ipos: IpoItem[] } | null = null;

export async function GET() {
  if (!cache || Date.now() - cache.at >= TTL_MS) {
    const { ipos } = await getIpos();
    cache = { at: Date.now(), ipos };
  }
  return NextResponse.json({ ipos: cache.ipos, asOf: new Date().toISOString() });
}
