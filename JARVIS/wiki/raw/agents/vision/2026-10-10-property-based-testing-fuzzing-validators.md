---
agent: vision
query: Property-based testing and fuzzing for validators and parsers: fast-check / Hypothesis, stating invariants instead of examples, shrinking, and where it finds the bugs example-based regression tests structurally miss
date: 2026-10-10
mode: concept
domain: secure-coding
top_finding: A property test is only as strong as its generator and its oracle. Against Kenneth's code, fast-check's default strings (printable ASCII only) never found the newline bypass in the ledger's proposed returnTo regex (0/20 seeds), while a 12-character targeted alphabet found it in 9/20. The shipped Alt. Ego safeReturnTo produced no counterexample in 6,000 generated cases. A metamorphic property pushed 105 wrapped placeholders through the real /network parse path and 53 got past the identity gate ("(TBD)", "_unknown_", U+2060/U+00AD prefixes).
applies_to: [jarvis, alt-ego, auctus]
connects_to: [2026-08-25-regression-tests-that-can-fail, 2026-07-14-safe-redirect-validation, 2026-07-30-shape-validation-at-trust-boundaries, 2026-08-04-unicode-security-human-review-controls, 2026-09-15-algorithmic-complexity-dos-parsers-work-budgets, 2026-06-06-input-validation-vs-output-encoding]
---

# Property-based testing and fuzzing for validators and parsers

## Mode
Concept. This is a technique Kenneth is learning, not a CVE or a landscape survey. I ran it against two of his real validators so the brief is measured, not just explained.

## Answer
An example-based test checks the inputs its author thought of. That author is usually the same person who wrote the validator, so the test shares the validator's blind spots. A property-based test (PBT) states an invariant that must hold for every input, for example "anything this validator accepts must resolve to our own origin". A generator then samples hundreds of inputs, and the runner shrinks any failure to a minimal counterexample. Coverage-guided fuzzing (libFuzzer, Atheris, Jazzer.js) is the byte-level cousin: it mutates raw input and keeps mutations that reach new code, and it is best at crashes and hangs in parsers.

Today's measurement shows the catch in both: **the generator's alphabet decides what is findable, and the oracle decides what counts as a bug.** fast-check's default `fc.string()` is printable ASCII only. Run against the ledger's proposed redirect fix, it found nothing in 20 seeds × 100 runs. A deliberate 12-character alphabet broke the same fix on 9 of 20 seeds. PBT with default generators is a confidence ritual, not a test.

## How it works

**The three parts.** Every property test has three pieces:
- a **generator** (fast-check calls it an *arbitrary*, Hypothesis a *strategy*);
- a **property**, a predicate that must hold for every generated value;
- a **runner** that samples, checks and shrinks.

Hypothesis's default is `max_examples = 100` [4]. fast-check's documented default `numRuns` is also 100 (not re-confirmed from the 4.10.2 source this run; the Parameters doc page returned 404). One hundred cases is a sample, not a proof. "No counterexample" means "none in this many draws from this distribution", nothing stronger.

**Shrinking** is what makes the output usable. On failure the runner reduces the input to a minimal case that still fails. In today's run, a failing `"/\n/e…"` shrank to exactly `"/\n/e"`: one slash, one newline, one slash, one host character. That is the bug, stated.

**Replay and determinism.**
- fast-check `check()` returns `counterexample`, `counterexamplePath` and the seed. Seed plus path replays the exact failure [2].
- Hypothesis saves failures to an example database (`.hypothesis/examples` by default) and replays them in the `reuse` phase. Its docs say plainly: "Do not rely on the database for correctness; to ensure Hypothesis always tries an input, use @example" [4].
- Hypothesis's built-in CI profile sets `derandomize=True`, `database=None`, `print_blob=True` and disables the deadline [4].

The discipline that follows: when a property finds a bug, pin the shrunk counterexample as an explicit example (`@example(...)`, or fast-check's `examples` option). That makes it a permanent regression test that fails on the unfixed code, which is the bar set in [[2026-08-25-regression-tests-that-can-fail]].

**Four property shapes that cover most validator and parser work:**
1. **Differential (oracle).** Compare your validator against the real parser downstream of it. For redirects, the oracle is the WHATWG URL parser, which browsers use to resolve `Location` and `location.href`. This is the strongest shape when an authoritative implementation exists, and it is the shape used in Part 1 below.
2. **Metamorphic.** Transform the input in a way that must not change the verdict. A placeholder wrapped in brackets is still a placeholder. A string with an invisible prefix is still the same string. This shape needs no oracle at all, which is why it is the workhorse for denylist-shaped checks (Part 2).
3. **Round-trip.** `parse(serialize(x)) == x`. This is the natural test for anything that writes frontmatter, JSON or CSV and reads it back.
4. **Post-condition / idempotence.** The validator's output must satisfy its own input rules, and `f(f(x)) == f(x)`.

**The oracle trap.** A property that re-asserts the formula the code under test was built from cannot fail. Lesson les-00011 records exactly this in the trading-sim realism check. The oracle must be independent of the implementation: a different parser, a spec, or a metamorphic relation.

**PBT vs coverage-guided fuzzing.**
- **PBT** uses typed generators and an explicit property. It is cheap, deterministic in CI, and runs inside the existing test runner.
- **Fuzzers** feed coverage back into byte mutation, so they reach deep parser states random sampling never hits. They find crashes, hangs and assertion failures, and they need a harness plus long runs.
- **Atheris** is Google's libFuzzer-based Python fuzzer. It supports Linux and macOS on Python 3.11–3.14 [5]; Windows is not listed, so on Kenneth's box it means WSL. Latest is 3.1.0, released 2026-06-17 on PyPI.
- **Jazzer.js** is libFuzzer-style, in-process and coverage-guided for Node, with a Jest integration [6]. It is not archived; npm `@jazzer.js/core` is at 4.0.0.

For validators, PBT is the right first tool. Fuzzers earn their setup cost on hand-written parsers of untrusted bytes: CSV/PDF ingestion and markdown/frontmatter parsers. They pair with the work-budget defenses in [[2026-09-15-algorithmic-complexity-dos-parsers-work-budgets]].

**WHATWG facts that drive Part 1** [7]:
- The basic URL parser removes leading and trailing C0 controls and spaces.
- It then removes **every ASCII tab and newline anywhere in the input**. That is recorded as a validation error, and parsing continues.
- For special schemes, a backslash is treated as a forward slash.
- So `/<TAB>/evil.com` and `/\evil.com` both resolve to `https://evil.com`. Measured in Node, both confirmed.

## How this applies to Kenneth's stack

All numbers below come from scratch scripts run against Kenneth's actual code, with fast-check 4.10.2 on Node in `%TEMP%/vision-pbt-20261010/`. Nothing was written into any repo.

### Part 1: Alt. Ego `safeReturnTo` (Google OAuth returnTo), differential vs the URL parser

The validator was loaded verbatim from `Alt.-Ego-/server/routes/auth.js:217-234` (fix commit `c1fcbb1`, 2026-10-03). The property: whatever the validator emits, resolved against `https://app.altego.example/start`, stays on that origin. The table shows how many of 20 seeds failed, at 100 runs each.

| Validator | default `fc.string()` | `binary-ascii` | targeted alphabet (`/ \ TAB LF e . : @ % ? # space`) |
|---|---|---|---|
| naive `v.startsWith('/')` (the original P0) | 12/20; shrunk to `/\&` | 7/20; `/\!` | 19/20; `//e` |
| ledger's proposed fix `/^\/[^/\\]/` | **0/20** | **0/20** | **9/20; shrunk to `/\n/e`** |
| **shipped `safeReturnTo`** | 0/20 | 0/20 | 0/20 |

What this says:
1. **The shipped fix holds.** It produced no counterexample in 6,000 generated cases across three generators. That is consistent with its design: it rejects all C0 controls and backslashes, rejects `//`, round-trips through `new URL`, and re-checks the normalized output against the same rules (`auth.js:228-233`). It is evidence, not proof.
2. **The ledger's proposed fix would have been a regression waiting to happen**, and default generators would have blessed it. The security-ledger entry (2026-09-30, `alt-ego (server/routes/auth.js:214,333) | open redirect ...`) still reads `open` with `fix: /^\/[^/\\]/.test(returnTo)`. The code shipped something stronger on 2026-10-03, but the ledger was never updated. Two consequences: the entry is stale, and its suggested fix is unsafe if anyone copies it to a surface where the value reaches a URL parser unencoded (`location.href = returnTo` client-side, an `<a href>`).
3. **Exploitability caveat, measured.** Through Express `res.redirect`, the tab case is defused: `encodeurl('/<TAB>/evil.com')` returns `/%09/evil.com`, and `%09` is not stripped by the URL parser. A raw newline in a header value should be rejected by Node's header validation (inference, not measured). So the proposed regex bites on client-side navigation, not on this server redirect. The point stands either way: the validator's correctness was resting on a downstream encoder it did not know about.
4. **Do next:** move this property into Alt. Ego's test suite as the regression guard for `c1fcbb1`, with the targeted alphabet and the shrunk counterexamples (`//e`, `/\&`, `/\n/e`) pinned as explicit examples. Then the fix cannot silently weaken.

### Part 2: JARVIS `/network` identity gate, metamorphic, through the real parse path

The gate path is `jarvis-ui/apps/web/lib/network-parse.mjs:1290-1301`: cell → `stripInlineMd` (`:168-181`) → `unresolvedGateFields` (`:1208`) → `isUnresolvedGateValue` (`:1192-1196`). The property: wrapping a known placeholder ("TBD", "unknown", "N/A", "pending", "?", "none", "unconfirmed") must leave it UNRESOLVED. The 105 cases are 7 placeholders × 15 wrappers.

| Held (stripped or matched) | Escaped the gate |
|---|---|
| bare, `**bold**`, `*italic*`, `` `code` ``, U+200B prefix, U+200D prefix, NBSP prefix | `_italic_`, `(TBD)`, `[TBD]`, `"TBD"`, **U+2060 word-joiner prefix**, **U+00AD soft-hyphen prefix**, `T.B.D.`, fullwidth `ＴＢＤ` |

**53/105 escaped.** fast-check found the first escape on run 1 and shrank it to `["TBD", "!"]`, i.e. `!TBD!`. The positive control held: "NA Partners LLC", "Nonesuch Capital", "Pendleton Advisors", "Not-For-Profit Trust Co" and "Goldman Sachs" all stay resolved. The gate is not over-blocking.

- **Why it misses.** `isUnresolvedGateValue` is a denylist of *spellings*, anchored with `^`. Any leading character the stripper doesn't remove defeats it. The 2026-07-29 P2 ("approve gate checks PRESENT, not RESOLVED") was closed by adding the denylist, so this is the residual of that fix.
- **Unicode residual.** The U+2060/U+00AD escapes are a residual of the 2026-07-29 bidi/zero-width P2 class. `stripUnicodeControls` removes U+200B and U+200D but not every invisible format character.
- **Live exposure today: none found.** A grep of the gate-field rows in all 409 `areas/network/contacts/*.md` found zero wrapped placeholders. The writers do wrap values in backticks (seen on Source URL rows), and backticks are stripped. This is a latent gap with low blast radius: the draft queue has no consumer, and Kenneth sends manually. Call it P3.
- **Fix sketch (untested; run the positive-control property before shipping):** derive a core before matching. `const core = t.normalize('NFKC').replace(/\p{Cf}/gu, '').replace(/[^\p{L}\p{N}]+/gu, ' ').trim();`. An empty core means unresolved. Match the placeholder regexes against `core`. `\p{Cf}` covers the whole invisible-format class (U+00AD, U+200B–U+200F, U+202A–U+202E, U+2060, U+FEFF) instead of a hand list, and NFKC folds fullwidth to ASCII.
- **Test gap.** `network-parse.test.mjs` has 75 `test(` cases, all example-based, and zero generated. This metamorphic property belongs there.

### Part 3: where the same move would have caught earlier ledger findings

- **Revolver class gate** (ledger 2026-08-17, P0). `'a'`, `undefined`, `null`, `''`, `0`, `{}` and `['A']` all fired to Class B. The property is "any value that is not an exact allowed token resolves to Class A". `fc.anything()` would have produced a counterexample on run 1. `bin/revolver/lib/revolver.mjs:96` still reads `if (c === 'A') return ceiling === 'A';`. I did not re-audit whether inputs are normalized upstream this run.
- **Cockpit `goalsWrite.ts` frontmatter line injection** (ledger 2026-07-11, P2). The round-trip property `parseGoal(serializeGoal(g))` deep-equals `g`, with titles drawn from a generator that includes CR/LF, finds it immediately. Current fix status not re-checked.
- **Revolver egress guard** (ledger 2026-08-17, P1). Zero-width, homoglyph and percent-encoding all bypassed it. The metamorphic property "the guard verdict is invariant under inserting U+200B / swapping a Cyrillic homoglyph / percent-encoding" is the exact test, and it only works with `fc.string({ unit: 'grapheme' })` or a targeted alphabet. **Default `fc.string()` cannot generate any of those characters** [1].

### Auctus Python deliverables (Streamlit/CSV tools)

Use Hypothesis for the input-cleaning and CSV/lead-normalization functions.
- **CI profile:** register `settings.register_profile("ci", derandomize=True, database=None, print_blob=True)` [4], so CI is reproducible and failures print a replay blob.
- **Generator default (from memory):** Hypothesis's `st.text()` draws from broad Unicode by default, the opposite of fast-check's ASCII default. Not re-confirmed from docs this run.
- **Fuzzing:** keep Atheris for a parser that ingests client-uploaded files, run under WSL.
- **Silent skips:** guard against suites that silently skip. Lesson les-00009: pytest exits 0 on an all-skipped suite. Hypothesis's health checks fail a test whose `assume()`/`.filter()` discards too much, which is the PBT analogue.

## How this connects to the wiki
- Strengthens: [[2026-08-25-regression-tests-that-can-fail]]. PBT is how you find the input; the pinned shrunk counterexample is the test that can fail. Same discipline, one level up.
- Strengthens: [[2026-07-14-safe-redirect-validation]]. It now has a measured differential test, plus the WHATWG tab/newline-stripping rule as the concrete reason "startsWith + second-char check" is not enough.
- Strengthens: [[2026-08-04-unicode-security-human-review-controls]]. The generator-alphabet point is the testing-side twin of that brief: if the generator can't emit U+2060, the test can't see the attack.
- Strengthens: [[2026-07-30-shape-validation-at-trust-boundaries]]. `fc.anything()` against a shape validator is the cheapest way to prove fail-closed on wrong types.
- Strengthens: [[2026-09-15-algorithmic-complexity-dos-parsers-work-budgets]]. Fuzzers find the hangs that budget is meant to bound.
- Contradicts: the security ledger's 2026-09-30 Alt. Ego open-redirect entry. Its status (`open`) and its suggested fix (`/^\/[^/\\]/`) are both wrong as of `c1fcbb1`.
- New page worth writing: [[property-based-testing]]. Concept page covering the four property shapes, the generator-alphabet rule and the oracle-independence rule.
- New page worth writing: [[metamorphic-testing]]. The oracle-free property shape that fits denylist-style checks.

## Where we're uncertain
- **"0/20 seeds" is not "secure".** It is no counterexample in 6,000 draws from three distributions. A different alphabet (Unicode slash look-alikes, `%2F`-style encodings) could still matter. The shipped validator's design argument carries as much weight as the test.
- **Header newline rejection.** The Express/Node claim that a raw newline in `Location` is rejected is an inference. Only the tab-to-`%09` encoding was measured.
- **fast-check `numRuns` default of 100** is from docs, not re-read from the 4.10.2 source (the API-reference URL 404'd). The `unit` default of `'grapheme-ascii'` IS confirmed from the official string-arbitrary doc [1].
- **Hypothesis `st.text()` default alphabet** is stated from memory (unverified this run).
- **The /network fix sketch is untested.** The `\p{Cf}` + NFKC approach must be run against the positive-control names before shipping. NFKC can also fold characters in real firm names.
- **Goldstein et al.** [8] was read at abstract level only, not the full paper.
- **Not checked this run:** Revolver and `goalsWrite.ts` current fix status.

## If Kenneth wants to push further
- **Model-based / stateful PBT** (`fc.commands`, Hypothesis `RuleBasedStateMachine`) against the JSON read-modify-write stores. This is the property-test form of the lost-update races Ultron keeps finding.
- **A 30-minute Atheris harness under WSL** on whichever Auctus deliverable parses uploaded CSV/PDF. It measures how quickly coverage-guided fuzzing finds what PBT doesn't.

## Sources

Accessed 2026-10-10. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **fast-check docs: `string` arbitrary.** https://fast-check.dev/docs/core-blocks/arbitraries/primitives/string/ — "By default, `unit` defaults to `'grapheme-ascii'`": printable ASCII only, no zero-width or combining characters. Tier: primary.
2. **fast-check docs: Runners.** https://fast-check.dev/docs/core-blocks/runners/ — `assert` vs `check`, `RunDetails` (`failed`, `counterexample`, `counterexamplePath`, `interrupted`). Tier: primary.
3. **npm registry: fast-check.** `npm view fast-check`: 4.10.2, modified 2026-09-19. The version used in the experiment. Tier: primary.
4. **Hypothesis API reference (settings, phases, database, health checks).** https://hypothesis.readthedocs.io/en/latest/reference/api.html — `max_examples=100`, deadline 200 ms, `.hypothesis/examples` database, CI profile, "use @example" rule. PyPI latest 6.168.5. Tier: primary.
5. **Atheris README.** https://github.com/google/atheris — libFuzzer-based Python fuzzer, Linux/macOS, Python 3.11–3.14, `instrument_imports`/`instrument_func`/`instrument_all`, `FuzzedDataProvider`. PyPI 3.1.0 (2026-06-17). Tier: primary.
6. **Jazzer.js README.** https://github.com/CodeIntelligenceTesting/jazzer.js — coverage-guided in-process Node fuzzer built on libFuzzer, Jest integration, not archived. npm `@jazzer.js/core` 4.0.0. Tier: primary.
7. **WHATWG URL Standard: basic URL parser.** https://url.spec.whatwg.org/#concept-basic-url-parser — "Remove all ASCII tab or newline from input"; backslash treated as slash for special schemes. Tier: primary.
8. **Goldstein, Cutler, Dickstein, Pierce, Head. "Property-Based Testing in Practice." ICSE 2024.** https://doi.org/10.1145/3597503.3639581 — 30 interviews at Jane Street. PBT's strength is complex code; its weaknesses are writing properties and generators and judging test effectiveness. Abstract read only. Tier: primary.
9. **Claessen & Hughes. "QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs." ICFP 2000.** https://doi.org/10.1145/351240.351266 — origin of PBT. Not re-read this run; cited as lineage only, not load-bearing. Tier: primary.
10. **Kenneth's code, read directly.** `Alt.-Ego-/server/routes/auth.js:214-234,383-385` (commit `c1fcbb1`, 2026-10-03); `JARVIS/jarvis-ui/apps/web/lib/network-parse.mjs:168-181,1163-1210,1278-1301`; `network-parse.test.mjs` (75 example tests); `bin/revolver/lib/revolver.mjs:96`. Tier: primary.
11. **Vision experiment, 2026-10-10.** `%TEMP%/vision-pbt-20261010/demo.mjs` and `part2b.mjs`: fast-check 4.10.2, 20 seeds × default runs per cell, plus exhaustive 105-case metamorphic sweep. `encodeurl` resolved from Alt. Ego's own `node_modules`. Tier: primary (measured).
12. **`areas/learning/security-ledger.md`.** Entries 2026-07-11 (goalsWrite), 2026-07-29 (network gate + Unicode), 2026-08-17 (revolver class gate + guard), 2026-09-30 (alt-ego open redirect). Tier: primary (internal record).

Save to: JARVIS/wiki/raw/agents/vision/2026-10-10-property-based-testing-fuzzing-validators.md — ready to /ingest after save.
