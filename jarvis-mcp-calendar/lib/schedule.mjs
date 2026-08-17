/**
 * schedule.mjs — the combined view.
 *
 * Every other read tool returns an array of event objects tagged with the
 * account they came from, which is the right shape for a program and the wrong
 * shape for a human: answering "what does my week look like?" from it means
 * re-sorting six accounts in your head. This module renders ONE timeline —
 * day by day, in one timezone, with the source as a trailing tag rather than a
 * grouping level. Which calendar a thing came from is a detail; when it happens
 * is the point.
 *
 * PURE + CREDENTIAL-FREE on purpose: it takes already-fetched events, so the
 * selftest can cover the rendering without a network or a token.
 *
 * TWO THINGS THAT ARE NOT COSMETIC
 * --------------------------------
 * 1. TITLES STAY FENCED. Event titles and locations are attacker-controlled
 *    (anyone who can email Kenneth an invite writes them — see lib/untrusted.mjs).
 *    Rendering to a string is exactly where a sanitizer normally gets bypassed,
 *    because `sanitizeResult` fences by KEY and a pre-rendered string has no
 *    keys left to match. So this module fences each title/location itself, with
 *    the caller's nonce, as it builds the line. The output is uglier than a
 *    plain schedule and that is the correct trade.
 *
 * 2. THE SOURCE TAG IS THE CONFIG LABEL, NOT THE FEED'S NAME. An .ics feed
 *    names itself with X-WR-CALNAME, which the feed publisher controls. The tag
 *    on every line comes from `label` in config/calendar-accounts.json — text
 *    from Kenneth's own repo — so the one part of the line a reader uses to
 *    decide whether to trust the rest cannot be forged by the feed.
 */

import { partsInTz, wallClockToUTC } from "./time.mjs";
import { fence } from "./untrusted.mjs";

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

/** Every day in [from,to) is listed — including empty ones — up to this many. */
export const MAX_LISTED_DAYS = 14;

/**
 * Local-calendar-date helpers.
 *
 * `parseWhen` maps a bare "2026-09-02" to UTC midnight, which is correct for a
 * machine-facing range query and wrong for a human-facing schedule: in New York
 * that instant is 8pm on Sep 1, so "show me Sep 2" renders a day early. A
 * schedule asks about calendar days in the viewer's zone, so it resolves them
 * in that zone.
 */
export function parseLocalDate(s, tz) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s ?? ""));
  return m ? wallClockToUTC(+m[1], +m[2], +m[3], 0, 0, 0, tz) : null;
}

export function startOfLocalDay(dateUTC, tz) {
  const p = partsInTz(dateUTC, tz);
  return wallClockToUTC(p.year, p.month, p.day, 0, 0, 0, tz);
}

/** Add N calendar days in `tz` — DST-safe, because it adds dates, not 24h blocks. */
export function addLocalDays(dateUTC, n, tz) {
  const p = partsInTz(dateUTC, tz);
  const nx = new Date(Date.UTC(p.year, p.month - 1, p.day + n));
  return wallClockToUTC(nx.getUTCFullYear(), nx.getUTCMonth() + 1, nx.getUTCDate(), 0, 0, 0, tz);
}

/** "9:00a" / "12:30p" — compact, and unambiguous at midnight and noon. */
export function fmtTime(dateUTC, tz) {
  const p = partsInTz(dateUTC, tz);
  const suffix = p.hour < 12 ? "a" : "p";
  let h = p.hour % 12;
  if (h === 0) h = 12;
  return `${h}:${String(p.minute).padStart(2, "0")}${suffix}`;
}

/**
 * Walk local calendar days across [from,to).
 * Days are derived from wall-clock dates, not by adding 86400000 ms, so the
 * DST-shift days (23h and 25h long) still produce exactly one bucket each.
 */
export function* localDays(from, to, tz, cap = 400) {
  const p = partsInTz(from, tz);
  let cur = { y: p.year, mo: p.month, d: p.day };
  for (let guard = 0; guard < cap; guard++) {
    const start = wallClockToUTC(cur.y, cur.mo, cur.d, 0, 0, 0, tz);
    if (start.getTime() >= to.getTime()) return;
    const nx = new Date(Date.UTC(cur.y, cur.mo - 1, cur.d + 1));
    const next = { y: nx.getUTCFullYear(), mo: nx.getUTCMonth() + 1, d: nx.getUTCDate() };
    const end = wallClockToUTC(next.y, next.mo, next.d, 0, 0, 0, tz);
    yield { start, end, y: cur.y, mo: cur.mo, d: cur.d };
    cur = next;
  }
}

/**
 * Conflicts are computed on the merged timeline, which is the whole reason the
 * combined view is worth building: a class on the school feed and a client call
 * on the business feed never collide inside either calendar alone.
 * All-day events don't create conflicts — most are informational.
 */
export function findConflicts(events) {
  const timed = events
    .filter((e) => !e.all_day && Number.isFinite(Date.parse(e.start)) && Number.isFinite(Date.parse(e.end)))
    .map((e, i) => ({ i, start: Date.parse(e.start), end: Date.parse(e.end), ref: e }))
    .sort((a, b) => a.start - b.start);
  const hit = new Set();
  for (let i = 0; i < timed.length; i++) {
    for (let j = i + 1; j < timed.length; j++) {
      if (timed[j].start >= timed[i].end) break;
      // A zero-length event touching another's edge is not a conflict.
      if (timed[j].start < timed[i].end && timed[j].end > timed[i].start) {
        hit.add(timed[i].ref);
        hit.add(timed[j].ref);
      }
    }
  }
  return hit;
}

/**
 * Render the merged schedule.
 *
 * @param {object[]} events  merged events (any provider), each {start,end,title,...,account}
 * @param {object}   opts
 * @param {Date}     opts.from
 * @param {Date}     opts.to
 * @param {string}   opts.tz          IANA zone the whole view is rendered in
 * @param {string}   opts.nonce       fence nonce for third-party text
 * @param {object}   opts.sources     accountId -> trusted display label
 * @param {boolean}  opts.show_empty_days
 * @param {boolean}  opts.show_location
 * @returns {{text:string, days:number, shown:number, conflicts:number, fenced:boolean, per_source:object}}
 */
export function renderSchedule(events, opts) {
  const {
    from,
    to,
    tz = "UTC",
    nonce,
    sources = {},
    show_empty_days = true,
    show_location = true,
  } = opts;

  const conflicts = findConflicts(events);
  const perSource = {};
  let fenced = false;
  let shown = 0;
  let dayCount = 0;
  const out = [];

  for (const day of localDays(from, to, tz)) {
    dayCount++;
    const dayStart = day.start.getTime();
    const dayEnd = day.end.getTime();

    // An event belongs to every local day it OVERLAPS, so a multi-day trip or a
    // meeting running past midnight appears on each day it actually occupies
    // instead of only the day it began.
    const onDay = events.filter((e) => {
      const s = Date.parse(e.start);
      const en = Date.parse(e.end);
      if (Number.isNaN(s)) return false;
      const end = Number.isNaN(en) ? s : en;
      return s < dayEnd && (end > dayStart || (end === s && s >= dayStart && s < dayEnd));
    });

    if (!onDay.length && !show_empty_days) continue;

    const weekday = partsInTz(day.start, tz).weekday;
    out.push(`${MONTHS[day.mo - 1]} ${day.d} (${weekday})`);

    if (!onDay.length) {
      out.push("   — nothing scheduled —");
      out.push("");
      continue;
    }

    const allDay = onDay.filter((e) => e.all_day);
    const timed = onDay.filter((e) => !e.all_day).sort((a, b) => Date.parse(a.start) - Date.parse(b.start));

    for (const e of [...allDay, ...timed]) {
      shown++;
      perSource[e.account] = (perSource[e.account] ?? 0) + 1;

      const s = Date.parse(e.start);
      const en = Date.parse(e.end);
      let when;
      if (e.all_day) {
        when = "all-day".padEnd(15);
      } else {
        // "→" marks a block that started yesterday or runs into tomorrow, so a
        // partial row is never mistaken for the event's real hours.
        const startsEarlier = s < dayStart;
        const endsLater = Number.isFinite(en) && en > dayEnd;
        const a = startsEarlier ? "  →  " : fmtTime(new Date(s), tz);
        const b = endsLater ? "  →  " : fmtTime(new Date(Number.isFinite(en) ? en : s), tz);
        when = `${a}-${b}`.padEnd(15);
      }

      const title = fence(e.title ?? "(no title)", nonce, 200);
      if (title !== (e.title ?? "(no title)")) fenced = true;

      const bits = [`${conflicts.has(e) ? "!" : " "}  ${when} ${title}`];
      const label = sources[e.account] ?? e.account;
      bits.push(`  · ${label}`);
      if (show_location && e.location) {
        const loc = fence(e.location, nonce, 120);
        if (loc !== e.location) fenced = true;
        bits.push(`  @ ${loc}`);
      }
      out.push(bits.join(""));
    }
    out.push("");
  }

  if (conflicts.size) {
    // Deliberately NOT starting this line with "!", so a reader (or a parser)
    // can tell the legend from the event rows it describes.
    out.push(`Legend: "!" marks an overlap on the merged timeline — ${conflicts.size} events across ${Object.keys(perSource).length} calendars.`);
  }

  return {
    text: out.join("\n").trimEnd(),
    days: dayCount,
    shown,
    conflicts: conflicts.size,
    fenced,
    per_source: perSource,
  };
}
