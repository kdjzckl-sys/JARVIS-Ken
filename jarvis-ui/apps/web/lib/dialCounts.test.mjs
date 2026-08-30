import test from "node:test";
import assert from "node:assert/strict";
import { viewCounts } from "./dialCounts.mjs";

const rows = (...ids) => ids.map((id) => ({ id }));
const COLD = [
  { key: "sourced", cold: true, count: 502 },
  { key: "contacted", cold: true, count: 197 },
  { key: "meeting", cold: false, count: 1 },
  { key: "proposal", cold: false, count: 2 },
];

test("the untouched work order reads the eligible total", () => {
  const c = viewCounts({
    queue: rows(...Array.from({ length: 699 }, (_, i) => `d${i}`)),
    filtered: [],
    stageRows: COLD,
    totalEligible: 699,
  });
  assert.equal(c.viewTotal, 699);
  assert.equal(c.remaining, 699);
  assert.equal(c.coldTotal, 699, "502 + 197");
});

test("BUG 1: switching to a small stage can no longer go negative", () => {
  // Three logged in the 699-row work order, then tap "Meeting 1".
  const done = { a: "No answer", b: "Left voicemail", c: "Gatekeeper" };
  const c = viewCounts({ queue: rows("m1"), filtered: rows("m1"), done, stageRows: COLD });
  assert.equal(c.remaining, 1, "the meeting stage holds one uncalled row");
  assert.equal(c.loggedInView, 0, "none of the three was in this stage");
  assert.ok(c.remaining >= 0, "the old formula gave -2 here");
});

test("BUG 2: a lead that left the view is not subtracted twice", () => {
  // "Meeting booked" on d1: it moves out of the cold list, so the refetched
  // queue is already one shorter. `done` still remembers it.
  const done = { d1: "Meeting booked" };
  const afterReload = rows("d2", "d3", "d4");
  const c = viewCounts({ queue: afterReload, filtered: afterReload, done, stageRows: COLD });
  assert.equal(c.remaining, 3, "three genuinely uncalled rows remain");
  assert.equal(c.loggedInView, 0, "d1 is gone from the view; do not subtract it again");
});

test("a lead that STAYS in view after logging is subtracted exactly once", () => {
  // "No answer" leaves the lead cold, so it is still in the refetched queue.
  const done = { d1: "No answer" };
  const q = rows("d1", "d2", "d3");
  const c = viewCounts({ queue: q, filtered: q, done, stageRows: COLD });
  assert.equal(c.loggedInView, 1);
  assert.equal(c.remaining, 2);
});

test("BUG 3: a search reports what the list is actually showing", () => {
  const q = rows(...Array.from({ length: 699 }, (_, i) => `d${i}`));
  const c = viewCounts({ queue: q, filtered: rows("d4", "d9"), query: "smith", stageRows: COLD });
  assert.equal(c.searching, true);
  assert.equal(c.shown, 2, "the header must be able to say 2, not 699");
  assert.equal(c.viewTotal, 699);
});

test("whitespace is not a search", () => {
  assert.equal(viewCounts({ query: "   " }).searching, false);
});

test("BUG 4: the cold total is seeded before the first poll returns", () => {
  const c = viewCounts({ queue: rows("a"), stageRows: [], totalEligible: 699 });
  assert.equal(c.coldTotal, 699, "must not flash 0 while the chips are empty");
});

test("once the poll lands, the chips win over the seed", () => {
  const c = viewCounts({ stageRows: COLD, totalEligible: 12345 });
  assert.equal(c.coldTotal, 699, "the live chips are authoritative");
});

test("only COLD chips make up the work order", () => {
  // meeting(1) + proposal(2) are reachable but not cold — they must not inflate it.
  assert.equal(viewCounts({ stageRows: COLD }).coldTotal, 699);
});

test("an empty pipeline reads as zeros, never as a negative", () => {
  const c = viewCounts({ queue: [], filtered: [], done: { ghost: "x" }, stageRows: [] });
  assert.equal(c.remaining, 0);
  assert.equal(c.viewTotal, 0);
  assert.equal(c.coldTotal, 0);
});
