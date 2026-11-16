import { test } from "node:test";
import assert from "node:assert/strict";
import { lineTypeOf, dealLineInput, segmentOf, outcomeOf, buildModel, scoreLead, orderDmFirst, dmTier } from "./dmReach.mjs";

const NOON_TUE = { min: 11 * 60, weekday: 2 };
const empty = buildModel([], null);
const lead = (x = {}) => ({ title: "Acme Realty", subtitle: "Pat Doe · Broker", notes: "", phoneConfidence: "unverified", phoneExt: "", tollFree: false, sharesNumberWith: [], ...x });

test("line type: the structural fact the priors encode", () => {
  assert.equal(lineTypeOf({ tollFree: true }), "toll-free");
  assert.equal(lineTypeOf({ shared: true, ext: true }), "shared");
  assert.equal(lineTypeOf({ ext: true }), "extension");
  assert.equal(lineTypeOf({ notes: "Phone is the DIRECT tel: link on Spiciarich's own card" }), "direct");
  assert.equal(lineTypeOf({ notes: "main line only", confidence: "direct" }), "main-line");
  assert.equal(lineTypeOf({ confidence: "direct" }), "verified");
  assert.equal(lineTypeOf({}), "unverified");
  assert.equal(dealLineInput({ channels: { phone: "845-564-2800 ext. 116" } }).ext, true);
  assert.equal(dealLineInput({ channels: { phone: "800-555-1212" } }).tollFree, true);
});

test("segments mirror mine.py", () => {
  assert.equal(segmentOf("Monarch Title Agency"), "title");
  assert.equal(segmentOf("Blue Wolf Capital Partners"), "ib-pe-vc");
  assert.equal(segmentOf("Silvera Realty Co"), "re-brokerage");
  assert.equal(segmentOf("Bathhouse"), "other");
});

test("tape outcomes", () => {
  assert.equal(outcomeOf({ disposition: "gatekeeper", gk_outcome: "passed" }), "dm");
  assert.equal(outcomeOf({ disposition: "gatekeeper", gk_outcome: "deflect-email" }), "gk");
  assert.equal(outcomeOf({ disposition: "voicemail" }), "none");
  assert.equal(outcomeOf({ disposition: "bad-number" }), null);
});

test("with no tape, priors order the lines: direct beats main line beats a shared switchboard", () => {
  const d = scoreLead(lead({ notes: "direct dial 201-555-0100" }), empty, NOON_TUE);
  const m = scoreLead(lead({ phoneConfidence: "main-line" }), empty, NOON_TUE);
  const s = scoreLead(lead({ sharesNumberWith: ["Other Firm"] }), empty, NOON_TUE);
  assert.ok(d.pDm > m.pDm && m.pDm > s.pDm);
  assert.ok(d.pReach > m.pReach);
  assert.equal(d.basis, "prior");
});

test("the lead's own tape moves it, both ways", () => {
  const rows = [
    { company: "Acme Realty", disposition: "gatekeeper", gk_outcome: "blocked", evidence: "gk shut it down" },
    { company: "Beta Homes", disposition: "voicemail", evidence: "left it on Ted's voicemail" },
  ];
  const model = buildModel(rows, () => ({ line: "unverified", segment: "re-brokerage" }));
  const base = scoreLead(lead({ title: "Gamma Realty" }), model, NOON_TUE).pDm;
  assert.ok(scoreLead(lead(), model, NOON_TUE).pDm < base, "a gatekeeper here lowers it");
  assert.ok(scoreLead(lead({ title: "Beta Homes" }), model, NOON_TUE).pDm > base, "the DM's own voicemail raises it");
});

test("observed counts take over from the prior as the tape grows", () => {
  const rows = Array.from({ length: 30 }, (_, i) => ({ company: `Firm ${i}`, disposition: "gatekeeper", gk_outcome: "blocked" }));
  const model = buildModel(rows, () => ({ line: "direct", segment: "other" }));
  const r = scoreLead(lead({ title: "New Firm", notes: "direct line" }), model, NOON_TUE);
  assert.equal(r.basis, "observed");
  assert.ok(r.pDm < 0.4, `30 gatekeepers on direct lines must pull the 80% prior down, got ${r.pDm}`);
});

test("a callback due now leads the DM-first list", () => {
  const rows = [
    { ...lead({ title: "A", notes: "direct line" }), openToday: { s: "open-now" } },
    { ...lead({ title: "B", phoneConfidence: "main-line" }), callback: { status: "due-now", label: "at 4pm" } },
    { ...lead({ title: "C" }), openToday: { s: "closed-today" } },
  ].map((r) => ({ ...r, dmReach: scoreLead(r, empty, NOON_TUE) }));
  assert.deepEqual(orderDmFirst(rows).map((r) => r.title), ["B", "A", "C"]);
  assert.equal(dmTier(rows[2]), 5);
});

test("probabilities stay in bounds however many factors stack", () => {
  const model = buildModel([{ company: "Acme Realty", disposition: "conversation" }], () => ({ line: "direct", segment: "re-brokerage" }));
  const r = scoreLead({ ...lead({ notes: "direct line" }), callback: { status: "due-now", label: "now" } }, model, { min: 20 * 60, weekday: 6 });
  assert.ok(r.pDm <= 0.95 && r.pAnswer <= 0.95 && r.pReach > 0);
});
