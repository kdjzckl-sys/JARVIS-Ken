/**
 * The three gates that made the phone's lead count dishonest:
 *   1. a number marked bad on a live call kept coming back
 *   2. one switchboard was counted as up to seven separate calls
 *   3. a toll-free line looked identical to a direct dial
 * Scenarios run in lib/__dialQueueHarness.ts; this asserts on their results.
 */
import test, { before } from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import path from "node:path";

let R;
before(() => {
  const web = path.join(import.meta.dirname, "..");
  // shell:true — on Windows `npx` is npx.cmd and spawnSync will not find it otherwise.
  const stdout = execFileSync("npx", ["tsx", path.join("lib", "__dialQueueHarness.ts")], {
    cwd: web,
    encoding: "utf8",
    timeout: 180000,
    shell: true,
  });
  R = JSON.parse(stdout.trim().split("\n").pop());
});

test("a number marked bad on a live call leaves the queue", () => {
  assert.deepEqual(R.badExcluded, ["ok"], "phone_verified:false must cost no dial slot");
});

test("phone_verified true, or absent, stays dialable", () => {
  assert.deepEqual(R.verifiedKept, ["a", "b"]);
});

test("leads sharing a switchboard collapse to one call", () => {
  assert.equal(R.collapse.rows, 1, "one number is one call");
  assert.equal(R.collapse.shared, 2, "the others ride along rather than vanish");
});

test("distinct numbers are never collapsed", () => {
  assert.equal(R.distinctKept, 2);
});

test("dedupeByPhone:false returns the raw per-lead rows", () => {
  assert.equal(R.optOut, 2);
});

test("a page of N is N distinct CALLS, not N rows", () => {
  assert.equal(R.limitIsCalls.n, 2);
  assert.equal(R.limitIsCalls.phones, 2);
});

test("toll-free is flagged, and only toll-free", () => {
  assert.deepEqual(R.tollFreeYes, [true, true, true, true]);
  assert.deepEqual(R.tollFreeNo, [false, false, false]);
  assert.equal(R.tollFreeFlagged, true, "the flag must reach the row");
});

test("THE CHIP INVARIANT: a stage chip's count equals the rows it opens", () => {
  const r = R.stageIsAViewFilter;
  assert.equal(r.chipSourced, r.rowsSourced, "sourced chip must equal sourced rows");
  assert.equal(r.chipContacted, r.rowsContacted, "contacted chip must equal contacted rows");
  assert.equal(
    r.chipSourced + r.chipContacted,
    r.total,
    "the chips must sum to the combined work order, with nothing double-counted",
  );
});

test("a cross-stage shared number collapses ONCE, for the whole book", () => {
  const r = R.stageIsAViewFilter;
  // Two leads on one line (one Sourced, one Contacted) plus one lead on its
  // own = 2 calls, not 3. The regression this guards: the single-stage view
  // used to keep its own copy because it had no cross-stage lead to lose to.
  assert.equal(r.total, 2);
  assert.equal(r.viewIdsAreSubset, true, "a stage view can never show a lead the work order lacks");
});

test("the list is grouped by stage — the board read column by column", () => {
  // Input alternates sourced/contacted/sourced/contacted. Grouped, that must
  // come back as exactly two contiguous blocks in the pipeline's column order.
  assert.deepEqual(R.grouping.blocks, ["sourced", "contacted"]);
  assert.deepEqual(R.grouping.stages, ["sourced", "sourced", "contacted", "contacted"]);
  assert.equal(R.grouping.blocks.length, 2, "one contiguous block per stage, never more");
});

test("groupByStage:false still returns the single interleaved ranking", () => {
  // The escape hatch has to actually differ, or the option is decoration.
  assert.ok(
    R.grouping.interleavedBlocks > 2,
    "ungrouped input alternates stages, so it must produce more than two blocks",
  );
});

test("a number with an extension is dialable, not dropped", () => {
  // The regression: normalizePhone stripped every non-digit, so "845-564-2800
  // ext. 116" became 13 digits, matched no case, returned "", and buildQueue's
  // `if (!phone) continue` removed the lead from the book. Six real leads —
  // every one of them a DIRECT dial to a named person — were in that state,
  // showing a phone in deals.json and appearing nowhere in the queue.
  assert.deepEqual(R.extNormalizes, [
    "8455642800",
    "9088101811",
    "6093099307",
    "7325897250",
    "9739210990",
    "3154729127",
    "2015550123",
  ]);
  assert.deepEqual(R.extParsed, ["116", "103", "700", "101", "240", "220", "55"]);
});

test("an extension is only reported when the base number is real", () => {
  assert.deepEqual(R.extAbsent, ["", ""], "no extension on a plain or undialable number");
});

test("the extension reaches the row, and the caller can see it", () => {
  assert.deepEqual(R.extQueued, [
    { phone: "8455642800", ext: "116", display: "(845) 564-2800 x116" },
  ]);
});

test("two extensions behind one main line are two calls", () => {
  // The switchboard collapse keys on number + extension. Keyed on the number
  // alone, the two direct dials would hide behind whichever sorted first —
  // discarding the most valuable contact detail on the record.
  assert.equal(R.extNotCollapsed, 3);
});
