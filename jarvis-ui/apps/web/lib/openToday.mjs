// @ts-check
/**
 * "Open today": the tier that puts leads whose business is open today at the
 * top of BOTH the /pipeline board and the /dial queue.
 *
 * Kenneth, 2026-11-14 (via TORQUE): "all the leads in the pipeline where the
 * business is open today put them at the top of the list and keep this as a
 * loop for the agents to do everyday".
 *
 * Data: `areas/auctus/lambo/open-today.json`, written by TORQUE's Class C
 * `bin/auctus/open_today.py` from `areas/auctus/enrich/hours.json` (posted hours
 * read off each lead's own site). The server reader (lib/openTodayServer.ts)
 * refuses a file whose `date` is not today in ET, and RE-DERIVES every
 * posted-hours status against the clock at request time. A snapshot written
 * at 07:00 that said "open now" must not still say it at 18:00.
 *
 * Pure and client-safe: no node:fs. The board (a client component) and
 * lib/dialer.ts both import it.
 *
 * Honesty rule: "likely-open" is an industry norm on a weekend with no posted
 * hours. It sorts below anything verified and its badge always says
 * "(unverified)". It is never rendered as "Open".
 */

/** Lower sorts first. A lead with no entry ranks as unknown. */
export const OPEN_RANK = Object.freeze({
  "open-now": 0,
  "opens-later": 1,
  "likely-open": 2,
  unknown: 3,
  "closed-for-today": 4,
  "closed-today": 4,
});
export const OPEN_UNKNOWN = 3;

/** Badge colour per status. likely-open is deliberately grey: a guess, not a green light. */
export const OPEN_COLOR = Object.freeze({
  "open-now": "#34d399",
  "opens-later": "#38bdf8",
  "likely-open": "#9ca3af",
  "closed-today": "#fb7185",
  "closed-for-today": "#fb7185",
});

/** @param {{ s?: string } | null | undefined} entry */
export function openRank(entry) {
  if (!entry || !entry.s) return OPEN_UNKNOWN;
  const r = /** @type {Record<string, number>} */ (OPEN_RANK)[entry.s];
  return typeof r === "number" ? r : OPEN_UNKNOWN;
}

/**
 * "09:00-17:00, 18:00-20:30" -> [[540, 1020], [1080, 1230]]. Bad pieces are
 * dropped rather than guessed at. A close at or before its open (an overnight
 * span) is clamped to midnight, so it can never read as open tomorrow morning.
 * @param {unknown} hours
 * @returns {Array<[number, number]>}
 */
export function parseSpans(hours) {
  if (typeof hours !== "string" || !hours.trim()) return [];
  /** @type {Array<[number, number]>} */
  const out = [];
  for (const part of hours.split(",")) {
    const m = part.trim().match(/^(\d{1,2}):(\d{2})\s*-\s*(\d{1,2}):(\d{2})$/);
    if (!m) continue;
    const o = Number(m[1]) * 60 + Number(m[2]);
    let c = Number(m[3]) * 60 + Number(m[4]);
    if (o > 1440 || c > 1440 || Number(m[2]) > 59 || Number(m[4]) > 59) continue;
    if (c <= o) c = 1440;
    out.push([o, c]);
  }
  return out.sort((x, y) => x[0] - y[0]);
}

/**
 * The status as of `nowMin` (minutes since midnight ET). Only posted-hours
 * statuses move with the clock. likely-open, unknown and closed-today are
 * facts about the day, not the hour.
 * @param {string} status
 * @param {unknown} hours
 * @param {number} nowMin
 */
export function liveStatus(status, hours, nowMin) {
  if (status !== "open-now" && status !== "opens-later" && status !== "closed-for-today") return status;
  const spans = parseSpans(hours);
  if (!spans.length) return status;
  if (spans.some(([o, c]) => nowMin >= o && nowMin < c)) return "open-now";
  if (spans.some(([o]) => o > nowMin)) return "opens-later";
  return "closed-for-today";
}

/** 540 -> "9am", 1050 -> "5:30pm", 720 -> "12pm", 1440 -> "midnight". */
export function fmtClock(min) {
  if (min >= 1440) return "midnight";
  const h = Math.floor(min / 60);
  const m = min % 60;
  const h12 = h % 12 === 0 ? 12 : h % 12;
  return `${h12}${m ? `:${String(m).padStart(2, "0")}` : ""}${h < 12 ? "am" : "pm"}`;
}

/**
 * The card badge for a status. Null means no badge (unknown).
 * @param {string} status
 * @param {unknown} hours
 * @param {number} nowMin
 * @returns {string | null}
 */
export function openBadgeText(status, hours, nowMin) {
  const spans = parseSpans(hours);
  if (status === "open-now") {
    const cur = spans.find(([o, c]) => nowMin >= o && nowMin < c);
    return cur ? `Open now · closes ${fmtClock(cur[1])}` : "Open now";
  }
  if (status === "opens-later") {
    const next = spans.find(([o]) => o > nowMin);
    return next ? `Opens ${fmtClock(next[0])}` : "Opens later today";
  }
  if (status === "likely-open") return "Likely open (unverified)";
  if (status === "closed-today" || status === "closed-for-today") return "Closed today";
  return null;
}

/** Minutes since midnight in America/New_York. Named, never inherited from the box. */
export function etMinutes(now = new Date()) {
  const parts = new Intl.DateTimeFormat("en-US", {
    timeZone: "America/New_York",
    hour: "2-digit",
    minute: "2-digit",
    hourCycle: "h23",
  }).formatToParts(now);
  const h = Number(parts.find((p) => p.type === "hour")?.value ?? 0);
  const m = Number(parts.find((p) => p.type === "minute")?.value ?? 0);
  return (h % 24) * 60 + m;
}
