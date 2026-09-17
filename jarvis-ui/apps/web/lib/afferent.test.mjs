// @ts-check
// Run: node --test lib/afferent.test.mjs
//
// These tests exist to hold three lines that a refactor would otherwise erase
// silently, because nothing downstream errors when they break — it just returns
// a clean, confident, wrong number:
//
//   1. PROVENANCE. A sibling agent's verdict must never be filed as external.
//      `areas/learning/bmw/performance.jsonl` is 1,105 rows, 99.9% "measured",
//      and every label is `dyno-heuristic-gate` — bmw graded on whether dyno
//      liked the lead. It looks like the healthiest store in the fleet.
//   2. THE NEGATIVE CLASS. A dud has to be as recordable as a win. A store that
//      only keeps winners teaches that everything works.
//   3. THE SCHEMA. The row has to land in the store the miner, the trainer and
//      os/afferent.py already read. A better-shaped second store is a store
//      nobody reads.
import test, { before } from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtemp, readFile, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import {
  CALL_DISPOSITIONS,
  appendJsonlLine,
  HUMAN_ACTORS,
  RESOLVED_STAGES,
  SOURCE_CALL_DISPOSITION,
  SOURCE_STAGE_HUMAN,
  SOURCE_STAGE_PENDING,
  WINNING_DISPOSITIONS,
  buildCallRow,
  buildTransitionRow,
  jsonlLine,
  scrubContacts,
  transitionSource,
  transitionValue,
} from "./afferent.mjs";

/* ───────────────────────────── 1. provenance ─────────────────────────────── */

test("the provenance strings are the ones os/afferent.py declares", () => {
  // Retyped on both sides; a rename on either is a silent reclassification.
  assert.equal(SOURCE_CALL_DISPOSITION, "call-disposition");
  assert.equal(SOURCE_STAGE_HUMAN, "stage-advance-human");
  assert.equal(SOURCE_STAGE_PENDING, "stage-advance (pending)");
});

test("a dial disposition is external — the call happened outside this repo", () => {
  const row = buildCallRow({
    date: "2026-09-17", company: "Oxford Title Services Inc", disposition: "voicemail",
  });
  assert.equal(row.outcome_source, SOURCE_CALL_DISPOSITION);
});

test("only a human's stage move is external; everything else is a proxy", () => {
  assert.equal(transitionSource("kenneth"), SOURCE_STAGE_HUMAN);
  // The bmw bug, in one assertion: a sibling agent moving the card is this repo
  // agreeing with itself, and must never sum with a booked meeting.
  for (const actor of ["dyno", "bmw", "lambo", "reconciler", "cron", "", null, undefined]) {
    assert.equal(transitionSource(actor), SOURCE_STAGE_PENDING, `actor=${actor}`);
  }
});

test("an unknown actor fails CLOSED to proxy, never promoted by omission", () => {
  assert.equal(HUMAN_ACTORS.has("kenneth"), true);
  assert.equal(HUMAN_ACTORS.size, 1);
  assert.equal(transitionSource("kenneth-bot"), SOURCE_STAGE_PENDING);
});

/* ─────────────────────────── 2. the negative class ───────────────────────── */

test("every disposition writes a full row — there is no dud fast path", () => {
  for (const d of CALL_DISPOSITIONS) {
    const row = buildCallRow({ date: "2026-09-17", company: "Acme Realty", disposition: d });
    assert.equal(row.disposition, d);
    assert.equal(row.method, "logged");
    assert.equal(row.outcome_source, SOURCE_CALL_DISPOSITION);
  }
});

test("the disposition vocabulary matches lib/dialer.ts exactly", () => {
  // Retyped from DISPOSITIONS in lib/dialer.ts and bin/trainer/_lib.py. All
  // three must agree or the join between a drilled rep and a real call produces
  // zero matches — the dead-seam failure that left lead_signals at 0 rows.
  assert.deepEqual([...CALL_DISPOSITIONS].sort(), [
    "bad-number", "callback", "conversation", "dnc", "gatekeeper",
    "meeting", "no-answer", "not-interested", "voicemail",
  ]);
});

test("the winning set is small — 7 of 9 dispositions are the negative class", () => {
  assert.deepEqual([...WINNING_DISPOSITIONS].sort(), ["conversation", "meeting"]);
  const duds = [...CALL_DISPOSITIONS].filter((d) => !WINNING_DISPOSITIONS.has(d));
  assert.equal(duds.length, 7);
});

test("a call row carries no outcome_value — os/afferent.py derives the class", () => {
  // Two class definitions in one file is how a dataset starts disagreeing with
  // itself. The 99 existing rows have none; a new row must not either.
  const row = buildCallRow({ date: "2026-09-17", company: "Acme", disposition: "conversation" });
  assert.equal("outcome_value" in row, false);
});

test("a move that resolves nothing abstains from the label", () => {
  // sourced -> contacted is forward motion and is NOT a win. Scoring it as one
  // is how a funnel dataset ends up 100% positive and carrying zero bits.
  assert.equal(transitionValue("contacted"), undefined);
  assert.equal(transitionValue("replied"), undefined);
  assert.equal(transitionValue("proposal"), undefined);
  assert.equal(transitionValue("won"), 1);
  assert.equal(transitionValue("meeting"), 1);
  assert.equal(transitionValue("lost"), 0);
  assert.equal(RESOLVED_STAGES.lost, 0);
});

test("a lost deal writes a 0 — the dud is collected on purpose", () => {
  const row = buildTransitionRow({
    ts: "2026-09-17T14:22:05-04:00", date: "2026-09-17", pipeline: "auctus",
    dealId: "acme-realty", company: "Acme Realty",
    fromStage: "contacted", toStage: "lost",
    actor: "kenneth", surface: "/dial", trigger: "call-disposition:not-interested",
  });
  assert.equal(row.outcome_value, 0);
  assert.equal(row.outcome_source, SOURCE_STAGE_HUMAN);
});

test("an unresolved move omits outcome_value entirely, not 0", () => {
  const row = buildTransitionRow({
    ts: "2026-09-17T14:22:05-04:00", date: "2026-09-17", pipeline: "auctus",
    dealId: "acme-realty", company: "Acme Realty",
    fromStage: "sourced", toStage: "contacted",
    actor: "kenneth", surface: "/pipeline", trigger: "manual-move",
  });
  assert.equal("outcome_value" in row, false);
  // ...but it still reads as an observation, so the instrument counts it.
  assert.equal(row.outcome, "contacted");
});

/* ───────────────────────────── 3. the schema ─────────────────────────────── */

test("a call row has the exact 11 keys of the 99 rows already in the store", () => {
  const row = buildCallRow({
    date: "2026-09-17", company: "Commonwealth Title", disposition: "gatekeeper",
    gkOutcome: "deflect-email", hour: 14, cohort: "bmw-title-nj", evidence: "gk, send an email",
  });
  assert.deepEqual(Object.keys(row), [
    "date", "company", "disposition", "gk_outcome", "objections", "segment",
    "hour", "cohort", "method", "confidence", "evidence", "outcome_source",
  ]);
});

test("objections and segment are left for the single Python implementation", () => {
  const row = buildCallRow({
    date: "2026-09-17", company: "Acme", disposition: "gatekeeper",
    evidence: "told me to send an email",
  });
  // Empty, not guessed. A TS copy of the objection regexes would drift, and then
  // an objection's count would depend on which writer produced the row.
  assert.deepEqual(row.objections, []);
  assert.equal(row.segment, "");
});

test("the gatekeeper axis is written on a gatekeeper call and nowhere else", () => {
  const gk = buildCallRow({
    date: "2026-09-17", company: "Acme", disposition: "gatekeeper", gkOutcome: "passed",
  });
  assert.equal(gk.gk_outcome, "passed");

  // Skipping the prompt is a real answer and is recorded as one.
  const skipped = buildCallRow({
    date: "2026-09-17", company: "Acme", disposition: "gatekeeper", gkOutcome: null,
  });
  assert.equal(skipped.gk_outcome, "unknown");

  // A gk key on a voicemail would read as data and mean nothing.
  const vm = buildCallRow({
    date: "2026-09-17", company: "Acme", disposition: "voicemail", gkOutcome: "passed",
  });
  assert.equal(vm.gk_outcome, "n/a");
});

test("an unknown disposition throws rather than writing an unreadable label", () => {
  assert.throws(
    () => buildCallRow({ date: "2026-09-17", company: "Acme", disposition: "answered" }),
    /unknown disposition/,
  );
});

test("a non-transition throws — a no-op move is not funnel history", () => {
  const base = {
    ts: "t", date: "2026-09-17", pipeline: "auctus", dealId: "a", company: "A",
    actor: "kenneth", surface: "/pipeline", trigger: "manual-move",
  };
  assert.throws(() => buildTransitionRow({ ...base, fromStage: "won", toStage: "won" }),
    /not a transition/);
  assert.throws(() => buildTransitionRow({ ...base, fromStage: "sourced", toStage: "" }),
    /toStage is required/);
});

test("hour is an integer or null, never a string or NaN", () => {
  assert.equal(buildCallRow({ date: "d", company: "c", disposition: "voicemail", hour: 9 }).hour, 9);
  assert.equal(buildCallRow({ date: "d", company: "c", disposition: "voicemail" }).hour, null);
  assert.equal(
    buildCallRow({ date: "d", company: "c", disposition: "voicemail", hour: NaN }).hour, null);
});

/* ───────────────────────── encoding + the BOM trap ───────────────────────── */

test("a line never carries a BOM — the deals.json incident, encoded", () => {
  // A PowerShell writer put a UTF-8 BOM on deals.json; readDeals threw, the store
  // was rebuilt from CSV, and every phone_verified flag in the pipeline was wiped.
  const line = jsonlLine(buildCallRow({ date: "d", company: "c", disposition: "dnc" }));
  assert.notEqual(line.charCodeAt(0), 0xfeff);
  assert.equal(line.charCodeAt(0), "{".charCodeAt(0));
  assert.equal(Buffer.from(line, "utf8")[0], 0x7b);
});

test("a multi-line note cannot split a row", () => {
  const row = buildCallRow({
    date: "d", company: "c", disposition: "conversation",
    evidence: "line one\nline two\r\nline three",
  });
  const line = jsonlLine(row);
  assert.equal(line.split("\n").length, 2); // body + the terminator
  assert.equal(line.endsWith("\n"), true);
  assert.deepEqual(JSON.parse(line), row);
});

test("scrubContacts strips the three direct identifiers and nothing clever", () => {
  const out = scrubContacts(
    "call chris at chris@oxfordtitle.com or 973-555-0142, see https://x.co/a");
  assert.equal(out.includes("@oxfordtitle.com"), false);
  assert.equal(out.includes("973-555-0142"), false);
  assert.equal(out.includes("https://"), false);
  // Narrow on purpose: the full verb-anchored identity scrub lives in
  // bin/trainer/_lib.py and is the only gate standing in front of egress.
  assert.equal(out.includes("chris"), true);
});

test("scrubContacts is idempotent and safe on empty input", () => {
  assert.equal(scrubContacts(""), "");
  assert.equal(scrubContacts(null), "");
  const once = scrubContacts("mail me at a@b.co");
  assert.equal(scrubContacts(once), once);
});

/* ──────────────────────── the append path, for real ──────────────────────── */

test("appendJsonlLine creates the store on the first row, with no BOM", async () => {
  const dir = await mkdtemp(path.join(tmpdir(), "afferent-"));
  const abs = path.join(dir, "nested", "calls.jsonl");
  const row = buildCallRow({ date: "2026-09-17", company: "Acme", disposition: "voicemail" });

  const res = await appendJsonlLine(abs, jsonlLine(row));
  assert.equal(res.ok, true);

  const bytes = await readFile(abs);
  // A UTF-8 BOM is EF BB BF. The deals.json incident started with three bytes.
  assert.notDeepEqual([...bytes.subarray(0, 3)], [0xef, 0xbb, 0xbf]);
  assert.equal(bytes[0], 0x7b);
  assert.deepEqual(JSON.parse(bytes.toString("utf8").trim()), row);
  await rm(dir, { recursive: true, force: true });
});

test("a store missing its trailing newline is repaired, not spliced", async () => {
  const dir = await mkdtemp(path.join(tmpdir(), "afferent-"));
  const abs = path.join(dir, "calls.jsonl");
  // Exactly the shape a torn append or a hand edit leaves behind. Without the
  // guard the next row splices onto this one and read_jsonl skips it SILENTLY.
  await writeFile(abs, '{"date":"2026-09-16","company":"Prior","disposition":"gatekeeper"}', "utf8");

  await appendJsonlLine(abs, jsonlLine(
    buildCallRow({ date: "2026-09-17", company: "Acme", disposition: "voicemail" })));

  const lines = (await readFile(abs, "utf8")).split("\n").filter(Boolean);
  assert.equal(lines.length, 2);
  for (const l of lines) JSON.parse(l); // both still parse
  await rm(dir, { recursive: true, force: true });
});

test("duds and wins append side by side, in order, nothing dropped", async () => {
  const dir = await mkdtemp(path.join(tmpdir(), "afferent-"));
  const abs = path.join(dir, "calls.jsonl");
  const seq = ["voicemail", "gatekeeper", "not-interested", "conversation", "bad-number"];
  for (const d of seq) {
    const r = await appendJsonlLine(abs, jsonlLine(
      buildCallRow({ date: "2026-09-17", company: "Acme", disposition: d })));
    assert.equal(r.ok, true);
  }
  const rows = (await readFile(abs, "utf8")).split("\n").filter(Boolean).map((l) => JSON.parse(l));
  assert.deepEqual(rows.map((r) => r.disposition), seq);
  // The ratio the recovered tape already shows: mostly duds. That is the dataset
  // working. A path that quietly skipped them would make this 1 of 5.
  assert.equal(rows.filter((r) => !WINNING_DISPOSITIONS.has(r.disposition)).length, 4);
  await rm(dir, { recursive: true, force: true });
});

test("an unwritable store reports and never throws at the caller", async () => {
  const dir = await mkdtemp(path.join(tmpdir(), "afferent-"));
  // A FILE where a directory has to be — mkdir then fails. The dial must still
  // be logged; only the observation row is lost.
  const blocker = path.join(dir, "blocked");
  await writeFile(blocker, "not a directory", "utf8");
  const res = await appendJsonlLine(path.join(blocker, "calls.jsonl"), "{}\n");
  assert.equal(res.ok, false);
  assert.equal(typeof res.error, "string");
  await rm(dir, { recursive: true, force: true });
});

test("a transition row survives the round trip with its provenance intact", async () => {
  const dir = await mkdtemp(path.join(tmpdir(), "afferent-"));
  const abs = path.join(dir, "transitions.jsonl");
  await appendJsonlLine(abs, jsonlLine(buildTransitionRow({
    ts: "2026-09-17T14:22:05-04:00", date: "2026-09-17", pipeline: "auctus",
    dealId: "acme-realty", company: "Acme Realty",
    fromStage: "contacted", toStage: "meeting",
    actor: "kenneth", surface: "/dial", trigger: "call-disposition:meeting",
  })));
  await appendJsonlLine(abs, jsonlLine(buildTransitionRow({
    ts: "2026-09-17T15:01:00-04:00", date: "2026-09-17", pipeline: "auctus",
    dealId: "borough-brokers", company: "Borough Brokers",
    fromStage: "sourced", toStage: "contacted",
    actor: "dyno", surface: "agent", trigger: "auto-route",
  })));

  const rows = (await readFile(abs, "utf8")).split("\n").filter(Boolean).map((l) => JSON.parse(l));
  assert.equal(rows[0].outcome_source, SOURCE_STAGE_HUMAN);
  assert.equal(rows[0].outcome_value, 1);
  // The bug this whole layer exists to avoid: an agent's own move must not read
  // as a booked meeting. Proxy, and no class value at all.
  assert.equal(rows[1].outcome_source, SOURCE_STAGE_PENDING);
  assert.equal("outcome_value" in rows[1], false);
  await rm(dir, { recursive: true, force: true });
});

/* ───────────────── 4. the wiring, driven through lib/deals.ts ────────────── */
//
// Everything above asserts the ROWS are right. These assert the CAPTURE IS
// ACTUALLY CALLED — the failure mode `os/AFFERENT.md` documents over and over
// (a ground-truth store at 0 bytes, `lead_signals` at 0 rows, an enricher tier
// with no production call sites, a declared loop that never made a run
// directory). A capture layer nothing invokes looks identical to one that works
// until someone counts the rows. Scenarios run in lib/__afferentHarness.ts
// against a throwaway vault; this asserts on what landed on disk.

let H;
before(() => {
  const web = path.join(import.meta.dirname, "..");
  // shell:true — on Windows `npx` is npx.cmd and spawnSync will not find it.
  const stdout = execFileSync("npx", ["tsx", path.join("lib", "__afferentHarness.ts")], {
    cwd: web, encoding: "utf8", timeout: 180000, shell: true,
  });
  H = JSON.parse(stdout.trim().split("\n").pop());
});

test("wiring: a real logCall writes a ground-truth row per dial", () => {
  assert.equal(H.calls.length, 3, "three dials, three rows");
  assert.deepEqual(H.calls.map((c) => c.disposition), ["voicemail", "no-answer", "gatekeeper"]);
  for (const c of H.calls) {
    assert.equal(c.method, "logged", "captured live, not mined out of prose later");
    assert.equal(c.outcome_source, SOURCE_CALL_DISPOSITION);
    assert.equal(typeof c.hour, "number", "hour-of-day is the highest-value field");
  }
});

test("wiring: the row lands in the store the miner already reads", () => {
  // Same 11 keys as the 99 rows mined out of prose, plus the stated provenance.
  // A second, better-shaped store would leave bin/trainer, bin/dial/learn.py and
  // os/afferent.py reading the old one and finding nothing new in it.
  assert.deepEqual(Object.keys(H.calls[0]), [
    "date", "company", "disposition", "gk_outcome", "objections", "segment",
    "hour", "cohort", "method", "confidence", "evidence", "outcome_source",
  ]);
});

test("wiring: the gatekeeper key survives the whole path, and PII does not", () => {
  const gk = H.calls.find((c) => c.disposition === "gatekeeper");
  assert.equal(gk.gk_outcome, "deflect-email");
  assert.equal(gk.evidence.includes("@"), false);
  assert.equal(gk.evidence.includes("973-555-0142"), false);
  assert.equal(gk.evidence.includes("[email]"), true);
});

test("wiring: a dial that moves no stage writes no transition", () => {
  // `no-answer` carries stage: null. A transition store that logged it would be
  // counting dials, not funnel movement.
  const ids = H.transitions.map((t) => `${t.deal_id}:${t.trigger}`);
  assert.equal(ids.includes("harbor-title:call-disposition:no-answer"), false);
  assert.equal(H.transitions.length, 3);
});

test("wiring: an agent's own stage move never files as external evidence", () => {
  const byActor = Object.fromEntries(H.transitions.map((t) => [t.actor + ":" + t.surface, t]));
  assert.equal(byActor["kenneth:/dial"].outcome_source, SOURCE_STAGE_HUMAN);
  assert.equal(byActor["kenneth:/pipeline"].outcome_source, SOURCE_STAGE_HUMAN);
  // The bmw bug: dyno deciding it liked the lead, filed as ground truth.
  assert.equal(byActor["dyno:agent"].outcome_source, SOURCE_STAGE_PENDING);
});

test("wiring: the CSV audit trail is untouched and deals.json keeps no BOM", () => {
  // Lambo still recomputes every funnel count from log.csv and never trusts a
  // number the UI wrote. This layer is additive history, not a replacement.
  assert.equal(H.csvCallRows, 3);
  assert.equal(H.csvStageRows, 2);
  // 0x7b is "{". A UTF-8 BOM here is what wiped every phone_verified flag once.
  assert.equal(H.dealsFirstByte, 0x7b);
  assert.deepEqual(H.stages, [
    ["acme-realty", "replied"], ["borough-brokers", "contacted"], ["harbor-title", "replied"],
  ]);
});
