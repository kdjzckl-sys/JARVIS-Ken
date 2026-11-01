---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-10-28
scope: Alt.-Ego- integ/rebuild-2026-10-28 @179b1b1 vs live 1b65457 (6 files) - auth-seam telemetry, events.js closed schemas + GET /api/events/steps, birth-first storage/sync + privacy claim, early-stop margin unit. 97fa102 NOT in scope and NOT cleared.
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 4
vision_topics: 0
top_finding: No P0/P1/P2. The auth-seam delta is 4 telemetry lines, and every auth/sync/claim/guest function is byte-identical to live. Web ships at 179b1b1 once JARVIS's shared-device.mjs passes on the tip.
---

# Alt. Ego rebuild 2026-10-28: pre-deploy gate

## Verdict: CONDITIONAL (web push of exactly 179b1b1)

No P0, P1 or P2. Four P3s, none of which blocks the push.

**Conditions (all three must hold):**
1. **JARVIS's `shared-device.mjs` run on 179b1b1 exits 0 with every case passing.** The gate brief's own table lists it as not re-run on the tip, and the E1/E2 merge conflict (39dc5a5) landed in `goToIntake`, which is the most shared-device-critical function in the app. I verified it statically: the resolution is a superset of the base, E1 (674916f) and E2 (c7f5500/ce1a429) versions, and no wipe was dropped. The test is still the regression net for the 10-08 bleed class, so a red there means NO-GO until re-gated.
2. **The push is 179b1b1 exactly.** It descends from 1b65457 (verified), so it fast-forwards `origin/beta/friends-2026-10-05`. 97fa102 is not an ancestor (verified). It stays off this push.
3. **No env change rides with it.** `RESEND_API_KEY` stays unset. The 10-27 ship order for the sign-in code is unchanged.

The Origin Card render re-run is a functional check, not a security one. I recommend it before the push, but it is not a condition from me.

**Native:** this diff adds one telemetry line inside `appUrlOpen`, after the marker is consumed, and changes nothing else in the native seam. It introduces no native blocker. R4 still applies to any `cap sync`: grep `www/` after the build.

**Before reading week-1 numbers (not a ship gate):** fix SUMMARY.md's watch item 2 (P3-2). As written, it points Kenneth at the wrong screens.

## Scope

`git diff 1b65457..179b1b1` (alt-ego-app.html, index.html, privacy.html, server/public/auth-callback.html, server/routes/events.js, server/scripts/test-step-telemetry.mjs), read at the tip via `git show 179b1b1:<file>`. Checked against the code it calls into: the whole auth seam (alt-ego-app.html:21942-EOF), the gate controller, profile sync/claim, `_admin-guard.js`, `_db.js`, migrations/neon/0002_events.sql, routes/geocode.js, and the step-funnel.mjs consumer. Read-only. Nothing in any altego worktree was modified (worktree clean at 179b1b1 before and after). No browser, no server, no DB, no Render.

## Threat model

1. **Shared-device sequential humans** (dorm lounge, a phone passed around after a reel). This is the 10-08 / 10-22 history. What is new here: a guest now holds birth data in storage before the test, not only after the reveal.
2. **Login-CSRF / fixation attacker**, who wants another person's birth data and answers. Any change near the pending marker, the save intent or the claim is where this attacker gets in.
3. **Anonymous junk-writer on the public `/api/events`**, poisoning the funnel Kenneth will make product calls from, or getting strings into the operator's readout.

## Q1. Auth seam: CONFIRMED, nothing that decides auth changed

- **The seam diff is 4 lines.** A diff of alt-ego-app.html from the seam start to EOF (base :21300, tip :21942) shows exactly four insertions plus CSS: the `altego.auth.method` read/remove at boot (:22087-22090), `signin_complete` after `store()` (:22093), the `altego.auth.method='google'` write beside the pending marker (:22222), and `signin_complete {method:'email'}` after a successful native exchange (:22316). auth-callback.html adds one line (:129).
- **Every function on the auth/sync/claim/guest path is byte-identical** to 1b65457, compared body for body: `captureFragment`, `store`, `exchangeMagicToken`, `_applyGate`, `authFetch`, `backendUrl`, `applyProfileToState`, `pullProfile`, `pushProfile`, `scheduleProfileSync`, `_disarmProfileSync`, `onAltEgoSignedIn`, `_collectEngineState`, `_restoreEngineState`, `_wipeUserLocalState`, `gateSignOut`, `startGuest`, `guestGateDecision`, `isGuestRun`, `_markSaveIntent`, `_takeSaveIntent`, `openSaveGate`, `closeSaveGate`, `hideAuthGate`, `showAuthGate`, `enterApp`, `showWorldSelect`, `saveState`, `_guestDeepLink`, `originIsNative`. Only `goToIntake`, `goToPhase1`, `submitIntake` and `_repaintRevealFromState` changed, and none of them is auth. server/routes/auth.js, _tokens.js, profile.js, server.js, capacitor.config.ts, android/ and ios/ show zero diff, so `safeReturnTo` and the `ae_oauth_nonce` cookie are untouched.
- **`altego.auth.method` is a label only.** It has 2 writers (:22222, auth-callback.html:129) and 1 reader (:22090), whose value only selects the `signin_complete` method string. The pending check (:22055-22056) still reads only `altego.auth.pending`. The native binding (`ae_magic_pending` at :22195/:22292-22315) is unchanged, and the new track line sits after `removeItem`. The one prefix sweep over sessionStorage (`restart()`, :21376) clears it, which is the safe direction. Ordering in `gateSignInGoogle` is unchanged: `_markSaveIntent` first, then track+flush, then `signInWithOAuth`. If the extra `setItem` throws, a try/catch absorbs it.
- **Beacon: the claim is right about the event and imprecise about the beacon.** `signin_request` is exactly `{name, step:null, props:{method:'google', ok:true}, anonId, sessionId, path, referrer, ts}` (`track()`, :4502-4513). But `AE.flush(true)` sends the **whole pending queue**: up to 30 events tracked in the previous 4 s or less, such as `save_gate_view {inapp}`, `gate_view` or a `client_error {message<=200}`. These are the same events the timer would have sent by fetch, so there is no security delta:
  - `sendBeacon` sets no headers, so no bearer is sent, and a guest at the gate has no session anyway.
  - `path` is `location.pathname` only, with no search and no hash.
  - The full `document.referrer` goes only to our own origin, and the server cuts it to its origin (`referrerOrigin`).
  - Nothing in the queue carries auth material.
- **Telemetry semantics, for reading the funnel (not a finding).** `signin_complete` counts a token capture, before `/api/auth/session` validates it (:22093 runs before :22103). `signin_request {google, ok:true}` is sent before the redirect is known to happen. When Google is unconfigured, the same attempt also logs `ok:false`.

## Q2. events.js: closed schemas hold; /steps is sound; one P3

- **Write pipeline order** (events.js POST): `cleanProps` (flat primitives, 12 keys, strings <=200), then `fitCheckProps`, then `schemaProps` (:376), then the derived `test_resume` step (an unknown item is dropped), then the via check, then `ENUM_PROPS`, then `scrubVia`. `step` is accepted only if it is in `STEPS` (:393). Unit test reproduced: 26/26.
- **Can free text, a birth value or answer text be stored?**
  - **From the shipped client: no.** I enumerated every intake/auth `AE.*` call site in the tip. Props are only enums (`flow`, `code`, `source`, `birth_time`, `method`, reconfirm `yes|somewhat|no`), small ints (`index`, `idx`, `at`, `words`, `ms`, `starter`), booleans, and item/option ids from the bundled item files. The prompt submit sends `words` (a count), never the text (:11730-11736). `intake_birth_submit` sends `{birth_time, has_place, from}` (:11050). `startingRead` goes into `state.archetype`, not an event.
  - **From an arbitrary client:** an ID slot (`item`, `choice`: 40 chars of `[A-Za-z0-9_.-]`; ID_RE is case-insensitive, :125, despite the "lowercase" comment) or `variant` (24 chars) can hold an attacker-chosen token, and a date like `1990-04-12` matches. That is the attacker's own junk about nobody, not another user's data. `path` (200), `sessionId` and `anonId` (64) were always free columns. No way to store someone else's data was added.
- **GET /api/events/steps:**
  - `adminOnly`: fail-closed 503 with no token, 403 otherwise, header only, sha256 + `timingSafeEqual`.
  - Input validation: `days` is clamped to 1-365. `from`/`to` must be real calendar dates via a round-trip check, else 400. `via` must be any|untagged|tagged, a VIA_RE tag, or `card:<one of the 12 ARCH_IDS>`, else 400. Array params fall safe: `via=a&via=b` becomes `any`, and an array `from` gets a 400.
  - Every value reaches SQL as `$1..$9` (:703), and date bounds are computed in SQL.
  - Output is aggregates only. `stages`, `steps` and `left_here` carry server-side constant names. The one raw string out is `breakdowns.value`: P3-1.
  - The `not in (subquery)` NULL trap is **ruled out by the schema**, not only by the insert path: `anon_id text not null` (0002_events.sql:53).
  - `percentile_cont` only casts rows whose `ms` passes `^[0-9]{1,9}$`, so pre-deploy junk rows can't break the cast.
- **Query cost:** `win` is referenced several times, so Postgres materializes it once per statement. The table has no index that leads on `created_at` (indexes are `(name, created_at)`, `(anon_id, created_at)` and `(user_id)`), so each of the 5 statements per request seq-scans `public.events`. That is fine at beta volume and admin-only. Backlog it for when the table nears ~1M rows: `create index if not exists events_created_idx on public.events (created_at);`.

## Q3. Birth data: guest storage ruled acceptable (P3, no fix); privacy claim accurate

- **When DOB reaches storage.** Across panes 1-2 the date exists only in the DOM (hidden `rawDate`, :10807). It reaches localStorage (`altego.birthInputRaw` / `birthInputNormalized`, then the chart keys) at the place-pane submit, through `ENGINE.intakeBirth` (:11031). A failed intake drops it (`_dropUncommittedBirth`, :11033), and so does a failed chart (:11069-11070). So "from the first screen" means from the end of the birth step, before question 1, not from pane 1. A walk-away on pane 1 or 2 leaves nothing in storage.
- **Guests can't push.** `scheduleProfileSync` returns at `!_profileReady` (:17226). `pushProfile` refuses without `_profileReady && _profileOwner` (:17024). A guest's birth data leaves the browser for our DB only after a sign-in, then an owner check, then the claim.
- **Against the 10-22 claim rules:** they are intact, because the code is byte-identical: this tab's guest nonce, plus a save intent this tab wrote within 15 min, plus an empty account. A walk-away guest's DOB cannot ride into another account. The only exception is the same-tab continuation already ruled acceptable on 10-22 (P3-1: B is physically in A's tab). It now also covers a mid-test tab, where B would also see A's chart preview. The reasoning is unchanged: B can read the tab, A has nothing saved to lose, and login-CSRF stays closed by the save intent.
- **Against 10-08 P2-1 (sign-out bleed):** the fixed path (wipe on sign-out, authoritative restore, owner check, `_authGen`) is byte-identical. The `goToIntake` merge kept all of the base, E1 and E2 deletions (BIRTH_KEYS + phase2Answers/phase2Extraction/modelRead).
- **Dwell time of a walk-away guest's DOB:** until the next `/app` open in that browser profile (the auto `startGuest` sees a foreign owner and wipes), a new run (`goToIntake`), or a sign-in (handoff wipe). Meanwhile it is readable only through devtools on that browser profile. Since 10-22, a mid-test walk-away guest has already left their written answers in the same place, and those are the more sensitive data.
- **Ruling: acceptable, P3, no fix required.** The only control that would shorten the dwell (wiping on page-hide) would kill the reload-resume this build adds to fight drop-off. The trade is not worth it.
- **Privacy claim** ("kept in your browser ... stored on our database when you save your results (straight away if you are already signed in)") is **accurate**:
  - Guests: stored only through the claim at save, as above.
  - Signed in: `saveState()` in `goToPhase1` (:11082) calls `scheduleProfileSync`, then `pushProfile` runs after 1.5 s with every `altego.*` key, which includes birthInputRaw. That happens at chart computation, before any answer, so "straight away" is true.
  - Events never carry birth values. `/api/events` is the only other write path, and its birth events are schema-closed.
  - One precision nit: P3-4.

## Q4. Early-stop margin unit: CORRECT, verified independently

- **Units:**
  - One keyword match adds 0.8 (:7833), and the prior score divides by 0.8 (:8182), so 1 keyword = 1 hit.
  - The chart term is `P*start_k` with start in [0,1] and P = 1, so at most 1 hit.
  - The quick-pick term `D*(K/20)*(phil-PH0[K])/C0` is in the same units by construction (:8173-8186).
  - `marginHits = ranked[0]-ranked[1]` (:8225) is set only in prior mode, and `scoreMargin` returns it (:8057-8061).
- **Read at call time:** `_probeMargin` calls `ENGINE.scoreMargin` (:11935). `_earlyStopReady` compares it against `_earlyStopCfg().theta` (:11906-11919), read from `TEST_CONFIG` on every call (theta 1.0, checkpoints [8,12,16], `sameAsFull` 0.9825; the promise shows only at >= 0.98). These match `prior-constants.json` `earlyStop`.
- **Checkpoint semantics:** `choosePhil` sets `index = i + 1`, which is the number of picks answered (:11889). Checkpoint 8 therefore means 8 picks.
- **No silent term drop:** `PH0` is defined for every K from 1 to 20. A Skip-the-rest or an early stop that leaves K anywhere in 8-19 still gets its quick-pick term.
- **The constants are the same as on disk:** the embedded `PRIOR_MODEL` equals `prior-constants.json` on D, MU, SD, KW0, C0 and PH0.
- **Reproduced `e1-prior-verify.mjs` on 179b1b1 (vm only):** bank 1 and bank 2 each gave 0 pick mismatches, 0 margin mismatches (max |dm| 5.0e-7) and 0 starting-read mismatches, in 6,480 checks per bank.
- **Mode mismatch fails safe.** If `CHART_SCORE` is not `'prior'`, `marginHits` is null and the legacy gap gets compared with 1.0. That makes the offer rarer: it fails toward finishing, never toward stopping early. Reaching that mode needs `globalThis.ALTEGO_CHART_SCORE`, which in production means script injection.
- **Not verified:** R3's synthetic population itself, i.e. that theta 1.0 gives 98.25%. I verified that the app does R3's arithmetic exactly, not that R3's simulated people are realistic. SUMMARY already calls the number a ceiling.

## Findings

### P0 / P1 / P2

None.

### P3: backlog (can ride the next push)

#### [P3-1] /steps returns `breakdowns.value` raw; "schema-closed on write" is false for `save_gate_view` and for pre-deploy rows
- **Where:** events.js:715 (the comment) and :725 (`save_gate_view` then `props->>'inapp'`). `save_gate_view` is in neither `SCHEMA_PROPS` nor `ENUM_PROPS`, so `inapp` gets only `cleanProps` (any string up to 200 chars). Every `intake_start` / `intake_birth_*` / `signin_*` row written **before** this deploy is also cleanProps-only, and `?days=365` reaches them.
- **Failure scenario:** an anonymous POST with `save_gate_view {inapp:"<200 chars incl. control bytes>"}` turns that string into a `value` in the admin readout. step-funnel.mjs prints it raw (`String(b.value).padEnd(14)`), so it can inject terminal escape sequences or junk labels into Kenneth's week-1 read. This needs no token; it is admin output only, and nothing is exposed.
- **Fix (XS):** `schemaProps` supports `'bool'`, so the 10-22 reason for leaving the event out (`enumProps` drops booleans) no longer applies. Also close the value at read time:
  ```js
  // SCHEMA_PROPS
  save_gate_view: { inapp: 'bool' },
  // /steps, before res.json
  const BD = { intake_start: SCHEMA_PROPS.intake_start.flow, early_stop_choice: SCHEMA_PROPS.early_stop_choice.choice,
    signin_request: SIGNIN_METHOD, signin_complete: SIGNIN_METHOD, intake_birth_submit: BIRTH_TIME,
    intake_birth_error: SCHEMA_PROPS.intake_birth_error.code, save_gate_view: new Set(['true', 'false']) };
  const closed = breakdowns.filter(r => r.value === 'unlabelled' || (BD[r.name] && BD[r.name].has(r.value)));
  ```
  Return `closed` instead of `breakdowns`. Same pattern as N-2 on `/via` (10-22).
- **Effort:** XS

#### [P3-2] Prompt step names are screen positions, but SUMMARY's week-1 watch list reads them as prompt ids
- **Where:** alt-ego-app.html:11530 `AE.enterStep('p' + (state.currentQ + 1), { index, kind: 'prompt' })`, with no `item`. TEST_CONFIG reorders the content (`prompts: ['p8','p6',...]`, :11341). SUMMARY.md:60 says: "Left here at prompt 1 (`p8` under the new order) and `p6`".
- **Failure scenario:** in the readout, step `p1` is the first prompt shown (content p8), and step `p8` is the last one shown (content p1). Following SUMMARY, Kenneth reads the 8th and 6th screens as "the old leak" and makes the starters/Skip call on the wrong rows. And because prompt views carry no content id, the readout can't be mapped back to content after a future reorder.
- **Fix (XS):** add `item: p.id` to the prompt `enterStep` props. `STEP_PROPS.item` (ID_RE) already accepts `p8`, so no server change is needed. Fix SUMMARY item 2 to: "`p1` and `p2` (the first two prompts shown: content p8, p6)". Position-based steps stay comparable with R1's "prompt 1", so keep them.
- **Effort:** XS

#### [P3-3] The new `altego_prompt_draft` (up to 4,000 chars of unsent answer text) survives sign-out and both shared-device wipes
- **Where:** key at alt-ego-app.html:11480-11488 (sessionStorage, deliberately not `altego.*` so it never syncs). `_wipeUserLocalState` (:16959-16966) removes only `altego_state`. `restart()`'s sweep (:21376) matches `altego.` with a dot, so it misses `altego_` too.
- **Failure scenario:** a signed-in A types half an answer, signs out and walks away. A's draft stays in that tab's sessionStorage until the next test start (`goToAssessment` clears it, :11458) or the tab closes. It is never rendered to B: after sign-out `altego_state` is gone, so there is no resume, and a fresh run clears the draft first. So it is reachable only through devtools in that same tab. The prefix choice did two jobs: opting out of sync silently opted the key out of the wipe as well.
- **Fix (XS):** add `sessionStorage.removeItem('altego_prompt_draft');` to `_wipeUserLocalState` and to `restart()`'s try block.
- **Effort:** XS

#### [P3-4] privacy.html: "During the initiation they are kept in your browser" reads stronger than the code for the birthplace
- **Where:** privacy.html:108. The type-ahead and the submit send the typed place to `/api/geocode?q=` (our server, 24 h in-memory cache, no person attached, no app-level access log) and on to Open-Meteo. Open-Meteo is disclosed in the processor table (:171), so the page as a whole is not misleading, but the row on its own suggests the place never leaves the device.
- **Fix (XS copy):** "During the initiation they are kept in your browser (the birthplace you type is looked up through Open-Meteo, see section 5), and they are stored on our database when you save your results (straight away if you are already signed in)."
- **Effort:** XS

## Checked and clean

- auth-callback.html: one line, set after a verify succeeds, beside the existing pending marker. It precedes `location.replace` and does not affect the interstitial.
- New DOM in the diff (starter chips, counters, reveal shift, birth panes): all `textContent` or static markup over constant data. The only added `innerHTML` is `''` (:11403).
- Draft restore writes `ta.value`, not HTML. Resume bounds-checks `state.currentQ` (:11496).
- step-funnel.mjs (consumer): defaults to `https://www.alt-ego.org`, header token, never printed. The live self-test refuses the prod Neon endpoint.

## Test runs (mine, on 179b1b1, no browser / server / DB)

RAM floor was checked before each run (1,726-2,120 MB free against a 1,500 MB floor).
1. `node server/scripts/test-step-telemetry.mjs` with `DATABASE_URL`/`NEON_DATABASE_URL` blank: **26/26, exit 0.**
2. `BANK=1 node os/altego/rebuild-2026-10-28/e1-prior-verify.mjs 1 <worktree>`: **0/0/0 in 6,480 checks, exit 0.**
3. `BANK=2` same: **0/0/0 in 6,480 checks, exit 0.**

## Not checked

- Browser suites (`shared-device.mjs`, `test-origin-card.mjs`, e2e, guest-flow). JARVIS is re-running the first two. The guest-flow 27/27 and the e2e results are E3's, per the brief. I did not reproduce them.
- The live-DB round trip (the brief's 26/26 on the smoke branch). Not reproduced, by instruction.
- R3's simulation validity. Render env flags. Whether Render's edge logs keep `/api/geocode?q=` query strings. Device/native behaviour.

## For Vision (knowledge-gap topics)

None. All four findings are one-off slips, not missing mental models.

## Next pass

1. Read JARVIS's `shared-device.mjs` result on 179b1b1. Green satisfies condition 1. Red means NO-GO and a re-gate of `goToIntake`.
2. Batch P3-1 to P3-4 into one small commit. A diff-only re-gate is enough (XS).

## Re-gate: P3 batch `5735eb3` (2026-10-29)

### Verdict: GO. Push `5735eb3` to `beta/friends-2026-10-05`.

Pushing `5735eb3` carries `179b1b1` with it. There is no P0, P1 or P2. All four P3s are closed. The new privacy sentence adds one new P3 (P3-5, below). It does not block the push, because the sentence is strictly more accurate than the `179b1b1` wording it replaces. That wording implied the birthplace never left the device.

**The 10-28 conditions, carried over:**
1. **`shared-device.mjs` green: met.** SUMMARY.md:56 records 12/12 on `179b1b1`. I did not re-run it on `5735eb3`, and the delta cannot change its outcome. It removes one more sessionStorage key after the existing wipe, through a function that cannot throw (Q1, P3-3). `test-intake-client.mjs` exercises that line on the real source.
2. **The push is `5735eb3` exactly.** It has one parent, `179b1b1`. `1b65457` is an ancestor and `97fa102` is not. It fast-forwards the local `origin/beta/friends-2026-10-05`, which is at `1b65457`, last updated 10-24. I did not fetch. If the remote has moved, a plain push is rejected rather than overwriting anything. Never `--force` it.
3. **No env change.** `RESEND_API_KEY` stays unset, as on 10-28.

### Scope

`git diff 179b1b1 5735eb3`: 5 files in 1 commit, read at the tip via `git show 5735eb3:<file>`. I also read the code the diff calls into or makes claims about:
- the draft helpers;
- all six wipe paths and their callers (`startGuest`, `onAltEgoSignedIn`);
- `AE.track` and `_inAppBrowser`, including every historical `save_gate_view` call shape;
- the events.js POST pipeline and `/steps`;
- routes/geocode.js, server.js, and privacy.html §3.

All reads were read-only. The worktree was clean before and after. No browser, no DB, no server.

### Q1. Does each fix close its finding? Yes, all four.

- **P3-1: closed on both sides.**
  - **Write side.** `save_gate_view: { inapp: 'bool' }` (events.js:162) runs at :379, after `cleanProps` (:374).
  - **Read side.** `closeBreakdowns` (:663) is applied before the response (:787, :797).
  - **No new 500 path.** Every `BREAKDOWN_VALUES` entry is a `Set`: `flow`, `choice`, `SIGNIN_METHOD` twice, `BIRTH_TIME`, `code`, and `{'true','false'}`. So `.has()` cannot throw.
  - **Read and write cannot drift.** The entries are the write-schema Set objects, by reference, and test 6d asserts this.
  - **No legitimate group is lost.** The SQL `case` lists exactly the 7 keys, and a stored JSON boolean reads back through `props->>'inapp'` as `'true'`/`'false'`.
  - **`breakdowns_filtered` is harmless.** It is an int count of groups. An attacker can inflate it, but it carries no value of theirs.
- **P3-2: closed.**
  - `item: p.id` is at alt-ego-app.html:11536. `p` is bound and null-guarded at :11526-11527, before that line, so there is no TDZ or undefined read.
  - The server keeps the id through `STEP_PROPS.item` (ID_RE), per test 6e.
  - SUMMARY.md:71 now reads `p1`/`p2` as screen positions.
- **P3-3: closed.**
  - `_clearPromptDraft()` was added to `_wipeUserLocalState` (:16972) and to `restart()` (:21385).
  - The helper (:11491) is a hoisted function declaration in the same classic script block (6858-21966) as both callers.
  - Its whole body is inside try/catch, including the read of the `_DRAFT_KEY` const, so a TDZ error or a storage throw is swallowed.
  - In both callers it sits after the existing try block. It cannot abort the existing wipe, `gateSignOut`'s `showAuthGate()`/`reload()`, or `ENGINE.reset()`.
- **P3-4: closed as written.**
  - The new sentence discloses that the place text leaves the device.
  - The cross-reference now points to §3, which is correct: §3, "Who your data is shared with", holds the Open-Meteo row at :171. My 10-28 fix text said §5, which was wrong.

### Q2. Does the diff introduce anything new? One P3, in the privacy sentence.

- **The `/steps` read filter is sound** (see P3-1 above). Its only effect is to close the output.
- **The `save_gate_view` write schema rejects nothing any shipped client sends.**
  - `schemaProps` drops keys, never rows.
  - There is one call site (:16874): `{ inapp: _inAppBrowser() }`. `_inAppBrowser` returns a `RegExp.test` result, so it is always a boolean. That has been true at every commit since the event shipped: `da79cf2`, live `1b65457`, and the tip.
  - Stripping unknown keys costs nothing. The client never sends any other key, including `debug`. `/steps` also excludes test traffic per `anon_id` (the `excluded` CTE), not per event.
- **Draft deletion removes nothing that should survive.**
  - There are six wipe paths. Five go through `_wipeUserLocalState`: guest foreign-owner (:16793), `gateSignOut` (:16957), handoff account mismatch (:17136), sign-out-everywhere (:20469) and account delete (:20495). The sixth is `restart()` (:21365).
  - Every one removes `altego_state` in the same function (:16970, :21368). A draft is only restored through resume, and resume needs `altego_state`, so every draft these paths now delete was already unreachable.
  - The two cases that must keep the draft never reach a wipe. A same-tab guest reload returns at `isGuestRun()` first, and a same-account reload has no owner mismatch.
  - No other sweep exists that could need the new call. The only prefix sweeps are `altego.` with a dot (:16968, :21382-21383).
- **The privacy sentence, checked against geocode.js claim by claim:**
  - *"Sent to our server as you type it and when you submit it."* True. Type-ahead fires at 3 or more chars with a 350 ms debounce (:10945-10952), plus the submit (:11003) and the error re-render (:11041). All three go through `fetch(_backendUrl('/api/geocode?q=…'))` (:10909).
  - *"Passes the place name (the part before any comma) to Open-Meteo."* True, at geocode.js:63-68. On a cache hit (:57-58), nothing is sent to Open-Meteo.
  - *"No account or identifier attached."* True. The request is a plain fetch with no bearer. The cache entry is `{at, results}`, keyed by the lowercased query. geocode.js has no DB import. server.js has no request-URL logging: `originalUrl` is read only by the canonical redirect. The IP is inherent to any HTTP request, and Render's edge logs are still unverified, as on 10-28.
  - *"Not written to our database."* True.
  - *"Keeps the lookup in memory for up to 24 hours."* **Not true as a retention bound.** See P3-5.
  - *"With one exception"* (the claim that nothing else leaves). True:
    - `/api/archetype/read` sends answers, not birth data.
    - `llmCompleteAsync` is only ever called for `higherSelfCoursePathway` (:9732), so the Origin Report never goes to the server.
    - The chart is computed client-side.
    - Events carry only the `birth_time` category and the `has_place` boolean.
    - The signed-in sync is covered by the sentence that follows.

### Q3. Is the push still the same shape? Yes.

- **Files.** It is 5 files in 1 commit. None of them is auth.js, _tokens.js, profile.js, server.js, capacitor.config.ts, `android/`, `ios/`, `package*`, `.env` or codemagic.yaml.
- **The auth-seam module** (`<script type="module">`, :21991-22362) has zero hunks.
- **The one sync-adjacent touch** is the added line in `_wipeUserLocalState`. That line is the P3-3 fix, and it decides nothing: it involves no owner, nonce, intent or token. Every other function on the 10-28 byte-identical list is untouched.
- **The `_test` export grew** (`cleanProps`, `closeBreakdowns`, `BREAKDOWN_VALUES`, `EVENT_NAMES`). Only `server/scripts/` consumes it.

### Findings

#### [P3-5] privacy.html promises a 24-hour memory bound that the geocode cache does not enforce
- **Where:** privacy.html:108 and server/routes/geocode.js:32-43.
- **What:** the cache checks its TTL only when an entry is read (`cacheGet`, :35). The only other eviction is the oldest entry once the cache passes 1,000 (`cacheSet`, :42).
  - An entry nobody looks up again therefore stays in process memory until 1,000 newer distinct queries arrive or the process restarts.
  - Type-ahead caches each debounced prefix ("new", "newa", "newark, nj"), so at beta volume 1,000 keys is a few hundred people. A place string can sit in memory for days.
  - The page says "keeps"; the code only stops *serving* an entry after 24 h.
- **Why it matters:** there is no exploit here. Nothing identifies the person, the data is in process memory only, and no endpoint lists the cache. But the page states a concrete retention bound that Kenneth is held to, and this is the third privacy-copy/code drift on this surface (10-03 P2, 10-28 P3-4, now this one). It does not block the push: it is a precision gap in a sentence that is more accurate than the one live.
- **Fix (XS):** make the copy true rather than weakening it. `cacheGet`'s refresh keeps the original `at`, so this bounds residence at 24 h from the first fetch.
  ```js
  // geocode.js, after cacheSet()
  const SWEEP_MS = 10 * 60 * 1000;
  setInterval(() => {
    const now = Date.now();
    for (const [k, v] of _cache) if (now - v.at > CACHE_TTL_MS - SWEEP_MS) _cache.delete(k);
  }, SWEEP_MS).unref();
  ```
  Optionally, in the same edit, drop `cached: true` from the hit response (:58). The client reads only `results`. The flag lets anyone ask "has someone searched this exact string in the last 24 h?" There is no identity in it and it predates this diff, so it is not a finding on its own. Removing it costs nothing.
- **Effort:** XS. It can ride the next push.

### Test runs (mine, on `5735eb3`)

RAM was checked first: 2,350 MB free against a 1,500 MB floor. `DATABASE_URL` and `NEON_DATABASE_URL` were blank, and nothing touched a browser or a server.
1. `node server/check-html-js.mjs <wt>/alt-ego-app.html`: **8/8 inline blocks OK, exit 0.**
2. `node scripts/test-step-telemetry.mjs` (from `server/`): **37/37, exit 0.**
3. `node scripts/test-intake-client.mjs`: **20/20, exit 0.**
4. Negative control on `altego-wt/rebuild/alt-ego-app.html`, whose HEAD is `179b1b1`: **7 FAIL (13/20), exit 1.** The new test is not vacuous.

### Not checked

- The browser suites on `5735eb3` (`shared-device.mjs`, origin card, e2e). The static argument in condition 1 stands in for them.
- Whether Render's edge logs retain `/api/geocode?q=` query strings. Unchanged from 10-28.
- A fresh fetch of the remote branch. The fast-forward check ran against the local remote-tracking ref only.

### For Vision

None. P3-5 is a one-off precision slip, not a missing mental model.

## Gate: wheel `cca6aca` (2026-10-29)

### Verdict: GO. Push `cca6aca` to `beta/friends-2026-10-05`.

There is no P0, P1 or P2. There are three new P3s (P3-6 to P3-8), all XS. None blocks the push, and all can ride the next one. P3-5 is fixed to within 10 minutes; P3-8 is the residual.

**Push mechanics.** These are not security conditions, but do them exactly:
1. **Push the SHA with an explicit refspec:** `git -C C:/Users/lionelke/Downloads/altego-wt/rebuild-wheel-on push origin cca6aca:refs/heads/beta/friends-2026-10-05`. The local branch `beta/friends-2026-10-05` is stale at `c46446e`, an ancestor of `5735eb3`, so `git push origin beta/friends-2026-10-05` would be rejected instead of shipping. Never `--force`.
2. **It fast-forwards.** A read-only `git ls-remote` (no fetch) shows the remote at `5735eb3`, which is the parent of `ca54e22`. The chain `ca54e22` -> `b6f8cd7` -> `cca6aca` is linear. `97fa102` is not an ancestor.
3. **No env change.** `RESEND_API_KEY` stays unset.
4. **Live check:** `curl -s https://www.alt-ego.org/app | findstr reveal-secondary-why` prints a line. If it prints nothing, run Render -> Manual Deploy.

### Scope

`git diff 5735eb3 cca6aca` covers 3 files: alt-ego-app.html, server/routes/geocode.js (+6) and server/scripts/test-intake-client.mjs (+23). I read them at the tip, along with the code the diff calls into:
- ENGINE scoring: `selectShadow`, `selectShadowOnWheel`, the secondary loop, `rationaleLines`, `scoreMargin`;
- the reveal: `computeAndReveal`, `_repaintRevealFromState`, `originUnlockReturn`, `_probeMargin`;
- telemetry: the fit-check sender and events.js `fitCheckProps`;
- geocode.js.

My context was SECONDARY-SHADOW-SPEC.md and SUMMARY.md. Everything was read-only, and the worktree was clean before and after. I ran no browser, server or DB. I ran one node process at a time and checked the RAM floor first: 1,231 MB at the first check was below the floor, so I waited and ran at 1,564 MB.

### Q1. The override: who can set it, and what it changes. No need to strip or gate it.

- **It is read once, at parse time.** `SECONDARY_SHADOW` (:8085) is built inside the ENGINE IIFE while the classic script executes. Setting the global later does nothing.
- **In production, only code already running in the page can set it.**
  - The repo has no writer: no `ALTEGO_*` assignment, no `window[...]` or `globalThis[...]` write, no `message` listener.
  - `/app` is served by `sendFile` with no templating, so there is no HTML injection point ahead of the script.
  - Only JARVIS's node-vm harnesses (`r3combos.mjs`, `r3vm.mjs`) set it.
  - In a browser that leaves the user's own devtools, extension or userscript, or an XSS, which already owns the bearer token.
- **DOM clobbering is inert.** No element has that id or name. Even a planted `<form name=ALTEGO_SECONDARY_SHADOW>` only turns `sim` on: `mode` must be the string `'on'` or `'off'`, and `lambda`, `mu` and every wheel entry must pass `num()`, which an HTMLElement fails.
- **What it changes, if set. Only the setter's own data.**
  - **Their scoreCard:** the secondary and the shadow.
  - **`V.scoring`:** it becomes `snapshot.versions` (:8441), then `state.archetype.versions` (:12351). From there it goes to their own localStorage, and through `pushProfile` to their own profile row.
  - **The fit-check `scoring` label:** the client slices it to 40 chars (:13159), and the server re-checks it against `/^[a-z0-9._-]{1,40}$/i` (events.js:87), storing `'unknown'` if it fails.
  - **With `sim` on:** `scoreCard.secondaryShadow`, holding numbers and one archetype id, lands in `altego.archetypeScoreCard` and syncs to their own row.
  - **The Origin Card** renders the setter's own result.
  - Nothing reaches another user.
- **No new capability.** `/api/events` is public and unauthenticated, so anyone can already POST a `fit_check_submit` with any regex-valid `scoring`, and a user can already rewrite their own profile with their own bearer. This is the same pattern as `ALTEGO_CHART_SCORE`, ruled acceptable on 10-28. It is recorded as ruled out in the ledger. Gating it would add a branch to the scoring path and reduce no risk.

### Q2. Is the change honest end to end? The displayed copy is. One latent coupling is a P3.

- **Users see only the reveal line.** The rationale lines and `SHADOW_WHY` are written into the scoreCard and synced, but nothing in the app renders `rationale` (grep: 0 readers outside the ENGINE).
- **The reveal line is true as a statement of inputs.** In prior mode the secondary is the argmax of `score_k + λ·sin²(θ_k − θ_p)` (:8282). `score_k` carries both the answers and the chart's `P·start_k`.
  - The line shows only with the wheel on AND a starting read (:12290, :12298). So a no-chart run, where the chart contributes nothing, never claims the chart.
  - It describes inputs, not what decided the secondary: the answers alone settle about 50%. Kenneth chose the wording with that sim in hand.
- **The tilt cannot move early stop.** `marginHits` is `ranked[0] − ranked[1]` on the untilted ranking (:8317), and the tilt never changes the primary. The "locked in" promise is still a claim about the primary only, as gated on 10-28.
- **`SHADOW_WHY.wheel` is accurate for the fallback:** the shadow nearest the point opposite the score-weighted circular mean. In the degenerate near-opposite pair (R < 0.05) the target is opposite the primary alone, so "taken together" is loose there. It is stored text only.
- **The blend, items-weak and language texts** still don't mention the μ tilt (spec copy note 2).
  - The text is stored only, and the tilt cannot elect a shadow with zero evidence: the branch still requires `blend[top] > 0` (:8031).
  - It is not a finding while `rationale` stays unrendered. If it is ever rendered, add the lean toward the opposite to those three texts.
- **The off-path text fix ("the next-strongest signal") is exactly true.** The old exclusion compares an archetype id with a shadow id, so it can't fire.
- **The wheel's integrity holds.**
  - The 12 wheel keys are exactly the 12 ARCHETYPES keys.
  - The 12 `shadow_pair` values are distinct and are exactly the 12 SHADOWS keys, so `shadowOwner` and `wheelRad` can never yield NaN.
  - The cherry-pick `ca54e22` has the same patch-id as `d7b402b`.

### Q3. Restore and shared device: clean.

- **An older profile never shows the line.**
  - **The restore path** (`_repaintRevealFromState`, :16959) passes the stored `state.archetype`. Its `versions` is the `V` serialized when that profile was scored.
  - **Verified in vm, starting from a stale visible line:** `prior-v1-p1-d4-zscore`, a missing `versions`, `rerank-v4-…`, no chart, an unknown starting read and `a = null` all end hidden and empty. Only wheel plus chart shows the line.
  - **Nothing rescores a stored profile on load.** `runScoringPipeline` has two callers: `computeAndReveal` and `_probeMargin`, which restores every ENGINE key.
- **The third route to the reveal**, `originUnlockReturn` (:10996), does not call `renderRevealShift`. That is correct: that user was scored without a chart, so the line must stay hidden.
- **Shared device:** the line is a constant string with no user data in it.
  - Both render paths set or clear it, sign-out reloads, and the diff touches no wipe, sync, claim or auth function.
  - The worst a stale line could tell B is that the previous person's profile was wheel-scored with a chart.
  - I did not re-run `shared-device.mjs`, because nothing it exercises changed.

### Q4. The geocode sweep is correct and timer-safe. The residual is P3-8.

- **The fake-clock run of the real geocode.js body passes every case:**
  - The interval is registered at 600,000 ms with `.unref()`.
  - An entry survives at exactly 24 h (strict `>`) and is swept at 24 h + 1 ms.
  - A `cacheGet` refreshes recency but not `at`, so the bound counts from the first fetch.
  - Deleting during Map iteration clears all 1,000 expired entries in one pass.
  - Importing the real module exits on its own, in 1.7 s.
- **The remaining gap.** Residence is now bounded at 24 h + one sweep period, i.e. 24 h 10 min; before, it was unbounded short of a restart or 1,000 newer entries. The page says "up to 24 hours", hence P3-8.

### Q5. The push shape: a fast-forward, with no auth, sync, claim, env or native change.

- **The alt-ego-app.html hunks** are one markup line (:5303), the ENGINE scoring (:7981-8350) and `renderRevealShift` (:12285-12300).
- **The auth seam is untouched.** The auth-seam module and every function on the 10-28 byte-identical list have zero hunks.
- **No other sensitive file is touched:** none of server.js, auth.js, _tokens.js, profile.js, events.js, capacitor.config.ts, `android/`, `ios/`, `package*`, `.env` or codemagic.yaml.
- **What syncs changes, by design.** The scoring change alters what gets synced (secondary, shadow, `scoringVersion`). That is the intended product change, not a change to how sync works.

### Findings

#### [P3-6] The `wheel0` tag is coupled to the reveal regex, and the code says the map is "the only thing to edit"
- **Where:** alt-ego-app.html:8082 (the comment), :8100 (`'-wheel0-l'`), :12298 (`/-wheel0-/`).
- **What:** the wheel's angles are not in `V.scoring`; only the literal `wheel0` is. That causes two problems:
  - Follow the comment and edit only the map, and fit-check labels from two different wheels share one version string. Those labels are the only evidence the spec names for whether the wheel is right.
  - Bump the tag to `wheel1`, and the reveal line silently disappears for every new profile.
- **Fix (XS).** The output is byte-identical at `WHEEL_V = 0`, so the parity and replay evidence still holds.
  ```js
  // :8082  "...approved by Kenneth 2026-10-29. Edit the map AND bump WHEEL_V, so labels from two wheels never share a version."
  const WHEEL_V = 0;
  if (SECONDARY_SHADOW.mode === 'on') V.scoring += '-wheel' + WHEEL_V + '-l' + SECONDARY_SHADOW.lambda + '-m' + SECONDARY_SHADOW.mu;
  // :12298
  const wheel = /-wheel\d+-/.test(String((a.versions && a.versions.scoring) || ''));
  ```
- **Effort:** XS

#### [P3-7] Two of the four new test checks cannot fail
- **Where:** server/scripts/test-intake-client.mjs:226. `el()` starts the element as `hidden: true, textContent: ''`, and checks w2 and w3 build on it.
- **What:** "never claims the pairing" (w2) and "no chart, no line" (w3) start from the state they assert. So they pass on code that never clears the line, which is why the negative control on `5735eb3` scored 22/24 and not 20/24.
  - I mutated `renderRevealShift` to drop both clears. The shipped w2 and w3 still pass, and the same checks started from a stale visible line catch it.
  - The real code passes from a stale start (Q3), so nothing is broken today. The test just can't catch the regression it is named for: the restore and shared-device one.
- **Fix (XS):** give w2 and w3 a stale, visible starting state.
  ```js
  const run = (a, init = { hidden: true, textContent: '' }) => {
    const dom = { 'reveal-shift': el('reveal-shift'), 'reveal-secondary-why': { id: 'reveal-secondary-why', ...init } };
    /* ...unchanged... */ };
  const STALE = { hidden: false, textContent: LINE };
  const w2 = run({ /* off */ }, STALE), w3 = run({ /* no chart */ }, STALE);
  ```
- **Effort:** XS

#### [P3-8] The geocode residence bound is 24 h 10 min, but the page says 24 h
- **Where:** server/routes/geocode.js:46-49.
- **What:** the sweep runs every 10 min and deletes when `now - at > CACHE_TTL_MS`, so an entry can sit up to one sweep period past 24 h.
  - The 10-29 fix spec subtracted the sweep period; the build dropped that.
  - The facts are the same as P3-5: no identifier, process memory only. The point is that the page's number should be exact, on the one surface that already has three privacy copy/code drifts.
- **Fix (XS):** `for (const [k, v] of _cache) if (now - v.at > CACHE_TTL_MS - 10 * 60_000) _cache.delete(k);`
- **Effort:** XS

### Test runs (mine, on `cca6aca`)

`DATABASE_URL` and `NEON_DATABASE_URL` were blank, and nothing touched a browser or a server.
1. `node check-html-js.mjs ../alt-ego-app.html`: **8/8, exit 0.**
2. `node scripts/test-intake-client.mjs`: **24/24.**
3. `node scripts/test-step-telemetry.mjs`: **37/37.**
4. `ultron-wheel-mut.mjs` (session scratchpad): **7/7** on the real `renderRevealShift` from a stale start. The mutant passes the shipped w2/w3 and is caught from a stale start.
5. `ultron-geo-sweep.mjs` (session scratchpad): **5/5.** Importing the real module exits in 1.7 s.

I accepted these from JARVIS without re-running them: vm parity 0 of 80,640; replay 0 of 67,200; spot 0 of 40,320; default-on 0 of 30,240; e2e on chromium and webkit with 0 console and 0 page errors; early stop 14/14.

### Not checked

- **The new line in a real browser.** e2e-intake.mjs records only `#reveal-shift` in its REVEAL capture (:194), not `#reveal-secondary-why`.
  - The chromium log does show the inputs that make the line visible: starting read The Jester, scoring `...-wheel0-l1-m0.1`. The vm test covers the function itself.
  - No run has looked at the rendered line. This is functional, not a gate. Add a `why` capture there before the next run.
- **`shared-device.mjs` on `cca6aca`.** Not needed (Q3).
- **A fresh `git fetch`.** The remote state comes from a read-only `ls-remote` only.
- **Whether the wheel is true.** The sim can't say. The week-1 fit-check labels, split by `scoring`, can.
- **An aside, outside this push.** The JARVIS test server used for the browser runs binds to every interface: wheel-server.log lists LAN and Tailscale addresses, in flat-file dev mode. The data is synthetic and the exposure lasts minutes.

### For Vision

None. P3-6 to P3-8 are one-off slips, not missing mental models.

## Re-gate: wheel P3 batch `784bc64` (2026-10-30)

### Verdict: GO. Push `784bc64` to `beta/friends-2026-10-05` as a fast-forward from `cca6aca`.

There is no P0, P1 or P2. P3-7 and P3-8 are closed. P3-6 is half closed. The reveal line can no longer vanish when the map is edited. But two edited maps can still share one fit-check label: that residual is new **P3-9**, caused by the new tag's length.

P3-9 is latent. Production runs the approved map, and its label is byte-identical to live (verified). So this push changes no live label, and changes no live behaviour except a shorter geocode retention. P3-9 must land before anyone edits the wheel map, not before this push.

**Push mechanics.** These are not security conditions, but do them exactly:
1. Get Kenneth's OK first (SUMMARY.md:37).
2. Push the SHA: `git -C C:/Users/lionelke/Downloads/altego-wt/rebuild-wheel-on push origin 784bc64:refs/heads/beta/friends-2026-10-05`. Never `--force`.
3. It fast-forwards. `784bc64` has one parent, `cca6aca`, and a read-only `git ls-remote` (no fetch) shows the remote at `cca6aca`.
4. No env change. `RESEND_API_KEY` stays unset.
5. **Live check:** `curl -s https://www.alt-ego.org/app | findstr WHEEL_SIG` prints a line. If it prints nothing, run Render -> Manual Deploy. `/app` and `/api/geocode` are one service, so one deploy carries both.

### Scope

`git diff cca6aca 784bc64` covers 3 files in 1 commit, +31/-7:
- alt-ego-app.html: the version tag (:8100-8106) and the reveal regex (:12304);
- geocode.js: the sweep (:44-51);
- test-intake-client.mjs: the reveal block.

I read them with the code they feed: the fit-check sender (:12374, :13165), events.js `fitCheckProps` (:87), fitcheck-readout.mjs (:73) and privacy.html:108. All reads were read-only, and the worktree was clean before and after. I ran no browser, server or DB.

### Q1. P3-6: half closed

- **Closed: the reveal half.** `/-wheel(0|x\.)/` matches the live `wheel0` tag and any edited-map tag. Mutant M3 (regex back to `/-wheel0-/`) fails the new check.
- **Closed: V.scoring itself.** Every map now gets its own string: 7 of 7 variants are distinct before the slice.
- **Open: the label half,** which is the evidence the spec names (SECONDARY-SHADOW-SPEC.md:61).
  - An edited map makes V.scoring 159-161 chars, and the stored label keeps only the first 40.
  - So every edit that leaves `innocent` at 0 stores the same label, and λ/μ are cut off. This is P3-9.
- **Continuity holds.** The real engine lines on `784bc64` and `cca6aca` both give `prior-v1-p1-d4-zscore-wheel0-l1-m0.1`: 36 chars, stored whole. The shipped test does not pin this, because its APPROVED map is a copy in the test, not the app's map.

### Q2. P3-7: closed

- All four reveal cases now start in the opposite of the state they assert.
- **Mutants against the shipped test.** M1 (never touches the line) fails all 4 reveal checks. M2, my 10-29 mutant that drops both clears, now fails w2 and w3; the cca6aca version of the test passed it.
- **Nit, not a finding.** The starting state is derived from `/-wheel/` and `startingRead` (:229), not from each case's own assertion. A future case whose expected state disagrees with that heuristic would start in its asserted state again. Passing the expected state per case removes the coupling.

### Q3. P3-8: closed

- **Residence is now in (23 h 50 min, 24 h].** The sweep runs every 10 min and drops anything older than 24 h - 10 min.
- **Fake-clock run of the real cache block, 207 insertion phases.** The worst case is exactly 24 h on `784bc64`, against 24 h 10 min on `cca6aca`. With 5 ms of timer drift per tick it stays under 24 h.
- **Serving is unchanged.** `cacheGet` still serves inside 24 h and never past it. The only side effect is an occasional early miss, which re-asks Open-Meteo (keyless, no cost).
- **The real module** imports, and the process exits on its own in 3.0 s.
- privacy.html:108 ("up to 24 hours") is now exact.

### Q4. Anything new? One P3. Nothing on security or privacy.

- **The tag holds no user data.** It is built only from config constants: the source literal, or an in-page override, which was ruled out on 10-29 because whoever sets it already owns the page.
- **The reveal line** is a constant written through `textContent`.
- **No sensitive file or seam is touched.** There is no auth, sync, claim, env, native or events.js change; events.js is byte-identical. Capacitor: no native change, and R4 applies to the next `cap sync`.
- **Every new test check can fail:**
  - M3 fails w4.
  - M4 fails "own tag".
  - M5 fails "approved is wheel0".
  - The cca6aca control fails "derived from the map".
- **But "own tag" asserts on V.scoring, not on the stored label.** That is why 28/28 passes with P3-9 present.

### Findings

#### [P3-9] An edited wheel's version tag overruns the 40-char fit-check label, so edited wheels merge and λ/μ are dropped
- **Where:** four places in the label's path:
  - alt-ego-app.html:8104-8106 builds the tag: `'wheelx.'` + the full signature.
  - :13165 is the client slice, `String(fc.scoring).slice(0, 40)`.
  - events.js:87 is the server check, `/^[a-z0-9._-]{1,40}$/i`.
  - fitcheck-readout.mjs:73 groups rows by the stored label.
- **What:** an edited map's V.scoring is 159-161 chars, and only the first 40 are stored.
  - Sage 45, sage 60 and creator 300 all store `prior-v1-p1-d4-zscore-wheelx.innocent0.s`.
  - λ never makes it into the label. Only an `innocent` edit is told apart.
  - The comment at :8100-8102 claims the opposite.
- **Why it matters:** nothing is exposed. But the week-1+ labels, split by `scoring`, are the only evidence the spec names for whether the wheel is right.
  - After the second map edit, two wheels pool into one row, which is the failure P3-6 was filed for.
  - It is latent until someone edits the map.
- **Fix (XS).** Keep `wheel0` for the approved map. Hash map + λ + μ into 8 hex chars for any other map, so the whole label fits. I verified this on a scratch copy.
  ```js
  // :8103, before WHEEL_SIG
  const fnv8 = s => { let x = 0x811c9dc5; for (let i = 0; i < s.length; i++) x = Math.imul(x ^ s.charCodeAt(i), 0x01000193); return (x >>> 0).toString(16).padStart(8, '0'); };
  // :8105
    ? 'wheel0' : 'wheelx' + fnv8(WHEEL_SIG + '|' + SECONDARY_SHADOW.lambda + '|' + SECONDARY_SHADOW.mu);
  // :8106
  if (SECONDARY_SHADOW.mode === 'on') V.scoring += '-' + WHEEL_TAG + (WHEEL_TAG === 'wheel0' ? '-l' + SECONDARY_SHADOW.lambda + '-m' + SECONDARY_SHADOW.mu : '');
  // :12304
  const wheel = /-wheel(0-|x)/.test(String((a.versions && a.versions.scoring) || ''));
  ```
  - **On the patched copy:**
    - The live label is unchanged.
    - Sage 45 and sage 60 store `...-wheelx03b34115` and `...-wheelx18d8080c`, 36 chars each.
    - λ is told apart.
    - The reveal shows the line for live, hashed and `784bc64`-format tags, and clears it for wheel-off and no-chart.
    - Syntax is 8/8.
  - **Record** the hash -> (map, λ, μ) mapping in the commit that edits the map.
  - **Test.** Run the whole cut block, from `const SECONDARY_SHADOW` through the `V.scoring +=` line. Then assert through the real slice (:13165) and the server regex (events.js:87):
    - (a) the app's own map stores the live label;
    - (b) two edited maps, and two λ under one edited map, store distinct labels;
    - (c) each stored label equals its V.scoring.
  - Change `startsWith('wheelx.')` to `'wheelx'`.
- **Effort:** XS. It rides the next push, and must land before the map is edited.

### Test runs (mine, on `784bc64`)

The DB env was blank, and I ran no browser, server or DB. I checked the RAM floor before every run. It was below at first (1,097 MB, then 820 MB), so I waited, and the runs went at 2,160-3,723 MB.

1. `node check-html-js.mjs <wt>/alt-ego-app.html`: **8/8, exit 0.** Pass the path explicitly: its default is the main repo's file, so with no argument it checks the wrong file and passes.
2. `node scripts/test-intake-client.mjs`: **28/28, exit 0.**
3. `node scripts/test-step-telemetry.mjs`: **37/37, exit 0.**
4. Negative control, the tip test on `cca6aca`'s app: **24/25, exit 1.** The only FAIL is "wheel tag: derived from the map". The other 3 new checks are skipped on the old code, so run 5 shows they can fail.
5. `ultron-r9-mut.mjs`: **5/5 mutants caught,** each failing exactly its named checks. M1 fails the 4 reveal checks; M2 fails w2 and w3; M3 fails w4; M4 fails "own tag"; M5 fails "approved is wheel0".
6. `ultron-r9-wheel.mjs`, running real engine lines through the real slice and the real server regex:
   - continuity 3/3 PASS;
   - 4 property FAILs, which are P3-9;
   - the cca6aca control reproduces P3-6.
7. `ultron-r9-geo.mjs`: **8/8** on `784bc64` (worst exactly 24 h) and **7/8** on `cca6aca` (worst 24 h 10 min).
8. The real geocode.js imports and exits on its own in 3.0 s.
9. The proposed P3-9 fix on a scratch copy: `ultron-r9-fixcheck.mjs` **7/7**. The wheel harness on it gives 12/13, and the 1 FAIL is the designed cca6aca control. Syntax is 8/8.

All harnesses are in the session scratchpad under `r9/bin`.

### Not checked

- **Browser suites on `784bc64`** (e2e, shared-device). They are not needed: there is no wipe, sync or auth change, and vm runs plus mutants cover the reveal. e2e still captures only `#reveal-shift`, not `#reveal-secondary-why`, as noted on 10-29.
- **The `5735eb3` control (20/25).** That is the fixer's number; I did not re-run it.
- **A fresh `git fetch`.** The remote state comes from a read-only `ls-remote` only.
- **Render's edge logs for `/api/geocode?q=`.** Unchanged since 10-28.

### For Vision

None. P3-9 is a one-off slip (a longer string fed into an existing fixed-width slot), not a missing mental model.
