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
