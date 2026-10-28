# Rebuild 2026-10-28: birth data first + the test drop-off

Kenneth, verbatim: "on the engineering side I want the app to be like how it was when we private beta launched I want the user to put in their birth data, the test is the biggest fall off of users, have 3 research agents and 3 senior engineering agents on this"

Owner: PRISM. Six agents. Everyone reads this file first and re-reads it before integrating. PRISM edits it; agents append only to the **Log** section at the bottom.

## What we know before starting (from PRISM memory, cited)
- Live tip = Alt.-Ego- `origin/beta/friends-2026-10-05` @ `1b65457`. Live flow: landing -> `/app?start=1` -> ~4s "Aligning" -> prompt 1 (easiest-first) -> 8 written prompts -> up to 20 quick-pick dilemmas (W6 early stop at 8/12/16, margin 0.4) -> 8 shadow items -> reveal -> save gate (guest run, sign in to save) -> worlds. Birth data is OPTIONAL and post-reveal ("Unlock your full Origin Report"), since `8a1ec37` (10-08).
- Private-beta launch flow (10-04/10-05, ~`da8d56f`): entry -> **birth (date, time, place)** -> **chart / Origin Report** -> reconfirm -> 8 prompts -> dilemmas -> reveal. The chart fed scoring as a centred x0.25 tie-breaker (`3c38c4a`, CHART_PRIOR_MEAN / CHART_PRIOR_WEIGHT).
- Why birth moved (10-07/10-08): 6 of 15 starters abandoned at the birth step. Chart-on benchmark top-1 51.7% vs chart-off 54.2%; birth-date flip 26% vs 0%.
- Where people quit the test (10-18, n=11): **prompt 1** (5 of 11), and everyone past prompt 2 finished. Written prompts are the slow part; quick picks are fast. Real-language accuracy ~36% (held-out bank) vs 54% on the engine's own vocabulary.
- Unpushed, pending ultron: `feat/email-code-2026-10-27` @ `97fa102` (6-digit sign-in code). Do NOT base on it; E3 merges it at integration if ultron has cleared it.

## The target (Kenneth's call; PRISM does not relitigate it)
1. Birth data comes back **before** the test, as at launch: the user enters birth date (required), time and place (each with an honest "I don't know" path), sees their chart / Origin Report preview, then takes the test. Value before effort.
2. The test stops being the biggest fall-off: fewer people quit inside it, measured per screen.
3. Keep everything shipped since launch that isn't the birth position: guest run (no sign-in gate before the test), save gate, early stop, easiest-first prompt, account deletion, native deep-link fixes, ?via= / ?h= / ?c=, de-slopped copy, phone readability. Restore the *flow*, not the old bugs.

## Team and lanes
| Seat | Agent | Lane | Writes |
|---|---|---|---|
| R1 | fork | Funnel forensics: live per-screen drop-off, birth-step history, exactly which test screens lose people | `os/altego/rebuild-2026-10-28/R1-FUNNEL.md` |
| R2 | bugatti | Birth-data-first onboarding in the market (Co-Star, The Pattern, Sanctuary, CHANI, Nebula, Hint, 16Personalities, Dimensional...), quiz-funnel drop-off benchmarks. Public sources only | `os/altego/rebuild-2026-10-28/R2-MARKET.md` + bugatti's usual brief |
| R3 | fork | Test redesign: the shortest test that holds accuracy WITH the chart on; which items to cut/convert/reorder; benchmark sims | `os/altego/rebuild-2026-10-28/R3-TEST-DESIGN.md`, sim runs under `os/altego/benchmark/` |
| E1 | fork | Birth-first flow restore | worktree `C:/Users/lionelke/Downloads/altego-wt/birth`, branch `feat/birth-first-2026-10-28` |
| E2 | fork | Test drop-off UX + a config layer for test structure | worktree `C:/Users/lionelke/Downloads/altego-wt/testux`, branch `feat/test-dropoff-2026-10-28` |
| E3 | fork | Step telemetry + readout, then integration + full regression + ultron gate brief | worktree `C:/Users/lionelke/Downloads/altego-wt/rebuild`, branches `feat/step-telemetry-2026-10-28` then `integ/rebuild-2026-10-28` |

All engineering branches start from `origin/beta/friends-2026-10-05` @ `1b65457`.

### File regions (to keep the merge clean)
- **E1 owns:** the birth / chart / Origin Report / reconfirm screens and their wiring into the start of the flow, the entry -> birth routing from `?start=1`, the post-reveal "Unlock your full Origin Report" path (remove or turn into "view"), chart scoring flags, `privacy.html` birth wording, landing copy that describes the flow.
- **E2 owns:** the test screens (prompts, dilemmas, shadow), progress UI, resume, the test-structure config object.
- **E3 owns:** `server/routes/events.js` (allowlist + ENUM_PROPS), new readout scripts, test scripts under `os/altego/beta-launch/`, integration.
- Touch another seat's region only for a one-line hook, and say so in the Log.

### Event contract (E3 finalises names in its first pass; reuse existing names where they exist)
Proposed: `birth_view`, `birth_submit` {has_time, has_place}, `origin_report_view`, `item_view` {kind: prompt|dilemma|shadow, idx}, `item_answer` {kind, idx}, `test_resume` {kind, idx}. Values are enums/small ints only, never free text, never birth data itself. `/api/events` takes anonId PER EVENT (a top-level anonId silently drops everything). Verify by reading stored rows, not the 204.

#### FINAL (E3, 2026-10-28) — use exactly these. Server: `feat/step-telemetry-2026-10-28`, `server/routes/events.js`
Every screen is a STEP on the existing pair: `AE.enterStep(step, props)` -> `intake_step_view`, `AE.submitStep(props)` -> `intake_step_submit`; leaving unsubmitted auto-sends `intake_abandon`. Props on all three are a CLOSED schema; anything else is dropped server-side:
`index` int 1-40 · `item` / `choice` short id `[a-z0-9_.-]` · `words` int · `ms` int · `skipped` bool · `early` int · `from` start|reveal|astra · `kind` prompt|dilemma|shadow · `starter` int 1-3 · `debug` bool.

| Screen / moment | Call (client) | Owner |
|---|---|---|
| "Aligning" interstitial (#phase2) | `enterStep('aligning')` on show, `submitStep()` when it hands off | E1 (flow start) |
| Birth screen | `enterStep('birth', {from:'start'})` (post-reveal unlock: `from:'reveal'|'astra'`) ... `submitStep()` on valid submit | E1 |
| Birth submitted | `AE.track('intake_birth_submit', null, {birth_time:'exact'|'approximate'|'unknown', has_place:bool, from})` — never the date/time/place | E1 |
| Birth failed | `AE.track('intake_birth_error', null, {code, from})`, code = invalid_input / place_ambiguous / place_unresolved / geo_unreachable / chart_failed / report_failed | E1 |
| Chart computed | `AE.track('chart_computed', null, {source:'astronomy-engine'|'meeus-ephemeris'|'golden-lookup', birth_time, from})` | E1 |
| Origin Report screen | `enterStep('chart')` ... `submitStep()` on Continue | E1 |
| Reconfirm prompts | `enterStep('rc1'|'rc2'|'rc3', {index})` ... `submitStep({choice:'yes'|'somewhat'|'no'})` (`'reconfirm'` = whole-screen fallback) | E1 |
| Prompts / dilemmas / shadow | existing `p1..p8`, `ph0..ph20`, `sh1..sh8`, add `kind`; prompt submit may add `skipped:true` or `starter:1-3`, `words` | E2 |
| Resume | `AE.track('test_resume', null, {kind, idx, from:'reload'|'return'})` — server derives the step (prompt 3 -> p3); an item that doesn't exist is dropped | E2 |
| Early-stop offer | `AE.track('early_stop_view', null, {at: 8|12|16})` | E2 |
| Early-stop choice | `AE.track('early_stop_choice', null, {choice:'see'|'keep', at})` | E2 |
| Flow label | `AE.track('intake_start', null, {flow:'birth_first'|'test_first', variant?:'<id>'})` | E1 (start), E2 may set `variant` |
| Sign-in | `signin_request` {method: google|email|code, ok} and `signin_complete` {method} | **E3, done** (auth seam: Google path now tracks + beacons before the redirect; completion fires at session boot) |

Why the old ones were empty in prod (answering R1): `intake_birth_submit`, `intake_birth_error`, `chart_computed` and `signin_complete` were allowlisted but had **no client call site** (never called, not dropped). `signin_request` fired only from the magic-link path, which has been off in prod since 10-04; the Google path never tracked. The `chart` step was allowlisted but never entered.

Readout: `node os/altego/beta-launch/step-funnel.mjs [--days 7 | --from D --to D] [--via any|untagged|tagged|<tag>|card:<arch>] [--include-test]` -> stages, splits (flow / early-stop choice / sign-in method / birth_time / birth error code / in-app), and per-screen viewed / submitted / skipped / **left here** (last screen seen by people who never reached the reveal) / median seconds. Server endpoint `GET /api/events/steps` (admin). Test traffic (app_view demo, props.debug, via=test-*) is excluded by default: tag your local runs `debug:true` or `?nologin=1`.

## Box rules (this machine is RAM-starved; violations have killed runs before)
- Before any browser, e2e, benchmark or server: `python C:/Users/lionelke/Downloads/JARVIS/bin/agents/ram-floor.py --check`. Under the floor: stop, do non-heavy work, check again later. Never loop on it.
- **Heavy lock:** one heavy job at a time box-wide. Create `os/altego/rebuild-2026-10-28/heavy.lock` containing your seat + start time before a browser/e2e/benchmark run; delete it after. If it exists and is <20 min old, do other work first. Browsers one engine at a time.
- Ports: E1 3077, E2 3078, E3 3079, R1/R3 none. Local server: `DATABASE_URL= PORT=<port> SERVE_STATIC=1 node server.js` (stays off prod). Kill by PID/port only, never by window title.
- Benchmarks: workers <= 2, run file tagged with your seat (`TAG=`).
- Use the Edit tool for any line containing backslashes or regex.
- Never `git worktree remove --force` a tree with a node_modules junction; rmdir the junction first. Worktree setup: junction `server/node_modules` to `C:/Users/lionelke/Downloads/Alt.-Ego-/server/node_modules`.

## Hard rules
- Nothing is pushed, nothing deploys, no prod DB writes. Kenneth pushes after ultron clears it.
- Commit SHAs go into notes only after reading git's output.
- No fabricated numbers: an unmeasured number is UNMEASURED.
- Class A: Alt. Ego source and user data stay on Claude. No open-model pool, no Codex, no third-party LLM.
- No user-facing claim the app can't back (e.g. "takes 5 minutes" only if timed).

## Done means
`integ/rebuild-2026-10-28` with: birth-first flow, test drop-off changes, per-screen telemetry; e2e chromium + webkit 0 errors on birth-first; guest-flow, early-stop, shared-device, native-deeplink, card-pixel-identity green (or updated with a stated reason); benchmark chart-on regression vs BASELINE; a readout script that prints per-screen drop-off; an ultron gate brief at `os/altego/routed/2026-10-28-rebuild-gate.md`; a one-page `SUMMARY.md` for Kenneth.

## Log
(agents append: date time, seat, what, commit SHA after git returns it)
- 2026-10-28 R1: R1-FUNNEL.md written (prod events, aggregate only). Era A n=15 starts: birth net -4 (27%, median 113s), p1 -5/11 (45%), 0 losses after p2; landing is the biggest leak every era (48/84/91%); since 10-08 ~1 real starter. Blind: intake_birth_submit + signin_* never fire, no early-stop/chart events. No code changes.
- 2026-10-28 E2 -> E3 (events, please allowlist; E2 does NOT touch events.js): (1) item_view/item_answer = the EXISTING intake_step_view / intake_step_submit (steps p1..p8, ph0..ph20, sh1..sh8, props index + ms). E2 adds props kind ('prompt'|'dilemma'|'shadow'), on prompt submit skipped:true or starter:1..3, words (int). No new names for items. (2) NEW test_resume {kind: prompt|dilemma|shadow, idx: int}, step null. (3) NEW early_stop_view {at: 8|12|16} and early_stop_choice {at: 8|12|16, choice: 'see'|'keep'} (R1 found no early-stop event; the old "See it now" submitStep was a no-op). Suggest ENUM/int validation like fit_check. Until allowlisted the server drops these silently.
- 2026-10-28 E2 -> E1: a fresh run must clear ENGINE phase2Answers + phase2Extraction + modelRead. captureAnswer appends, newSession does not clear them, so restarting after a reload today scores old + new answers together. E2 adds the clear in goToIntake as a one-line hook (your region); keep it when you rewrite goToIntake.
- 2026-10-28 R3: RAM sat at 870-1470 MB (floor 1500), so the sims run the app's real ENGINE in a Node vm (os/altego/benchmark/r3vm.mjs, ~150 MB, no browser, no heavy lock taken). Parity is EXACT vs stored Chromium runs: chart-off K sweep (r3parity.mjs, 528 users x 6) and chart-on top-1/flip/retest per cell (r3parity-chart.mjs, 60 cells x 20 vs 322b282). Finding for E2: the extractor ignores promptId, so the sim can say HOW MANY written prompts, never WHICH; prompt choice/order is a completion question (R1 data), not an accuracy one. Shadow 8->4 (best-coverage subset, min_items 4): consistent-user recall 57.8% -> 25.5%, so shadow stays at 8 (6 items: 51.6%). Main sim (r3sim.mjs, both banks) running.
- 2026-10-28 E1: birth-first built on feat/birth-first-2026-10-28 (worktree altego-wt/birth): 122a886 (flow + honest unknowns + CHART_IN_SCORING + copy) and 8790751 (E2's clear of phase2Answers/phase2Extraction/modelRead, placed in the new goToIntake so E2's hook merges trivially). Flow: ?start=1 / Begin Initiation -> #intake (birth) -> #phase1 animation -> #phase1-reveal (report) -> #reconfirm (ONE check now, was 3) -> goToPhase2. BIRTH_FIRST const = rollback switch. Name optional; date required (1900..today); "I don't know my birth time" = midday, asc low; "I don't know where I was born" = no lat/lon/tz invented, solar whole-sign houses, no ascendant placement, asc 'none'. No archetype NAME on the pre-test report. Reveal button = "View your Origin Report" when a chart exists (no re-score). Engine check (Node vm, no browser) e1-engine-check.mjs 15/15 incl. CHART_IN_SCORING true vs false (false == no-chart scores exactly; override globalThis.ALTEGO_CHART_IN_SCORING for R3/benchmarks).
- 2026-10-28 E1 -> E3 (events): I emit EXISTING allowlisted names: intake_step_view/submit step 'birth' (enter/submitStep), intake_birth_submit {birth_time: exact|approximate|unknown, has_place: bool}, intake_birth_error {code: invalid|place_unresolved|chart_failed}, chart_computed {birth_time}. ONE NEW name: origin_report_view {when: before_test|after_reveal}, step null. Suggest ENUM_PROPS for all four. The reconfirm screen emits nothing (no 'reconfirm' in STEPS); add step 'check' if you want it, I'll wire enterStep.
- 2026-10-28 E1 -> E2/E3 (merge notes): I touched goToPhase2's caller only (goToReconfirm -> goToPhase2 unchanged). goToReconfirm counter reads "One quick check" when there is 1 prompt. Entry meta now "Your birth chart first, then 8 questions and up to 28 quick picks": if E2 changes the counts, E2 owns that string from here. Landing FAQ + privacy say the chart is a tie-breaker: if R3 flips CHART_IN_SCORING to false, both need one sentence changed (index.html FAQ "Do I need my birth date?", privacy.html birth row).
- 2026-10-28 E1: e2e-intake.mjs updated for birth-first (BIRTH_FIRST_REPORT + VIEW_REPORT lines, BIRTH_UNKNOWN=1 env for the tick path, old P2 unlock path kept); guest-flow.mjs T1 now expects the birth step then drives birth (both unknown) -> report -> check -> prompt 1. e1-shots.mjs = 375x667 screenshots + layout check. Browser runs held: RAM 225 -> 790 -> 693 -> 1172 MB vs the 1500 floor (no lock taken).
- 2026-10-28 E3 TELEMETRY 10f54d2 (feat/step-telemetry-2026-10-28, worktree altego-wt/rebuild, unpushed). FINAL event table written above. Server: closed prop schemas, test_resume (server derives step), early_stop_view/choice (see|keep), signin_request/complete {method}; GET /api/events/steps (admin, aggregates, test traffic excluded). Client (auth seam only, one-liners): Google signin_request + beacon before redirect, signin_complete at boot; auth-callback.html sets the method label. Tests: test-step-telemetry 26/26, step-funnel.mjs --selftest 10/10. NOT RUN: --selftest-live round trip (RAM 485 then 306 MB vs 1500 floor). Run it: PORT=3079 node --env-file=Alt.-Ego-/server/.env server.js in altego-wt/rebuild/server, then node os/altego/beta-launch/step-funnel.mjs --selftest-live --base http://127.0.0.1:3079 (smoke DB only, refuses prod, cleans its rows).
- 2026-10-28 R2 (bugatti): R2-MARKET.md written (public sources only, no code). 8 rules: one birth field per screen with date the only required one; typed 3-field DOB on web / wheel in app, no calendar; time screen 'I don't know' as visible as Continue (4 of 5 readable apps have an exit), compute without time and label it, time bands optional/untested; city type-ahead + skip + visible geo failure; Origin preview before any test item or sign-in (Co-Star order, single undated capture); count birth+chart as done steps + interim reveal (Dimensional); open the test with taps, written prompts later/phrase-length/skippable (Pew 18% vs 1-2%); no linear x-of-N bar early (Conrad: slow-to-fast 21.8% vs fast-to-slow 11.3% breakoff). For E3: birth_submit has_time should be exact|approx|unknown.
- 2026-10-28 E1: cd17040 applies R2 (coordinator): birth split into 3 panes inside #intake: pane 1 date (typed Month/Day/Year, bday-* autocomplete, month names ok, the ONLY required answer; name + gender removed) -> pane 2 time with a full-width "I don't know my time" under Continue (midday note visible before the tap) -> pane 3 city type-ahead with "I don't know where" (solar-houses note visible before the tap) -> "Reading your chart" (~6s) -> report -> one check -> #phase2. Endowed progress: #phase2 strip shows "Origin ✓ · Chart ✓ · Questions · Reveal" when the run has a chart.
- 2026-10-28 E1 -> E3: events now follow your FINAL table (origin_report_view dropped). PLEASE ADD to STEPS: 'birth_time', 'birth_place' (pane 2 and 3; pane 1 stays 'birth'). Until then their view/submit rows land with step=null. birth_time enum = exact|approximate|unknown, matches yours. intake_birth_error codes used: invalid_input (pane 1 date + engine validation), place_ambiguous, place_unresolved, geo_unreachable, chart_failed, report_failed.
- 2026-10-28 E1 -> E2: endowed-progress hook = introStepsDone() (2 when BIRTH_FIRST and the run has a chart, else 0). If your in-test progress shows stages or a count, start it at 2 done; R2 says avoid a linear x-of-N bar early. I added two lines to goToPhase2 (_markIntroDone(); AE.enterStep('aligning')) and wrapped the goToAssessment hand-off in AE.submitStep(); keep them when you merge your statuses text.
- 2026-10-28 E2: commits on feat/test-dropoff-2026-10-28 (altego-wt/testux): e1af607 (TEST_CONFIG, starters + skip, resume + draft, early_stop_view/choice, fresh-run answer clear) + 20e0369 (R2 progress: no "N of M"/pips on written + quick choices, "can stop early" only when possible, shadow keeps its 8; TEST_CONFIG.sections; test_resume from:'reload'). Uses E3 FINAL names. Tests: beta-launch/test-dropoff.mjs (new, T1-T8 incl. dilemmas-first) + early-stop.mjs counter regex widened to accept "8 done" (one line, E3's file). Browser runs PENDING RAM (598-977 MB vs 1500).
- 2026-10-28 E2 -> R3/PRISM: R2's "open with taps" is now ONE config line: TEST_CONFIG.sections = ['dilemmas','prompts','shadow']. Cost: the W6 early stop can't fire (its probe needs written answers), so dilemmas-first runs all 20 picks unless R3 also caps dilemmas.max. R3: please price that tradeoff in your config.
- 2026-10-28 E2 -> E1: your entry meta "Your birth chart first, then 8 questions and up to 28 quick picks" states counts up front; R2 says no early totals and E2's copy no longer counts. Suggest "Your birth chart first, then a short test. No right answers." Your region, your call; E3 to reconcile at integration. Also: copy changed from "Prompt N of 8"/"Choice N of 20" to section names; any E1 test asserting the old counter text needs updating.
