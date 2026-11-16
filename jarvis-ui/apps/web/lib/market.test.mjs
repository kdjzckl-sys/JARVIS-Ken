import { test } from "node:test";
import assert from "node:assert/strict";
import {
  stateOf,
  focusRank,
  leadZones,
  phoneZone,
  windowFor,
  ET,
  PT,
} from "./market.mjs";
import { sortLeads } from "./leadOrder.mjs";
import { orderDmFirst } from "./dmReach.mjs";

test("DM-first: callback due now, then callable CA, then the tiers; a 6 AM CA call sinks", () => {
  const at4pmET = new Date("2026-11-17T21:00:00Z"); // Tue 16:00 EST = 13:00 PST
  const rows = [
    { title: "NJ open", openToday: { s: "open-now" }, zones: [ET], dmReach: { pReach: 0.3 } },
    { title: "CA unknown", focus: true, zones: [PT], dmReach: { pReach: 0.05 } },
    { title: "NJ callback", callback: { status: "due-now", label: "4pm" }, zones: [ET] },
  ];
  assert.deepEqual(orderDmFirst(rows, at4pmET).map((r) => r.title), ["NJ callback", "CA unknown", "NJ open"]);
  const at9amET = new Date("2026-11-17T14:00:00Z"); // 06:00 PST
  assert.deepEqual(orderDmFirst(rows, at9amET).map((r) => r.title), ["NJ callback", "NJ open", "CA unknown"]);
});

test("stateOf: hq_state wins, codes and names both read", () => {
  assert.equal(stateOf({ hq_state: "ca" }), "CA");
  assert.equal(stateOf({ hq_state: "California" }), "CA");
  assert.equal(stateOf({ hq_state: "", notes: "x · Newark, NJ" }), "NJ");
});

test("stateOf: reads the ingest's whole 'City, ST' segment, never free text", () => {
  assert.equal(stateOf({ notes: "Escrow shop · Signal: hired ops (2026-10-01) · BMW fit 4 / signal 3 / reach 4 · Irvine, CA" }), "CA");
  // An NY firm that mentions a CA plant is NOT Californian.
  assert.equal(stateOf({ notes: "plants in Hauppauge NY and Carson CA, hardware" }), "");
  assert.equal(stateOf({ notes: "Operates in NJ, NY, CA and FL; HQ unknown" }), "");
  // Kenneth's own lowercase prose can't fake a state code.
  assert.equal(stateOf({ notes: "11/16: Called, ok" }), "");
  // His later notes after the tag don't hide it.
  assert.equal(stateOf({ notes: "a · San Diego, CA\n11/16: no answer, try Thu" }), "CA");
});

test("focusRank: CA first, everything else equal", () => {
  assert.equal(focusRank({ hq_state: "CA" }), 0);
  assert.equal(focusRank({ hq_state: "NJ" }), 1);
  assert.equal(focusRank({}), 1);
});

test("zones: HQ clock plus a Pacific phone; default ET", () => {
  assert.deepEqual(leadZones({}), [ET]);
  assert.deepEqual(leadZones({ hq_state: "CA" }), [PT]);
  assert.deepEqual(leadZones({ hq_state: "NY" }, "(415) 555-0100"), [ET, PT]);
  assert.equal(phoneZone("+1 212 555 0100"), "");
  assert.equal(phoneZone("1-949-555-0100"), PT);
});

test("windowFor: a CA lead at 9:00 AM ET is a 6 AM call and is blocked", () => {
  const at9et = new Date("2026-11-17T14:00:00Z"); // Tue 09:00 EST = 06:00 PST
  const w = windowFor([PT], at9et);
  assert.equal(w.callable, false);
  assert.match(w.reason, /Too early/);
  assert.equal(w.local, "6:00 AM PT");
  assert.equal(windowFor([ET], at9et).callable, true);
});

test("windowFor: 7:30 PM ET is closed for NJ, polite for CA", () => {
  const t = new Date("2026-11-18T00:30:00Z"); // Tue 19:30 EST = 16:30 PST
  const ca = windowFor([PT], t);
  assert.equal(ca.callable, true);
  assert.equal(ca.polite, true);
  assert.equal(windowFor([ET], t).polite, false);
});

test("windowFor: a lead on two clocks needs both open", () => {
  const t = new Date("2026-11-17T14:00:00Z"); // 9 AM ET / 6 AM PT
  assert.equal(windowFor([ET, PT], t).callable, false);
});

test("sortLeads: CA leads lead the list, above Kenneth's green flag", () => {
  const ctx = { hasPhone: () => true, attemptsOf: () => 0, rankOf: () => 0 };
  const leads = [
    { title: "NJ green", priority: "green", stage: "sourced", qual: { score: 90 }, notes: "x · Newark, NJ" },
    { title: "CA plain", priority: null, stage: "sourced", qual: { score: 10 }, notes: "x · Irvine, CA" },
    { title: "NY plain", priority: null, stage: "sourced", qual: { score: 50 }, hq_state: "NY" },
    { title: "CA red", priority: "red", stage: "sourced", qual: { score: 99 }, hq_state: "CA" },
    { title: "Dead CA", priority: null, stage: "sourced", qual: { disqualified: true }, hq_state: "CA" },
  ];
  assert.deepEqual(
    sortLeads(leads, ctx).map((l) => l.title),
    ["CA plain", "CA red", "NJ green", "NY plain", "Dead CA"],
  );
});
