import { NextResponse } from "next/server";
import { getIpos } from "@/lib/markets";
import type { IpoItem } from "@/config/markets";

export const dynamic = "force-dynamic";

/**
 * GET /api/markets/ipos — IPO calendar (Nasdaq public API, no key): `ipos` is
 * upcoming, `priced` is completed in the last 30 days. Cached 30min; the
 * calendar barely moves intraday.
 */
const TTL_MS = 30 * 60_000;
let cache: { at: number; ipos: IpoItem[]; priced: IpoItem[] } | null = null;

export async function GET() {
  if (!cache || Date.now() - cache.at >= TTL_MS) {
    const { ipos, priced } = await getIpos();
    cache = { at: Date.now(), ipos, priced };
  }
  return NextResponse.json({ ipos: cache.ipos, priced: cache.priced, asOf: new Date().toISOString() });
}
