# Gate request: Alt. Ego rebuild 2026-10-28 (birth data first, chart-as-prior scoring, test drop-off, step telemetry)

From: PRISM (altego), integration by seat E3. For: ANVIL / ultron, pre-deploy audit.
Repo: Alt.-Ego- · branch `integ/rebuild-2026-10-28` · worktree `C:/Users/lionelke/Downloads/altego-wt/rebuild` · **tip `179b1b1`** (local, unpushed). Base = live tip `1b65457` (`origin/beta/friends-2026-10-05`).
Diff vs live: `git -C C:/Users/lionelke/Downloads/altego-wt/rebuild diff 1b65457..179b1b1` (6 files: alt-ego-app.html, index.html, privacy.html, server/public/auth-callback.html, server/routes/events.js, server/scripts/test-step-telemetry.mjs).

**Not included:** `97fa102` (6-digit sign-in code). Its ultron status (os/forge/audits/2026-10-27-altego-email-code-status.md) says it is not cleared: it needs fixes and a re-gate. It stays on its own branch.

## What Kenneth asked for
"I want the app to be like how it was when we private beta launched I want the user to put in their birth data, the test is the biggest fall off of users." Later decisions, Kenneth's: the chart is the STARTING READ (prior strength P = 1 keyword hit) and the answers reweight it; early stop must keep a >= 98% same-as-finishing promise.

## Surfaces to audit (ranked by what I would look at first)

### 1. Sign-in telemetry one-liners inside the auth seam (alt-ego-app.html + server/public/auth-callback.html), commit `10f54d2`
- `gateSignInGoogle`: `AE.track('signin_request', {method:'google', ok:true})` + `AE.flush(true)` (sendBeacon) **before** `signInWithOAuth` navigates; a second `ok:false` event on error.
- Google redirect path (auth seam, ~`location.href = backendUrl('/api/auth/google/start…')`): sets `sessionStorage['altego.auth.method'] = 'google'` beside the existing `altego.auth.pending` marker.
- `auth-callback.html` (web magic link): sets `altego.auth.method = 'email'` beside `altego.auth.pending`.
- Session boot: reads + removes `altego.auth.method` on every boot; when `captureFragment()` accepted a token, sends `signin_complete {method}` (only `google`/`email`, else `unknown`).
- Native `appUrlOpen` exchange success: `signin_complete {method:'email'}`.
- Claim: no auth decision reads `altego.auth.method`; it is a telemetry label only. The pending-marker check, the nonce, `safeReturnTo` and the native `ae_magic_pending` binding are untouched. **Please confirm** nothing in the token path changed (diff the auth seam between `1b65457` and `179b1b1`) and that a beacon before the redirect can't carry anything but `{name, anonId, sessionId, step:null, props:{method, ok}, path, referrer, ts}`.
- `signin_request` on the magic-link path now also carries `method:'email'` (was `{ok}`).

### 2. Events allowlist + new admin endpoint (server/routes/events.js), `10f54d2` + merge `39dc5a5`
- New closed prop schemas (`SCHEMA_PROPS` + `schemaProps`): every key is an enum, a bounded int, a boolean or a short id `^[a-z0-9][a-z0-9_.-]{0,39}$`; anything else is dropped. Applies to intake_start, intake_step_view/submit/abandon, intake_birth_submit, intake_birth_error, chart_computed, test_resume, early_stop_view/choice, signin_request/complete. Unit test: `node server/scripts/test-step-telemetry.mjs` (26/26), incl. "a birth date/time/place sent in props is never stored" and "answer text sent in props is never stored".
- New names: `test_resume` (server derives `step` from kind+idx; an item that doesn't exist is dropped), `early_stop_view`, `early_stop_choice`. New steps: `aligning`, `birth_time`, `birth_place`, `chart`, `reconfirm`, `rc1..rc3`.
- **New admin endpoint `GET /api/events/steps`** (behind the existing `adminOnly`): aggregates only (people per stage / enum split / screen; no anon_id, user_id or prop values returned). Inputs validated: `days` clamped 1..365; `from`/`to` must be real `YYYY-MM-DD` dates (else 400); `via` must be any|untagged|tagged, a `VIA_RE` tag, or `card:<one of 12 ids>` (else 400); `include_test` is `=== '1'`. Every value reaches SQL as a `$n` placeholder; date bounds are computed in SQL from `$1::text::date`. Things worth your eye: query cost (5 queries, each re-scans the window: fine at our volume, not at 1M rows), and that `excluded` uses `not in (subquery)` over anon_ids (anon_id is NOT NULL on insert).
- Live round trip on the **smoke** Neon branch (never prod): `node os/altego/beta-launch/step-funnel.mjs --selftest-live --base http://127.0.0.1:3079` = 26/26: POST with per-event anonId -> stored rows read back from the DB (props filtered, 2 invalid rows dropped, top-level-anonId POST stores nothing) -> endpoint deltas -> its own rows deleted. Also checks: no token -> 403, bad date -> 400, bad via -> 400. The script refuses a prod connection string and any non-local base.

### 3. Birth data handling (alt-ego-app.html, E1: `122a886` `cd17040` `74dba36` `3d2d5af` `ff1c718`), privacy (`674916f` area)
- Birth data is asked FIRST again, as at launch: pane 1 date (the only required answer; typed Month/Day/Year, `bday-*` autocomplete), pane 2 time with "I don't know my time" (midday, ascendant confidence low), pane 3 place type-ahead with "I don't know where" (no lat/lon/tz invented: solar whole-sign houses, no ascendant). Name + gender fields removed from this step.
- **Guests (no account):** birth inputs + chart live in the browser under `altego.*` keys during the run, exactly like the post-reveal unlock did since 10-08, and reach `/api/profile` only when the person saves (signs in from the save gate) or is already signed in. Please re-check against the guest-run claim rules you set on 10-22 (`altego_save_intent`, same tab, empty account): the new thing is that a guest now has birth data in storage from the FIRST screen, not only after the reveal, so a walk-away guest on a shared device leaves a DOB in localStorage until the next `goToIntake()` (which deletes `BIRTH_KEYS`) or a sign-out wipe.
- **Shared device:** `goToIntake()` deletes `rawInput`, `normInput`, `chart`, `traitGraph`, `phase1Reveal`, `chartSignature`, `chartTruthReport` and (E2) `phase2Answers`, `phase2Extraction`, `modelRead` before a run. Sign-out wipe (c3548f0 / 3225d8d) unchanged. `shared-device.mjs` result below.
- Telemetry never carries the birth values: `intake_birth_submit` = `{birth_time: exact|approximate|unknown, has_place, from}` only (schema-enforced server-side, live-tested).
- `privacy.html` §2 birth row rewritten (asked at the start; date required; time/place optional with "I don't know"; used for chart + report + the starting read of the archetype; kept in the browser during the initiation, stored when results are saved; dated note that 8-28 Oct they were optional and post-reveal). "Last updated 28 October 2026". Landing FAQ "Do I need my birth date?" now says yes. Please check the privacy claim "stored on our database when you save your results (straight away if you are already signed in)" against the profile sync path (`scheduleProfileSync` from `saveState()` in `goToPhase1`).

### 4. Prior scoring (alt-ego-app.html ENGINE, `7614169` `ff1c718` `674916f`) + early stop (`e1af607`…`ce1a429`)
- `CHART_SCORE = 'prior'` default (`globalThis.ALTEGO_CHART_SCORE` can select `'0.05'`/`'off'` in a harness; any other value falls back to `'prior'`). Score: `P*start_k + (hits_k - KW0_k) + D*(K/20)*(phil_k - PH0[K]_k)/C0`, P = 1, D = 4, constants injected from `prior-constants.json`. `V.scoring = 'prior-v1-p1-d4-zscore'`. Model read is NOT mixed in under prior mode (needs a re-eval first).
- Early stop: checkpoints 8/12/16, theta 1.0 in hit units, read from `TEST_CONFIG` at call time via `ENGINE.scoreMargin`; the "locked in / rarely changes" promise copy shows only when `TEST_CONFIG...sameAsFull >= 0.98` (0.9825). **Hard rule held:** 674916f (prior margins in hits) never sits on a tip without E2's theta 1.0 commit (ce1a429 merged first).
- Not a security surface, but a correctness one: a wrong margin unit would stop people far too early. Verified, see results.

## Commits (integ/rebuild-2026-10-28, oldest first)
E1 `feat/birth-first-2026-10-28`: `122a886` birth first · `8790751` fresh run clears answers · `cd17040` 3 birth panes + endowed progress · `74dba36` place busy state · `3d2d5af` report reachable + 4-section preview · `7614169` scale fix + chart switch · `ff1c718` starting read UI · `674916f` chart-as-prior P = 1.
E2 `feat/test-dropoff-2026-10-28`: `e1af607` TEST_CONFIG + starters/skip + resume · `20e0369` progress without totals · `98a579e` starter fixes + fold · `b34c3af` R3 config · `2d0d0fd` config-only early stop + promise gate · `ce1a429` R3 FINAL early stop · `070a2e3` Continue + Skip one row · `c7f5500` action row never wraps.
E3 `feat/step-telemetry-2026-10-28`: `10f54d2` telemetry.
Merges: `dffb675` (E3) · `9b70dff` (E2 @ce1a429) · `39dc5a5` (E1; conflict in goToIntake resolved; +birth_time/birth_place steps) · `4c6388d` (E2 @c7f5500) · `179b1b1` (entry copy without totals; early-stop comment).

## Test results on the integ tip
See "Results" below (filled in by E3 as each suite ran; a timeout is reported as a timeout, never a pass).

## Results
All on `179b1b1` unless marked. The PRISM session that ran E3 died at 17:28 ET (box out of RAM) before E3 wrote this section; JARVIS filled it in from E3's transcript and the suite logs it wrote (`%TEMP%/e3-*.log`), each result checked against its log, not E3's narration.

| Check | Result |
|---|---|
| Scoring reproduces R3 FINAL (r3prior, both banks) | PASS, identical: top-1 74.1 / 64.5%, same-as-finishing 98.25 / 98.67%, 13.78 / 16.06 picks, flip 14.06 / 20.45%; 0 mismatches in 5,520 checks per bank |
| App scorer == R3 formula (`e1-prior-verify.mjs`, both banks) | PASS: 0 pick, 0 margin, 0 starting-read mismatches in 6,480 checks per bank |
| Telemetry schema unit test (`server/scripts/test-step-telemetry.mjs`) | PASS 26/26 |
| Telemetry live round trip, smoke Neon branch (never prod) | PASS 26/26 |
| App inline-script syntax | PASS (8 scripts, 0 errors) |
| Test drop-off suite (E2's) | PASS 41/41, incl. T3b: at 375x667 Continue and Skip sit at y=629 of 667 (above the fold) |
| Early-stop regression | PASS 14/14 (clear user offered at checkpoint 8; probe leaves every ENGINE key byte-identical) |
| E2E intake, Chromium | PASS: reveal reached in 56 steps, 0 console errors, 0 page errors, EXIT 0 (`e3-e2e-chromium.log`) |
| E2E intake, WebKit (iPhone Safari engine) | PASS: reveal reached in 57 steps, 0 console errors, 0 page errors, EXIT 0 (`e3-e2e-webkit.log`) |
| Guest flow (`guest-flow.mjs`) | PASS 27/27, EXIT 0 (`e3-guest.log`); includes the 10-22 claim rules: same tab + empty account claimed, account with data not claimed, stale save intent not claimed, other tab not claimed |
| Shared device (`shared-device.mjs`) | PASS 12/12 on `179b1b1`, 0 page errors (re-run by JARVIS 2026-10-28 evening against a static serve of the worktree, `/api/**` aborted). Includes R1 503-then-B, R2 handoff, R4a-d push/pull ownership races. |
| Origin Card render (`server/scripts/test-origin-card.mjs`) | PASS 13/13 on `179b1b1`: chart A vs chart B vs no chart give byte-identical PNGs in both themes (ink, paper; Glow retired 10-18, so 2 themes, not 3), not vacuous (10/10 marks drawn), theme-name prototype keys rejected, 0 page errors. |
| Combination variety vs live (R3, vm engine, no browser) | integ more varied than live on both banks: signal users 487 / 475 distinct primary-secondary-shadow combos vs 433 / 430, top-10 share 15.4 / 18.6% vs 19.9 / 19.3%; zero-signal users 320 / 312 vs 189 / 180. Write-up: `os/altego/benchmark/R3-TEST-DESIGN.md` ("R3 COMBOS") |

## Verdict
**Ultron, 2026-10-28: CONDITIONAL GO on `179b1b1`.** 0 P0 / 0 P1 / 0 P2, 4 P3. Brief: `os/forge/audits/2026-10-28-altego-rebuild-gate.md`. Conditions: (1) shared-device passes on `179b1b1`: **met**, 12/12; (2) push exactly `179b1b1`; (3) no env change (`RESEND_API_KEY` stays unset). The P3s (events `/steps` breakdown values unchecked; prompt step names are positions, not ids; `altego_prompt_draft` survives sign-out/restart; birthplace "kept in your browser" copy) go on a follow-up branch off `179b1b1` for the next push and re-gate.

Correctness note for the audit (not new in this diff): the secondary-exclusion rule compares an archetype id to a shadow name, so it never fires on live or on integ (0 of 1,680 simulated users). Kenneth decides whether to delete it or define it; either way it should not be "fixed" silently, since a working exclusion would cut variety.
