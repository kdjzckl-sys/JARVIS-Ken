/**
 * time.mjs — timezone + interval helpers.
 *
 * No dependencies: IANA timezone math is done with Intl, which ships with Node.
 * Everything internal is a UTC Date; timezones only matter at the edges
 * (parsing an ICS wall-clock time, and rendering working hours for find_slot).
 */

/**
 * Constructing an Intl.DateTimeFormat is expensive (~0.5 ms) and
 * wallClockToUTC builds two per call, twice — which is what made the ICS
 * recurrence expander a CPU amplifier (see lib/ics.mjs occurrence budget).
 * Formatters are stateless and reusable, so cache them per (kind, tz).
 * The cache is bounded by the number of distinct IANA zones a feed names.
 */
const _dtf = new Map();
function formatter(kind, tz, opts) {
  const key = `${kind}|${tz}`;
  let f = _dtf.get(key);
  if (!f) {
    f = new Intl.DateTimeFormat("en-US", { timeZone: tz, ...opts });
    if (_dtf.size < 500) _dtf.set(key, f);
  }
  return f;
}

/** Offset (ms) of `tz` at instant `dateUTC`. Positive east of UTC. */
export function tzOffsetMs(dateUTC, tz) {
  const dtf = formatter("offset", tz, {
    hourCycle: "h23",
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
  });
  const p = Object.fromEntries(dtf.formatToParts(dateUTC).map((x) => [x.type, x.value]));
  const asIfUTC = Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour, +p.minute, +p.second);
  return asIfUTC - dateUTC.getTime();
}

/**
 * Convert a wall-clock time in `tz` to a UTC Date.
 * Two passes settle DST boundaries (the offset depends on the instant we're solving for).
 */
export function wallClockToUTC(y, mo, d, h = 0, mi = 0, s = 0, tz = "UTC") {
  const naive = Date.UTC(y, mo - 1, d, h, mi, s);
  let guess = naive;
  for (let i = 0; i < 2; i++) guess = naive - tzOffsetMs(new Date(guess), tz);
  return new Date(guess);
}

/** Wall-clock parts of `dateUTC` as seen in `tz`. */
export function partsInTz(dateUTC, tz) {
  const dtf = formatter("parts", tz, {
    hourCycle: "h23",
    weekday: "short",
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
  });
  const p = Object.fromEntries(dtf.formatToParts(dateUTC).map((x) => [x.type, x.value]));
  return {
    year: +p.year,
    month: +p.month,
    day: +p.day,
    hour: +p.hour,
    minute: +p.minute,
    weekday: p.weekday, // "Mon", "Tue", …
  };
}

/** "2026-08-02 09:30 EDT"-ish label, for human-readable slot output. */
export function labelInTz(dateUTC, tz) {
  return new Intl.DateTimeFormat("en-US", {
    timeZone: tz,
    weekday: "short",
    month: "short",
    day: "numeric",
    hour: "numeric",
    minute: "2-digit",
    timeZoneName: "short",
  }).format(dateUTC);
}

/** Parse an ISO-ish string to a Date, or null. Accepts YYYY-MM-DD (treated as UTC midnight). */
export function parseWhen(input) {
  if (!input) return null;
  if (/^\d{4}-\d{2}-\d{2}$/.test(input)) return new Date(input + "T00:00:00Z");
  const d = new Date(input);
  return Number.isNaN(d.getTime()) ? null : d;
}

/** Merge overlapping [start,end) intervals (ms numbers). Input need not be sorted. */
export function mergeIntervals(intervals) {
  const sorted = intervals
    .filter((i) => i.end > i.start)
    .sort((a, b) => a.start - b.start);
  const out = [];
  for (const iv of sorted) {
    const last = out[out.length - 1];
    if (last && iv.start <= last.end) last.end = Math.max(last.end, iv.end);
    else out.push({ start: iv.start, end: iv.end });
  }
  return out;
}

/** Complement of `busy` within [from,to) — the free gaps. */
export function invertIntervals(busy, from, to) {
  const free = [];
  let cursor = from;
  for (const b of busy) {
    if (b.end <= from || b.start >= to) continue;
    if (b.start > cursor) free.push({ start: cursor, end: Math.min(b.start, to) });
    cursor = Math.max(cursor, b.end);
    if (cursor >= to) break;
  }
  if (cursor < to) free.push({ start: cursor, end: to });
  return free.filter((f) => f.end > f.start);
}

export const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
