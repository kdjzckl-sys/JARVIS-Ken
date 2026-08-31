/**
 * The shared pipeline metrics. The tests that matter here are the two that pin
 * the LABEL problem: these numbers count the whole book, and the dial queue
 * counts a strict subset. A test that let them look interchangeable would be
 * worse than none.
 */
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { pipelineStats } from "./pipelineStats.mjs";

const CONFIG = {
  stages: [
    { key: "sourced" },
    { key: "contacted" },
    { key: "replied" },
    { key: "meeting" },
    { key: "proposal" },
    { key: "won", terminal: "won" },
    { key: "lost", terminal: "lost" },
  ],
};

const TODAY = "2026-08-30";

function d(over = {}) {
  return {
    stage: over.stage ?? "sourced",
    next_touch: over.next_touch ?? "",
    priority: over.priority ?? null,
    acv: over.acv ?? null,
    qual: { disqualified: false, band: "cold", ...(over.qual ?? {}) },
  };
}

test("terminal stages and disqualified leads are not open", () => {
  const file = {
    deals: [
      d(),
      d({ stage: "won" }),
      d({ stage: "lost" }),
      d({ qual: { disqualified: true } }),
    ],
  };
  const s = pipelineStats(file, CONFIG, TODAY);
  assert.equal(s.open, 1);
  assert.equal(s.total, 4, "total counts everything, open does not");
});

test("`terminal` is read for truthiness — StageDef types it as a string", () => {
  // A boolean check would have been fine; a `=== true` check would have made
  // won/lost count as open and quietly inflated the pipeline.
  const s = pipelineStats({ deals: [d({ stage: "won" })] }, CONFIG, TODAY);
  assert.equal(s.open, 0);
});

test("overdue is strictly before today; due-today is its own bucket", () => {
  const file = {
    deals: [
      d({ next_touch: "2026-08-29" }),
      d({ next_touch: TODAY }),
      d({ next_touch: "2026-09-05" }),
      d({ next_touch: "" }),
    ],
  };
  const s = pipelineStats(file, CONFIG, TODAY);
  assert.equal(s.overdue, 1);
  assert.equal(s.dueToday, 1);
});

test("today is a PARAMETER — the count cannot drift onto a UTC day", () => {
  // The dial lane has already lost a day to a timestamp built from two clocks.
  const file = { deals: [d({ next_touch: "2026-08-30" })] };
  assert.equal(pipelineStats(file, CONFIG, "2026-08-30").overdue, 0);
  assert.equal(pipelineStats(file, CONFIG, "2026-08-31").overdue, 1);
});

test("acv sums only open deals, and a null acv is not a zero-crash", () => {
  const file = {
    deals: [d({ acv: 1000 }), d({ acv: null }), d({ stage: "won", acv: 9_000_000 })],
  };
  assert.equal(pipelineStats(file, CONFIG, TODAY).pipelineAcv, 1000);
});

test("an empty book reads as zeros, never NaN", () => {
  const s = pipelineStats({ deals: [] }, CONFIG, TODAY);
  for (const [k, v] of Object.entries(s)) {
    assert.equal(Number.isFinite(v), true, `${k} is not finite`);
    assert.equal(v, 0);
  }
  assert.deepEqual(pipelineStats(undefined, CONFIG, TODAY).open, 0);
});

test("LIVE: `open` is much larger than the dial queue, and that is correct", () => {
  // The trap this guards is a screen printing both numbers unlabelled. `open`
  // counts leads with no phone at all; the work order does not. board.md
  // already reports 754 sourced against a dial view that opens 451.
  let file;
  try {
    file = JSON.parse(
      readFileSync(
        new URL("../../../../areas/auctus/lambo/deals.json", import.meta.url),
        "utf8",
      ),
    );
  } catch {
    return; // not running in the vault — the pure tests above still stand
  }
  const s = pipelineStats(file, CONFIG, TODAY);
  assert.ok(s.total > 900, `expected the real book, got ${s.total}`);
  assert.ok(s.open > 0);
  assert.ok(s.open <= s.total);
  const withPhone = file.deals.filter((x) => x.channels && x.channels.phone).length;
  assert.ok(
    s.open > withPhone,
    "open must exceed the phone-holding subset — if it ever does not, the " +
      "two numbers have converged and the labels need re-checking",
  );
});
