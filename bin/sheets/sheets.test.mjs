/**
 * Tests for the recruiting-sheet projection.
 *
 *   node --test bin/sheets/sheets.test.mjs
 *
 * The parsers themselves are covered by `jarvis-ui/apps/web/lib/*.test.mjs`.
 * What is tested here is the thin layer this lane actually adds: the contact-
 * point confidence labels, and the computed action queue.
 */

import { test } from "node:test";
import assert from "node:assert/strict";
import { extractContactPoints, summarizePoints, confidenceFor } from "./contactPoints.mjs";
import { actionQueue, peopleRows, PEOPLE_HEADERS, QUEUE_HEADERS } from "./project.mjs";

/* -------------------------------------------------------- contact points */

test("a stated, retrieved address is verified", () => {
  const pts = extractContactPoints(
    "| Source URL | published in plaintext, retrieved 2026-08-20 — email `m@navesink.com` |",
  );
  assert.equal(pts.length, 1);
  assert.equal(pts[0].confidence, "verified");
});

test("an address the file flags as a firm pattern is NEVER verified", () => {
  const pts = extractContactPoints("Email is pattern-matched from the firm format: k.lionel@evercore.com");
  assert.equal(pts[0].confidence, "pattern");
});

test("pattern beats verified on the same line — fails closed", () => {
  // "verified the pattern" is a pattern claim wearing the word verified. A
  // bounce sent in Kenneth's name costs more than one confirmation click.
  assert.equal(confidenceFor("verified the firm email pattern is first.last@"), "pattern");
});

test("an address with no provenance stays `found`, never promoted", () => {
  const pts = extractContactPoints("- someone@firm.com");
  assert.equal(pts[0].confidence, "found");
});

test("role-account and example addresses are not contact points", () => {
  const pts = extractContactPoints("no-reply@x.com info@y.com someone@example.com");
  assert.equal(pts.length, 0);
});

test("an email inside a URL is a citation, not an address", () => {
  const pts = extractContactPoints("https://site.com/staff@2x.png");
  assert.equal(pts.filter((p) => p.kind === "email").length, 0);
});

test("a phone number is only read on a line that says it is one", () => {
  assert.equal(extractContactPoints("Ref 212 555 0147 in the filing").length, 0);
  const pts = extractContactPoints("Direct phone: 212-555-0147");
  assert.equal(pts.length, 1);
  assert.equal(pts[0].kind, "phone");
});

test("the strongest confidence for a value wins, whatever order it appears in", () => {
  const pts = extractContactPoints(
    ["- a@firm.com", "a@firm.com — confirmed on the firm bio page", "- a@firm.com"].join("\n"),
  );
  assert.equal(pts.length, 1);
  assert.equal(pts[0].confidence, "verified");
});

test("summary picks the verified address over a pattern one", () => {
  const s = summarizePoints([
    { kind: "email", value: "guess@f.com", confidence: "pattern", context: "" },
    { kind: "email", value: "real@f.com", confidence: "verified", context: "" },
  ]);
  assert.equal(s.email, "real@f.com");
  assert.equal(s.emailConfidence, "verified");
  assert.equal(s.reachable, true);
});

test("a person whose only address is pattern-matched is NOT reachable", () => {
  const s = summarizePoints([{ kind: "email", value: "g@f.com", confidence: "pattern", context: "" }]);
  assert.equal(s.reachable, false);
});

/* ---------------------------------------------------------- action queue */

const role = (over = {}) => ({
  slug: "r", employer: "E", role: "R", live: true, closesDate: "2026-10-01",
  closes: "2026-10-01", daysToClose: 23, score: 85, status: "open",
  packet: "drafted", applied: "", applyUrl: "u", ...over,
});

test("the queue is sorted by close date, soonest first", () => {
  const { rows } = actionQueue(
    [
      role({ slug: "c", employer: "C", closesDate: "2026-12-01", closes: "2026-12-01" }),
      role({ slug: "a", employer: "A", closesDate: "2026-09-10", closes: "2026-09-10" }),
      role({ slug: "b", employer: "B", closesDate: "2026-10-05", closes: "2026-10-05" }),
    ],
    null,
  );
  assert.deepEqual(rows.map((r) => r[0]), ["a", "b", "c"]);
  assert.deepEqual(rows.map((r) => r[1]), [1, 2, 3]);
});

test("below the packet bar and not-live are excluded", () => {
  const { rows } = actionQueue(
    [role({ slug: "low", score: 40 }), role({ slug: "closed", live: false }), role({ slug: "keep" })],
    null,
  );
  assert.deepEqual(rows.map((r) => r[0]), ["keep"]);
});

test("A ROLLING QUALIFIER IS SURFACED, NOT DROPPED — after the dated rows", () => {
  // The sort is by close date, so an undated role can never place in it. On
  // 2026-09-08 that cost PGIM's 2027 Sophomore Externships (87 and 83, open,
  // Kenneth's exact graduation window) — qualifying on every axis except the
  // one the sort needs. Dropping them silently would reproduce the 09-07
  // failure this tab exists to catch, one column over.
  const q = actionQueue(
    [
      role({ slug: "pgim", score: 87, closesDate: "", closes: "rolling" }),
      role({ slug: "dated", score: 71 }),
    ],
    null,
  );
  assert.equal(q.dated, 1);
  assert.equal(q.rolling, 1);
  assert.deepEqual(q.rows.map((r) => r[0]), ["dated", "pgim"], "dated rows come first");
  const pgim = q.rows[1];
  assert.match(String(pgim[4]), /rolling/i);
  assert.equal(pgim[5], "", "days_left is blank, not zero - unknown is not urgent");
  assert.match(String(pgim[11]), /ROLLING/);
});

test("THE 2026-09-07 FAILURE: a qualifying role missing from the written queue is reported", () => {
  // areas/career/state.md: three roles scoring 84-86 with deadlines inside 21
  // days were sourced, scored, packeted — and left off apply-queue.md, because
  // the queue was assembled by hand. This is the mechanical check it asked for.
  const q = actionQueue(
    [role({ slug: "nyfed", employer: "Federal Reserve Bank of New York", score: 86 })],
    { items: [{ employer: "Blackstone", role: "Future Leaders" }] },
  );
  assert.equal(q.agrees, false);
  assert.equal(q.onBoardOnly.length, 1);
  assert.match(q.onBoardOnly[0], /Federal Reserve/);
});

test("an employer named differently in the two files is NOT a false alarm", () => {
  // The role file says "Deutsche Bank AG (Deutsche Bank Americas)"; the queue
  // page says "Deutsche Bank". Exact matching reported that as both a missing
  // role AND a phantom queue item — two false alarms for one tracked
  // application. A warning that cries wolf gets ignored.
  const q = actionQueue(
    [role({ employer: "Deutsche Bank AG (Deutsche Bank Americas)" })],
    { items: [{ employer: "Deutsche Bank", role: "Insight Series" }] },
  );
  assert.equal(q.agrees, true, `false alarm: ${q.onBoardOnly.join("; ")} / ${q.queueOnly.join("; ")}`);
});

test("every queue row is exactly as wide as its header", () => {
  const { rows } = actionQueue([role()], null);
  assert.equal(rows[0].length, QUEUE_HEADERS.length);
});

/* ----------------------------------------------------------- people rows */

const contact = (over = {}) => ({
  contact: {
    slug: "jane-doe", name: "Jane Doe", firm: "Evercore", role: "Analyst",
    lane: "s-and-t", priority: "high", status: "cold", sourced: "2026-09-01",
    firstTouch: "", lastTouch: "", drafts: [], sourceUrls: ["https://x"],
    gate: { whyThem: "why" }, gateComplete: true, gateMissing: [],
    ...over.contact,
  },
  points: over.points || [],
  due: { target: "2026-10-01", daysToTarget: 23, overdueDays: 0, due: false, quiet: false, ...over.due },
});

test("a people row is exactly as wide as its header, and keyed by slug", () => {
  const rows = peopleRows([contact()]);
  assert.equal(rows[0].length, PEOPLE_HEADERS.length);
  assert.equal(rows[0][0], "jane-doe");
});

test("a person with no address is marked unreachable, not left blank", () => {
  // Blank reads as "not filled in yet". This lane has 92 people who are
  // sourced, verified and genuinely uncontactable; that is a finding, and a
  // finding rendered as an empty cell is a finding nobody acts on.
  const rows = peopleRows([contact()]);
  const i = PEOPLE_HEADERS.indexOf("reachable");
  assert.match(String(rows[0][i]), /^NO/);
});
