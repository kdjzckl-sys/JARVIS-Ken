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
  MIN_EVIDENCE_ITEMS,
  SLOP_PATTERNS,
  cadenceFor,
  decisionKey,
  dueState,
  goalGate,
  isSafeSlug,
  parseDecisionKey,
  parseAlumniDrafts,
  parseAlumniPipeline,
  parseAlumniUnverified,
  parseContact,
  parseDrafts,
  parseEvents,
  parseRunState,
  parseSections,
  researchRefusal,
  slugFromFilename,
  specificKindsFor,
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

test("every parsed draft carries a body, and an unstated channel blocks the queue", () => {
  const drafts = liveContacts().flatMap((c) => c.drafts);
  assert.ok(drafts.length >= 7, `only ${drafts.length} drafts parsed`);
  for (const d of drafts) {
    assert.ok(d.body.length > 40, `draft "${d.label}" has no real body`);
    assert.equal(d.chars, d.body.length);
    // A draft that never states its channel is NOT a parse failure — inferring
    // one would be the same mistake as inventing an email address, so the
    // parser reports `unspecified` honestly. What must hold is that such a
    // draft cannot be queued: the queue line carries `channel` and its consumer
    // routes on it. `christopher-stout.md` Draft 2 is the live instance.
    if (d.channel === "unspecified") {
      assert.equal(
        d.quality.ok,
        false,
        `draft "${d.label}" has no channel yet is queueable`,
      );
      assert.ok(
        d.quality.reasons.some((r) => r.includes("**Channel:**")),
        `draft "${d.label}" is blocked but not for its missing channel`,
      );
    }
  }
});

test("the message is the SUBJECT-anchored blockquote, never an editorial note", () => {
  // chris-droussiotis.md opens its draft section with a quoted rewrite notice
  // and a quoted channel instruction, then archives the superseded draft below
  // the live one — four blockquote runs in one section. Taking the first run
  // (the old rule) made the parsed "message" an editorial note, which is the
  // text the approval card would show and the text the queue would carry.
  const chris = liveContacts().find((c) => c.slug === "chris-droussiotis");
  const d = chris.drafts[0];
  assert.equal(d.channel, "email");
  assert.ok(d.quoteRuns > 1, "this test is pointless if the file stops carrying several quotes");
  assert.equal(d.bodyAmbiguous, false, "a subject line disambiguates — this must not read ambiguous");
  assert.ok(d.body.startsWith("Professor Droussiotis"), `body is not the message: ${d.body.slice(0, 60)}`);
  assert.ok(!/REWRITTEN|preserved below/i.test(d.body), "an editorial note leaked into the message");
  assert.ok(d.body.includes("Kenneth Lionel\nB.S. Mathematical Finance"), "signature was joined into the body");
});

test("several blockquotes and no subject line is AMBIGUOUS, and ambiguous never queues", () => {
  const sections = parseSections(
    [
      "## Draft — first touch",
      "",
      "**Channel:** LinkedIn note.",
      "",
      "> An editorial note about why this was rewritten.",
      "",
      "**Evidence:**",
      "- work — Wrote the 2026 municipal outlook naming a 20-point confidence gap — https://example.org/x (retrieved 2026-08-01)",
      "- tie — Seton Hall 2017 cohort, same Stillman program — https://example.org/y (retrieved 2026-08-01)",
      "",
      "> Dana — the real message, which mentions Stillman and the outlook.",
    ].join("\n"),
  );
  const [d] = parseDrafts(sections, { name: "Dana Reyes", firm: "Stillman" });
  assert.equal(d.quoteRuns, 2);
  assert.equal(d.bodyAmbiguous, true, "two runs with no subject line must read ambiguous");
  assert.equal(d.quality.ok, false, "an ambiguous body must never be queueable");
  assert.ok(d.quality.reasons.some((r) => r.includes("ambiguous")));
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
  // "post-accept DM" in a heading is PROSE describing the touch, not a channel
  // declaration, and since 2026-08-10 the parser only reads declarations. An
  // undeclared channel is `unspecified`, which the gate refuses to queue.
  assert.equal(drafts[1].channel, "unspecified");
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
  // `chars` is the parsed length and is authoritative. This previously asserted
  // the file's own count agreed within 2, which is the opposite of doctrine 1 —
  // it made the suite go red when extro's arithmetic drifted (283 parsed vs 292
  // claimed on 2026-08-10) rather than when the PARSER was wrong. What must hold
  // is that the parsed number is the message's real length and that any
  // disagreement is recorded so the board can show it.
  assert.equal(d.chars, d.body.length);
  assert.ok(d.statedChars === null || Number.isInteger(d.statedChars));
});

test("a hard-wrapped email draft keeps its list items and signature on separate lines", () => {
  // Pinned on a synthetic doc. This used to assert against the live
  // droussiotis draft, which has since been rewritten from a numbered list into
  // a single question — the unwrapping RULE was still correct, but the test was
  // asserting one pass's prose and went red when extro did its job. The live
  // subject line is still checked, since that is a shape not a sentence.
  const sections = parseSections(
    [
      "## Draft — first touch (email)",
      "",
      "**Channel:** Email.",
      "",
      "**Subject:** Math Finance '29 — one question",
      "",
      "> Professor —",
      ">",
      "> Kenneth Lionel, B.S. Mathematical Finance. Two questions, and this line is",
      "> deliberately long enough to be treated as a hard wrap by the unwrapper.",
      ">",
      "> 1. Which of your courses should I register for this fall, and is it the one",
      ">    where the loan-book mechanics actually get taught?",
      "> 2. Are you holding office hours before add/drop closes?",
      ">",
      "> Kenneth Lionel",
      "> B.S. Mathematical Finance '29",
    ].join("\n"),
  );
  const [d] = parseDrafts(sections);
  assert.equal(d.channel, "email");
  assert.ok(d.subject.includes("Math Finance"), "subject not parsed");
  const lines = d.body.split("\n");
  assert.ok(lines.some((l) => l.startsWith("1. Which of your courses")), "list item 1 lost");
  assert.ok(lines.some((l) => l.startsWith("2. Are you holding office hours")), "list item 2 merged");
  assert.ok(lines.includes("Kenneth Lionel"), "signature was joined into the body");

  const chris = liveContacts().find((c) => c.slug === "chris-droussiotis");
  assert.ok(chris.drafts[0].subject.includes("Math Finance"), "live subject not parsed");
});

test("a contact with two drafts reports both, indexed in file order", () => {
  const wood = liveContacts().find((c) => c.slug === "emily-wood");
  assert.equal(wood.drafts.length, 2);
  assert.deepEqual(wood.drafts.map((d) => d.index), [0, 1]);
  // Asserted as an invariant, not as one pass's opening sentence — extro
  // rewrites these bodies and pinning the prose made the suite red when it did.
  // What must hold is that both drafts carry a real, distinct message.
  for (const d of wood.drafts) assert.ok(d.body.length > 40, `draft ${d.index} has no body`);
  assert.notEqual(wood.drafts[0].body, wood.drafts[1].body);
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
    // A third legitimate shape, added 2026-08-10: a frontmatter `blocked_by`
    // holding a REASON rather than a filename. `aliyah-sahqani.md` carries
    // `blocked_by: retrieved-channel` — no way to reach her was retrieved, so
    // she is blocked on channel, not behind another person's thread. That is a
    // correct block and the parser is right to honour it (P1-1: any truthy
    // blocked_by blocks, whatever the writer meant by it). What this test still
    // catches is the failure it was written for: a block with NO stated reason,
    // which is what a body sentence tripping the prose matcher would produce.
    const byReason = /^[\w][\w .,'\/-]*$/.test(c2.blockedBy);
    assert.ok(
      byPointer || byProse || byReason,
      `${c2.slug} is blocked by "${c2.blockedBy}", which is neither a contact file, a stated hard rule, nor a stated reason — the gate is matching something it shouldn't`,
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

// ── research evidence + slop (the draft-quality gate) ─────────────────────
//
// The contract these enforce is written up in `areas/network/CRM-SPEC.md` under
// "Draft quality". extro and pirate write against that; this asserts the reader
// holds them to it, deterministically and with no LLM in the loop.

/** Build a one-draft section from evidence bullets + a body. */
function draftDoc({ evidence = [], body = "Placeholder body.", channel = "LinkedIn note.", subject = "" }) {
  return parseSections(
    [
      "## Draft — first touch",
      "",
      ...(channel ? [`**Channel:** ${channel}`] : []),
      ...(subject ? ["", `**Subject:** ${subject}`] : []),
      ...(evidence.length ? ["", "**Evidence:**", ...evidence.map((e) => `- ${e}`)] : []),
      "",
      ...body.split("\n").map((l) => `> ${l}`),
    ].join("\n"),
  );
}

const GOOD_EVIDENCE = [
  "event — Spoke on the Women in Wealth panel at the Feb 2026 O'Brien Colloquium — https://shu.edu/business/x.html (retrieved 2026-07-28)",
  "tie — Seton Hall 2017, sits on the SHU Alumni Board — https://advancement.shu.edu/y.html (retrieved 2026-07-28)",
];
const GOOD_BODY =
  "Vina — Stillman '29, Math Finance. Saw you on the Feb colloquium agenda for the Women in Wealth panel. Fifteen minutes to ask three questions about that seat?";
const GROUNDING = { name: "Vina Reddy", firm: "BlackRock", seat: "Associate, COO team", role: "" };

test("an evidence bullet parses kind, fact, source and retrieval date", () => {
  const [d] = parseDrafts(draftDoc({ evidence: GOOD_EVIDENCE, body: GOOD_BODY }), GROUNDING);
  assert.equal(d.evidence.length, 2);
  const [a, b] = d.evidence;
  assert.equal(a.kind, "event");
  assert.ok(a.fact.includes("Women in Wealth"), `fact lost: ${a.fact}`);
  assert.equal(a.source, "https://shu.edu/business/x.html");
  assert.equal(a.retrieved, "2026-07-28");
  assert.deepEqual(a.problems, []);
  assert.equal(a.valid, true);
  assert.equal(b.kind, "tie");
  assert.equal(b.valid, true);
});

test("a fact containing its own dashes survives — first separator ends the kind, last opens the source", () => {
  const [d] = parseDrafts(
    draftDoc({
      evidence: [
        "work — Published the June 2026 city outlook — the one naming a 20-point gap — https://example.org/a (retrieved 2026-08-01)",
        GOOD_EVIDENCE[1],
      ],
      body: "Aliyah — the June 2026 outlook and its 20-point gap is why I am writing. Seton Hall '29.",
    }),
    { name: "Aliyah Sahqani", firm: "Comptroller" },
  );
  assert.equal(d.evidence[0].kind, "work");
  assert.equal(d.evidence[0].source, "https://example.org/a");
  assert.ok(d.evidence[0].fact.includes("the one naming a 20-point gap"), d.evidence[0].fact);
});

test("evidence with no source, an unknown kind, or a hollow fact fails — and says which", () => {
  const [d] = parseDrafts(
    draftDoc({
      evidence: [
        "event — Spoke at a real named panel in Feb 2026 at Seton Hall",
        "vibes — Seems like a genuinely great person to know — https://example.org/z",
        "work — She is in finance — https://example.org/z",
        "tie — Seton Hall 2017 cohort, Stillman program — her LinkedIn",
      ],
      body: GOOD_BODY,
    }),
    GROUNDING,
  );
  assert.equal(d.evidence.length, 4, "malformed items must be kept, not dropped");
  assert.equal(d.quality.validCount, 0);
  assert.ok(d.evidence[0].problems.some((p) => p.includes("source")), String(d.evidence[0].problems));
  assert.ok(d.evidence[1].problems.some((p) => p.includes("not one of")), String(d.evidence[1].problems));
  assert.ok(
    d.evidence[2].problems.some((p) => p.includes("names nothing specific")),
    String(d.evidence[2].problems),
  );
  assert.ok(d.evidence[3].problems.some((p) => p.includes("source")), String(d.evidence[3].problems));
  assert.equal(d.quality.ok, false);
});

test("touchpoint:YYYY-MM-DD is an accepted source — a fact from a conversation has no URL", () => {
  const [d] = parseDrafts(
    draftDoc({
      evidence: [
        'interest — Said she wants to "move off the COO track into a markets seat" — touchpoint:2026-08-01',
        GOOD_EVIDENCE[1],
      ],
      body: "Vina — you mentioned wanting a markets seat. Seton Hall '29 here, aiming the same way.",
    }),
    GROUNDING,
  );
  assert.equal(d.evidence[0].valid, true, String(d.evidence[0].problems));
  assert.equal(d.quality.ok, true, String(d.quality.reasons));
});

test("evidence that is only role + firm is GENERIC — it restates the gate table", () => {
  const [d] = parseDrafts(
    draftDoc({
      evidence: [
        "role — Associate on the COO team, US Wealth Advisory — https://example.org/a (retrieved 2026-08-01)",
        "firm — BlackRock, 50 Hudson Yards, New York — https://example.org/b (retrieved 2026-08-01)",
      ],
      body: "Vina — you are an Associate on the COO team at BlackRock. Fifteen minutes to ask about that seat?",
    }),
    GROUNDING,
  );
  assert.equal(d.quality.validCount, 2, "both items are well-formed");
  assert.equal(d.quality.evidenceOk, false, "two generic items must not clear the gate");
  assert.ok(d.quality.reasons.some((r) => r.includes("generic")), String(d.quality.reasons));
  assert.equal(researchRefusal(d).code, "unresearched");
});

test("one specific kind plus a second item clears the evidence gate", () => {
  const [d] = parseDrafts(draftDoc({ evidence: GOOD_EVIDENCE, body: GOOD_BODY }), GROUNDING);
  assert.equal(d.quality.validCount, 2);
  assert.deepEqual(d.quality.specificKinds.slice().sort(), ["event", "tie"]);
  assert.equal(d.quality.evidenceOk, true);
  assert.equal(d.quality.ok, true, String(d.quality.reasons));
  assert.equal(researchRefusal(d), null);
});

test("a missing **Evidence:** block is the strictest fail, and names itself", () => {
  const [d] = parseDrafts(draftDoc({ evidence: [], body: GOOD_BODY }), GROUNDING);
  assert.deepEqual(d.evidence, []);
  assert.equal(d.quality.ok, false);
  assert.ok(
    d.quality.reasons.some((r) => r.includes("no **Evidence:** block")),
    String(d.quality.reasons),
  );
  assert.equal(researchRefusal(d).headline, "unresearched — send back to extro");
});

test("every slop pattern fires on the phrase it exists for", () => {
  // One canonical body per pattern. A pattern that stops matching its own tell
  // is a dead rule, and a dead rule inside a fail-closed gate fails OPEN.
  const canonical = {
    "hope-well": "I hope this email finds you well.",
    "came-across": "I came across your profile the other day.",
    "stumbled-upon": "I stumbled upon your recent write-up.",
    "reach-out": "Reaching out because our work overlaps.",
    "touch-base": "Wanted to touch base on this.",
    "circle-back": "Happy to circle back next quarter.",
    "pick-your-brain": "I would love to pick your brain for 15 minutes.",
    "as-a-fellow": "As a fellow Seton Hall grad, I thought I would write.",
    "wanted-to-connect": "I just wanted to connect with you here.",
    "would-love-to": "I would love to learn more about your path.",
    "know-youre-busy": "I know you're very busy so I will be brief.",
    "corporate-filler": "I am passionate about markets and value-add work.",
    "superlative-opener": "I am a huge fan of everything you have built.",
  };
  for (const p of SLOP_PATTERNS) {
    const body = canonical[p.id];
    assert.ok(body, `SLOP_PATTERNS has "${p.id}" with no canonical test phrase — add one`);
    const [d] = parseDrafts(draftDoc({ evidence: GOOD_EVIDENCE, body }), GROUNDING);
    assert.ok(
      d.quality.slop.some((s) => s.id === p.id),
      `pattern "${p.id}" did not fire on its own canonical phrase: ${body}`,
    );
    assert.equal(d.quality.ok, false, `"${p.id}" fired but did not block the queue`);
  }
});

test("a clean, grounded draft trips no slop pattern", () => {
  const [d] = parseDrafts(draftDoc({ evidence: GOOD_EVIDENCE, body: GOOD_BODY }), GROUNDING);
  assert.deepEqual(d.quality.slop, [], JSON.stringify(d.quality.slop));
});

test("superlative words are a tell in the opener and ordinary mid-message", () => {
  const opener = `Amazing work on the Q2 outlook. ${"padding ".repeat(4)}Seton Hall '29 here, Women in Wealth panel.`;
  const [bad] = parseDrafts(draftDoc({ evidence: GOOD_EVIDENCE, body: opener }), GROUNDING);
  assert.ok(bad.quality.slop.some((s) => s.id === "superlative-opener"));

  const late =
    "Vina — Stillman '29, Math Finance. Saw you on the Feb colloquium agenda for the Women in Wealth panel, " +
    "and the margin math there is genuinely impressive. Fifteen minutes to ask about it?";
  const [ok] = parseDrafts(draftDoc({ evidence: GOOD_EVIDENCE, body: late }), GROUNDING);
  assert.ok(
    !ok.quality.slop.some((s) => s.id === "superlative-opener"),
    "a superlative past the opener window must not fire",
  );
});

test("a message that names nothing about the person is blocked, even with good evidence", () => {
  // The swap test: change the name at the top and it reads identically.
  const generic =
    "Vina — second-year student aiming at markets. Any chance of fifteen minutes in the next two weeks?";
  const [d] = parseDrafts(draftDoc({ evidence: GOOD_EVIDENCE, body: generic }), GROUNDING);
  assert.equal(d.quality.grounded, false, `grounded on: ${d.quality.groundedBy}`);
  assert.ok(
    d.quality.reasons.some((r) => r.includes("names nothing specific")),
    String(d.quality.reasons),
  );
  assert.equal(d.quality.ok, false);
});

test("the contact's own name never counts as grounding", () => {
  // Every draft opens with it, so counting it would pass every template ever
  // written.
  const [d] = parseDrafts(draftDoc({ evidence: GOOD_EVIDENCE, body: GOOD_BODY }), GROUNDING);
  for (const t of d.quality.groundedBy) {
    assert.ok(!["vina", "reddy"].includes(t), `grounding leaked the contact's own name: ${t}`);
  }
});

test("the queue gate is fail-closed: refused unless every check passes", () => {
  // recordDecision calls researchRefusal and refuses `yes` on anything truthy,
  // so this is the exact predicate the API keys on. Each row flips one thing.
  const cases = [
    ["no evidence", { evidence: [], body: GOOD_BODY }],
    ["one evidence item", { evidence: [GOOD_EVIDENCE[0]], body: GOOD_BODY }],
    [
      "generic evidence only",
      {
        evidence: [
          "role — Associate on the COO team, US Wealth Advisory — https://a.org/a (retrieved 2026-08-01)",
          "firm — BlackRock, 50 Hudson Yards, New York — https://a.org/b (retrieved 2026-08-01)",
        ],
        body: "Vina — Associate on the COO team at BlackRock. Fifteen minutes to ask about that seat?",
      },
    ],
    ["template opener", { evidence: GOOD_EVIDENCE, body: `I hope this finds you well. ${GOOD_BODY}` }],
    ["no channel stated", { evidence: GOOD_EVIDENCE, body: GOOD_BODY, channel: "" }],
  ];
  for (const [label, spec] of cases) {
    const [d] = parseDrafts(draftDoc(spec), GROUNDING);
    const r = researchRefusal(d);
    assert.ok(r, `"${label}" must refuse the queue`);
    assert.ok(r.reasons.length > 0, `"${label}" refused with no stated reason`);
    assert.equal(r.headline, "unresearched — send back to extro");
  }
  const [good] = parseDrafts(draftDoc({ evidence: GOOD_EVIDENCE, body: GOOD_BODY }), GROUNDING);
  assert.equal(researchRefusal(good), null, String(good.quality.reasons));
});

test("a draft the gate clears has, by construction, sourced and specific evidence", () => {
  // The invariant across the whole live corpus, whatever extro wrote today.
  for (const c of liveContacts()) {
    for (const d of c.drafts) {
      if (!d.quality.ok) continue;
      assert.ok(d.quality.validCount >= MIN_EVIDENCE_ITEMS, `${c.slug}:${d.index}`);
      assert.ok(d.quality.specificKinds.length >= 1, `${c.slug}:${d.index} is generic yet queueable`);
      assert.notEqual(d.channel, "unspecified", `${c.slug}:${d.index} queueable with no channel`);
      for (const e of d.quality.evidence.filter((x) => x.valid)) {
        assert.ok(
          /^https?:\/\//i.test(e.source) || /^touchpoint:/i.test(e.source),
          `${c.slug}:${d.index} evidence source not checkable: ${e.source}`,
        );
      }
    }
  }
});

// ── channel is a DECLARED value, never a substring sniff ──────────────────

test("the anti-fabrication sentence must not reclassify a LinkedIn note as email", () => {
  // THE BUG, pinned. The old classifier lowercased the whole Channel paragraph
  // and tested /\bemail\b/ anywhere in it, so the CRM's own standing sentence —
  // "No email address was retrieved and none may be constructed" — flipped the
  // draft it appears in to channel:"email". Four live LinkedIn notes were
  // misrouted by the exact sentence that exists to prevent fabricating an
  // address, and a queued line routes on this field.
  const sentences = [
    "No email address was retrieved and none may be constructed.",
    "No mailbox has been recorded and none has been constructed.",
    "No SIFMA staff email address was retrieved.",
    "Do not guess an email address; there is no published email for this person.",
  ];
  for (const s of sentences) {
    const [d] = parseDrafts(
      parseSections(
        [
          "## Draft — first touch",
          "",
          `**Channel:** LinkedIn connection request with note. **280 characters** (limit 300). ${s}`,
          "",
          "> Body text long enough to be a real message for this assertion.",
        ].join("\n"),
      ),
    );
    assert.equal(d.channel, "linkedin", `"${s}" reclassified the channel`);
  }
});

test("every live draft that declares LinkedIn is classified LinkedIn, both lanes", () => {
  const all = [
    ...liveContacts().flatMap((c) => c.drafts),
    ...parseAlumniDrafts(read("alumni", "pipeline.md"), parseAlumniPipeline(read("alumni", "pipeline.md"))),
  ];
  let checked = 0;
  for (const d of all) {
    if (!/^\s*\*{0,2}linked\s?-?in\b/i.test(d.channelNote || "")) continue;
    checked++;
    assert.equal(d.channel, "linkedin", `"${(d.channelNote || "").slice(0, 70)}" -> ${d.channel}`);
  }
  assert.ok(checked >= 10, `only ${checked} LinkedIn declarations found — is the corpus intact?`);
});

test("a channel is read from the declaration, including a heading parenthetical", () => {
  const decl = (channel, heading = "## Draft — first touch") =>
    parseDrafts(
      parseSections(
        [heading, "", channel ? `**Channel:** ${channel}` : "", "", "> A message body long enough to count."].join("\n"),
      ),
    )[0].channel;

  assert.equal(decl("Email to peter@example.com — published, first-party."), "email");
  assert.equal(decl("LinkedIn DM, after she accepts the request in Draft 1."), "linkedin");
  assert.equal(decl("X DM."), "x");
  assert.equal(decl("Text message, he gave Kenneth his number."), "text");
  assert.equal(decl("In-person, at the colloquium."), "in-person");
  // `**Channel — …**` carries the bold across the value; the closing marks must
  // not survive onto the front of it or the anchored match silently fails. This
  // is what made every alumni draft read `unspecified` on the first pass.
  assert.equal(
    parseDrafts(
      parseSections(
        ["## Draft — x", "", "**Channel — LinkedIn connection note, 300-char limit.**", "", "> Body long enough to count."].join("\n"),
      ),
    )[0].channel,
    "linkedin",
  );
  // Declared in the heading's parenthetical — chris-droussiotis.md's only
  // declaration, since its channel paragraph is a retrieval instruction.
  assert.equal(decl("", "## Draft — first touch (email, OVERDUE since 2026-07-29)"), "email");
  // A parenthetical that is not a channel must not be read as one.
  assert.equal(decl("", "## Draft — first touch (send 2026-08-12)"), "unspecified");
  // Prose mentioning a channel is not a declaration.
  assert.equal(decl("", "## Draft 2 — post-accept DM"), "unspecified");
  // A URL's slashes must not read as a list of alternatives.
  assert.equal(decl("LinkedIn connection request with note to https://www.linkedin.com/in/x/"), "linkedin");
});

test("a RESOLVED preamble does not hide the declaration behind it", () => {
  // "**Channel — RESOLVED 2026-08-05. X DM to `@quintendf`.**" — the writer
  // pinned the channel down and recorded when. Reading only the first clause
  // saw "resolved 2026-08-05", declared nothing, and fell through to a stale
  // heading that still offered two options.
  const decl = (channel, heading = "## Draft — first touch (X DM or LinkedIn connection note)") =>
    parseDrafts(
      parseSections([heading, "", `**Channel — ${channel}**`, "", "> Body long enough to count."].join("\n")),
    )[0];

  assert.equal(decl("RESOLVED 2026-08-05. X DM to `@quintendf` (`https://x.com/quintendf`).").channel, "x");
  assert.equal(decl("RESOLVED 2026-08-04: LinkedIn, `https://www.linkedin.com/in/chrysb/`.").channel, "linkedin");
  // The paragraph beats the heading — the heading is history, the paragraph is
  // the resolution.
  assert.equal(decl("RESOLVED. Email to a published, first-party address.").channel, "email");

  // And the guard that makes clause-scanning safe: a NEGATING clause is not a
  // declaration, so the anti-fabrication sentence still cannot declare email.
  const [neg] = parseDrafts(
    parseSections(
      [
        "## Draft — first touch",
        "",
        "**Channel — RESOLVED. Email addresses are not published for this person, so use the note.**",
        "",
        "> Body long enough to count.",
      ].join("\n"),
    ),
  );
  assert.notEqual(neg.channel, "email", "a negated clause must not declare a channel");
});

test("a declaration offering two channels picks neither, and blocks the queue", () => {
  // "X DM or LinkedIn connection note" is two doors and no choice. Taking the
  // first is the same guess the substring sniff was making. Two live drafts
  // (daniel-reid-cahn, quinten-farmer) declare exactly this way.
  for (const heading of [
    "## Draft — first touch (X DM or LinkedIn connection note, send 2026-08-25)",
    "## Draft — first touch (email or LinkedIn, whichever resolves first)",
  ]) {
    const [d] = parseDrafts(
      parseSections([heading, "", "> A message body long enough to be a real draft."].join("\n")),
    );
    assert.equal(d.channel, "unspecified", heading);
    assert.equal(d.channelAmbiguous, true, heading);
    assert.ok(
      d.quality.reasons.some((r) => r.includes("picks none")),
      String(d.quality.reasons),
    );
  }

  const [single] = parseDrafts(
    parseSections(
      ["## Draft — x", "", "**Channel:** X DM to @handle.", "", "> Body long enough to count."].join("\n"),
    ),
  );
  assert.equal(single.channel, "x");
  assert.equal(single.channelAmbiguous, false);
});

// ── the fund lane is gated on the same terms ──────────────────────────────

test("alumni drafts parse from pipeline.md and carry a quality object", () => {
  // Before 2026-08-10 parseDrafts ran only inside parseContact, so pirate's
  // drafts had no `quality` at all and recordDecision enforced nothing on them.
  const text = read("alumni", "pipeline.md");
  const rows = parseAlumniPipeline(text);
  const drafts = parseAlumniDrafts(text, rows);
  assert.ok(drafts.length >= 10, `only ${drafts.length} alumni drafts parsed`);
  for (const d of drafts) {
    assert.ok(d.quality, "an alumni draft with no quality object is ungoverned");
    assert.ok(Array.isArray(d.quality.reasons));
    assert.ok(d.body.length > 40, `alumni draft "${d.label}" has no real body`);
  }
});

test("an alumni draft naming nobody in the pipeline table is not approvable", () => {
  const rows = parseAlumniPipeline(read("alumni", "pipeline.md"));
  const [d] = parseAlumniDrafts(
    [
      "## Draft — Someone Whollynot Inthetable — Nov 4 panel (send 2026-08-12)",
      "",
      "**Channel:** LinkedIn connection note.",
      "",
      "**Evidence:**",
      "- work — Ran a global equity sales desk at a named firm for seventeen years — https://example.org/a (retrieved 2026-08-10)",
      "- event — Spoke at the 2026 markets colloquium on campus — https://example.org/b (retrieved 2026-08-10)",
      "",
      "> A message body long enough to be a real draft for this assertion.",
    ].join("\n"),
    rows,
  );
  assert.equal(d.row, null, "a heading naming nobody must not be joined to a row");
});

test("every live alumni draft joins to a row, and the join survives a middle name", () => {
  const text = read("alumni", "pipeline.md");
  const rows = parseAlumniPipeline(text);
  const drafts = parseAlumniDrafts(text, rows);
  for (const d of drafts) {
    assert.ok(d.row, `alumni draft "${d.label}" matched no pipeline row`);
  }
  // The table carries "Kevin Thomas Grier"; the heading says "Kevin Grier".
  // Requiring every token dropped this match and left a verified invitee
  // looking unidentified.
  const grier = drafts.find((d) => /grier/i.test(d.label));
  if (grier) assert.match(grier.row.name, /Grier/);
});

test("the fund lane demotes `tie` — alumni status is the lane, not evidence", () => {
  const evidence = [
    "tie — Seton Hall University, Class of 1976, B.A. Economics per Form ADV — https://example.org/adv (retrieved 2026-08-10)",
    "tie — Stillman School alumnus and a past attendee of the alumni panel — https://example.org/b (retrieved 2026-08-10)",
  ];
  const doc = parseSections(
    [
      "## Draft — someone",
      "",
      "**Channel:** LinkedIn connection note.",
      "",
      "**Evidence:**",
      ...evidence.map((e) => `- ${e}`),
      "",
      "> Hall Street Fund - Seton Hall's student fund. Stillman alumni panel, Nov 4. Form ADV lists the 1976 Economics degree.",
    ].join("\n"),
  );

  // In the contacts lane a shared school is real signal and clears the gate.
  const [asContact] = parseDrafts(doc, { name: "A B", firm: "Seton Hall", seat: "" });
  assert.equal(asContact.quality.evidenceOk, true);

  // In the fund lane it restates the pipeline row and does not.
  const [asFund] = parseDrafts(doc, { lane: "fund", name: "A B", firm: "Seton Hall", seat: "" });
  assert.equal(asFund.quality.evidenceOk, false, "tie-only evidence must not clear the fund gate");
  assert.ok(asFund.quality.reasons.some((r) => r.includes("generic")), String(asFund.quality.reasons));
  assert.ok(!specificKindsFor("fund").includes("tie"));
  assert.ok(specificKindsFor("s-and-t").includes("tie"));
});

test("closing the fund gap does not change any live alumni draft's verdict", () => {
  // The threshold change is only meaningful if it costs nothing today: every
  // live alumni draft that passes must pass on a researched fact, not on being
  // an alum. If this ever goes red, pirate has shipped a tie-only draft.
  const text = read("alumni", "pipeline.md");
  const rows = parseAlumniPipeline(text);
  for (const d of parseAlumniDrafts(text, rows)) {
    if (researchRefusal(d)) continue;
    assert.ok(
      d.quality.specificKinds.length >= 1,
      `${d.label} passes with no specific kind under the fund threshold`,
    );
    assert.ok(!d.quality.specificKinds.includes("tie"), "tie must never count as specific in this lane");
  }
});

test("every blocked live draft states why, in the words the API returns", () => {
  for (const c of liveContacts()) {
    for (const d of c.drafts) {
      const r = researchRefusal(d);
      if (!r) continue;
      assert.ok(r.reasons.length > 0, `${c.slug}:${d.index} is blocked with no reason`);
      for (const reason of r.reasons) {
        assert.equal(typeof reason, "string");
        assert.ok(reason.length > 10, `${c.slug}:${d.index} reason is not a sentence: ${reason}`);
      }
    }
  }
});
