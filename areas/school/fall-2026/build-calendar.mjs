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

/* ---------- date helpers (civil-date math only, no Date-arithmetic traps) ---------- */

const DAY_CODES = ['SU', 'MO', 'TU', 'WE', 'TH', 'FR', 'SA'];
const DAY_NAMES = { SU: 'Sun', MO: 'Mon', TU: 'Tue', WE: 'Wed', TH: 'Thu', FR: 'Fri', SA: 'Sat' };

/** Parse YYYY-MM-DD as UTC noon so DST can never shift the calendar day. */
function d(iso) {
  const [y, m, day] = iso.split('-').map(Number);
  return new Date(Date.UTC(y, m - 1, day, 12));
}
const iso = (dt) => dt.toISOString().slice(0, 10);
const addDays = (dt, n) => new Date(dt.getTime() + n * 86400000);
const dayCode = (dt) => DAY_CODES[dt.getUTCDay()];
const dowName = (isoStr) => DAY_NAMES[dayCode(d(isoStr))];

function range(fromIso, toIso) {
  const out = [];
  for (let x = d(fromIso), end = d(toIso); x <= end; x = addDays(x, 1)) out.push(x);
  return out;
}
function weekSpan(n) {
  const start = addDays(d(cfg.registrar.classes_begin), (n - 1) * 7);
  return { start: iso(start), end: iso(addDays(start, 6)) };
}
const hhmm = (t) => t.replace(':', '') + '00';
const stampFmt = (dtIso, time) => dtIso.replace(/-/g, '') + 'T' + hhmm(time);
const toMin = (t) => {
  const [h, m] = t.split(':').map(Number);
  return h * 60 + m;
};
/** Add minutes to HH:MM. Throws rather than silently wrapping past midnight. */
function shift(time, mins) {
  const t = toMin(time) + mins;
  if (t < 0 || t >= 1440) throw new Error(`time ${time} ${mins >= 0 ? '+' : ''}${mins}m crosses midnight`);
  return String(Math.floor(t / 60)).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0');
}
/** Half-open interval overlap: touching edges (13:45 / 13:45) do NOT count. */
const overlaps = (aS, aE, bS, bE) => toMin(aS) < toMin(bE) && toMin(bS) < toMin(aE);

/* ---------- the no-class days every course inherits ---------- */

const CLOSED = new Set([
  ...range(cfg.registrar.fall_break.start, cfg.registrar.fall_break.end).map(iso),
  ...range(cfg.registrar.thanksgiving_recess.start, cfg.registrar.thanksgiving_recess.end).map(iso),
]);

/** All dates a pattern would land on, before break removal. */
function patternDates(meeting) {
  const days = new Set(meeting.days);
  return range(cfg.registrar.classes_begin, cfg.registrar.last_day_of_classes)
    .filter((x) => days.has(dayCode(x)))
    .map(iso);
}
/** Actual meeting dates, break days removed. */
const meetingDates = (meeting) => (meeting ? patternDates(meeting).filter((x) => !CLOSED.has(x)) : []);
const cancelledDates = (meeting) => (meeting ? patternDates(meeting).filter((x) => CLOSED.has(x)) : []);

/* ---------- ICS emitter ---------- */

const esc = (s) =>
  String(s).replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\r?\n/g, '\\n');

/** RFC 5545 folding, counted in UTF-8 octets rather than JS chars. */
function fold(line) {
  const bytes = Buffer.from(line, 'utf8');
  if (bytes.length <= 75) return line;
  const out = [];
  let i = 0;
  let limit = 75;
  while (i < bytes.length) {
    let take = Math.min(limit, bytes.length - i);
    while (take > 0 && i + take < bytes.length && (bytes[i + take] & 0xc0) === 0x80) take--;
    out.push(bytes.slice(i, i + take).toString('utf8'));
    i += take;
    limit = 74; // continuation lines carry a leading space
  }
  return out.join('\r\n ');
}

const DTSTAMP = '20260830T000000Z'; // fixed: the build must be byte-reproducible
const lines = [];
const put = (s) => lines.push(fold(s));

function vevent({ uid, summary, description, location, start, end, allDayStart, allDayEnd, alarmMins, rrule, exdates }) {
  put('BEGIN:VEVENT');
  put(`UID:${uid}@fall2026.jarvis.local`);
  put(`DTSTAMP:${DTSTAMP}`);
  if (allDayStart) {
    put(`DTSTART;VALUE=DATE:${allDayStart.replace(/-/g, '')}`);
    put(`DTEND;VALUE=DATE:${iso(addDays(d(allDayEnd), 1)).replace(/-/g, '')}`); // DTEND is exclusive
  } else {
    put(`DTSTART;TZID=${TZ}:${start}`);
    put(`DTEND;TZID=${TZ}:${end}`);
  }
  if (rrule) put(rrule);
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
put('BEGIN:VTIMEZONE'); // America/New_York, US rules in force for 2026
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
for (const [uid, summary, s, e] of [
  ['reg-classes-begin', 'Classes begin — Fall 2026', R.classes_begin, R.classes_begin],
  ['reg-add-drop', 'Add/Drop deadline', R.add_drop_deadline, R.add_drop_deadline],
  ['reg-fall-break', 'Fall Break — no classes', R.fall_break.start, R.fall_break.end],
  ['reg-thanksgiving', 'Thanksgiving recess — University closed', R.thanksgiving_recess.start, R.thanksgiving_recess.end],
  ['reg-last-day', 'Last day of classes', R.last_day_of_classes, R.last_day_of_classes],
  ['reg-reading-day', 'Reading day', R.reading_day, R.reading_day],
  ['reg-finals', 'Final exam period', R.final_exam_period.start, R.final_exam_period.end],
]) {
  vevent({ uid, summary, allDayStart: s, allDayEnd: e, description: 'Source: SHU registrar academic calendar (confirmed).' });
}

/* ---------- per-course ---------- */

const report = { classBlocks: [], sessions: [], due: [], gaps: [], conflicts: [], sameDay: [], pending: [] };

for (const c of cfg.courses) {
  const tag = c.section ? `${c.code}-${c.section}` : c.code;
  const dates = meetingDates(c.meeting);
  const skipped = cancelledDates(c.meeting);

  // an enrollment the registrar has not processed — loud, regardless of how much else is known
  if (c.registration_status === 'pending') {
    report.pending.push(
      `${tag} — ${c.title}: ENROLLMENT NOT ON FILE with the registrar.` +
        (c.meeting
          ? ' Meeting blocks ARE on the calendar (from the section listing), but showing up is not the same as being registered.'
          : ' No meeting pattern — nothing emitted to the calendar.') +
        (c._course_identity_note ? ' COURSE CODE UNCONFIRMED — see _course_identity_note in courses.json.' : '') +
        (c._superseded ? ` Replaces ${c._superseded.code}-${c._superseded.section}, which is NOT emitted.` : '')
    );
  }

  // resolve week_plan week N -> the Nth real meeting date (schedule_mode: "sessions")
  const sessionMap = new Map();
  if (Array.isArray(c.week_plan) && c.schedule_mode === 'sessions') {
    for (const w of c.week_plan) {
      const date = dates[w.week - 1] || null; // null = week overflows the semester
      sessionMap.set(w.week, date);
      report.sessions.push({ course: c.code, week: w.week, date, topic: w.topic, milestone: !!w.milestone });
    }
  }

  /* recurring class meetings */
  if (c.meeting) {
    if (dates.length === 0) {
      report.gaps.push(`${tag}: meeting pattern yields zero dates — check days/registrar range.`);
    } else {
      const planLines = [...sessionMap]
        .filter(([, date]) => date)
        .map(([w, date]) => `  wk ${String(w).padStart(2)}  ${date}  ${c.week_plan.find((x) => x.week === w).topic}`);
      vevent({
        uid: `${tag}-class`,
        summary: `${c.code} — ${c.title}`,
        location: c.meeting.location || undefined,
        start: stampFmt(dates[0], c.meeting.start),
        end: stampFmt(dates[0], c.meeting.end),
        rrule: `RRULE:FREQ=WEEKLY;BYDAY=${c.meeting.days.join(',')};UNTIL=${dates[dates.length - 1].replace(/-/g, '')}T235959Z`,
        exdates: skipped.map((x) => stampFmt(x, c.meeting.start)),
        description:
          `${c.instructor.name}${c.instructor.email ? ` <${c.instructor.email}>` : ''}\n` +
          (c.office_hours
            ? `Office hours: ${c.office_hours.days.map((x) => DAY_NAMES[x]).join('/')} ${c.office_hours.start}-${c.office_hours.end}` +
              (c.office_hours.note ? ` (${c.office_hours.note})` : '') +
              '\n'
            : '') +
          `${dates.length} meetings. Break days already excluded.` +
          (c.syllabus === null ? '\nNO SYLLABUS ON FILE — graded dates unknown for this course.' : '') +
          (c.meeting.location ? '' : '\nROOM UNKNOWN — not printed in the syllabus.') +
          (planLines.length ? `\n\nSession plan:\n${planLines.join('\n')}` : ''),
        alarmMins: 15,
      });
      report.classBlocks.push(
        `${tag}: ${dates.length} meetings, ${dates[0]} → ${dates[dates.length - 1]}` +
          (skipped.length ? ` (${skipped.length} cancelled for breaks: ${skipped.join(', ')})` : '') +
          (c.meeting.location ? ` @ ${c.meeting.location}` : ' @ ROOM UNKNOWN')
      );
      if (!c.meeting.location) report.gaps.push(`${tag}: room unknown — the syllabus prints none. Get it from PirateNet.`);
    }
  } else {
    report.gaps.push(`${tag}: NO meeting pattern — no class blocks emitted. Fill courses.json -> ${c.code}.meeting and re-run.`);
  }

  /* assessments */
  for (const a of c.assessments || []) {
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
      start = stampFmt(a.due, shift(cfg.default_due_time, -30));
      end = stampFmt(a.due, cfg.default_due_time);
    }
    const isBig = a.type === 'exam' || a.type === 'project';
    vevent({
      uid: a.id,
      summary: `${tentative ? '[TENTATIVE] ' : ''}${c.code}: ${a.title}${a.points ? ` (${a.points} pts)` : ''}`,
      location: inClass ? c.meeting.location || undefined : undefined,
      start,
      end,
      description:
        [
          a.note,
          inClass ? 'Taken in class.' : a.start ? null : `Due time assumed ${cfg.default_due_time} — the syllabus prints no clock time.`,
          c.policies?.late ? `Late policy: ${c.policies.late}` : null,
          c.policies?.ai_use ? `AI policy: ${c.policies.ai_use}` : null,
        ]
          .filter(Boolean)
          .join('\n') || undefined,
      alarmMins: isBig ? 5 * 24 * 60 : 2 * 24 * 60,
    });
    report.due.push({
      course: c.code,
      ...a,
      tentative,
      startT: a.start || (inClass ? c.meeting.start : cfg.default_due_time),
      endT: a.end || (inClass ? c.meeting.end : cfg.default_due_time),
    });
    if (tentative) report.gaps.push(`${tag}: "${a.title}" is TENTATIVE (${a.due}) — ${a.note || 'unverified'}`);
  }

  /* milestone weeks that are not already covered by a dated assessment */
  for (const w of c.week_plan || []) {
    if (!w.milestone || w.assessment_id) continue;
    const date = sessionMap.get(w.week);
    if (date && c.meeting) {
      vevent({
        uid: `${tag}-wk${w.week}`,
        summary: `[TENTATIVE] ${c.code} week ${w.week}: ${w.topic}`,
        location: c.meeting.location || undefined,
        start: stampFmt(date, c.meeting.start),
        end: stampFmt(date, c.meeting.end),
        description:
          `Session ${w.week} of ${c.week_plan.length}, resolved to the ${w.week}th real meeting date. ` +
          `The syllabus prints no dates and calls the pace "temporary" — confirm on Canvas before relying on this.`,
        alarmMins: 5 * 24 * 60,
      });
      report.gaps.push(`${tag}: week ${w.week} ("${w.topic}") placed on ${date} (${dowName(date)}) by session count — TENTATIVE, the syllabus calls the pace temporary.`);
    } else {
      const span = weekSpan(w.week);
      vevent({
        uid: `${tag}-wk${w.week}`,
        summary: `[TENTATIVE] ${c.code} week ${w.week}: ${w.topic}`,
        allDayStart: span.start,
        allDayEnd: span.end,
        description: 'No meeting date could be resolved for this week — placed on the calendar-week span instead.',
        alarmMins: 7 * 24 * 60,
      });
      report.gaps.push(`${tag}: week ${w.week} has no resolvable meeting date; emitted as a calendar-week span.`);
    }
  }
}

put('END:VCALENDAR');

/* ---------- conflict detection ---------- */

// pattern-level: class vs class, and class vs the OTHER course's office hours
for (let i = 0; i < cfg.courses.length; i++) {
  for (let j = 0; j < cfg.courses.length; j++) {
    const a = cfg.courses[i];
    const b = cfg.courses[j];
    if (i === j) continue;
    if (i < j && a.meeting && b.meeting) {
      const shared = a.meeting.days.filter((x) => b.meeting.days.includes(x));
      if (shared.length && overlaps(a.meeting.start, a.meeting.end, b.meeting.start, b.meeting.end)) {
        report.conflicts.push(
          `HARD — ${a.code} (${a.meeting.start}-${a.meeting.end}) vs ${b.code} (${b.meeting.start}-${b.meeting.end}) on ${shared.map((s) => DAY_NAMES[s]).join('/')}`
        );
      }
    }
    if (b.office_hours && a.meeting) {
      const shared = a.meeting.days.filter((x) => b.office_hours.days.includes(x));
      if (shared.length && overlaps(a.meeting.start, a.meeting.end, b.office_hours.start, b.office_hours.end)) {
        report.conflicts.push(
          `OFFICE HOURS — ${b.code} office hours (${shared.map((s) => DAY_NAMES[s]).join('/')} ${b.office_hours.start}-${b.office_hours.end}) are unreachable: ${a.code} meets ${a.meeting.start}-${a.meeting.end} on ${shared.map((s) => DAY_NAMES[s]).join('/')}. Appointment only.`
        );
      }
    }
  }
}

// date-level: a graded item landing on a day that already has class, and same-day pileups
const classDatesByCourse = new Map(cfg.courses.map((c) => [c.code, new Set(meetingDates(c.meeting))]));
const byDate = new Map();
for (const a of report.due) {
  if (!byDate.has(a.due)) byDate.set(a.due, []);
  byDate.get(a.due).push(a);
}
for (const [date, items] of [...byDate].sort()) {
  const alsoClass = cfg.courses.filter((c) => classDatesByCourse.get(c.code).has(date) && !items.some((i) => i.course === c.code && i.in_class));
  if (items.length > 1 || alsoClass.length) {
    report.sameDay.push(
      `${date} (${dowName(date)}): ` +
        items.map((i) => `${i.course} ${i.title}${i.points ? ` [${i.points}pts]` : ''}`).join('  +  ') +
        (alsoClass.length ? `  ||  also in class: ${alsoClass.map((c) => `${c.code} ${c.meeting.start}-${c.meeting.end}`).join(', ')}` : '')
    );
  }
}

/* ---------- report ---------- */

const W = (s, n) => String(s).padEnd(n);
const out = [];
out.push('Fall 2026 — SHU course calendar');
out.push(`Semester: ${R.classes_begin} → ${R.last_day_of_classes}   Finals: ${R.final_exam_period.start} → ${R.final_exam_period.end}`);
out.push('');
if (report.pending.length) {
  out.push('!! REGISTRATION PENDING — THIS CALENDAR IS INCOMPLETE');
  for (const l of report.pending) out.push('  ' + l);
  const daysLeft = Math.round((d(R.add_drop_deadline) - d(iso(new Date()))) / 86400000);
  out.push(
    `  Add/Drop closes ${R.add_drop_deadline} (${dowName(R.add_drop_deadline)})` +
      (Number.isFinite(daysLeft) ? ` — ${daysLeft} day(s) from today.` : '.') +
      ' An unprocessed swap past that date is the schedule you keep.'
  );
  out.push('');
}
out.push('CLASS BLOCKS');
for (const l of report.classBlocks) out.push('  ' + l);
out.push('');
if (report.sessions.length) {
  out.push('SESSION PLAN (week N = Nth real meeting)');
  for (const s of report.sessions) {
    out.push(`  ${W(s.course, 10)}wk ${W(s.week, 4)}${W(s.date ? `${s.date} ${dowName(s.date)}` : 'NO SESSION', 18)}${s.milestone ? '* ' : '  '}${s.topic}`);
  }
  out.push('');
}
out.push('GRADED CALENDAR');
out.push(`  ${W('DATE', 12)}${W('DAY', 5)}${W('COURSE', 10)}${W('PTS', 6)}TITLE`);
for (const a of [...report.due].sort((x, y) => x.due.localeCompare(y.due) || x.course.localeCompare(y.course))) {
  out.push(`  ${W(a.due, 12)}${W(dowName(a.due), 5)}${W(a.course, 10)}${W(a.points || '-', 6)}${a.tentative ? '[T] ' : ''}${a.title}`);
}
out.push('');
out.push('CONFLICTS');
if (!report.conflicts.length) out.push('  none');
for (const l of report.conflicts) out.push('  ' + l);
out.push('');
out.push('SAME-DAY LOAD');
if (!report.sameDay.length) out.push('  none');
for (const l of report.sameDay) out.push('  ' + l);
out.push('');
out.push(`FINALS WEEK (${R.final_exam_period.start} → ${R.final_exam_period.end})`);
{
  const fin = report.due.filter((a) => a.due >= R.final_exam_period.start && a.due <= R.final_exam_period.end);
  const days = [...new Set(fin.map((a) => a.due))].sort();
  for (const day of days) {
    const items = fin.filter((a) => a.due === day).sort((x, y) => x.startT.localeCompare(y.startT));
    const certain = items.filter((i) => !i.tentative);
    out.push(`  ${day} ${dowName(day)}${items.length > 1 ? `  — ${items.length} candidate slot(s)` : ''}`);
    for (const i of items) out.push(`      ${i.startT}-${i.endT}  ${i.tentative ? '[T] ' : '[CONFIRMED] '}${i.course}  ${i.title}`);
    if (certain.length > 1) out.push(`      !! ${certain.length} CONFIRMED exams stacked on this day`);
  }
  // which courses could all land on the same day
  const byCourse = new Map();
  for (const a of fin) {
    if (!byCourse.has(a.course)) byCourse.set(a.course, new Set());
    byCourse.get(a.course).add(a.due);
  }
  const pinned = [...byCourse].filter(([, ds]) => ds.size === 1).map(([c, ds]) => `${c}→${[...ds][0]}`);
  out.push(`  Pinned to a single date: ${pinned.length ? pinned.join(', ') : 'none'}`);
  const worst = days.map((day) => [day, [...byCourse].filter(([, ds]) => ds.has(day)).length]).sort((a, b) => b[1] - a[1])[0];
  if (worst) out.push(`  Worst-case pile-up: ${worst[0]} ${dowName(worst[0])} could carry finals from ${worst[1]} of ${byCourse.size} courses.`);
}
out.push('');
out.push('OPEN GAPS — what the calendar still cannot tell you');
for (const l of report.gaps) out.push('  - ' + l);

console.log(out.join('\n'));

if (!CHECK_ONLY) {
  writeFileSync(OUT, lines.join('\r\n') + '\r\n', 'utf8');
  console.log(`\nWrote ${OUT} (${lines.length} lines, ${lines.filter((l) => l === 'BEGIN:VEVENT').length} events)`);
} else {
  console.log('\n--check: nothing written.');
}
