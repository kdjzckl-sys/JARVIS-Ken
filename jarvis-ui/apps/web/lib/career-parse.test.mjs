// @ts-check
// Run: node --test lib/career-parse.test.mjs
//
// Same two-kind split as network-parse.test.mjs, for the same reason:
//
//   1. Against the REAL files in areas/career/. hunter rewrites this board every
//      pass and the parser has to hold on what it actually writes, not on a
//      fixture that drifts from it.
//   2. Against synthetic strings for the exact behaviours the live data does not
//      currently exercise — chiefly A LIVE, UNBARRED REFERRAL PATH, which as of
//      2026-08-10 exists on zero roles. That branch is the whole point of the
//      feature, so it cannot go untested just because hunter hasn't found one
//      yet.
//
// NOTE ON COUNTS: hunter added 7 roles on 2026-08-09 alone. Live-data tests
// assert FLOORS and INVARIANTS, never frozen totals — a test pinned to "exactly
// 34 roles" goes red the next time the agent does its job.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync, existsSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import {
  BAR_PATTERNS,
  LIVE_STATUSES,
  PACKET_BAR,
  boardSplit,
  contactsMentioning,
  coverageGaps,
  employerKeys,
  isBarred,
  parseApplyQueue,
  parseHunterRun,
  parseReferralContacts,
  parseRole,
  referralIndex,
} from "./career-parse.mjs";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const VAULT = path.resolve(HERE, "../../../..");
const ROLES_DIR = path.join(VAULT, "areas/career/roles");
const CONTACTS_DIR = path.join(VAULT, "areas/network/contacts");
const TODAY = "2026-08-10";

function liveRoles() {
  if (!existsSync(ROLES_DIR)) return [];
  return readdirSync(ROLES_DIR)
    .filter((f) => f.toLowerCase().endsWith(".md") && !/^readme\.md$/i.test(f))
    .map((f) => parseRole(f.replace(/\.md$/i, "").toLowerCase(), readFileSync(path.join(ROLES_DIR, f), "utf8"), TODAY));
}

function liveHaystacks() {
  if (!existsSync(CONTACTS_DIR)) return [];
  return readdirSync(CONTACTS_DIR)
    .filter((f) => f.toLowerCase().endsWith(".md") && !/^readme\.md$/i.test(f))
    .map((f) => {
      const slug = f.replace(/\.md$/i, "").toLowerCase();
      return { slug, name: slug, text: readFileSync(path.join(CONTACTS_DIR, f), "utf8") };
    });
}

// ── frontmatter → role ────────────────────────────────────────────────────

test("parseRole reads the ROLE-SPEC frontmatter schema", () => {
  const role = parseRole(
    "acme-analyst",
    [
      "---",
      "employer: Acme Capital",
      "role: Summer Analyst",
      "lane: s-and-t",
      "status: open",
      "term: Summer 2027",
      'class_years: "stated: none"',
      "eligible: yes",
      "location: New York, NY",
      "opens: rolling",
      "closes: 2026-09-11",
      "date_confidence: stated",
      "score: 88",
      "score_note: strong edge fit",
      "apply_url: https://acme.example/apply",
      "source_urls:",
      "  - https://acme.example/careers",
      "lead_urls: []",
      'crm_link: ""',
      "packet: drafted",
      "sourced: 2026-08-01",
      'applied: ""',
      'revisit: ""',
      "---",
      "",
      "## Referral path",
      "None in CRM.",
      "",
    ].join("\n"),
    TODAY,
  );

  assert.equal(role.employer, "Acme Capital");
  assert.equal(role.role, "Summer Analyst");
  assert.equal(role.lane, "s-and-t");
  assert.equal(role.score, 88);
  assert.equal(role.closesDate, "2026-09-11");
  assert.equal(role.daysToClose, 32);
  assert.equal(role.rolling, false);
  assert.equal(role.live, true);
  assert.equal(role.packet, "drafted");
  assert.deepEqual(role.sourceUrls, ["https://acme.example/careers"]);
  assert.equal(role.crmLink, "");
  assert.equal(role.referralNone, true);
  assert.deepEqual(role.gateMissing, []);
  assert.equal(role.gateComplete, true);
});

test("the five-field gate reports its holes rather than filling them", () => {
  const role = parseRole(
    "hole",
    ["---", "employer: Someone", "status: unverified", "score: 66", "---", ""].join("\n"),
    TODAY,
  );
  // No role title, no eligibility, no dates, no first-party source. All four
  // named; none guessed.
  assert.equal(role.gateComplete, false);
  assert.deepEqual(role.gateMissing, [
    "role title",
    "eligibility",
    "dates",
    "first-party source url",
  ]);
  assert.equal(role.score, 66);
});

test("`stated: none` is an eligibility STATEMENT, not a missing field", () => {
  const role = parseRole(
    "zf",
    [
      "---",
      "employer: Z Fellows",
      "role: Z Fellows",
      'class_years: "stated: none — technical builders of all ages"',
      "closes: rolling",
      "source_urls:",
      "  - https://www.zfellows.com/",
      "---",
    ].join("\n"),
    TODAY,
  );
  assert.equal(role.gateComplete, true);
  assert.equal(role.rolling, true);
  assert.equal(role.closesDate, "");
  // Rolling never produces a day count — there is no date to count to, and
  // inventing 0 would render it as "closes today".
  assert.equal(role.daysToClose, null);
});

// ── the bar ───────────────────────────────────────────────────────────────

test("isBarred catches hunter's actual bar vocabulary, VERBATIM", () => {
  // Every string below is copied out of a role file on the live board. The two
  // marked REGRESSION are the ones an earlier pattern list read as open referral
  // paths — both were unmistakable warnings, and both would have put an ask in
  // front of a relationship hunter wrote three paragraphs to protect.
  const barred = [
    "both are **barred, not opportunities**",
    "`status: cold`, `blocked_by: anthony-russo.md`",
    "carries a SIG/prop angle but is hard-gated",
    "that is an employer-class adjacency, NOT a referral path",
    'explicitly *"not a resume, an internship request, or a referral ask"*',
    // REGRESSION — optiver-quantitative-intern-s2027.md
    "He is **not** an Optiver referral and must not be used as one.",
    "Same employer *class* (principal market maker)",
    // REGRESSION — morgan-stanley-early-insights.md
    "She is not a recruiter and must not be treated as one",
    "Do not route a program question through her.",
    "burn a genuine alumni relationship on an application logistics question",
  ];
  for (const t of barred) assert.equal(isBarred(t), true, `should be barred: ${t}`);

  const open = [
    "Warm intro available through a mutual at the firm.",
    "She offered to forward a resume to the desk head.",
  ];
  for (const t of open) assert.equal(isBarred(t), false, `should NOT be barred: ${t}`);
  assert.ok(BAR_PATTERNS.length > 0);
});

test("the verdict FAILS CLOSED — a mention with no path language is barred", () => {
  // No bar words anywhere, and still not a door: nothing here says anyone will
  // do anything. Under the old "barred only if a bar pattern matches" default
  // this rendered as an open referral path.
  const found = parseReferralContacts(
    "- `areas/network/contacts/pat-jones.md` — VP at the firm, Seton Hall '11.",
  );
  assert.equal(found.length, 1);
  assert.equal(found[0].barred, true, "no affirmative way in stated → not a path");
});

test("an affirmative path is recognised as one", () => {
  const found = parseReferralContacts(
    "- `areas/network/contacts/jane-doe.md` — offered to forward his resume to the partner.",
  );
  assert.equal(found.length, 1);
  assert.equal(found[0].barred, false, "an explicit offer IS a door");
});

test("parseReferralContacts reads both mention forms and scopes the verdict per chunk", () => {
  const section = [
    "Two contacts sit near this employer:",
    "",
    "- `areas/network/contacts/aaron-price.md` — TechUnited:NJ. `status: cold`,",
    "  `priority: low`, `blocked_by: anthony-russo.md`. Not a referral path.",
    "- `areas/network/contacts/jane-doe.md` — offered a warm intro to the partner.",
    "",
  ].join("\n");

  const found = parseReferralContacts(section);
  const bySlug = Object.fromEntries(found.map((f) => [f.slug, f]));

  assert.equal(found.length, 2);
  assert.equal(bySlug["aaron-price"].barred, true);
  // THE LOAD-BEARING ASSERTION. A chunk that bars one contact must not bar the
  // next one — collapsing them would render every referral on the board as
  // blocked, and the feature would show nothing but warnings.
  assert.equal(bySlug["jane-doe"].barred, false);
  // The wrapped second line of aaron-price's bullet is part of his chunk, not
  // a chunk of its own.
  assert.match(bySlug["aaron-price"].note, /blocked_by/);
});

test('a section declaring "None in CRM" bars every name below it', () => {
  // hunter's real structure: state the verdict, then record the near-misses so a
  // future pass does not mistake them for doors. The topic sentence governs —
  // otherwise the very list written to prevent a mistake becomes the mistake.
  const found = parseReferralContacts(
    [
      "**None in CRM.** No contact at this employer exists.",
      "",
      "- `areas/network/contacts/hopeful.md` — would happily intro if asked.",
    ].join("\n"),
  );
  assert.equal(found.length, 1);
  assert.equal(
    found[0].barred,
    true,
    'the section says there is no path; a bullet cannot quietly contradict it',
  );
});

test("parseReferralContacts ignores repo files that are not people", () => {
  const found = parseReferralContacts(
    "Packets build from `compass.md` + `memory.md`, escalated in `state.md`.",
  );
  assert.deepEqual(found, []);
});

test("a contact named twice keeps the stricter verdict", () => {
  const found = parseReferralContacts(
    [
      "- `areas/network/contacts/joe.md` — possible intro.",
      "- `areas/network/contacts/joe.md` — on reflection, hard-gated. Do not contact.",
    ].join("\n"),
  );
  assert.equal(found.length, 1);
  assert.equal(found[0].barred, true, "fail closed on a relationship");
});

// ── run log ───────────────────────────────────────────────────────────────

test("parseHunterRun reads packets/submitted, not extro's drafted", () => {
  const run = parseHunterRun(
    [
      "- **2026-08-09 — FIFTH PASS: prose line.**",
      "- 2026-08-09 | sourced 7 / packets 2 / submitted 0 | slug: hunter-daily",
      "<!-- packet-count: 2 -->",
    ].join("\n"),
    "2026-08-09",
  );
  assert.equal(run.lastRun?.date, "2026-08-09");
  assert.equal(run.lastRun?.sourced, 7);
  assert.equal(run.lastRun?.packets, 2);
  assert.equal(run.lastRun?.submitted, 0);
  assert.equal(run.lastRun?.slug, "hunter-daily");
  assert.equal(run.packetsToday, 2);
  assert.equal(run.reportedPacketCount, 2);
  assert.equal(run.ranToday, true);
});

test("a prose-only pass still reports a date", () => {
  const run = parseHunterRun("- **2026-08-08 — FOURTH PASS: no marker line.**", "2026-08-10");
  assert.equal(run.lastRun, null);
  assert.equal(run.lastEntryDate, "2026-08-08");
  assert.equal(run.ranToday, false);
});

// ── apply queue ───────────────────────────────────────────────────────────

test("parseApplyQueue counts numbered headings only, and flags a self-report gap", () => {
  const q = parseApplyQueue(
    [
      "---",
      "owner: hunter",
      "updated: 2026-08-09",
      "live_items: 5",
      "cap: 5",
      "---",
      "",
      "## 🔴 THE CLOCK — read this line and nothing else",
      "## ⏱ ONE 60-SECOND BROWSER CHECK — it expires tomorrow",
      "## 🔴 1 — Pear VC · Pear Fellows · **closes TODAY, Sun 2026-08-09 · 0 DAYS**",
      "## 🟠 2 — Dorm Room Fund · Investment Partner · **closes 2026-09-11 · 33 days**",
      "## The cap is full — what changed",
      "## How this file works",
    ].join("\n"),
    TODAY,
  );

  // The banner and housekeeping sections are NOT items. Counting them would
  // inflate the queue past its own cap and make `mismatch` meaningless.
  assert.equal(q.items.length, 2);
  assert.equal(q.items[0].employer, "Pear VC");
  assert.equal(q.items[0].role, "Pear Fellows");
  assert.equal(q.items[1].employer, "Dorm Room Fund");
  assert.equal(q.items[1].closesDate, "2026-09-11");
  assert.equal(q.items[1].daysToClose, 32);
  // The heading says "0 DAYS" for Pear because that was true when hunter wrote
  // it. Recomputed against today it is -1 — already closed.
  assert.equal(q.items[0].daysToClose, -1);
  assert.equal(q.reportedLiveItems, 5);
  assert.equal(q.mismatch, true, "file claims 5, two headings exist");
  assert.equal(q.overCap, false);
});

// ── employer matching + gaps ──────────────────────────────────────────────

test("employerKeys never yields a single word from a multi-word employer", () => {
  // THE REGRESSION THIS PINS. An earlier version took a "distinctive enough"
  // leading token and turned these into `scale`, `thrive` and `collide` — all
  // ordinary English that appears in networking prose about other people. Each
  // one would have reported a door Kenneth does not have.
  for (const name of ["Scale AI", "Thrive Capital", "Collide Capital", "Quadrillion Labs"]) {
    for (const k of employerKeys(name)) {
      assert.ok(
        k.split(" ").length >= 2,
        `"${name}" produced the single-word key "${k}"`,
      );
    }
  }

  assert.deepEqual(employerKeys("Scale AI"), ["scale ai"]);
  assert.deepEqual(employerKeys("Thrive Capital"), ["thrive capital"]);
  // Suffix stripping still runs where it leaves two or more words standing.
  assert.deepEqual(employerKeys("First Round Capital"), ["first round capital", "first round"]);
  assert.deepEqual(employerKeys("Dorm Room Fund"), ["dorm room fund"]);
  assert.deepEqual(employerKeys(""), []);
});

test("contactsMentioning matches the same text hunter greps", () => {
  const hay = [
    { slug: "a", name: "A", text: "He runs a desk at Optiver in Chicago." },
    { slug: "b", name: "B", text: "Citadel Securities, equities." },
  ];
  assert.deepEqual(contactsMentioning("Optiver", hay), [{ slug: "a", name: "A" }]);
  assert.deepEqual(contactsMentioning("Quadrillion Labs", hay), []);
});

test("coverageGaps holds to live + packet-eligible, and a real path removes the gap", () => {
  const mk = (over) =>
    parseRole(
      over.slug,
      [
        "---",
        `employer: ${over.employer}`,
        "role: Analyst",
        "lane: s-and-t",
        `status: ${over.status}`,
        'class_years: "stated: none"',
        "closes: rolling",
        `score: ${over.score}`,
        "source_urls:",
        "  - https://example.com",
        "---",
        "",
        "## Referral path",
        over.referral ?? "None in CRM.",
      ].join("\n"),
      TODAY,
    );

  const roles = [
    mk({ slug: "cold", employer: "Coldco", status: "open", score: 80 }),
    mk({ slug: "low", employer: "Lowco", status: "open", score: 50 }),
    mk({ slug: "parked", employer: "Watchco", status: "watch", score: 90 }),
    mk({
      slug: "warm",
      employer: "Warmco",
      status: "open",
      score: 85,
      referral: "- `areas/network/contacts/jane-doe.md` — offered a warm intro.",
    }),
    mk({
      slug: "nailed",
      employer: "Barredco",
      status: "open",
      score: 85,
      referral: "- `areas/network/contacts/joe.md` — hard-gated, do not contact.",
    }),
  ];

  const gaps = coverageGaps(roles, [], TODAY).map((g) => g.slug);
  assert.ok(gaps.includes("cold"), "live, packet-eligible, no path → a gap");
  assert.ok(!gaps.includes("low"), `below the packet bar of ${PACKET_BAR}`);
  assert.ok(!gaps.includes("parked"), "watch is not live");
  assert.ok(!gaps.includes("warm"), "a real path is not a gap");
  assert.ok(
    gaps.includes("nailed"),
    "a BARRED contact is not a path — the door is still missing",
  );

  const barredGap = coverageGaps(roles, [], TODAY).find((g) => g.slug === "nailed");
  assert.equal(barredGap?.barred.length, 1, "the bar rides along so the board can say why");
});

test("referralIndex inverts to contacts and puts live paths above bars", () => {
  const role = (slug, employer, referral, score) =>
    parseRole(
      slug,
      [
        "---",
        `employer: ${employer}`,
        "role: Analyst",
        "status: open",
        `score: ${score}`,
        "---",
        "",
        "## Referral path",
        referral,
      ].join("\n"),
      TODAY,
    );

  const idx = referralIndex([
    role("r1", "Alpha", "- `areas/network/contacts/pat.md` — hard-gated.", 90),
    role("r2", "Beta", "- `areas/network/contacts/pat.md` — happy to intro.", 70),
  ]);

  assert.equal(idx.pat.length, 2);
  assert.equal(idx.pat[0].barred, false, "the live path sorts first despite the lower score");
  assert.equal(idx.pat[0].employer, "Beta");
  assert.equal(idx.pat[1].barred, true);
});

// ── against the real board ────────────────────────────────────────────────

test("live: every role file parses and carries an employer", (t) => {
  const roles = liveRoles();
  if (!roles.length) return t.skip("no areas/career/roles/ in this checkout");
  for (const r of roles) {
    assert.ok(r.employer, `${r.slug}.md has no employer in frontmatter`);
    assert.ok(r.status, `${r.slug}.md has no status`);
  }
  assert.ok(roles.length >= 20, `board has ${roles.length} roles, expected a floor of 20`);
});

test("live: statuses stay inside the ROLE-SPEC vocabulary", (t) => {
  const roles = liveRoles();
  if (!roles.length) return t.skip("no areas/career/roles/ in this checkout");
  const known = new Set([
    "open",
    "watch",
    "applied",
    "interviewing",
    "closed",
    "killed",
    "unverified",
  ]);
  for (const r of roles) {
    assert.ok(known.has(r.status), `${r.slug}.md carries unknown status "${r.status}"`);
  }
  const split = boardSplit(roles);
  assert.equal(
    Object.values(split).reduce((a, b) => a + b, 0),
    roles.length,
    "the split must account for every role",
  );
});

test("live: every contact a role names resolves to a real contact file", (t) => {
  const roles = liveRoles();
  const hay = liveHaystacks();
  if (!roles.length || !hay.length) return t.skip("board or CRM absent in this checkout");
  const known = new Set(hay.map((h) => h.slug));
  for (const [slug] of Object.entries(referralIndex(roles))) {
    assert.ok(
      known.has(slug),
      `a role names areas/network/contacts/${slug}.md, which does not exist`,
    );
  }
});

test("live: hunter's recorded warnings all read as barred, none as a path", (t) => {
  const roles = liveRoles();
  if (!roles.length) return t.skip("no areas/career/roles/ in this checkout");
  const idx = referralIndex(roles);

  /**
   * THE REGRESSION GUARD FOR THE WHOLE FEATURE.
   *
   * As of 2026-08-10 every contact hunter has ever named on a role is a warning
   * it wrote so a future pass would not burn the relationship. Not one is an
   * open door. If the parser reports a path here, either hunter has genuinely
   * found one — in which case update this test with the role that produced it —
   * or the verdict has regressed to fail-open, which is how `cheryl-glory` and
   * `david-silber` were briefly rendered as referral routes.
   */
  const claimed = [];
  for (const [slug, hits] of Object.entries(idx)) {
    for (const h of hits) if (!h.barred) claimed.push(`${slug} → ${h.employer} (${h.slug}.md)`);
  }
  assert.deepEqual(
    claimed,
    [],
    `parser claims an open referral path. Verify against the role file before accepting:\n  ${claimed.join("\n  ")}`,
  );

  // The three hunter has warned about by name, so a silently-empty index cannot
  // pass this test by accident.
  for (const slug of ["joseph-sellitto", "cheryl-glory", "david-silber"]) {
    assert.ok(idx[slug]?.length, `${slug} is no longer named on any role — check why`);
    assert.ok(
      idx[slug].every((h) => h.barred),
      `${slug} is rendered as a referral path; hunter's file says otherwise`,
    );
  }
});

test("live: coverage gaps are all live and at or above the packet bar", (t) => {
  const roles = liveRoles();
  if (!roles.length) return t.skip("no areas/career/roles/ in this checkout");
  const gaps = coverageGaps(roles, liveHaystacks(), TODAY);
  for (const g of gaps) {
    assert.ok(LIVE_STATUSES.includes(g.status), `${g.slug} is ${g.status}, not live`);
    assert.ok((g.score ?? 0) >= PACKET_BAR, `${g.slug} scores ${g.score}, under the bar`);
  }
  // Clocked before rolling, soonest first — the ordering the desk relies on.
  const clocked = gaps.filter((g) => g.daysToClose !== null).map((g) => g.daysToClose);
  assert.deepEqual(clocked, [...clocked].sort((a, b) => (a ?? 0) - (b ?? 0)));
});

test("live: the apply queue holds to its own cap", (t) => {
  const p = path.join(VAULT, "areas/career/apply-queue.md");
  if (!existsSync(p)) return t.skip("no apply-queue.md in this checkout");
  const q = parseApplyQueue(readFileSync(p, "utf8"), TODAY);
  assert.ok(q.items.length > 0, "the queue parsed to zero items — the heading form changed");
  assert.equal(q.overCap, false, `${q.items.length} items against a cap of ${q.cap}`);
  for (const item of q.items) assert.ok(item.employer, `queue item ${item.n} has no employer`);
});

test("live: hunter's run log parses", (t) => {
  const p = path.join(VAULT, "areas/career/hunter/state.md");
  if (!existsSync(p)) return t.skip("no hunter/state.md in this checkout");
  const run = parseHunterRun(readFileSync(p, "utf8"), TODAY);
  assert.ok(run.lastRun, "no structured `sourced N / packets M` line found");
  assert.match(run.lastRun?.date ?? "", /^\d{4}-\d{2}-\d{2}$/);
  assert.ok(run.lastEntryDate, "no dated log line at all");
});
