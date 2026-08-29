// @ts-check
// Run: node --test lib/day.test.mjs
//
// These assert the ONE property that matters and that the old code got wrong:
// for the last four or five hours of every ET day, the UTC date is already
// tomorrow. Every case below is pinned to a fixed instant, because a test that
// calls `new Date()` passes all afternoon and only fails after 20:00 ET — which
// is precisely the window the bug lived in and precisely why it survived so long.
//
// Two real incidents are encoded here as regression cases:
//   - the dial console's first logged call (21:00 ET Fri) filed as Saturday
//   - `getUsage()` filtering an ET-stamped log by the UTC day and reporting $0
import { test } from "node:test";
import assert from "node:assert/strict";
import { DAY_ZONE, etDay, etDaysAgo, etToday, shiftDay } from "./day.mjs";

/** The instant the dial console logged its first real call: 21:00 ET, Fri 2026-08-28. */
const FIRST_CALL = new Date("2026-08-29T01:00:47.215Z");

test("DAY_ZONE is the footprint's zone, stated not inherited", () => {
  assert.equal(DAY_ZONE, "America/New_York");
});

test("etDay disagrees with UTC exactly when the incident happened", () => {
  // The whole bug in one assertion.
  assert.equal(FIRST_CALL.toISOString().slice(0, 10), "2026-08-29");
  assert.equal(etDay(FIRST_CALL), "2026-08-28");
});

test("etDay tracks the ET midnight boundary, not the UTC one", () => {
  // EDT = UTC-4, so the ET day rolls at 04:00Z.
  assert.equal(etDay(new Date("2026-08-29T03:59:59Z")), "2026-08-28");
  assert.equal(etDay(new Date("2026-08-29T04:00:00Z")), "2026-08-29");
});

test("etDay handles EST as well as EDT", () => {
  // EST = UTC-5, so in January the ET day rolls at 05:00Z — and the divergence
  // window is an hour LONGER, i.e. the bug bit from 19:00 ET in winter.
  assert.equal(etDay(new Date("2026-01-15T02:30:00Z")), "2026-01-14");
  assert.equal(etDay(new Date("2026-01-15T04:59:59Z")), "2026-01-14");
  assert.equal(etDay(new Date("2026-01-15T05:00:00Z")), "2026-01-15");
});

test("etDay emits zero-padded ISO order", () => {
  // en-CA is chosen because its short format IS ISO-8601. Guard the assumption:
  // a single-digit month or day must not come back as "2026-1-5".
  assert.equal(etDay(new Date("2026-01-05T17:00:00Z")), "2026-01-05");
  assert.match(etDay(new Date("2026-11-09T17:00:00Z")), /^\d{4}-\d{2}-\d{2}$/);
});

test("etDay is stable at midday, where UTC and ET agree", () => {
  assert.equal(etDay(new Date("2026-08-28T16:00:00Z")), "2026-08-28");
});

test("shiftDay does calendar arithmetic, both directions", () => {
  assert.equal(shiftDay("2026-08-28", 2), "2026-08-30");
  assert.equal(shiftDay("2026-08-28", -1), "2026-08-27");
  assert.equal(shiftDay("2026-08-28", 0), "2026-08-28");
});

test("shiftDay crosses month, year and leap boundaries", () => {
  assert.equal(shiftDay("2026-08-31", 1), "2026-09-01");
  assert.equal(shiftDay("2026-12-31", 1), "2027-01-01");
  assert.equal(shiftDay("2027-01-01", -1), "2026-12-31");
  assert.equal(shiftDay("2028-02-28", 1), "2028-02-29"); // 2028 is a leap year
  assert.equal(shiftDay("2026-02-28", 1), "2026-03-01"); // 2026 is not
});

test("shiftDay survives the DST transitions it is anchored against", () => {
  // Spring forward 2026-03-08, fall back 2026-11-01. A midnight-anchored or
  // millisecond-based shift lands an hour off here and flips the date; noon
  // anchoring is what keeps these exact.
  assert.equal(shiftDay("2026-03-07", 1), "2026-03-08");
  assert.equal(shiftDay("2026-03-08", 1), "2026-03-09");
  assert.equal(shiftDay("2026-10-31", 1), "2026-11-01");
  assert.equal(shiftDay("2026-11-01", 1), "2026-11-02");
  // ...and across the boundary in one hop, which is where a 7-day cutoff sits.
  assert.equal(shiftDay("2026-11-04", -7), "2026-10-28");
});

test("shiftDay passes non-dates through instead of inventing one", () => {
  // `next_touch` is legitimately "" on plenty of deals; returning "1970-01-01"
  // for that would read as wildly overdue on every board that compares it.
  assert.equal(shiftDay("", 1), "");
  assert.equal(shiftDay("not-a-date", 1), "not-a-date");
  assert.equal(shiftDay("2026-08", 1), "2026-08");
});

test("etDaysAgo is etToday walked backwards on the calendar", () => {
  const today = etToday();
  assert.equal(etDaysAgo(0), today);
  assert.equal(etDaysAgo(7), shiftDay(today, -7));
  assert.equal(etDaysAgo(1), shiftDay(today, -1));
});

test("etToday is a well-formed day and agrees with etDay(now)", () => {
  const t = etToday();
  assert.match(t, /^\d{4}-\d{2}-\d{2}$/);
  assert.equal(t, etDay(new Date()));
});

test("regression: an ET-stamped log line matches the ET day, not the UTC one", () => {
  // This is the `getUsage()` failure, reduced. `agent-usage.log` writes local
  // (ET) timestamps; filtering with the UTC day asked for a prefix no line in
  // the file carried, so the burn gauge read $0 every evening.
  const logLine = "2026-08-28T20:25:11 agent=aston-loop status=ok cost_usd=0.9397206";
  const at = FIRST_CALL; // same evening, after the UTC roll
  assert.ok(!logLine.startsWith(at.toISOString().slice(0, 10)), "UTC day must miss");
  assert.ok(logLine.startsWith(etDay(at)), "ET day must match");
});
