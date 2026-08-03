/**
 * slots.mjs — busy/free math shared by calendar_free_busy and calendar_find_slot.
 *
 * Provider-agnostic on purpose: it runs on the unified event shape, so a Google
 * meeting, an Outlook class and an .ics course block all block a slot the same
 * way. That union is the point of the multi-account server.
 */

import { mergeIntervals, partsInTz, wallClockToUTC } from "./time.mjs";

const DAY_MS = 86400000;

/** Merged busy intervals (ms) from unified events. */
export function busyIntervals(events, { all_day_blocks = false, buffer_minutes = 0 } = {}) {
  const buf = (buffer_minutes ?? 0) * 60000;
  const iv = [];
  for (const e of events) {
    if (e.status === "cancelled") continue;
    if (e.transparent) continue; // explicitly marked "free" — doesn't block
    if (e.all_day && !all_day_blocks) continue;
    const s = new Date(e.start).getTime();
    const en = new Date(e.end ?? e.start).getTime();
    if (!Number.isFinite(s) || !Number.isFinite(en)) continue;
    iv.push({ start: s - buf, end: Math.max(en, s + 60000) + buf });
  }
  return mergeIntervals(iv);
}

/** Working-hour windows (in `tz`) intersected with [from, to]. */
export function workingWindows(from, to, { tz, start, end, days }) {
  const [sh, sm] = start.split(":").map(Number);
  const [eh, em] = end.split(":").map(Number);
  const allowed = new Set(days.map((d) => d.slice(0, 3).toLowerCase()));
  const out = [];

  // Walk day-by-day in the target zone, starting a day early to absorb tz skew.
  let cursor = new Date(from.getTime() - DAY_MS);
  const limit = to.getTime() + DAY_MS;
  let guard = 0;
  while (cursor.getTime() < limit && guard++ < 400) {
    const p = partsInTz(cursor, tz);
    if (allowed.has(p.weekday.slice(0, 3).toLowerCase())) {
      const ws = wallClockToUTC(p.year, p.month, p.day, sh, sm, 0, tz).getTime();
      const we = wallClockToUTC(p.year, p.month, p.day, eh, em, 0, tz).getTime();
      const s = Math.max(ws, from.getTime());
      const e = Math.min(we, to.getTime());
      if (e > s) out.push({ start: s, end: e });
    }
    cursor = new Date(cursor.getTime() + DAY_MS);
  }
  // Dedupe (a day can be visited twice near a DST edge) and sort.
  const seen = new Set();
  return out
    .filter((w) => {
      const k = `${w.start}:${w.end}`;
      if (seen.has(k)) return false;
      seen.add(k);
      return true;
    })
    .sort((a, b) => a.start - b.start);
}
