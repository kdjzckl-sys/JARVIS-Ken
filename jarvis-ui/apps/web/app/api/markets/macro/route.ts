import { NextResponse } from "next/server";
import { getMacro } from "@/lib/markets";
import type { MacroItem } from "@/config/markets";

export const dynamic = "force-dynamic";

/**
 * GET /api/markets/macro — the macro print board (FRED). Cached 30min; these
 * series update at most daily/weekly, so the dashboard barely moves intraday.
 * Takes NO input — series come from config — so there is no injection surface,
 * and the FRED key stays inside the server-only data layer.
 */
const TTL_MS = 30 * 60_000;
let cache: { at: number; macro: MacroItem[] } | null = null;
let inflight: Promise<MacroItem[]> | null = null;

async function load(): Promise<MacroItem[]> {
  if (cache && Date.now() - cache.at < TTL_MS) return cache.macro;
  if (inflight) return inflight;
  inflight = (async () => {
    try {
      const macro = await getMacro();
      cache = { at: Date.now(), macro };
      return macro;
    } finally {
      inflight = null;
    }
  })();
  return inflight;
}

export async function GET() {
  const macro = await load();
  return NextResponse.json({ macro, asOf: new Date().toISOString() });
}
