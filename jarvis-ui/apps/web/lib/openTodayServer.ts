import fs from "node:fs/promises";
import path from "node:path";
import { getVaultPath } from "@/lib/vault";
import { etDay } from "@/lib/day.mjs";
import { OPEN_RANK, liveStatus, openBadgeText, etMinutes } from "@/lib/openToday.mjs";
import { ET, localClock } from "@/lib/market.mjs";

/**
 * Read side of the open-today ranking (`areas/auctus/lambo/open-today.json`,
 * written by TORQUE's Class C `bin/auctus/open_today.py`, daily 07:00 ET).
 *
 * Same contract as the bosch and Cycle Diagnostic sidecars: it never writes
 * deals.json, and it NEVER throws. A missing, malformed or stale file means
 * "no ranking today" and degrades to the old order, not to a broken board.
 *
 * Two guards that are the whole point:
 *   - Stale day. A file whose `date` is not today in ET is ignored outright,
 *     so yesterday's "open now" can never leak into today's call order.
 *   - Stale hour. A posted-hours status is re-derived against the ET clock at
 *     request time. The 07:00 snapshot's "open now" for a 9-5 shop reads
 *     "opens later" at 07:30 and "closed today" at 17:00 without a re-run.
 *
 * `unknown` entries are dropped from the map. They rank the same as a lead the
 * file never mentioned, and leaving them out keeps the board payload small.
 */
export type OpenTodayEntry = { s: string; b: string | null };

export async function readOpenToday(
  now: Date = new Date(),
  /**
   * Lead id -> IANA zone. Posted hours are local hours, so a California shop's
   * "09:00-17:00" is re-derived on the Pacific clock (2026-11-16). Omitted or
   * unknown id = ET, the old behaviour.
   */
  tzOf?: (id: string) => string | undefined,
): Promise<Map<string, OpenTodayEntry>> {
  const out = new Map<string, OpenTodayEntry>();
  let raw: string;
  try {
    raw = await fs.readFile(path.join(getVaultPath(), "areas/auctus/lambo/open-today.json"), "utf8");
  } catch {
    return out;
  }
  let doc: { date?: unknown; leads?: unknown };
  try {
    doc = JSON.parse(raw.replace(/^﻿/, ""));
  } catch {
    return out;
  }
  if (typeof doc.date !== "string" || doc.date !== etDay(now)) return out;
  if (!Array.isArray(doc.leads)) return out;
  const etMin = etMinutes(now);
  for (const l of doc.leads as Array<Record<string, unknown>>) {
    if (!l || typeof l !== "object" || typeof l.id !== "string" || !l.id) continue;
    const tz = tzOf?.(l.id);
    const nowMin = tz && tz !== ET ? localClock(tz, now).min : etMin;
    const s = liveStatus(String(l.status ?? ""), l.hours_today, nowMin);
    if (!(s in OPEN_RANK) || s === "unknown") continue;
    out.set(l.id, { s, b: openBadgeText(s, l.hours_today, nowMin) });
  }
  return out;
}
