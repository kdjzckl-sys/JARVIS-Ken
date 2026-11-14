import { test } from "node:test";
import assert from "node:assert/strict";
import {
  OPEN_UNKNOWN, openRank, parseSpans, liveStatus, fmtClock, openBadgeText, etMinutes,
} from "./openToday.mjs";
import { sortLeads } from "./leadOrder.mjs";

test("rank order: open-now < opens-later < likely < unknown < closed", () => {
  const r = (s) => openRank({ s });
  assert.ok(r("open-now") < r("opens-later"));
  assert.ok(r("opens-later") < r("likely-open"));
  assert.ok(r("likely-open") < r("unknown"));
  assert.ok(r("unknown") < r("closed-today"));
  assert.equal(r("closed-for-today"), r("closed-today"));
  assert.equal(openRank(undefined), OPEN_UNKNOWN);
  assert.equal(openRank({ s: "made-up" }), OPEN_UNKNOWN, "an unknown status fails closed to unknown");
});

test("parseSpans keeps good pieces, drops junk, clamps overnight to midnight", () => {
  assert.deepEqual(parseSpans("09:00-17:00, 18:00-20:30"), [[540, 1020], [1080, 1230]]);
  assert.deepEqual(parseSpans("9:00-17:00, junk, 25:00-26:00"), [[540, 1020]]);
  assert.deepEqual(parseSpans("18:00-02:00"), [[1080, 1440]]);
  assert.deepEqual(parseSpans(null), []);
});

test("liveStatus moves posted hours with the clock, leaves day facts alone", () => {
  const h = "09:00-17:00";
  assert.equal(liveStatus("open-now", h, 8 * 60), "opens-later");
  assert.equal(liveStatus("opens-later", h, 10 * 60), "open-now");
  assert.equal(liveStatus("open-now", h, 17 * 60), "closed-for-today", "closes AT 17:00");
  assert.equal(liveStatus("likely-open", null, 23 * 60), "likely-open");
  assert.equal(liveStatus("closed-today", null, 12 * 60), "closed-today");
  assert.equal(liveStatus("unknown", null, 12 * 60), "unknown");
});

test("badges: likely is never 'Open', closing time is the current span", () => {
  assert.equal(openBadgeText("open-now", "09:00-12:00, 13:00-17:30", 14 * 60), "Open now · closes 5:30pm");
  assert.equal(openBadgeText("opens-later", "13:00-17:00", 9 * 60), "Opens 1pm");
  assert.equal(openBadgeText("likely-open", null, 600), "Likely open (unverified)");
  assert.ok(!/^Open/.test(openBadgeText("likely-open", null, 600)));
  assert.equal(openBadgeText("closed-for-today", "09:00-17:00", 1100), "Closed today");
  assert.equal(openBadgeText("unknown", null, 600), null);
  assert.equal(fmtClock(720), "12pm");
  assert.equal(fmtClock(0), "12am");
});

test("etMinutes reads ET, not the box (EST and EDT)", () => {
  assert.equal(etMinutes(new Date("2026-11-14T17:36:00Z")), 12 * 60 + 36); // EST, UTC-5
  assert.equal(etMinutes(new Date("2026-07-01T16:05:00Z")), 12 * 60 + 5); // EDT, UTC-4
});

test("sortLeads: open-today leads first, R/Y/G then work-rank inside a tier", () => {
  const open = { "a": { s: "unknown" }, "b": { s: "likely-open" }, "c": { s: "open-now" }, "d": { s: "closed-today" } };
  const leads = [
    { id: "a", title: "A", stage: "sourced", priority: "green" },
    { id: "b", title: "B", stage: "sourced", priority: null },
    { id: "c", title: "C", stage: "sourced", priority: "red" },
    { id: "d", title: "D", stage: "sourced", priority: "green" },
    { id: "e", title: "E", stage: "sourced", priority: null, qual: { disqualified: true } },
    { id: "f", title: "F", stage: "sourced", priority: null },
  ];
  const ctx = { hasPhone: () => true, attemptsOf: () => 0, rankOf: () => 0, openRankOf: (d) => openRank(open[d.id]) };
  assert.deepEqual(sortLeads(leads, ctx).map((l) => l.id), ["c", "b", "a", "f", "d", "e"]);
  // Without the open tier the old order is untouched: R/Y/G leads.
  const { openRankOf: _drop, ...old } = ctx;
  assert.deepEqual(sortLeads(leads, old).map((l) => l.id), ["a", "d", "b", "f", "c", "e"]);
});
