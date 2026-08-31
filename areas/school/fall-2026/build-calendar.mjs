#!/usr/bin/env node
/**
 * Fall 2026 course calendar builder.
 *
 * Reads courses.json (the only source of truth) and emits fall-2026.ics —
 * importable into Google Calendar, Outlook, or Apple Calendar with no OAuth,
 * no connector, and no API key. Deterministic: same input, same bytes out.
 *
 *   node build-calendar.mjs           build fall-2026.ics
 *   node build-calendar.mjs --check   print the workload/conflict report, write nothing
 *   node build-calendar.mjs --out x.ics
 *
 * Nothing here calls a model and nothing here contacts a network.
 */

import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const HERE = dirname(fileURLToPath(import.meta.url));
const argv = process.argv.slice(2);
const CHECK_ONLY = argv.includes('--check');
const OUT = (() => {
  const i = argv.indexOf('--out');
  return i >= 0 && argv[i + 1] ? argv[i + 1] : join(HERE, 'fall-2026.ics');
})();

const cfg = JSON.parse(readFileSync(join(HERE, 'courses.json'), 'utf8'));
const TZ = cfg.timezone;

/* ---------- date helpers (all civil-date math, no Date-arithmetic traps) ---------- */

const DAY_CODES = ['SU', 'MO', 'TU', 'WE', 'TH', 'FR', 'SA'];

/** Parse YYYY-MM-DD into a UTC-noon Date so DST can never shift the calendar day. */
function d(iso) {
  const [y, m, day] = iso.split('-').map(Number);
  return new Date(Date.UTC(y, m - 1, day, 12));
}
function iso(dt) {
  return dt.toISOString().slice(0, 10);
}
function addDays(dt, n) {
  return new Date(dt.getTime() + n * 86400000);
}
function dayCode(dt) {
  return DAY_CODES[dt.getUTCDay()];
}
/** Every civil date in [from, to] inclusive. */
function range(fromIso, toIso) {
  const out = [];
  for (let x = d(fromIso), end = d(toIso); x <= end; x = addDays(x, 1)) out.push(x);
  return out;
}
/** Registrar week number: week 1 begins on the first day of classes. */
function weekOf(dtIso) {
  const delta = Math.floor((d(dtIso) - d(cfg.registrar.classes_begin)) / 86400000);
  return Math.floor(delta / 7) + 1;
}
function weekSpan(n) {
  const start = addDays(d(cfg.registrar.classes_begin), (n - 1) * 7);
  return { start: iso(start), end: iso(addDays(start, 6)) };
}
function hhmm(t) {
  return t.replace(':', '') + '00';
}
function stampFmt(dtIso, time) {
  return dtIso.replace(/-/g, '') + 'T' + hhmm(time);
}
/** Add minutes to a HH:MM clock time. Returns HH:MM; throws if it would cross midnight. */
function shift(time, mins) {
  const [h, m] = time.split(':').map(Number);
  const t = h * 60 + m + mins;
  if (t < 0 || t >= 1440) throw new Error(`time ${time} ${mins >= 0 ? '+' : ''}${mins}m crosses midnight`);
  return String(Math.floor(t / 60)).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0');
}

/* ---------- the no-class days every course inherits ---------- */

const CLOSED = new Set([
  ...range(cfg.registrar.fall_break.start, cfg.registrar.fall_break.end).map(iso),
  ...range(cfg.registrar.thanksgiving_recess.start, cfg.registrar.thanksgiving_recess.end).map(iso),
]);

/** Actual meeting dates for a course, break days already removed. */
function meetingDates(meeting) {
  if (!meeting) return [];
  const days = new Set(meeting.days);
  return range(cfg.registrar.classes_begin, cfg.registrar.last_day_of_classes)
    .filter((x) => days.has(dayCode(x)))
    .map(iso)
    .filter((x) => !CLOSED.has(x));
}

/* ---------- ICS emitter ---------- */

const esc = (s) =>
  String(s).replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\r?\n/g, '\\n');

/** RFC 5545 line folding, counted in UTF-8 octets, not JS chars. */
function fold(line) {
  const bytes = Buffer.from(line, 'utf8');
  if (bytes.length <= 75) return line;
  const out = [];
  let i = 0;
  let limit = 75;
  while (i < bytes.length) {
    let take = Math.min(limit, bytes.length - i);
    // never split a multi-byte sequence
    while (take > 0 && i + take < bytes.length && (bytes[i + take] & 0xc0) === 0x80) take--;
    out.push(bytes.slice(i, i + take).toString('utf8'));
    i += take;
    limit = 74; // continuation lines carry a leading space
  }
  return out.join('\r\n ');
}

// Fixed DTSTAMP: the build is deterministic, so re-running produces identical bytes.
const DTSTAMP = '20260830T000000Z';
const lines = [];
const put = (s) => lines.push(fold(s));

function vevent({ uid, summary, description, location, start, end, allDayStart, allDayEnd, alarmMins, exdates }) {
  put('BEGIN:VEVENT');
  put(`UID:${uid}@fall2026.jarvis.local`);
  put(`DTSTAMP:${DTSTAMP}`);
  if (allDayStart) {
    put(`DTSTART;VALUE=DATE:${allDayStart.replace(/-/g, '')}`);
    // DTEND on an all-day event is exclusive
    put(`DTEND;VALUE=DATE:${iso(addDays(d(allDayEnd), 1)).replace(/-/g, '')}`);
  } else {
    put(`DTSTART;TZID=${TZ}:${start}`);
    put(`DTEND;TZID=${TZ}:${end}`);
  }
  if (exdates && exdates.length) put(`EXDATE;TZID=${TZ}:${exdates.join(',')}`);
  put(`SUMMARY:${esc(summary)}`);
  if (location) put(`LOCATION:${esc(location)}`);
  if (description) put(`DESCRIPTION:${esc(description)}`);
  put('TRANSP:OPAQUE');
  if (alarmMins != null) {
    put('BEGIN:VALARM');
    put('ACTION:DISPLAY');
    put(`TRIGGER:-PT${alarmMins}M`);
    put(`DESCRIPTION:${esc(summary)}`);
    put('END:VALARM');
  }
  put('END:VEVENT');
}

put('BEGIN:VCALENDAR');
put('VERSION:2.0');
put('PRODID:-//JARVIS//Fall 2026 Course Calendar//EN');
put('CALSCALE:GREGORIAN');
put('METHOD:PUBLISH');
put('X-WR-CALNAME:SHU Fall 2026');
put(`X-WR-TIMEZONE:${TZ}`);
// America/New_York, US rules in force for 2026
put('BEGIN:VTIMEZONE');
put(`TZID:${TZ}`);
put('BEGIN:DAYLIGHT');
put('TZOFFSETFROM:-0500');
put('TZOFFSETTO:-0400');
put('TZNAME:EDT');
put('DTSTART:19700308T020000');
put('RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU');
put('END:DAYLIGHT');
put('BEGIN:STANDARD');
put('TZOFFSETFROM:-0400');
put('TZOFFSETTO:-0500');
put('TZNAME:EST');
put('DTSTART:19701101T020000');
put('RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU');
put('END:STANDARD');
put('END:VTIMEZONE');

/* ---------- registrar milestones ---------- */

const R = cfg.registrar;
const registrarEvents = [
  ['reg-classes-begin', 'Classes begin — Fall 2026', R.classes_begin, R.classes_begin],
  ['reg-add-drop', 'Add/Drop deadline', R.add_drop_deadline, R.add_drop_deadline],
  ['reg-fall-break', 'Fall Break — no classes', R.fall_break.start, R.fall_break.end],
  ['reg-thanksgiving', 'Thanksgiving recess — University closed', R.thanksgiving_recess.start, R.thanksgiving_recess.end],
  ['reg-last-day', 'Last day of classes', R.last_day_of_classes, R.last_day_of_classes],
  ['reg-reading-day', 'Reading day', R.reading_day, R.reading_day],
  ['reg-finals', 'Final exam period', R.final_exam_period.start, R.final_exam_period.end],
];
for (const [uid, summary, s, e] of registrarEvents) {
  vevent({
    uid,
    summary,
    allDayStart: s,
    allDayEnd: e,
    description: 'Source: SHU registrar academic calendar (confirmed).',
  });
}

/* ---------- per-course ---------- */

const report = { classBlocks: [], due: [], gaps: [], conflicts: [] };

for (const c of cfg.courses) {
  const tag = c.section ? `${c.code}-${c.section}` : c.code;

  // recurring class meetings
  if (c.meeting) {
    const dates = meetingDates(c.meeting);
    if (dates.length === 0) {
      report.gaps.push(`${tag}: meeting pattern yields zero dates — check days/registrar range.`);
    } else {
      const first = dates[0];
      const skipped = range(cfg.registrar.classes_begin, cfg.registrar.last_day_of_classes)
        .filter((x) => c.meeting.days.includes(dayCode(x)))
        .map(iso)
        .filter((x) => CLOSED.has(x));
      vevent({
        uid: `${tag}-class`,
        summary: `${c.code} — ${c.title}`,
        location: c.meeting.location,
        start: stampFmt(first, c.meeting.start),
        end: stampFmt(first, c.meeting.end),
        description:
          `${c.instructor.name} <${c.instructor.email}>\n` +
          `Office hours: ${c.office_hours.days.join('/')} ${c.office_hours.start}-${c.office_hours.end}` +
          (c.office_hours.note ? ` (${c.office_hours.note})` : '') +
          `\n${dates.length} meetings. Break days already excluded.`,
        alarmMins: 15,
      });
      // RRULE + EXDATE go straight after DTEND, so patch them into the block we just wrote
      const idx = lines.lastIndexOf(fold(`SUMMARY:${esc(`${c.code} — ${c.title}`)}`));
      const rule = [
        `RRULE:FREQ=WEEKLY;BYDAY=${c.meeting.days.join(',')};UNTIL=${
          dates[dates.length - 1].replace(/-/g, '')
        }T235959Z`,
      ];
      if (skipped.length) {
        rule.push(
          fold(`EXDATE;TZID=${TZ}:${skipped.map((x) => stampFmt(x, c.meeting.start)).join(',')}`)
        );
      }
      lines.splice(idx, 0, ...rule);
      report.classBlocks.push(
        `${tag}: ${dates.length} meetings, ${first} → ${dates[dates.length - 1]}` +
          (skipped.length ? ` (${skipped.length} cancelled for breaks: ${skipped.join(', ')})` : '')
      );
    }
  } else {
    report.gaps.push(
      `${tag}: NO meeting time or room in the syllabus — no class blocks emitted. ` +
        `Fill courses.json -> ${c.code}.meeting and re-run.`
    );
  }

  // assessments
  for (const a of c.assessments) {
    const tentative = a.confidence !== 'confirmed';
    const inClass = a.in_class && c.meeting;
    let start;
    let end;
    if (a.start && a.end) {
      start = stampFmt(a.due, a.start);
      end = stampFmt(a.due, a.end);
    } else if (inClass) {
      start = stampFmt(a.due, c.meeting.start);
      end = stampFmt(a.due, c.meeting.end);
    } else {
      const t = cfg.default_due_time;
      start = stampFmt(a.due, shift(t, -30));
      end = stampFmt(a.due, t);
    }
    const isBig = a.type === 'exam' || a.type === 'project';
    vevent({
      uid: a.id,
      summary: `${tentative ? '[TENTATIVE] ' : ''}${c.code}: ${a.title}${
        a.points ? ` (${a.points} pts)` : ''
      }`,
      location: inClass ? c.meeting.location : undefined,
      start,
      end,
      description:
        [
          a.note,
          inClass ? 'Taken in class.' : `Due time assumed ${cfg.default_due_time} — the syllabus prints no clock time.`,
          c.policies.late ? `Late policy: ${c.policies.late}` : null,
          c.policies.ai_use ? `AI policy: ${c.policies.ai_use}` : null,
        ]
          .filter(Boolean)
          .join('\n') || undefined,
      alarmMins: isBig ? 5 * 24 * 60 : 2 * 24 * 60,
    });
    report.due.push({ course: c.code, ...a, week: weekOf(a.due), tentative });
    if (tentative) report.gaps.push(`${tag}: "${a.title}" is TENTATIVE (${a.due}) — ${a.note || 'unverified'}`);
  }

  // week-numbered plan with no dates of its own (BITM)
  if (Array.isArray(c.week_plan)) {
    for (const w of c.week_plan) {
      if (!w.milestone) continue;
      const span = weekSpan(w.week);
      vevent({
        uid: `${tag}-wk${w.week}`,
        summary: `[TENTATIVE] ${c.code} week ${w.week}: ${w.topic}`,
        allDayStart: span.start,
        allDayEnd: span.end,
        description:
          `Week ${w.week} of the syllabus grid, anchored to the registrar first day of classes ` +
          `(${cfg.registrar.classes_begin}). The syllabus prints no dates and calls the pace temporary; ` +
          `Fall Break sits in week 7, so the real date is likely LATER than this. Confirm on Canvas.`,
        alarmMins: 7 * 24 * 60,
      });
    }
    report.gaps.push(
      `${tag}: week 1-15 grid has no dates of its own; ${c.week_plan.filter((w) => w.milestone).length} exam weeks ` +
        `emitted as TENTATIVE all-day spans anchored to ${cfg.registrar.classes_begin}.`
    );
  }
}

put('END:VCALENDAR');

/* ---------- conflict + workload report ---------- */

// same-day collisions between graded items
const byDate = new Map();
for (const a of report.due) {
  if (!byDate.has(a.due)) byDate.set(a.due, []);
  byDate.get(a.due).push(a);
}
for (const [date, items] of [...byDate].sort()) {
  if (items.length > 1) {
    report.conflicts.push(`${date} (week ${items[0].week}): ${items.map((i) => `${i.course} ${i.title}`).join('  +  ')}`);
  }
}

// heaviest weeks by points at stake
const byWeek = new Map();
for (const a of report.due) byWeek.set(a.week, (byWeek.get(a.week) || 0) + (a.points || 0));

const W = (s, n) => String(s).padEnd(n);
const out = [];
out.push('Fall 2026 — SHU course calendar');
out.push(`Semester: ${R.classes_begin} → ${R.last_day_of_classes}   Finals: ${R.final_exam_period.start} → ${R.final_exam_period.end}`);
out.push('');
out.push('CLASS BLOCKS');
for (const l of report.classBlocks) out.push('  ' + l);
out.push('');
out.push('GRADED CALENDAR');
out.push(`  ${W('DATE', 12)}${W('WK', 4)}${W('COURSE', 10)}${W('PTS', 6)}TITLE`);
for (const a of [...report.due].sort((x, y) => x.due.localeCompare(y.due))) {
  out.push(
    `  ${W(a.due, 12)}${W(a.week, 4)}${W(a.course, 10)}${W(a.points || '-', 6)}${a.tentative ? '[T] ' : ''}${a.title}`
  );
}
out.push('');
out.push('POINTS AT STAKE BY WEEK (ECON is out of 1000; BITM has no dated items yet)');
for (const [w, pts] of [...byWeek].sort((a, b) => b[1] - a[1]).slice(0, 6)) {
  const s = weekSpan(w);
  out.push(`  week ${W(w, 4)}${s.start} → ${s.end}   ${pts} pts   ${'#'.repeat(Math.round(pts / 15))}`);
}
out.push('');
out.push('SAME-DAY COLLISIONS');
if (report.conflicts.length === 0) out.push('  none');
for (const l of report.conflicts) out.push('  ' + l);
out.push('');
out.push('OPEN GAPS — these are what the calendar cannot tell you');
for (const l of report.gaps) out.push('  - ' + l);

console.log(out.join('\n'));

if (!CHECK_ONLY) {
  writeFileSync(OUT, lines.join('\r\n') + '\r\n', 'utf8');
  console.log(`\nWrote ${OUT} (${lines.length} lines, ${lines.filter((l) => l === 'BEGIN:VEVENT').length} events)`);
} else {
  console.log('\n--check: nothing written.');
}
