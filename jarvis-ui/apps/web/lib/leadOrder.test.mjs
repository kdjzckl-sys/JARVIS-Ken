/**
 * The shared comparator. These tests exist because the bug they cover was
 * invisible: both screens rendered a plausible list, and the only way to see
 * that they disagreed was to hold them side by side.
 */
import { test } from "node:test";
import assert from "node:assert/strict";
import { compareLeads, sortLeads, priorityRankOf } from "./leadOrder.mjs";

const CTX = {
  hasPhone: () => true,
  attemptsOf: (d) => d.attempts ?? 0,
  rankOf: (d) => d.rank ?? 0,
};

function lead(over = {}) {
  return {
    title: over.title ?? "A Firm",
    stage: over.stage ?? "sourced",
    next_touch: over.next_touch ?? "",
    priority: over.priority ?? null,
    qual: { disqualified: false, score: 0, ...(over.qual ?? {}) },
    attempts: over.attempts ?? 0,
    rank: over.rank ?? 0,
  };
}

test("THE BUG: a green flag outranks a higher work-rank", () => {
  // This is exactly what the dial queue got wrong. Its old sort read attempts
  // then rank and never looked at `priority`, so the flagged lead lost.
  const flagged = lead({ title: "Flagged", priority: "green", rank: 10 });
  const computed = lead({ title: "Computed", priority: null, rank: 99 });
  const [first] = sortLeads([computed, flagged], CTX);
  assert.equal(first.title, "Flagged");
});

test("a red flag sinks below everything unflagged", () => {
  const red = lead({ title: "Red", priority: "red", rank: 99 });
  const plain = lead({ title: "Plain", priority: null, rank: 1 });
  const order = sortLeads([red, plain], CTX).map((d) => d.title);
  assert.deepEqual(order, ["Plain", "Red"]);
});

test("priority ranks green < yellow < unset < red", () => {
  assert.ok(priorityRankOf("green") < priorityRankOf("yellow"));
  assert.ok(priorityRankOf("yellow") < priorityRankOf(null));
  assert.ok(priorityRankOf(null) < priorityRankOf("red"));
  assert.equal(priorityRankOf("nonsense"), priorityRankOf(null));
});

test("disqualified sinks below even a red flag", () => {
  const dq = lead({ title: "Dead", priority: "green", qual: { disqualified: true } });
  const red = lead({ title: "Red", priority: "red" });
  assert.deepEqual(sortLeads([dq, red], CTX).map((d) => d.title), ["Red", "Dead"]);
});

test("attempts sit BELOW priority, not above it", () => {
  // The regression this guards: making the dialer honour priority by bolting it
  // on below attempts would bury a flagged-and-called-once lead under every
  // untouched cold lead in the book.
  const flaggedCalled = lead({ title: "Flagged", priority: "green", attempts: 3 });
  const freshPlain = lead({ title: "Fresh", priority: null, attempts: 0 });
  assert.deepEqual(
    sortLeads([freshPlain, flaggedCalled], CTX).map((d) => d.title),
    ["Flagged", "Fresh"],
  );
});

test("within a tier, fewer attempts still win", () => {
  const once = lead({ title: "Once", attempts: 1, rank: 50 });
  const never = lead({ title: "Never", attempts: 0, rank: 50 });
  assert.deepEqual(sortLeads([once, never], CTX).map((d) => d.title), ["Never", "Once"]);
});

test("qual score leads at sourced/contacted only", () => {
  const hi = lead({ title: "Hi", stage: "contacted", qual: { score: 80 }, rank: 1 });
  const lo = lead({ title: "Lo", stage: "sourced", qual: { score: 20 }, rank: 90 });
  assert.deepEqual(sortLeads([lo, hi], CTX).map((d) => d.title), ["Hi", "Lo"]);

  // Past contacted the work-rank leads instead — a live deal's urgency beats
  // raw buyer-fit, and comparing a proposal's score to a sourced lead's is
  // comparing two different measurements.
  const late = lead({ title: "Late", stage: "proposal", qual: { score: 10 }, rank: 90 });
  const early = lead({ title: "Early", stage: "proposal", qual: { score: 80 }, rank: 1 });
  assert.deepEqual(sortLeads([early, late], CTX).map((d) => d.title), ["Late", "Early"]);
});

test("order is stable across reloads: title breaks a total tie", () => {
  const rows = [lead({ title: "Zeta" }), lead({ title: "Alpha" }), lead({ title: "Mid" })];
  assert.deepEqual(sortLeads(rows, CTX).map((d) => d.title), ["Alpha", "Mid", "Zeta"]);
  // Twice, from a different input order — same answer.
  assert.deepEqual(sortLeads([...rows].reverse(), CTX).map((d) => d.title), ["Alpha", "Mid", "Zeta"]);
});

test("next_touch breaks a tie before the title does", () => {
  const soon = lead({ title: "Zeta", next_touch: "2026-01-01" });
  const later = lead({ title: "Alpha", next_touch: "2026-09-01" });
  const none = lead({ title: "Beta" });
  assert.deepEqual(
    sortLeads([none, later, soon], CTX).map((d) => d.title),
    ["Zeta", "Alpha", "Beta"],
  );
});

test("sortLeads never mutates its input", () => {
  const rows = [lead({ title: "B" }), lead({ title: "A" })];
  const before = rows.map((d) => d.title);
  sortLeads(rows, CTX);
  assert.deepEqual(rows.map((d) => d.title), before);
});

test("BOARD PARITY: with attempts zeroed, both surfaces produce one order", () => {
  // The board passes attemptsOf: () => 0. The dial lane passes real attempts.
  // With today's log (one call ever) they are the same function on the same
  // data, which is the whole claim being made to Kenneth — assert it rather
  // than assume it.
  const book = [
    lead({ title: "Red One", priority: "red", rank: 90, qual: { score: 90 } }),
    lead({ title: "Green One", priority: "green", rank: 5, qual: { score: 5 } }),
    lead({ title: "Plain High", rank: 70, qual: { score: 70 } }),
    lead({ title: "Plain Low", rank: 10, qual: { score: 10 } }),
  ];
  const boardCtx = { hasPhone: () => true, attemptsOf: () => 0, rankOf: (d) => d.rank };
  const dialCtx = { hasPhone: () => true, attemptsOf: (d) => d.attempts ?? 0, rankOf: (d) => d.rank };
  assert.deepEqual(
    sortLeads(book, boardCtx).map((d) => d.title),
    sortLeads(book, dialCtx).map((d) => d.title),
  );
  assert.deepEqual(sortLeads(book, dialCtx).map((d) => d.title), [
    "Green One",
    "Plain High",
    "Plain Low",
    "Red One",
  ]);
});

test("the comparator is a valid total order (antisymmetric)", () => {
  const a = lead({ title: "A", priority: "green", rank: 3 });
  const b = lead({ title: "B", rank: 9 });
  assert.equal(Math.sign(compareLeads(a, b, CTX)), -Math.sign(compareLeads(b, a, CTX)));
  assert.equal(compareLeads(a, a, CTX), 0);
});
