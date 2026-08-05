/**
 * ics.mjs — minimal, dependency-free iCalendar (RFC 5545) reader.
 *
 * Why hand-rolled: an ICS subscription URL is the ONLY calendar surface that
 * needs no OAuth app at all — iCloud "Public Calendar", a university course
 * schedule, a shared team calendar, a Calendly feed. It makes the multi-account
 * calendar useful on day one, before any Google Cloud / Azure setup exists.
 *
 * READ ONLY, by protocol: an .ics feed is a file. There is no write verb here
 * and there cannot be one.
 *
 * Honest scope of the recurrence engine: FREQ DAILY/WEEKLY/MONTHLY/YEARLY with
 * INTERVAL, COUNT, UNTIL, BYDAY (incl. ordinals like 3TH), BYMONTHDAY, EXDATE,
 * and RECURRENCE-ID overrides. Not implemented: BYSETPOS, BYWEEKNO, BYYEARDAY.
 * Events using those are returned as their base occurrence with
 * `recurrence_unsupported: true` rather than silently expanded wrong.
 */

import { wallClockToUTC, WEEKDAYS } from "./time.mjs";

/** Unfold RFC 5545 line continuations, then split into logical lines. */
function unfold(text) {
  return text.replace(/\r\n[ \t]/g, "").replace(/\n[ \t]/g, "").split(/\r\n|\n|\r/);
}

/** Split "DTSTART;TZID=America/New_York:20260801T090000" → {name, params, value}. */
function parseLine(line) {
  const colon = line.indexOf(":");
  if (colon === -1) return null;
  const head = line.slice(0, colon);
  const value = line.slice(colon + 1);
  const segs = head.split(";");
  const name = segs[0].toUpperCase();
  const params = {};
  for (const seg of segs.slice(1)) {
    const eq = seg.indexOf("=");
    if (eq === -1) continue;
    params[seg.slice(0, eq).toUpperCase()] = seg.slice(eq + 1).replace(/^"|"$/g, "");
  }
  return { name, params, value };
}

function unescapeText(v) {
  return String(v)
    .replace(/\\n/gi, "\n")
    .replace(/\\,/g, ",")
    .replace(/\\;/g, ";")
    .replace(/\\\\/g, "\\");
}

/** Parse an ICS date/date-time value → { date: Date, allDay: boolean }. */
function parseIcsDate(value, params, calTz) {
  const v = String(value).trim();
  const isDateOnly = params?.VALUE === "DATE" || /^\d{8}$/.test(v);
  if (isDateOnly) {
    const y = +v.slice(0, 4), mo = +v.slice(4, 6), d = +v.slice(6, 8);
    // All-day: anchor at midnight in the calendar's zone so it lands on the right day.
    return { date: wallClockToUTC(y, mo, d, 0, 0, 0, calTz || "UTC"), allDay: true };
  }
  const m = /^(\d{4})(\d{2})(\d{2})T(\d{2})(\d{2})(\d{2})(Z)?$/.exec(v);
  if (!m) {
    const d = new Date(v);
    return { date: Number.isNaN(d.getTime()) ? null : d, allDay: false };
  }
  const [, y, mo, d, h, mi, s, z] = m;
  if (z) return { date: new Date(Date.UTC(+y, +mo - 1, +d, +h, +mi, +s)), allDay: false };
  const tz = params?.TZID || calTz || "UTC";
  let date;
  try {
    date = wallClockToUTC(+y, +mo, +d, +h, +mi, +s, tz);
  } catch {
    date = wallClockToUTC(+y, +mo, +d, +h, +mi, +s, "UTC"); // unknown TZID → don't crash
  }
  return { date, allDay: false };
}

function parseRRule(value) {
  const out = {};
  for (const part of String(value).split(";")) {
    const eq = part.indexOf("=");
    if (eq === -1) continue;
    out[part.slice(0, eq).toUpperCase()] = part.slice(eq + 1);
  }
  return out;
}

const UNSUPPORTED_RRULE_PARTS = ["BYSETPOS", "BYWEEKNO", "BYYEARDAY"];

/** "3TH" → {ord: 3, day: 4}; "MO" → {ord: 0, day: 1} */
function parseByDay(token) {
  const m = /^([+-]?\d)?([A-Z]{2})$/.exec(token.trim().toUpperCase());
  if (!m) return null;
  const day = WEEKDAYS.findIndex((w) => w.toUpperCase().startsWith(m[2]));
  if (day === -1) return null;
  return { ord: m[1] ? +m[1] : 0, day };
}

const DAY_MS = 86400000;
const MAX_OCCURRENCES = 750;

/**
 * Expand one VEVENT into concrete occurrences overlapping [winStart, winEnd].
 * Returns [{ start: Date, end: Date }].
 */
function expandRecurrence(ev, winStart, winEnd) {
  const durMs = Math.max(0, ev.end.getTime() - ev.start.getTime());
  const first = { start: ev.start, end: ev.end };
  if (!ev.rrule) {
    return ev.start.getTime() < winEnd && ev.end.getTime() > winStart ? [first] : [];
  }

  const r = ev.rrule;
  const freq = String(r.FREQ || "").toUpperCase();
  const interval = Math.max(1, +(r.INTERVAL || 1));
  const count = r.COUNT ? +r.COUNT : null;
  const until = r.UNTIL ? parseIcsDate(r.UNTIL, {}, ev.tz).date : null;
  const byDay = (r.BYDAY ? r.BYDAY.split(",") : []).map(parseByDay).filter(Boolean);
  const byMonthDay = r.BYMONTHDAY ? r.BYMONTHDAY.split(",").map(Number) : [];

  const out = [];
  const pushIf = (startDate) => {
    const t = startDate.getTime();
    if (until && t > until.getTime()) return false;
    if (ev.exdates.has(t)) return true; // consumed by COUNT, but not emitted
    const endDate = new Date(t + durMs);
    if (t < winEnd && endDate.getTime() > winStart) out.push({ start: startDate, end: endDate });
    return true;
  };

  // Walk in the event's own zone so DST shifts keep the same wall-clock time.
  const tz = ev.tz || "UTC";
  const s = ev.start;
  const base = {
    y: +new Intl.DateTimeFormat("en-US", { timeZone: tz, year: "numeric" }).format(s),
    mo: +new Intl.DateTimeFormat("en-US", { timeZone: tz, month: "numeric" }).format(s),
    d: +new Intl.DateTimeFormat("en-US", { timeZone: tz, day: "numeric" }).format(s),
    h: +new Intl.DateTimeFormat("en-US", { timeZone: tz, hour: "numeric", hourCycle: "h23" }).format(s),
    mi: +new Intl.DateTimeFormat("en-US", { timeZone: tz, minute: "numeric" }).format(s),
  };

  let emitted = 0;
  let guard = 0;

  const tryEmit = (date) => {
    if (count && emitted >= count) return false;
    if (date.getTime() < ev.start.getTime()) return true;
    emitted++;
    return pushIf(date);
  };

  if (freq === "DAILY") {
    for (let i = 0; guard++ < MAX_OCCURRENCES; i += interval) {
      const dt = wallClockToUTC(base.y, base.mo, base.d + i, base.h, base.mi, 0, tz);
      if (dt.getTime() > winEnd && (!count || emitted >= count)) break;
      if (!tryEmit(dt)) break;
      if (count && emitted >= count) break;
      if (dt.getTime() > winEnd) break;
    }
  } else if (freq === "WEEKLY") {
    const days = byDay.length ? byDay.map((b) => b.day) : [ev.start.getUTCDay()];
    // Start from the Sunday of the event's first week.
    const startDow = new Date(
      wallClockToUTC(base.y, base.mo, base.d, 12, 0, 0, tz),
    ).getUTCDay();
    for (let w = 0; guard++ < MAX_OCCURRENCES; w += interval) {
      let weekPastWindow = true;
      for (const dow of days.slice().sort((a, b) => a - b)) {
        const offset = w * 7 + (dow - startDow);
        const dt = wallClockToUTC(base.y, base.mo, base.d + offset, base.h, base.mi, 0, tz);
        if (dt.getTime() <= winEnd) weekPastWindow = false;
        if (!tryEmit(dt)) return out;
        if (count && emitted >= count) return out;
      }
      if (weekPastWindow) break;
    }
  } else if (freq === "MONTHLY") {
    for (let m = 0; guard++ < MAX_OCCURRENCES; m += interval) {
      const y = base.y + Math.floor((base.mo - 1 + m) / 12);
      const mo = ((base.mo - 1 + m) % 12) + 1;
      let dates = [];
      if (byDay.length) {
        for (const bd of byDay) dates.push(nthWeekdayOfMonth(y, mo, bd, base, tz));
      } else if (byMonthDay.length) {
        dates = byMonthDay.map((d) =>
          wallClockToUTC(y, mo, d > 0 ? d : daysInMonth(y, mo) + 1 + d, base.h, base.mi, 0, tz),
        );
      } else {
        dates = [wallClockToUTC(y, mo, base.d, base.h, base.mi, 0, tz)];
      }
      let past = true;
      for (const dt of dates.filter(Boolean).sort((a, b) => a - b)) {
        if (dt.getTime() <= winEnd) past = false;
        if (!tryEmit(dt)) return out;
        if (count && emitted >= count) return out;
      }
      if (past) break;
    }
  } else if (freq === "YEARLY") {
    for (let i = 0; guard++ < MAX_OCCURRENCES; i += interval) {
      const dt = wallClockToUTC(base.y + i, base.mo, base.d, base.h, base.mi, 0, tz);
      if (dt.getTime() > winEnd) break;
      if (!tryEmit(dt)) break;
      if (count && emitted >= count) break;
    }
  } else {
    return ev.start.getTime() < winEnd && ev.end.getTime() > winStart ? [first] : [];
  }

  return out;
}

function daysInMonth(y, mo) {
  return new Date(Date.UTC(y, mo, 0)).getUTCDate();
}

/** The nth (or last, ord<0) weekday of a month, as a UTC Date at the event's wall time. */
function nthWeekdayOfMonth(y, mo, bd, base, tz) {
  const dim = daysInMonth(y, mo);
  const matches = [];
  for (let d = 1; d <= dim; d++) {
    const probe = new Date(Date.UTC(y, mo - 1, d, 12));
    if (probe.getUTCDay() === bd.day) matches.push(d);
  }
  if (!matches.length) return null;
  let day;
  if (!bd.ord) day = matches[0];
  else if (bd.ord > 0) day = matches[bd.ord - 1];
  else day = matches[matches.length + bd.ord];
  if (!day) return null;
  return wallClockToUTC(y, mo, day, base.h, base.mi, 0, tz);
}

/**
 * Parse an .ics document into unified events overlapping [timeMin, timeMax].
 * `calendarName` labels the pseudo-calendar the feed represents.
 */
export function parseIcs(text, { timeMin, timeMax, calendarName = "ics" } = {}) {
  const lines = unfold(text);
  const winStart = timeMin ? timeMin.getTime() : Date.now() - 30 * DAY_MS;
  const winEnd = timeMax ? timeMax.getTime() : Date.now() + 90 * DAY_MS;

  let calTz = "UTC";
  let calName = calendarName;
  for (const line of lines) {
    const p = parseLine(line);
    if (!p) continue;
    if (p.name === "X-WR-TIMEZONE") calTz = p.value.trim();
    if (p.name === "X-WR-CALNAME") calName = p.value.trim();
    if (p.name === "BEGIN" && p.value === "VEVENT") break;
  }

  const raw = [];
  let cur = null;
  let depth = 0;
  for (const line of lines) {
    const p = parseLine(line);
    if (!p) continue;
    if (p.name === "BEGIN" && p.value === "VEVENT") {
      cur = { exdates: new Set(), tz: calTz };
      depth = 1;
      continue;
    }
    if (!cur) continue;
    if (p.name === "BEGIN") { depth++; continue; }
    if (p.name === "END" && p.value === "VEVENT") { raw.push(cur); cur = null; depth = 0; continue; }
    if (p.name === "END") { depth--; continue; }
    if (depth > 1) continue; // inside VALARM etc.

    switch (p.name) {
      case "UID": cur.uid = p.value; break;
      case "SUMMARY": cur.title = unescapeText(p.value); break;
      case "DESCRIPTION": cur.description = unescapeText(p.value); break;
      case "LOCATION": cur.location = unescapeText(p.value); break;
      case "STATUS": cur.status = p.value.toLowerCase(); break;
      case "TRANSP": cur.transparent = p.value.toUpperCase() === "TRANSPARENT"; break;
      case "URL": cur.url = p.value; break;
      case "ORGANIZER": cur.organizer = (p.params?.CN || p.value || "").replace(/^mailto:/i, ""); break;
      case "DTSTART": {
        const { date, allDay } = parseIcsDate(p.value, p.params, calTz);
        cur.start = date; cur.allDay = allDay;
        if (p.params?.TZID) cur.tz = p.params.TZID;
        break;
      }
      case "DTEND": {
        const { date } = parseIcsDate(p.value, p.params, calTz);
        cur.end = date;
        break;
      }
      case "DURATION": cur.durationRaw = p.value; break;
      case "RRULE": cur.rrule = parseRRule(p.value); break;
      case "RECURRENCE-ID": cur.recurrenceId = parseIcsDate(p.value, p.params, calTz).date; break;
      case "EXDATE": {
        for (const v of p.value.split(",")) {
          const d = parseIcsDate(v, p.params, calTz).date;
          if (d) cur.exdates.add(d.getTime());
        }
        break;
      }
      default: break;
    }
  }

  // Overrides (RECURRENCE-ID) replace the generated occurrence with that start.
  const overrides = new Map();
  for (const ev of raw) {
    if (ev.recurrenceId && ev.uid) overrides.set(`${ev.uid}@${ev.recurrenceId.getTime()}`, ev);
  }

  const events = [];
  for (const ev of raw) {
    if (!ev.start) continue;
    if (ev.recurrenceId) continue; // emitted via the override path below
    if (!ev.end) ev.end = new Date(ev.start.getTime() + durationToMs(ev.durationRaw, ev.allDay));

    const unsupported = ev.rrule && UNSUPPORTED_RRULE_PARTS.some((k) => k in ev.rrule);
    const occurrences = unsupported
      ? (ev.start.getTime() < winEnd && ev.end.getTime() > winStart ? [{ start: ev.start, end: ev.end }] : [])
      : expandRecurrence(ev, winStart, winEnd);

    for (const occ of occurrences) {
      const override = ev.uid ? overrides.get(`${ev.uid}@${occ.start.getTime()}`) : null;
      const src = override ?? ev;
      const start = override ? override.start : occ.start;
      const end = override ? (override.end ?? new Date(start.getTime() + (occ.end - occ.start))) : occ.end;
      if (src.status === "cancelled") continue;
      events.push({
        id: `${ev.uid ?? "nouid"}#${start.toISOString()}`,
        calendar: calName,
        title: src.title ?? "(no title)",
        start: start.toISOString(),
        end: end.toISOString(),
        all_day: !!ev.allDay,
        location: src.location ?? null,
        // Carried for lib/meeting.mjs join-link detection; index.mjs `slim`
        // strips it from the classic read tools so their shape is unchanged.
        description: typeof src.description === "string" ? src.description.slice(0, 4000) : null,
        status: src.status ?? "confirmed",
        organizer: src.organizer ?? null,
        transparent: !!src.transparent,
        url: src.url ?? null,
        recurring: !!ev.rrule,
        ...(unsupported ? { recurrence_unsupported: true, rrule: ev.rrule } : {}),
      });
    }
  }

  events.sort((a, b) => a.start.localeCompare(b.start));
  return events;
}

/** ISO 8601 duration (PT1H30M / P1D) → ms. Default: 1h timed, 1 day all-day. */
function durationToMs(raw, allDay) {
  if (!raw) return allDay ? DAY_MS : 3600000;
  const m = /^P(?:(\d+)W)?(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?$/.exec(String(raw).trim());
  if (!m) return allDay ? DAY_MS : 3600000;
  const [, w, d, h, mi, s] = m.map((x) => (x ? +x : 0));
  return ((w * 7 + d) * 86400 + h * 3600 + mi * 60 + s) * 1000 || (allDay ? DAY_MS : 3600000);
}
