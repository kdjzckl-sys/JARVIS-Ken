// @ts-check
// Run: node --test lib/network-parse.test.mjs
//
// Two kinds of test here, deliberately:
//
//   1. Against the REAL files in areas/network/. The read model has to hold on
//      the live data, not on a fixture that drifts from what extro and pirate
//      actually write.
//   2. Against synthetic strings for the exact-count behaviours and for the
//      branches the live data doesn't currently exercise (a contact with a hole
//      in its gate). Those are built in memory rather than written into
//      `contacts/`, because this UI never writes to an agent-owned directory —
//      not even to test itself.
//
// NOTE ON COUNTS: extro and pirate rewrite these files on every daily pass —
// the alumni pipeline grew from 8 rows to 10 during the build of this route. So
// the live-data tests assert FLOORS and INVARIANTS, never frozen totals. A test
// pinned to "exactly 8 alumni" would go red the next time the agent did its job
// correctly, which is the wrong thing to teach the suite.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import {
  LANES,
  cadenceFor,
  decisionKey,
  dueState,
  goalGate,
  isSafeSlug,
  parseDecisionKey,
  parseAlumniPipeline,
  parseAlumniUnverified,
  parseContact,
  parseDrafts,
  parseEvents,
  parseRunState,
  parseSections,
  slugFromFilename,
} from "./network-parse.mjs";

const HERE = path.dirname(fileURLToPath(import.meta.url));
// lib -> web -> apps -> jarvis-ui -> JARVIS
const VAULT = path.resolve(HERE, "..", "..", "..", "..");
const NET = path.join(VAULT, "areas", "network");
const read = (...p) => readFileSync(path.join(NET, ...p), "utf8");

const contactFiles = () =>
  readdirSync(path.join(NET, "contacts")).filter((f) => f.toLowerCase().endsWith(".md"));

function liveContacts() {
  return contactFiles()
    .map((f) => [slugFromFilename(f), f])
    .filter(([slug]) => slug)
    .map(([slug, f]) => parseContact(slug, read("contacts", f)));
}

// ── the live read model ───────────────────────────────────────────────────

test("README.md is the index, never a contact", () => {
  assert.equal(slugFromFilename("README.md"), null);
  assert.equal(slugFromFilename("michael-gormally.md"), "michael-gormally");
  // The shipped gate script globs *.md and so counts the index as a person;
  // this parser is one lower, on purpose.
  assert.equal(liveContacts().length, contactFiles().length - 1);
});

test("every contact on disk parses with a name and a known lane", () => {
  const contacts = liveContacts();
  assert.ok(contacts.length >= 10, `only ${contacts.length} contacts parsed`);
  for (const c of contacts) {
    assert.ok(c.name, `${c.slug} has no name`);
    assert.ok(LANES.includes(c.lane), `${c.slug} has unknown lane "${c.lane}"`);
  }
});

test("every live contact clears the five-field gate", () => {
  for (const c of liveContacts()) {
    assert.deepEqual(c.gateMissing, [], `${c.slug} missing ${c.gateMissing.join()}`);
    assert.ok(c.gate.whyThem.length > 20, `${c.slug} why-them is too thin to be a reason`);
    assert.ok(c.gate.sourceUrl, `${c.slug} has no source URL`);
  }
});

test("every parsed draft carries a body and a resolved channel", () => {
  const drafts = liveContacts().flatMap((c) => c.drafts);
  assert.ok(drafts.length >= 7, `only ${drafts.length} drafts parsed`);
  for (const d of drafts) {
    assert.ok(d.body.length > 40, `draft "${d.label}" has no real body`);
    assert.equal(d.chars, d.body.length);
    assert.notEqual(d.channel, "unspecified", `draft "${d.label}" has no channel`);
  }
});

// ── draft counting: each ## Draft heading is one draft ────────────────────

test("a ## Draft heading is one draft, and only a ## Draft heading is", () => {
  // Pinned on a synthetic doc so the rule holds independent of what extro
  // wrote today. This is the doctrine the 2026-07-29 "12 drafts vs 7" gap
  // came from: count headings, never prose.
  const doc = [
    "## Gate fields",
    "",
    "## Draft — first touch (LinkedIn connection note, send 2026-08-17)",
    "**Channel:** LinkedIn connection request with note. **12 characters** (limit 300).",
    "",
    "> Hello there.",
    "",
    "## Why no draft this pass — deliberate staging",
    "This describes three more messages that were not written.",
    "",
    "## Draft 2 — post-accept DM",
    "",
    "> Second one.",
    "",
    "## Follow-up trigger",
    "> Not a draft. This is a conditional follow-up.",
    "",
  ].join("\n");
  const drafts = parseDrafts(parseSections(doc));
  assert.equal(drafts.length, 2, "staging notes and follow-up triggers are not drafts");
  assert.deepEqual(drafts.map((d) => d.index), [0, 1]);
  assert.equal(drafts[0].body, "Hello there.");
  assert.equal(drafts[1].body, "Second one.");
  assert.equal(drafts[1].channel, "dm");
  // The file claims 12 characters; the message is 12 long. When they disagree,
  // the parsed number is the one that ships.
  assert.equal(drafts[0].statedChars, 12);
  assert.equal(drafts[0].chars, 12);
});

test("'## Why no draft this pass' files really do carry zero drafts on disk", () => {
  const staged = liveContacts().filter((c) => c.prose.staging);
  assert.ok(staged.length >= 3);
  for (const c of staged) assert.equal(c.drafts.length, 0, `${c.slug} counted a staging note`);
});

test("a single-line LinkedIn note survives unwrapping byte for byte", () => {
  const gormally = liveContacts().find((c) => c.slug === "michael-gormally");
  const d = gormally.drafts[0];
  assert.equal(d.channel, "linkedin");
  assert.equal(d.limit, 300);
  assert.ok(d.body.startsWith("Michael — cold note, no mutual"));
  assert.ok(!d.body.includes("\n"), "a one-line note must stay one line");
  assert.ok(Math.abs(d.chars - d.statedChars) <= 2, `chars ${d.chars} vs stated ${d.statedChars}`);
});

test("a hard-wrapped email draft keeps its list items and signature on separate lines", () => {
  const chris = liveContacts().find((c) => c.slug === "chris-droussiotis");
  const d = chris.drafts[0];
  assert.equal(d.channel, "email");
  assert.ok(d.subject.includes("Math Finance"), "subject not parsed");
  const lines = d.body.split("\n");
  assert.ok(lines.some((l) => l.startsWith("1. Which of your courses")), "list item 1 lost");
  assert.ok(lines.some((l) => l.startsWith("2. Are you holding office hours")), "list item 2 merged");
  assert.ok(lines.includes("Kenneth Lionel"), "signature was joined into the body");
});

test("a contact with two drafts reports both, indexed in file order", () => {
  const wood = liveContacts().find((c) => c.slug === "emily-wood");
  assert.equal(wood.drafts.length, 2);
  assert.deepEqual(wood.drafts.map((d) => d.index), [0, 1]);
  assert.ok(wood.drafts[0].body.startsWith("Emily — congrats on the COO seat"));
});

// ── the approve gate (CRM-SPEC hard constraint 5) ─────────────────────────

test("a hole in the gate table removes canApprove", () => {
  const base = read("contacts", "michael-gormally.md");
  const holed = base.replace(/^\| Source URL \|.*$/m, "| Source URL |  |");
  const c = parseContact("michael-gormally", holed);
  assert.deepEqual(c.gateMissing, ["sourceUrl"]);
  assert.equal(c.gateComplete, false);
  assert.equal(c.canApprove, false, "an unconfirmed identity must not be approvable");
  // The draft still parses — the block is on the ACTION, not on rendering the
  // contact, so Kenneth can see what is blocked and why.
  assert.equal(c.drafts.length, 1);
});

test("a missing why-them alone is enough to block approval", () => {
  const base = read("contacts", "vina-reddy.md");
  const holed = base.replace(/^\| Why-them \|.*$/m, "| Why-them |  |");
  const c = parseContact("vina-reddy", holed);
  assert.deepEqual(c.gateMissing, ["whyThem"]);
  assert.equal(c.canApprove, false);
});

test("blocked_by removes canApprove even with a complete gate", () => {
  const brecher = liveContacts().find((c) => c.slug === "joseph-brecher");
  assert.equal(brecher.blockedBy, "emily-wood.md");
  assert.equal(brecher.gateComplete, true);
  assert.equal(brecher.canApprove, false, "the file's own hard rule must bind the UI");
});

test("canApprove is exactly gateComplete AND not blocked, for every live contact", () => {
  for (const c of liveContacts()) {
    assert.equal(c.canApprove, c.gateComplete && !c.blockedBy, `${c.slug}`);
  }
});

// ── decisions.json keying ─────────────────────────────────────────────────

test("a decision key round-trips slug and draft index", () => {
  assert.equal(decisionKey("emily-wood", 1), "emily-wood:1");
  assert.deepEqual(parseDecisionKey("emily-wood:1"), { slug: "emily-wood", draftIndex: 1 });
  assert.deepEqual(parseDecisionKey(decisionKey("michael-gormally", 0)), {
    slug: "michael-gormally",
    draftIndex: 0,
  });
});

test("each of a contact's drafts gets its own key — the whole point of the re-key", () => {
  const wood = liveContacts().find((c) => c.slug === "emily-wood");
  assert.equal(wood.drafts.length, 2);
  const keys = wood.drafts.map((d) => decisionKey(wood.slug, d.index));
  assert.deepEqual(keys, ["emily-wood:0", "emily-wood:1"]);
  assert.equal(new Set(keys).size, 2, "two drafts must not collide onto one key");
});

test("malformed and superseded keys are rejected, not coerced", () => {
  for (const bad of [
    "emily-wood", // the OLD contact-keyed shape — has no resolvable draft
    "emily-wood:", // no index
    ":0", // no slug
    "emily-wood:x", // non-numeric index
    "emily-wood:1.5",
    "emily-wood:-1",
    "emily-wood:100", // out of the 0-99 range the write path accepts
    "../etc/passwd:0", // traversal in the slug half
    "a/b:0",
    "Emily-Wood:0", // slug must be lowercase
    "",
    null,
    42,
  ]) {
    assert.equal(parseDecisionKey(bad), null, `${String(bad)} was accepted`);
  }
});

test("a colon inside a slug cannot smuggle a second index (last colon wins)", () => {
  // Splitting on the FIRST colon would read "a" / "b:0" and mis-key the record.
  assert.equal(parseDecisionKey("a:b:0"), null, "a:b is not a safe slug");
  assert.deepEqual(parseDecisionKey("a-b:0"), { slug: "a-b", draftIndex: 0 });
});

// ── the approve gate's edge (Ultron 2026-07-29 P1-1 / P2-4 / P2-3) ────────

/** Inject a frontmatter key into a live contact file. */
const withKey = (text, line) => text.replace("pirate_overlap: false", `pirate_overlap: false\n${line}`);
/** Inject a section ahead of ## Touchpoints. */
const withSection = (text, title, body = "Blocked.") =>
  text.replace("## Touchpoints", `## ${title}\n\n${body}\n\n## Touchpoints`);

test("P1-1: any truthy blocked_by blocks, whatever type the writer used", () => {
  const base = read("contacts", "michael-gormally.md");
  // Every one of these yielded canApprove=true before the fix. An agent writing
  // `blocked_by: true` to mean "blocked" is completely ordinary.
  for (const [line, why] of [
    ["blocked_by: emily-wood.md", "string (what extro writes today)"],
    ["blocked_by: true", "boolean true"],
    ["blocked_by:", "bare key — parses to [], ambiguous, fails closed"],
    ["blocked_by: 1", "numeric-ish"],
  ]) {
    const c = parseContact("t", withKey(base, line));
    assert.equal(c.canApprove, false, `${why}: still approvable`);
    assert.ok(c.blockedBy, `${why}: no reason recorded`);
  }
});

test("P1-1: an explicit empty/false blocked_by is the writer CLEARING the flag", () => {
  const base = read("contacts", "michael-gormally.md");
  // Matches the `first_touch: ""` convention these files already use for
  // "not yet" — an explicit empty value is an assertion, not an omission.
  for (const line of ['blocked_by: ""', "blocked_by: false"]) {
    const c = parseContact("t", withKey(base, line));
    assert.equal(c.canApprove, true, `${line} should not block`);
    assert.equal(c.blockedBy, "");
  }
});

test("P1-1: a hard rule stated only in prose blocks on its own", () => {
  const base = read("contacts", "michael-gormally.md");
  for (const title of [
    "⚠ HARD RULE — do not contact yet",
    "HARD RULE",
    "Do not contact — wait for the other thread",
    "Do not send until October",
  ]) {
    const c = parseContact("t", withSection(base, title));
    assert.equal(c.canApprove, false, `"${title}" did not block`);
    assert.match(c.blockedBy, /hard rule stated in prose/);
  }
});

test("P1-1: prose matching is title-only — ordinary section bodies must not block", () => {
  // Bodies routinely say things like "do not send a third unprompted message"
  // (a follow-up rule, not a block). Matching bodies would block nearly every
  // contact, which is a broken gate in the other direction.
  const base = read("contacts", "michael-gormally.md");
  const c = parseContact("t", withSection(base, "Notes", "Do not contact her before August. Do not send twice."));
  assert.equal(c.canApprove, true, "a body sentence must not trip the block");

  // Proof the live corpus doesn't self-block. Asserted as an INVARIANT, not a
  // frozen list: extro adds `blocked_by` chains on its daily passes — the
  // deliberate spreading rule from contacts/README.md — so the blocked SET
  // legitimately grows (1 contact on 2026-07-29, 7 on 2026-07-31). Pinning the
  // slugs made the suite go red for the agent doing its job correctly, which is
  // exactly what this file's header says not to teach.
  //
  // What must stay true is that every block has a REASON of a known kind:
  // either a frontmatter pointer at a real contact file, or a hard rule stated
  // in a section TITLE. A body sentence tripping the gate would show up here as
  // a block with neither shape.
  const live = liveContacts();
  const contactFiles = new Set(
    readdirSync(path.join(VAULT, "areas/network/contacts")).filter((n) =>
      n.toLowerCase().endsWith(".md"),
    ),
  );
  for (const c2 of live.filter((x) => x.blockedBy)) {
    const byPointer = contactFiles.has(c2.blockedBy);
    const byProse = c2.blockedBy.startsWith("hard rule stated in prose:");
    assert.ok(
      byPointer || byProse,
      `${c2.slug} is blocked by "${c2.blockedBy}", which is neither a contact file nor a stated hard rule — the gate is matching something it shouldn't`,
    );
  }

  // canApprove is exactly "gate resolved AND not blocked" — never drifting to a
  // third rule that could let an unconfirmed identity through.
  for (const c2 of live) {
    assert.equal(
      c2.canApprove,
      c2.gateComplete && !c2.blockedBy,
      `${c2.slug}: canApprove disagrees with gateComplete && !blockedBy`,
    );
  }
});

test("P2-4: a placeholder gate value is UNRESOLVED, not present", () => {
  const base = read("contacts", "michael-gormally.md");
  for (const v of [
    "TBD", "tbc", "unknown", "Unknown (not published)", "UNCONFIRMED - needs verification",
    "unverified", "pending", "none", "n/a", "N/A", "not found", "not stated",
    "???", "-", "—", "_", "   ",
  ]) {
    const c = parseContact("t", base.replace(/^\| Current firm \|.*$/m, `| Current firm | ${v} |`));
    assert.deepEqual(c.gateMissing, ["firm"], `${JSON.stringify(v)} passed the gate`);
    assert.equal(c.canApprove, false);
  }
});

test("P2-4: real values that merely start like a placeholder still pass", () => {
  const base = read("contacts", "michael-gormally.md");
  // "NA Partners LLC" is why `n/a` is matched only as a whole cell, and
  // "Napier Park Global Capital" is a real firm already in the alumni pipeline.
  for (const v of [
    "Nonesuch Capital",
    "NA Partners LLC",
    "Napier Park Global Capital",
    "Pendleton Advisors",
    "Not-For-Profit Trust Co",
    "Unknowns Ltd",
  ]) {
    const c = parseContact("t", base.replace(/^\| Current firm \|.*$/m, `| Current firm | ${v} |`));
    assert.deepEqual(c.gateMissing, [], `${JSON.stringify(v)} was wrongly blocked`);
  }
});

test("P2-3: bidi and zero-width controls never reach the draft body", () => {
  const base = read("contacts", "michael-gormally.md");
  const evil = base.replace(
    "> Michael — cold note",
    "> ‮EVIL‬​‍⁦iso⁩﻿‎ Michael — cold note",
  );
  const c = parseContact("t", evil);
  const body = c.drafts[0].body;
  assert.doesNotMatch(body, /[​-‏‪-‮⁦-⁩﻿]/,
    "a control char survived into the text that gets queued");
  // The visible words are untouched — this strips controls, not content.
  assert.ok(body.includes("EVIL") && body.includes("iso") && body.includes("Michael"));
  assert.equal(c.drafts[0].chars, body.length);
});

test("P2-3: controls are stripped from gate cells and headings too", () => {
  const base = read("contacts", "michael-gormally.md");
  const evil = base.replace("| Current firm | PGIM", "| Current firm | ‮PG​IM");
  const c = parseContact("t", evil);
  assert.doesNotMatch(c.gate.firm, /[​-‏‪-‮⁦-⁩﻿]/);
  assert.ok(c.gate.firm.startsWith("PGIM"));
});

test("isSafeSlug refuses traversal, absolute paths and separators", () => {
  assert.equal(isSafeSlug("michael-gormally"), true);
  for (const bad of ["../etc/passwd", "a/b", "a\\b", "..", "/abs", "Michael", "", null, 42]) {
    assert.equal(isSafeSlug(bad), false, `${String(bad)} was accepted`);
  }
});

// ── due / cadence ─────────────────────────────────────────────────────────

test("a reached next_touch is due; a future one is not", () => {
  const chris = liveContacts().find((c) => c.slug === "chris-droussiotis");
  assert.equal(dueState(chris, "2026-07-29").due, true);
  assert.equal(dueState(chris, "2026-07-28").due, false);
});

test("a hard-blocked contact is never marked due", () => {
  const brecher = liveContacts().find((c) => c.slug === "joseph-brecher");
  const st = dueState(brecher, "2027-01-01");
  assert.equal(st.scheduled, true, "its date has long passed");
  assert.equal(st.due, false, "but firing it would break its own file's rule");
});

test("an untouched contact past its lane ceiling reads as gone quiet", () => {
  const gormally = liveContacts().find((c) => c.slug === "michael-gormally");
  // s-and-t ceiling is 56 days; sourced 2026-07-28.
  assert.equal(dueState(gormally, "2026-08-20").quiet, false);
  const late = dueState(gormally, "2026-10-01");
  assert.equal(late.quiet, true);
  assert.equal(late.ceiling, 56);
});

test("a standing-lane contact never goes quiet, however long it sits", () => {
  // `work` and `personal` have no elapsed-time cadence: Kenneth sees these
  // people in real life, and a due-now card telling him to contact his teammate
  // turns the board into a nag. Before the standing lanes existed, cadenceFor()
  // fell back to a 91-day ceiling — which would have made every friend "due"
  // after a quarter of silence. This is the test that keeps that from returning.
  for (const lane of ["work", "personal"]) {
    const cadence = cadenceFor(lane);
    assert.equal(cadence.maxDays, null, `${lane} must carry no ceiling`);
    const contact = {
      slug: "someone",
      lane,
      cadence,
      nextTouch: "",
      plannedFirstTouch: "",
      lastTouch: "",
      firstTouch: "",
      sourced: "2020-01-01",
      blockedBy: "",
    };
    const st = dueState(contact, "2026-07-30");
    assert.equal(st.quiet, false, `${lane} went quiet after six years of silence`);
    assert.equal(st.due, false, `${lane} came due with no date set`);
  }
});

test("a standing-lane contact IS due when Kenneth set an explicit date", () => {
  // The rule is "no cadence engine", not "unreachable". An explicit next_touch
  // he set himself still fires — otherwise the lane would be write-only.
  const contact = {
    slug: "someone",
    lane: "personal",
    cadence: cadenceFor("personal"),
    nextTouch: "2026-07-01",
    plannedFirstTouch: "",
    lastTouch: "",
    firstTouch: "",
    sourced: "2026-06-01",
    blockedBy: "",
  };
  assert.equal(dueState(contact, "2026-07-30").due, true);
});

test("faculty keeps a semester ceiling — it is a standing lane but not an unscheduled one", () => {
  const cadence = cadenceFor("faculty");
  assert.equal(cadence.maxDays, 120);
  const contact = {
    slug: "a-professor",
    lane: "faculty",
    cadence,
    nextTouch: "",
    plannedFirstTouch: "",
    lastTouch: "",
    firstTouch: "",
    sourced: "2026-01-01",
    blockedBy: "",
  };
  assert.equal(dueState(contact, "2026-03-01").quiet, false, "inside one term");
  assert.equal(dueState(contact, "2026-07-30").quiet, true, "two terms of silence");
});

test("every lane the CRM defines has lane identity in the UI", async () => {
  // A lane in LANES but missing from LANE_META renders as "Unassigned", which is
  // a lie when the frontmatter did set it — the failure mode is silent, so it
  // gets a test rather than a comment.
  const { LANE_META } = await import("../components/network/lane.ts");
  for (const lane of LANES) {
    assert.ok(LANE_META[lane], `lane "${lane}" has no LANE_META entry`);
  }
});

// ── alumni (pirate) ───────────────────────────────────────────────────────

test("the alumni pipeline parses, and every row clears the five-cell gate", () => {
  const rows = parseAlumniPipeline(read("alumni", "pipeline.md"));
  assert.ok(rows.length >= 8, `only ${rows.length} alumni rows`);
  assert.equal(rows.filter((r) => r.verified).length, rows.length);
  for (const r of rows) {
    assert.ok(r.name && r.firm && r.seat && r.shuTie && r.status, `incomplete row: ${r.name}`);
  }
  assert.ok(rows.some((r) => r.name === "Jim O'Brien"));
  assert.equal(rows.find((r) => r.name === "Vina Reddy").status, "drafted");
});

test("blocked rows parse — and the out-of-scope table is NOT among them", () => {
  const rows = parseAlumniUnverified(read("alumni", "unverified.md"));
  assert.ok(rows.length >= 8, `only ${rows.length} unverified rows`);
  for (const r of rows) assert.ok(r.missing, `${r.name} has no stated blocker`);
  // unverified.md carries a SECOND table of people deliberately excluded.
  // Counting those as leads would put a non-alumnus into an alumni pipeline.
  assert.equal(rows.some((r) => r.name === "Edward Cerny"), false);
  assert.equal(rows.some((r) => r.name === "Aubrey Amatelli"), false);
  assert.ok(rows.filter((r) => /class year/i.test(r.missing)).length >= 5);
});

test("the event roster is empty, and the calendar anchors are not counted as events", () => {
  const roster = parseEvents(read("alumni", "events.md"));
  // The file records Seton Hall's own published fall calendar as ### headings
  // under a different section. Those are other people's events; counting them
  // would manufacture a roster the fund does not have.
  assert.equal(roster.events.length, 0);
  assert.ok(roster.needs.length >= 1, "the file states what it needs; surface it");
  const joined = roster.needs.join(" ").toLowerCase();
  assert.ok(/audience|headcount|date/.test(joined), `needs did not survive the fold: ${joined}`);
  // Folding must recover whole sentences, not a truncated wrapped line.
  assert.ok(roster.needs.some((n) => n.length > 60), "continuation lines were not folded in");
});

// ── run state + gate ──────────────────────────────────────────────────────

/**
 * The date of the LAST run line in an agent's own log.
 *
 * Derived, never hardcoded. These logs are append-only and the agents rewrite
 * them on every pass, so a test pinned to "2026-07-29" goes red the next time
 * pirate or extro does its job correctly — which is the wrong thing to teach the
 * suite, and is exactly what the header of this file warns about. (It happened:
 * pirate's 2026-07-30 11:10 pass turned this red for no real reason.)
 */
function lastRunDate(area) {
  const dates = [...read(area, "state.md").matchAll(/^- (\d{4}-\d{2}-\d{2}) \d{2}:\d{2} \| sourced /gm)].map(
    (m) => m[1],
  );
  assert.ok(dates.length, `${area}/state.md has no parseable run lines`);
  return dates[dates.length - 1];
}

test("extro's last run and today's draft markers parse", () => {
  const day = lastRunDate("extro");
  const run = parseRunState(read("extro", "state.md"), day);
  assert.equal(run.lastRun.date, day, "lastRun must be the most recent run line");
  assert.ok(run.lastRun.sourced >= 0 && Number.isInteger(run.lastRun.sourced));
  assert.ok(run.lastRun.drafted >= 1);
  assert.ok(run.draftsToday >= 1, "the draft marker under the last run line counts on its own date");
});

test("draft markers dated other than today do not count", () => {
  const run = parseRunState(read("extro", "state.md"), "1999-01-01");
  assert.equal(run.draftsToday, 0, "a marker from another day must not count as today's work");
});

test("draftsToday mirrors the gate script: marker attributed to the run line above it", () => {
  const log = [
    "# lane log",
    "- 2026-07-28 09:00 | sourced 3 / drafted 5 | slug: yesterday",
    "<!-- draft-count: 5 -->",
    "- 2026-07-29 10:00 | sourced 4 / drafted 2 | slug: today",
    "<!-- draft-count: 2 -->",
    "  (orchestrator note on its own indented line)",
  ].join("\n");
  const run = parseRunState(log, "2026-07-29");
  assert.equal(run.draftsToday, 2, "yesterday's 5 must not be counted as today's");
  assert.equal(run.lastRun.slug, "today");
  assert.equal(run.lastRun.sourced, 4);
});

test("pirate's run parses from its own log", () => {
  const day = lastRunDate("pirate");
  const run = parseRunState(read("pirate", "state.md"), day);
  // `sourced N` on a run line is NET-NEW THAT PASS, not the size of the
  // pipeline: pirate's 11:30 pass logged "sourced 2" while pipeline.md held 10
  // rows. Asserting a cumulative floor here would be reading the log wrong, and
  // the Run health panel labels it per-run for the same reason.
  assert.ok(Number.isInteger(run.lastRun.sourced) && run.lastRun.sourced >= 0);
  assert.equal(run.lastRun.date, day, "lastRun must be the most recent run line");
  assert.ok(run.draftsToday >= 1);
});

test("the goal gate is people = contacts + verified alumni, both floors required", () => {
  const g = goalGate(10, 8, 11);
  assert.equal(g.people, 18);
  assert.equal(g.peopleOk, false, "18 is short of 20 — do not pad the count");
  assert.equal(g.draftsOk, true);
  assert.equal(g.pass, false);
  assert.equal(goalGate(12, 8, 2).pass, true);
  assert.equal(goalGate(12, 8, 1).pass, false, "a full pipeline with no drafts today is stalled");
  assert.equal(goalGate(19, 0, 5).pass, false, "one short is still short");
});
