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
