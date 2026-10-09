---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-10-08
scope: Alt.-Ego- integ/gtm-2026-10-08 @ 308660b (FF of beta/friends-2026-10-05 @ 4bc7c12) - re-gate 6ee83c3 (P1-1), new 8a1ec37 (birth optional), 83eb656 (via x origin-card merge), 308660b (privacy wording), c46446e (licence)
p0_count: 0
p1_count: 0
p2_count: 1
p3_count: 4
vision_topics: 1
top_finding: Birth optional makes chart-less profiles normal; sign-out leaves altego.* engine keys and profile restore only overwrites keys the server holds, so user B signing in on user A's browser inherits A's name/DOB/birthplace + chart and the next save writes them into B's server profile (demonstrated locally).
---

# Alt. Ego GTM integration (W1 bundle): security audit, 2026-10-08

**Verdict: SHIP-WITH-FIXES.**
- **P0 / P1:** none.
- **P1-1 re-gate:** the card's P1-1 is fixed and I verified it myself.
- **The merge:** sound.
- **The licence commit:** text only.
- **One new P2 (P2-1):** a cross-account bleed that 8a1ec37 makes reachable. The fix is XS, so land it in this FF if you can do it today. If not, ship and fix this week. It needs a shared browser and a specific sign-out/sign-in sequence.
- **Four P3s:** backlog.

Gate tip moved from 83eb656 to 308660b on ANVIL's instruction. 308660b changes only `privacy.html`, and §2d reviews PRISM's wording against the code.

## Scope

Read-only, worktree `C:/Users/lionelke/Downloads/altego-wt/gtm`.
- **Commit range:** `git log 4bc7c12..308660b` is 10 commits, a clean FF (`merge-base --is-ancestor` true).
- **Diff:** 7 files, +1016/-73.
- **Read:** all of 6ee83c3, 8a1ec37, 83eb656 (against both parents), 308660b and c46446e. I also traced the unchanged code they depend on: the ENGINE chart paths, profile sync (`_collectEngineState` / `_restoreEngineState` / `applyProfileToState` / `pushProfile`), `gateSignOut`, `server/routes/profile.js` identity binding, and `server/routes/events.js` `cleanProps`.

**Executed (local only, `/api/**` aborted, no DB, no prod):**
- `server/scripts/test-origin-card.mjs`: 12/12 ok.
- A scratch probe of the shared-device sequence, which drives the app's real `applyProfileToState` / `_collectEngineState` / `phase1Report`.

**Checked but not run:**
- PRISM's `card-pixel-identity.mjs` and `e2e-intake.mjs`. Running the e2e writes into PRISM's folder.

**GitHub alerts:** Dependabot, code scanning and secret scanning are all disabled on `kdjzckl-sys/Alt.-Ego-` (403/404), so I saw no alerts. That is not the same as zero alerts.

**Secrets:** a grep of the + lines across the range was clean.

## Threat model

1. **The shared-device second user.** A roommate, sibling or friend signs into their own account on a browser where someone else used Alt. Ego and signed out. P2 makes this newly relevant, because a chart-less profile is now the normal case.
2. **The curious card viewer with a script.** The P1-1 adversary from this morning: someone who inverts a posted Origin Card back into birth data.
3. **The anonymous funnel forger.** `/api/events` is public. They are trying to smuggle a free string through the `via` / `c` merge, or fake attribution.

## PRISM's three questions, answered

**Q1 (privacy.html after P2).** It is mostly accurate. One clause is false for users who onboarded before this deploy, and one claim is broken by P2-1. See §2d below.

**Q2 (removing the seeded-RNG mock chart).** No objection; it's the right call.
- `seededRng` now has zero callers.
- A failed ephemeris throws (`computeChart`, alt-ego-app.html:7109-7113). `goToPhase1` catches it, deletes `chart` + `chartSignature`, restores the neutral graph and shows an error. It never falls back to prompts or to fake placements.
- Two residual approximate-data paths remain and are pre-existing: the GOLDEN date override (P3-1) and Meeus treating local time as UTC (P3-4).

**Q3 (reading `via` before `enumProps`).** The order is sound.
- `viaTag` is non-null only when `name === 'landing_view'` and the value passes `VIA_RE`, which is anchored `^...$`, has no flags, and checks the source against `VIA_SOURCES`.
- `enumProps` then rebuilds props from the spec, so every other key is gone.
- `scrubVia` runs as a redundant second check, and only the already-validated tag is re-attached.
- The read-before-filter step extracts exactly one named key and validates it completely. Nothing else can ride along.
- `props` is always a fresh `{}` from `cleanProps`, so `props.via` cannot be inherited. A string assigned to `__proto__` is a no-op.
- `via` cannot ride on a non-`landing_view` event. The `viaTag` guard and `scrubVia` both check the name.

## Item-by-item

### 1. 6ee83c3: P1-1 re-gate. PASS, and the fix is held by a test

**Does the test vary the chart input?** Yes.
- Both tests compute real charts through `ENGINE.intakeBirth` + `ENGINE.computeChart`. The repo test uses 1991 NYC / 2004 Lagos; PRISM's uses 2006 NYC / 1971 Sydney, plus no chart.
- Both call `markRevealChart()` so the marks are actually on the plate.
- Both are non-vacuous. In my run of the repo test the plate held 10 dots per chart and 0 with no chart, and the test asserts that. PRISM reports 20 children (10 dots + 10 ticks).

**Does it compare final PNG bytes?**
- PRISM's script: yes. It hashes `originRender(t)` → `r.blob.arrayBuffer()`, which is the exact blob `originDeliver` shares or downloads.
- The repo test compares `canvas.toDataURL()` of the same canvas after `originDraw`. That is pixel-equivalent but not the shipped encoder call. Fine as a regression; optionally switch it to `originRender` so it pins the shipped path.

**My run:** ink, paper and glow are each byte-identical for chart A = chart B = no chart, 9/9. The `__proto__` theme falls back to ink. 0 page errors.

**Does any other card element still derive from birth data?** No.
- `originSigilGeometry` (alt-ego-app.html:11478) skips every element inside `#reveal-plate-marks`. The remaining face is static markup (alt-ego-app.html:5060-5084): three fixed rings, twelve spokes at fixed `rotate(0..330)`, and a hub. Nothing is rotated by the ascendant.
- The ornament (`originOrnament`) is FNV-1a → mulberry32 over `data.key` only. It is identical for every user of that archetype.
- Text comes from `originCardData()` (alt-ego-app.html:11453), built from constant tables:
  - primary, secondary and shadow: archetype/shadow names
  - essence: `reveal_line` / `essence`
  - pathway: the archetype pathway plus an optional EDT suffix
  The EDT band comes from the written answers, not the chart.
- There is no seed, timestamp, name, email or date anywhere. Theme is the user's own choice. Colours come from `ORIGIN_THEMES`.
- For users who onboarded *before* P2, the archetype itself was chart-influenced, at 0.25× centred weight. A 12-way categorical label printed in plain text cannot be inverted to a birth date, so this is ruled out.

**P3s from the morning audit:**
- P3-1 (own-key theme check): fixed.
- P3-3 (`.catch` + honest native message): fixed.
- P3-2 (k-factor forgeability): still open by design.

### 2. 8a1ec37: birth optional

**(a) Session/profile when birth is added later.**
- **The engine session is local scratch.** It holds `sessionId`, a cosmetic `u_<ts>` userId and `displayName`. The server never trusts it: `server/routes/profile.js:15-16, 228-247` binds `user_id = req.auth.sub` and never reads identity from the body.
- **No overwrite of another user's profile is possible from `submitIntake`.** Patching the existing session instead of calling `newSession()` only changes this browser's own scratch object.
- **Unlock is safe within one user.** `goToIntake` (alt-ego-app.html:10275) now deletes `BIRTH_KEYS` before every new run, which is an improvement over the old flow. `goToPhase1` → `saveState()` mirrors `birthInputRaw` / `birthInputNormalized` / `chartObject` / `chartSignature` into the caller's own `profiles.data.engine`. That matches the policy's "stored".
- **The archetype is not re-scored.**
  - `goToPhase1` no longer calls `composePhase1Reveal` or the scoring pipeline.
  - `confirmPhase1` short-circuits on `state.archetype`.
  - `goToPhase1Reveal` hides the chart-only "emerging pattern".
  - `retryScoring` is reachable only from the scoring-error screen inside a run.
  - The resume paths fire only when there is no archetype.
- **The bleed exists, but across sign-out, not in `submitIntake`.** That is P2-1 below.

**(b) Chart-reading screens with no chart.**
- **The neutral prior is correct.** The `buildTraitGraph` no-chart branch (alt-ego-app.html:7221-7232) sets `archetypePrior[k] = CHART_PRIOR_MEAN[k] || 0`. The reranker (alt-ego-app.html:7744) uses `(prior[k] || 0) - (CHART_PRIOR_MEAN[k] || 0)` with the same `|| 0` fallback, so the centred contribution is exactly 0 for every key, including any key missing from the mean table.
- **There is no TDZ problem.** `CHART_PRIOR_MEAN` (alt-ego-app.html:7676) is a `const` in the same IIFE, and `buildTraitGraph` is only called after ENGINE has initialised.
- **Remaining throws are all caught or unreachable:**
  - `composePhase1Reveal` throws on `source:'none'` (intentional). Its only callers are `seedDemoAndEnter` (`?demo=1`, which builds a chart first) and the old pre-reveal path, which is now unreachable.
  - `computeChartSignature` throws with no chart. Its callers are `api.phase1Report` and `composeChartTruthReport`, and every app caller wraps them in try/catch: `renderAstraReport` (alt-ego-app.html:12382) and `goToPhase1Reveal` (alt-ego-app.html:10494, which now shows an error instead of falling back to prompts).
- **Other consumers are null-safe:**
  - `astraGuidance` / `composeHigherSelfPathway` use `store.get(chartSignature) || null`.
  - `insightFromTraitGraph`, `computeReflectionPrompt`, `checkIdentityConflict` and `_patternMovementSummary` all tolerate `dominantDimensions: []` and `confidence: null`.
  - `contradictionMarkers[0]` is guarded by the empty array.
  - `buildSnapshot` handles a null chart.
- **No biased silent scoring path found.** PRISM's e2e reports 0 page errors across all 4 worlds on Chromium and WebKit, which is consistent with this.

**(c) Mock chart removal.** Confirmed for the RNG. `seededRng` / `hash32` have no remaining callers. Two pre-existing fake or approximate paths remain:
- the GOLDEN date override (P3-1)
- the Meeus fallback treating local time as UTC (P3-4)

The other "mock" hits in the file (Phase 2 extraction `isMock`, calendar, Higher-Self seeds) are unrelated to birth data.

**(d) privacy.html at 308660b. PRISM's wording, checked against the code.**

| PRISM's claim | What the code does | Verdict |
|---|---|---|
| "Optional. Asked only if you choose to unlock … after your result" | `goToIntake` → `goToPhase2`; the intake is reachable only from `openOriginUnlock` | Accurate |
| "stored only then" | Stored locally when submitted, and mirrored to the profile by `saveState()` in `goToPhase1`, so the stored birth keys **are** mirrored to the profile | Accurate for the happy path. Two gaps: a failed or abandoned unlock still stores the typed data (P3-2), and P2-1 can copy one user's birth data into another account |
| "Your archetype is computed without them" | True for every run started after this deploy (neutral graph built before the prompts) | **False for pre-deploy users**, whose archetype used the chart at 0.25× weight (P3-3) |
| "does not change the archetype you were shown" | No re-score anywhere after unlock (see 2a) | Accurate |
| Short version: "your birth details if you choose to add them" | Matches | Accurate |

Not misleading for new users. Minimal fixes are under P3-2 and P3-3. Deletion (§6, "we remove … your birth details") stays true once P2-1 is fixed. Until then, a copy in another user's row would survive the owner's deletion.

### 3. 83eb656: the merge
- **Order:** sound (Q3 above).
- **Conflict resolution, checked against each parent:**
  - Against parent 1 (GTM line): the merge adds exactly the via side's `VIA_SOURCES` / `VIA_RE` / `scrubVia`, the `/via` admin route and the landing `withVia`.
  - Against parent 2 (via line): it adds exactly origin-card's `EVENT_NAMES` entries, `ENUM_PROPS` / `enumProps`, the `c`-only-with-`ref:card` delete, and the `?c=` landing block.
- **Nothing dropped from either side.** The via side's `scrubVia` call and the origin side's enum filter both run.
- **Landing:** `via` is attached in both the card and non-card branches. The client regex mirrors `VIA_SOURCES`, and the server re-checks it.
- **PRISM's stored-row readback agrees:** `{ref:card,c:<script>,via:test-ep992}` → `{ref:card,via:test-ep992}`.

### 4. c46446e: licence
Text only. It touches one file (`LICENSE`: Unlicense → all-rights-reserved). No code, config or build change. The repo is PRIVATE, so the notice's "never distributed outside this private repository" claim holds for the source.

## Findings

### P0: none
### P1: none

### P2: fix this week (ideally in this FF; XS)

#### [P2-1] Sign-out leaves engine state behind and profile restore merges instead of replacing, so a second user inherits the first user's birth data and chart, and it syncs into their account
- **Where:**
  - `alt-ego-app.html:15713-15717` (`gateSignOut`: clears the bearer only)
  - `alt-ego-app.html:15743-15751` (`_restoreEngineState`: sets the keys present in the server blob and never removes local ones)
  - `alt-ego-app.html:15780-15792` (`applyProfileToState`)
  - The 8a1ec37 change that makes it reachable: profiles can now legitimately lack `birthInputRaw` / `chartObject`.
- **What:**
  1. User A completes a run with birth data on a browser, then signs out. `altego.birthInputRaw` (name, DOB, time, birthplace), `birthInputNormalized`, `chartObject`, `chartSignature` and the rest stay in localStorage.
  2. User B, whose profile was made chart-off on another device, signs in. `pullProfile` restores B's keys over the top, but B's blob has no birth keys, so A's survive.
  3. `refreshOriginUnlock` hides the unlock button because `hasChart()` is true, and B's Astra > Origin Report renders A's 9-section chart report.
  4. The next `saveState()` (any hexagon boost or phase change) `pushProfile`s the whole `altego.*` set, A's raw birth input included, into **B's** `profiles.data.engine`.

  Before P2, every completed profile carried its own chart keys, which overwrote the leftovers, so this was effectively unreachable.
- **Evidence:** reproduced locally with the app's real functions (scratch probe, `/api/**` aborted). After restoring a chart-off B profile:
  ```
  {"hasChart": true,
   "rawInBlob": "{\"rawName\":\"Alice Example\",\"rawDate\":\"2005-02-11\",\"rawTime\":\"07:10\",...,\"rawPlaceText\":\"Newark, NJ\"}",
   "chartInBlob": true, "reportSections": 9}
  ```
- **Why it matters:**
  - A's DOB and birthplace are shown to B and **persisted in B's server row**.
  - That copy survives A's deletion request, which contradicts privacy.html §6.
  - B's report is silently someone else's chart.

  It's P2, not P1, because it needs a shared browser profile plus the A-out, B-in sequence, and anyone on that browser could already read A's localStorage. What the bug adds is effortless exposure and server-side persistence into another account.
- **Fix (XS, both halves):**
  ```js
  // 1. gateSignOut(): a sign-out is a user handoff -- wipe user-scoped local state.
  async function gateSignOut() {
    try { if (window.__altEgoAuth && window.__altEgoAuth.signOut) await window.__altEgoAuth.signOut(); }
    catch (_e) {}
    try {
      Object.keys(localStorage).filter(k => k.indexOf('altego.') === 0 && _PROFILE_LOCAL_SKIP.indexOf(k) === -1)
        .forEach(k => localStorage.removeItem(k));
      sessionStorage.removeItem('altego_state');
    } catch (_e) {}
    state = { ...state, archetype: null };   // or reuse restart()'s state reset
    showAuthGate();
  }
  // 2. _restoreEngineState(): the server blob is authoritative when present.
  function _restoreEngineState(obj) {
    if (!obj || typeof obj !== 'object') return;
    try {
      Object.keys(localStorage).forEach(k => {
        if (k.indexOf('altego.') === 0 && _PROFILE_LOCAL_SKIP.indexOf(k) === -1 && !(k in obj)) localStorage.removeItem(k);
      });
      Object.keys(obj).forEach(k => { /* existing set loop */ });
    } catch (_e) {}
  }
  ```
  Half 2 alone closes the cross-account sync. Half 1 also stops B from seeing A's archetype in `sessionStorage` state when B is new and has no profile, which is pre-existing.
- **Regression test:** extend `e2e-intake.mjs` or the scratch probe. Seed A's chart, call `applyProfileToState` with a chart-less blob, and assert that `hasChart()` is false and `_collectEngineState()` has no `altego.birthInputRaw`.
- **Effort:** XS (about 15 lines plus a test).

### P3: backlog

#### [P3-1] GOLDEN_CHARTS overrides any real user born on 2007-09-18
- **Where:** `alt-ego-app.html:7086-7089` (the `computeChart` golden branch) and the `GOLDEN_CHARTS` key at `:6989`.
- **What:** The override keys on the date alone. A real 2007-09-18 birth, which is squarely in the beta's age band, gets a hand-coded test chart regardless of their time and place, labelled "Reference chart". That is invented Moon and ascendant placements for a real person, the exact thing 8a1ec37 set out to remove.
- **Fix:** let the golden branch fire only for the test runner, which already stages `countryCode: 'TEST'`:
  ```js
  const golden = norm.countryCode === 'TEST' ? GOLDEN_CHARTS[dateKey] : null;
  ```
- **Effort:** XS

#### [P3-2] A failed or abandoned unlock still keeps, and later syncs, the birth data that was typed
- **Where:** `alt-ego-app.html:6702` (`intakeBirth` writes `rawInput` before validating), the `goToPhase1` catch at `:10457-10464` (deletes `chart` / `chartSignature` only), and `originUnlockReturn` ("Not now").
- **What:** If a user types their DOB and the chart fails or validation errors, then taps "Not now", `birthInputRaw` / `birthInputNormalized` stay in localStorage and ride the next `saveState()` into their profile. That sits awkwardly with "stored only then", since they never actually unlocked.
- **Fix:**
  - In the `goToPhase1` catch, and in `originUnlockReturn` when `!hasChart()`, also delete `rawInput` + `normInput`.
  - Optionally, move the `rawInput` put after validation.
- **Effort:** XS

#### [P3-3] privacy.html says "Your archetype is computed without them", which is false for pre-deploy users
- **Where:** `privacy.html:108`.
- **What:** Anyone who onboarded on `beta/friends-2026-10-05` before this deploy had the chart at 0.25× centred weight in their scoring. PRISM's wording is otherwise accurate (see the §2d table).
- **Fix (minimal, keeps PRISM's sentence):** "Since 8 October 2026 your archetype is computed without them; …". Alternatively, re-score or annotate the handful of pre-deploy users.
- **Effort:** XS

#### [P3-4] The Meeus fallback treats local birth time as UTC
- **Where:** `alt-ego-app.html:6926` (`computeChartFromEphemeris`).
- **What:** When astronomy-engine fails to load from the CDN, the fallback ignores the timezone. That shifts the Moon by up to ~7° and can put the ascendant in the wrong sign. It is labelled "lower precision", but the error is bigger than that label suggests. This is pre-existing; it is noted because Q2 asks whether anything else invents data. It doesn't invent anything, but it can be quietly wrong.
- **Fix:** apply `norm.normalizedDateTimeUTC` (already computed) instead of the local string. Or throw like the RNG path did, now that a failed chart is a supported state.
- **Effort:** S

## Ruled out (verified)
- **Card leaks birth data after 6ee83c3:** ruled out. The static face plus the archetype-only ornament give byte-identical PNGs across charts (9/9, my run). The text comes from constant tables.
- **`submitIntake` writing another user's server profile:** not possible. Server `user_id` = `req.auth.sub` only, and the engine session is local scratch.
- **Neutral graph biasing the score:** no. The prior equals the mean per key, so the centred contribution is exactly 0, and the keys and fallback match.
- **`via` smuggling through the merge:** not possible. The exact anchored allowlist regex is applied before and after the enum rebuild, on `landing_view` only. Other keys can't pass, and prototype keys are inert.
- **Merge dropped a check:** no. I diffed against both parents and every check from both sides is present.
- **c46446e changes behaviour:** no. It is a LICENSE text change only.

## Not checked
- **PRISM's e2e and pixel scripts:** I did not run them. I read them, and ran the in-repo pixel test plus my own probe instead. The e2e writes into PRISM's folder.
- **Live paths:** no device or Capacitor build, no Render deploy, no Neon. I did not read the `profiles` table to see whether any pre-deploy user already has a cross-account blob. A one-line check on the smoke branch would tell you: rows where `data->'engine'->>'altego.birthInputRaw'` has a `rawName` different from `data->'engine'->'altego.session'->>'displayName'`.
- **GitHub alerts:** Dependabot, code scanning and secret scanning are disabled on the repo, so the GitHub-side signal is zero. Enabling Dependabot alerts is free on private repos.
- **Older open Alt. Ego P1s from the ledger** (deep-link `appUrlOpen` fixation, login CSRF): outside this diff, and not re-verified here.

## For Vision (knowledge-gap topics)

- Client-side state across an identity switch: why logout must clear user-scoped local storage, and why a server restore must *replace* local state rather than merge into it. Shared-device handoff, the "restore only overwrites what the server has" bug class, and how an optional field turns a latent merge bug into a live one.  [ultron alt-ego 2026-10-08 P2]

## Next pass
1. After P2-1 lands: rerun the probe (it should give `hasChart:false` and no `birthInputRaw`), and add it to `e2e-intake.mjs` as a two-user step.
2. Before public beta: re-gate the native share path (`@capacitor/share` + filesystem). Most cards will be shared from inside the Capacitor shell, and today that path only shows a "coming soon" message.

## Ledger lines (for ANVIL / parent to append to areas/learning/security-ledger.md)

Confirmed vuln classes:
- 2026-10-08 | alt-ego (integ/gtm @308660b, 6ee83c3) | derived-graphic leak: Origin Card sigil drew whole-sign placement marks (= birth longitudes) | fixed | originSigilGeometry skips #reveal-plate-marks; ornament from archetype key only; test-origin-card.mjs 9/9 byte-identical PNG across 2 real charts + no chart (ultron ran it). Supersedes the 2026-10-08 open P1-1 line.

Open risks:
- 2026-10-08 | alt-ego (integ/gtm @308660b) | identity-switch state bleed: gateSignOut clears bearer only + _restoreEngineState merges (never removes) -> user B inherits A's birthInputRaw/chart and pushProfile writes it into B's profiles row; reachable since birth became optional (8a1ec37) | open | P2-1; alt-ego-app.html:15713,15743,15780; demonstrated locally. Fix XS: wipe altego.* on sign-out + server blob authoritative on restore. Brief: os/forge/audits/2026-10-08-altego-gtm-integration.md
- 2026-10-08 | alt-ego | GOLDEN_CHARTS date-only override gives real 2007-09-18 births a hand-coded test chart | open | P3-1; alt-ego-app.html:7088; gate on norm.countryCode==='TEST'.
- 2026-10-08 | alt-ego | failed/abandoned birth unlock retains birthInputRaw and syncs it; privacy "archetype computed without them" false for pre-deploy users | open | P3-2/P3-3; XS each.

Ruled-out false positives:
- 2026-10-08 | alt-ego (events.js merge 83eb656) | via read-before-enumProps lets other keys or via-on-other-events through | false-positive | viaTag only for name==='landing_view' + anchored VIA_RE over allowlisted sources; enumProps rebuilds props; scrubVia re-checks; props from cleanProps is a fresh {} so no inheritance; both parents' checks present.
- 2026-10-08 | alt-ego (8a1ec37) | submitIntake attaching to the existing session overwrites another user's server profile | false-positive | engine session is local scratch; profiles.user_id = req.auth.sub only (profile.js:15-16,228-247).

## Re-gate: c3548f0

**Verdict: SHIP-WITH-FIXES.** c3548f0 is strictly better than 308660b, so ship it. The P2-1 sequence as written (A signs out, B signs in) is closed and PRISM's test proves it. But the owner check only runs **after a successful pull**, while sync is armed **before** it. That leaves a narrower path: A's session lapses without a sign-out, then B signs in and saves while `GET /api/profile` is slow or failing. On that path A's data still gets written into B's row, and once it is in B's row the owner check can't help, because B now legitimately owns it. I reproduced it locally. Land the fix (XS, below) this week, ideally in the same FF.

Scope: `git diff 308660b..c3548f0` (`alt-ego-app.html` +42/-1, `privacy.html` 1 line), plus `server/routes/profile.js`, the auth seam (`alt-ego-app.html:20200-20530`), `authFetch` (`:15567`), and `saveState` (`:10255`). Read-only on the worktree, which was clean at c3548f0. No prod, no Neon.

### Runs
- **PRISM's `shared-device.mjs`:** I ran it against a local static server on the worktree (127.0.0.1:3091, `/api/**` aborted) and got **5/5 PASS**, with no page errors. It is not vacuous: it exercises the real `applyProfileToState`, `_restoreEngineState` and `gateSignOut` and asserts on `_collectEngineState()`. **What it does not cover:** it runs with `?nologin=1`, so `window.__altEgoAuth` is absent and `pushProfile`/`scheduleProfileSync` are no-ops. It also calls `applyProfileToState` directly. That means no push ordering, no pull failure, no `onAltEgoSignedIn` and no server shape is under test, and those are where the residual lives.
- **My probe** (`race-probe.mjs`, in the Ultron session scratchpad, not committed) stubs a live seam with B's token and mocks `/api/profile`, with A's chart, birth data and a reflection seeded and `altego.owner=user-A`:
  - **R1:** GET returns 503, then B saves: 1 PUT, and it **contains Alice / 2005-02-11 / A's reflection**.
  - **R2:** GET takes 4 s (a cold start), and B saves meanwhile: 1 PUT **before the pull returns**, and it **contains A's data**.
  - **R3:** the debounce timer is armed when the mismatch branch fires. The timer is still armed after the wipe (`timerStillArmed:true`), but the local reload beat it (0 PUTs). That makes it a latent race, not a demonstrated one.

### The six questions
1. **Does GET carry `userId`?** Yes. `profile.js:229-240` returns `{ok, profile: rowToProfile(row)}`, `rowToProfile` sets `userId: row.user_id` (`profile.js:51`), and `pullProfile` reads `json.profile` (`alt-ego-app.html:15840`). The owner check is live code. `user_id` is `uuid` (`server/migrations/neon/0001_init.sql:151`), so `p.userId` is a string, and both sides of the comparison go through `String()`.
2. **Can a push happen before the pull?** Yes, demonstrated. That is **[P2-R1]** below. `hideAuthGate()` runs at `:20519` before `onAltEgoSignedIn` awaits the pull at `:20520`/`:15849`, so the app is interactive with whatever is in local storage. When the pull returns null (`:15838` non-200, or the catch), `applyProfileToState` never runs, so there is no owner check at all and every later `saveState` pushes. The same unguarded push also fires from the `gateSignOut` flush (`:15719`) if B signs out in that state. The onChange path is the same function (`_applyGate` calls `onAltEgoSignedIn`), and so is the native `appUrlOpen` sign-in, which doesn't even reload the page.
3. **Can the `gateSignOut` flush land on the wrong account, or hang?** It goes to the account of the token being signed out, which is correct whenever the local state passed an owner check. It lands on the wrong account only on the R1/R2 path above. **It can hang:** `authFetch` has no timeout or AbortController (`:15567-15597`), and the flush is awaited *before* `signOut()` (`:15719-15720`). A stalled or cold-starting PUT means the button does nothing, and the bearer token stays in `altego.auth.session`. On a shared device that is the worst outcome available, because A walks away still signed in. That is **[P3-R2]**.
4. **Can the reload loop?** It converges in one reload. Mismatch leads to a wipe, then the owner is set to B, then a reload. After the reload the owner equals B, so no second reload; PRISM's cases 1 and 2 show this. Type mismatch is impossible (uuid string). If localStorage throws on read, the owner is null and the branch is skipped, so no loop. **The one loop:** `getItem` succeeds but `setItem('altego.owner')` throws (quota full of non-`altego.*` keys), and then every boot mismatches and reloads forever. That is improbable, but it's an unbounded loop on a phone. See **[P3-R3]**.
5. **Is the residual (a pre-deploy device has no owner) acceptable?** Yes for a friends beta. The pre-deploy population is Kenneth's own test devices plus a handful of friends (auth "never had a user" as of the Neon cut-over, per memory; I did not re-verify against prod). And `_restoreEngineState` now purges any engine key that B's blob lacks, so the only adoption case left is a **brand-new or empty B** on that device. The cheapest close is three lines (see the R1 fix, part 3): when the owner is missing, local user state exists, and the server profile has neither `data.engine` nor `data.state`, treat it as a mismatch. The downside is wiping a pre-deploy user whose every push failed. That is acceptable and fails toward privacy.
6. **Does privacy.html match the code?** Yes. "Since 8 October 2026 your archetype is computed without them" (`privacy.html:108`) is the wording I proposed for P3-3, and the scoring path is untouched by this diff (the neutral graph was verified in §2). **Caveat:** the date has to be the date this actually reaches prod. If the deploy slips past 10-08, change the date. P3-3 is closed.

**Can sign-out destroy a user's only copy of unsynced data beyond what the flush covers?** Yes, in two cases, both P3 and both integrity issues rather than confidentiality ones:
- `pushProfile` never checks `res.ok` and swallows errors (`:15801-15807`). An earlier PUT that got a 503 or failed offline leaves no armed timer, so the flush is skipped, and a flush that fails is followed by the wipe anyway.
- **The fix:** `pushProfile` returns `res.ok`. `gateSignOut` always flushes (not only when the timer is armed), bounded by a timeout, and if that fails it asks: "Some changes on this device haven't synced and will be lost. Sign out anyway?"

### Findings

#### [P2-R1] Sync is armed before the owner check, so a slow or failed pull still writes A's data into B's row, and the owner check then adopts it
- **Where:** `alt-ego-app.html:20519-20520` (gate hidden before the pull), `:15838` (non-200 returns null, so no owner check), `:15860-15863` (`scheduleProfileSync`, no readiness gate), `:15791` (`pushProfile`, no readiness gate), and `:15719` (the sign-out flush).
- **What:** A's session ends without `gateSignOut`, through expiry, `logout-all`, or a refresh 401. A's `altego.*` keys and the owner `user-A` stay. B signs in. If `GET /api/profile` returns non-200, or is still in flight when B triggers any `saveState`, then `pushProfile` PUTs `data.engine` with A's `birthInputRaw` and chart (plus `data.state` with A's reflections when it's the same tab) into **B's** row. If the pull then returns, the mismatch wipes and reloads, but the next pull restores A's data from B's row with owner = B, and it is now permanent. Demonstrated (R1, R2).
- **Why P2:** same severity class as P2-1, with one extra condition: the pull has to be slow or fail. That is plausible here, given Render cold starts and the Neon 503s already seen.
- **Fix (XS, about 12 lines):**
  ```js
  let _profileReady = false;   // set only after a successful, owner-checked pull this page load
  function scheduleProfileSync() {
    if (!window.__altEgoAuth || !_profileReady) return;
    /* existing debounce */
  }
  async function pushProfile() {
    if (!window.__altEgoAuth || !_profileReady) return false;
    /* existing body; end with: return !!(res && res.ok); */
  }
  function applyProfileToState(p) {
    if (!p) return false;
    let owner = null; try { owner = localStorage.getItem('altego.owner'); } catch (_e) {}
    const uid = p.userId ? String(p.userId) : null;
    const emptyServer = !(p.data && (p.data.engine || p.data.state));
    let localHasUser = false;
    try { localHasUser = Object.keys(localStorage).some(k => k.indexOf('altego.') === 0 && _PROFILE_LOCAL_SKIP.indexOf(k) === -1); } catch (_e) {}
    if (uid && ((owner && owner !== uid) || (!owner && localHasUser && emptyServer))) {   // part 3 = Q5 close
      _profileReady = false;
      if (_profileSyncTimer) { clearTimeout(_profileSyncTimer); _profileSyncTimer = null; }  // R3
      _wipeUserLocalState();
      try { localStorage.setItem('altego.owner', uid); } catch (_e) {}
      try { location.reload(); } catch (_e) {}
      return 'handoff';
    }
    /* existing owner set + restore */
    _profileReady = true;
    return true;
  }
  // onAltEgoSignedIn: if pullProfile() gave null, leave _profileReady false and retry with backoff
  // (saves stay local in sessionStorage); if applyProfileToState returned 'handoff', return
  // before enterApp('home') so B never renders A's in-memory state.
  ```
  `pullProfile` needs to pass the return value of `applyProfileToState` through. **The trade-off:** edits made while the pull is pending are overwritten by the server restore once it lands. That is the correct direction (server authoritative, never cross-account).
- **Regression test:** add R1 and R2 to `shared-device.mjs`. Stub `window.__altEgoAuth`, mock GET as 503 and as delayed, call `onAltEgoSignedIn` and `saveState`, and assert that no PUT body contains A's markers.
- **Effort:** XS

#### [P3-R2] The sign-out flush has no timeout and runs before `signOut()`, so a hung PUT leaves the user signed in
- **Where:** `alt-ego-app.html:15719-15720`; `authFetch` at `:15567` has no timeout.
- **Fix:**
  ```js
  const ok = await Promise.race([pushProfile(), new Promise(r => setTimeout(() => r(false), 3000))]);
  ```
  If `!ok`, show a `confirm()` about unsynced data, then always call `signOut()`. A cheaper alternative is to call `signOut()` (which clears the local token synchronously in `store(null)`) and fire the flush with the captured token and `keepalive: true`.
- **Effort:** XS

#### [P3-R3] The reload has no guard against a storage write that fails
- **Where:** `alt-ego-app.html:15816-15818`.
- **Fix:** before reloading, read the owner back. If it doesn't equal `uid`, or the session flag `altego_handoff_reload` is already set, don't reload. Wipe and render the gate instead.
- **Effort:** XS

#### Sign-out data loss (P3, folded into the R2 fix)
- **What:** described under the six questions above. `pushProfile` ignores `res.ok`, and the flush only runs when a timer is armed.
- **Effort:** XS

### Closed by c3548f0
- **P2-1** as specified: closed. The wipe on sign-out works (`:15722`, `:15731-15738`), server-authoritative restore works (`:15769-15774`), and so does the owner mismatch on a pre-existing owner. 5/5 by PRISM's test, run by me.
- **P3-3:** closed. The privacy wording matches.
- **Still open from the first gate:** P3-1, P3-2 and P3-4. This diff doesn't touch them.

### Not checked
- Session lifetime: how long A's token lives decides how often "lapsed without sign-out" happens. I didn't find the session TTL in `server/routes/auth.js`.
- Prod / Neon: whether any `profiles` row already carries a foreign `birthInputRaw`. The query from the first gate still applies.
- The native build: `location.reload()` under `capacitor://localhost`, and the `appUrlOpen` sign-in path, are untested on a device. By reading, they hit the same `_applyGate` path.

### Ledger lines (parent to append)
- 2026-10-08 | alt-ego (integ/gtm @c3548f0) | identity-switch bleed: sign-out wipe + authoritative restore + altego.owner check | fixed | P2-1 closed for the A-signs-out sequence; shared-device.mjs 5/5 (ultron ran it). Supersedes the P2-1 open line.
- 2026-10-08 | alt-ego (integ/gtm @c3548f0) | push-before-pull: sync armed before owner check; 503/slow GET /api/profile lets B's first save PUT A's engine blob into B's row, then owner check adopts it | open | P2-R1; alt-ego-app.html:15838,15860,20519; demonstrated (race-probe R1/R2). Fix XS: _profileReady gate set only after owner-checked pull.
- 2026-10-08 | alt-ego (integ/gtm @c3548f0) | gateSignOut awaits an untimed PUT before signOut -> hung network leaves bearer on a shared device; failed flush then wipes unsynced data | open | P3-R2; alt-ego-app.html:15719. Fix: 3s race + confirm.

## Re-gate: 4561ef0

**Verdict: SHIP-WITH-FIXES.** Ship 4561ef0 to the **web** friends beta. On the web it closes P2-R1, P3-R3, and the hang half of P3-R2: R1, R2 and R3 all come back clean. It leaves one hole. **`_profileReady` belongs to the page, not to the session.** It is cleared only on `gateSignOut` and on a mismatch, never when the session changes inside a live page. Any switch from A to B that doesn't reload therefore inherits A's armed sync. On the web, every sign-in is a page load (a Google redirect, or a magic link opened in a new tab), so the web is not exposed. In the **Capacitor build** the switch happens in place: `refresh()` 401 calls `store(null)` (`alt-ego-app.html:20435`), and `appUrlOpen` calls `store(B)` (`:20566-20567`). I demonstrated three leaks of A's birth data into B's row on that path (R4, R4b, R5 below). **Hold any native or TestFlight build until P2-R4 lands. The fix is XS.**

Scope: `git diff c3548f0..4561ef0` (`alt-ego-app.html` only, +80/-11), plus the seam's `store`/`refresh`/`appUrlOpen`/`_applyGate` (`:20322-20585`) and `server/routes/profile.js` PUT (`:246-259`). The worktree was clean at 4561ef0 (= `origin/integ/gtm-2026-10-08`). Read-only, no prod, no Neon.

### Runs
- **PRISM's `shared-device.mjs`** against 4561ef0, served from 127.0.0.1:3092 with `/api/**` mocked: **8/8 PASS**, no page errors. That includes the R2 control, which shows the push path is live, so R1's zero is not vacuous.
- **My probe** `race-probe-4561.mjs` (Ultron session scratchpad, not committed) stubs the seam with a switchable token (`window.__tok`), mocks GET by bearer, and records the bearer and body of every PUT:

| Case | Result |
|---|---|
| R1: owner A, B signs in, GET 503s, B saves | 0 PUTs, `_profileDirty=true`. **Closed** |
| R2: GET slow (4 s), B saves meanwhile | 0 PUTs before the pull, reloads on handoff. **Closed** |
| R3: timer armed at mismatch | `'handoff'`, `timerStillArmed:false`, 0 PUTs. **Closed** |
| **R4**: A owner-checked (`'ok'`), session flips to B in-page, B's GET slow, B saves | **1 PUT, `Bearer tokB`, contains Alice / 2005-02-11 / A's reflection** |
| **R4b**: same flip, B never saves; A's 1.5 s debounce was pending | **1 PUT as B with A's data** |
| **R5**: A's GET in flight (3 s), flip to B, B's `onAltEgoSignedIn` joins it | A's profile applied under B: `ready:true, owner:user-A, hasChart:true`; B's next save **PUTs A's data as B** |
| Q1: `altego_handoff` already = B, pre-ready save, mismatch, then `'ok'` | `_profileDirty` survives the handoff, memory still holds A's reflection, the replay **PUTs it as B** (latent, see Q1) |
| Q2: retry loop, session nulled mid-backoff | 2 unauthenticated GETs in 8 s, `_pullInFlight` still set. **Does not stop** |
| Q4: clean browser context, first boot, before sign-in | `altego.higher.trainingBlock` is written, so `_hasUserLocalState()` = **true** |

### The five questions
1. **Can the dirty-flag replay push A's leftovers after a handoff? Does the wipe reset `_profileDirty`?** **No, nothing resets it.** The mismatch branch (`:15844-15858`) clears `_profileReady` and the timer but not `_profileDirty`. On the normal path the reload discards it, so there is no leak. When the reload is suppressed (`once === uid`, `:15851`), the flag survives and so does in-memory `state`. Storage is wiped; memory is not. The next `'ok'` for that uid replays it (`:15871`), and `pushProfile` sends `data: { state }` from memory. When `d.state` is absent, `applyProfileToState` keeps the in-memory state (`:15862-15866`). The Q1 probe demonstrates it. Reaching it needs a stuck `altego_handoff` and another user's state in memory together, which I could not build from real user actions on one tab, so it's **latent, P3**. One line closes it: `_profileDirty = false` in the mismatch branch. P2-R4's fix below also covers it.
2. **Is the retry single-flight, does it stop on sign-out, and can a late retry land on another session?** **Single-flight: yes,** per page (`_pullInFlight`, `:15889-15903`). **Stops on sign-out:** only because `gateSignOut` reloads (`:15730`). The loop's own exit test `!window.__altEgoAuth` (`:15898`) checks that the seam exists, not that a session does. The seam is permanent in prod, so after a lapse (`refresh` 401 then `store(null)`) it polls `GET /api/profile` unauthenticated every 30 s for the life of the page (Q2). That's noise, P3. **Late apply onto another session: yes, demonstrated (R5).** `pullProfile` never checks that the token that sent the GET is still the session's token, and `onAltEgoSignedIn(B)` reuses A's in-flight promise. A's profile is then applied under B, owner set to A, sync armed, and B's `onAltEgoSignedIn` can `enterApp('home')` on A's data. Native only. Folded into **P2-R4**.
3. **Does every path to `pushProfile` respect `_profileReady`?** **Yes, syntactically.** There are only two call sites: the debounce timer (`:15924`) and the sign-out flush (`:15722`). `pushProfile` checks the flag at fire time (`:15801`), `scheduleProfileSync` checks it at arm time (`:15922`), and `onChange`/`appUrlOpen` reach sync only through `onAltEgoSignedIn` → `applyProfileToState` → `saveState`. **But the flag's lifetime is wrong:** it isn't reset when the session changes, so a true value from A's owner check still holds under B (R4, R4b). That is **P2-R4**.
4. **Can the residual-close wipe a legitimate user's real local work, and how bad is it?** It fires only when `altego.owner` is missing. Since c3548f0, every successful pull and every handoff writes the owner, and the sign-out wipe keeps it (it's in `_PROFILE_LOCAL_SKIP`). So a returning user whose pushes failed but who has an owner set is **not** affected: owner equals uid, which gives `'ok'`, and absent `d.engine`/`d.state` restore nothing, so local work is kept. The people it can wipe are **devices last run on a build from before c3548f0 whose every PUT failed**, so their server blob is empty. Per memory, the Neon backend "never had a user", and I did not re-verify that against prod. **The cost is total loss of that device's chart and reflections, with no prompt.** For a friends beta that is acceptable, because it fails toward privacy and the affected population is around zero. **Separate side effect (P3):** the predicate doesn't discriminate. A fresh boot writes `altego.higher.trainingBlock` before sign-in (Q4), so **every brand-new user** (no owner, server-seeded empty profile) is classified as a handoff. They get a wipe, which loses nothing because the gate precedes any user input, plus **one extra reload on first sign-in**. That's a UX cost, not a privacy one. Fix: test for the identity keys that matter (`ENGINE.KEYS.rawInput`, `altego.birthInputRaw`, `altego.chartObject`) rather than "any non-skip `altego.*` key".
5. **What happens when `altego_handoff` is stuck set?** It's set on a handoff reload and cleared only by an `'ok'` (`:15869`), so a tab whose pull never succeeds after the reload keeps it for the tab's life. A later mismatch to the **same** uid then wipes and writes the owner, does **not** reload, and returns `'handoff'`, and `onAltEgoSignedIn` returns before `enterApp`. Sync stays disarmed until the next pull, from a token refresh or a relaunch, and that pull sees owner equal to uid and gives `'ok'`. **This fails closed, apart from Q1:** in-memory state isn't refreshed, so whatever the page held is what the dirty replay pushes. A mismatch to a **different** uid still reloads once. **No loop:** the wipe runs before `setItem('altego.owner')` (`:15847` then `:15850`), so a quota-full device frees space before the owner write. If storage is fully blocked, the session isn't persisted, so a reload lands on the gate. P3-R3 is closed.

### Findings

#### [P2-R4] `_profileReady` is page-scoped, not session-scoped, so an in-page A→B switch (native) PUTs A's data into B's row
- **Where:** `alt-ego-app.html:15906-15915` (`onAltEgoSignedIn` doesn't disarm sync), `:15876-15886` (`pullProfile` applies a response without checking the session that requested it), `:15889-15903` (B joins A's in-flight pull), `:15924` (A's armed timer fires with B's token). The triggers are `:20435` (`refresh` 401 → `store(null)`, no reload) and `:20566-20567` (`appUrlOpen` → `store(B)`, no reload).
- **What:** on native, A's state is owner-checked and sync is armed. Then the session becomes B without a page load: A's token lapses and B taps a magic link, **or an attacker-supplied `altego://auth/callback#access_token=` link fixes the session**, which is the open P1 from 2026-10-02/10-03. From that point, A's pending timer (R4b), any save B makes before B's pull returns (R4), or a pull A started that lands late (R5) PUTs A's `birthInputRaw`, chart and reflections into B's row with B's bearer. In the R4/R4b case, B's pull then mismatches, wipes and reloads, but B's row already holds A's PII and the next pull adopts it (the same end state as P2-R1). **Combined with the open deep-link fixation P1, this turns session fixation into exfiltration of the victim's birth PII into an attacker-owned row.**
- **Why P2, not P1:** native only. The web has no in-page sign-in (no `storage` listener, and every sign-in is a navigation). It also needs a session switch inside one WebView lifetime. It is **P1 for any native build** that reaches testers while the deep-link fixation stays open.
- **Fix (XS client, about 10 lines):**
  ```js
  let _authGen = 0;
  async function onAltEgoSignedIn(session) {
    _authGen++;                                   // a new session (or a refresh) disarms sync
    _profileReady = false; _profileDirty = false;
    if (_profileSyncTimer) { clearTimeout(_profileSyncTimer); _profileSyncTimer = null; }
    const r = await _pullProfileWithRetry(_authGen);
    ...
  }
  // _pullProfileWithRetry(gen): single-flight keyed by gen (a new gen starts its own loop);
  // exit when gen !== _authGen or !(await getAccessToken()).
  // pullProfile(gen): const tok = await getAccessToken(); ... after res.json():
  //   if (gen !== _authGen || (await getAccessToken()) !== tok) return null;   // stale: never apply
  ```
  In `_applyGate`'s signed-out branch, also set `_profileReady = false` and drop the timer. **Trade-off:** `refresh()` success calls `store()`, which re-fires `onAltEgoSignedIn`, so a debounce pending at refresh time is dropped and the restore overwrites it. That clobber already existed (every refresh re-pulls and restores), and it fails toward integrity loss, not leakage.
- **Durable fix (S, server, recommended alongside):** the client sends the owner-checked uid with every PUT, and `profile.js:246` rejects a mismatch: `if (req.body.owner && String(req.body.owner) !== String(req.auth.sub)) return res.status(409).json({ok:false,error:'owner_mismatch'})`. Make `owner` required once clients have rolled. That closes R4, R4b, R5 and Q1 at the one place an honest client's race can't get around.
- **Regression:** add R4, R4b and R5 from `race-probe-4561.mjs` to `shared-device.mjs`. The token switch is just the stub's `getAccessToken` returning a different value.
- **Effort:** XS (client), S (server assertion)

#### [P3-R5] The retry loop doesn't stop when the session ends
- **Where:** `alt-ego-app.html:15898`.
- **What:** after a lapse, `GET /api/profile` repeats every 30 s with no bearer for the life of the page, and it is the in-flight promise that R5 hijacks.
- **Fix:** covered by the P2-R4 gen/token exit.
- **Effort:** XS

#### [P3-R6] The residual-close predicate fires for every new user
- **Where:** `alt-ego-app.html:15824-15828` and `:15843`.
- **What:** `altego.higher.trainingBlock` exists before sign-in (Q4), so a first sign-in costs a wipe plus an extra reload.
- **Fix:** test identity keys, e.g. `[ENGINE.KEYS.rawInput, 'altego.birthInputRaw', 'altego.chartObject'].some(k => localStorage.getItem(k) != null)`.
- **Effort:** XS

#### [P3-R2, residual] Unsynced data is still lost silently at sign-out
- **Where:** `alt-ego-app.html:15719-15724` and `:15812`.
- **What:** the hang is fixed: a 3 s race, and sign-out always proceeds. But the `res.ok` that `pushProfile` now returns is consumed nowhere. The flush still runs only when a timer is armed, and a failed PUT doesn't set `_profileDirty`. So a 503 earlier in the session, or a flush that times out, is followed by the wipe with no warning.
- **Fix:** mark `_profileDirty = true` on `!ok` in the timer callback. In `gateSignOut`, flush when `_profileReady && (_profileSyncTimer || _profileDirty)`, and on `!ok` ask `confirm()` before signing out.
- **Effort:** XS

#### [P3-Q1] The dirty flag survives a no-reload handoff
- **Where:** `alt-ego-app.html:15844`.
- **What:** latent; described under question 1.
- **Fix:** add `_profileDirty = false;` beside `_profileReady = false;` in the mismatch branch.
- **Effort:** XS

### Closed by 4561ef0
- **P2-R1:** closed on every page-load sign-in path, which is every web path (R1, R2, and PRISM's R1). Reopened in narrower form for native as P2-R4.
- **P3-R3:** closed. There is a one-shot reload, the wipe precedes the owner write, and no loop is reachable.
- **P3-R2:** half closed. The hang is fixed; the silent loss remains (residual above).
- **R3 timer race:** closed (`timerStillArmed:false`).

### Not checked
- On a device: Capacitor `location.reload()` and a real `appUrlOpen` delivery. R4 and R5 simulate the token flip with a stub, and the seam's `store` → `emit` → `_applyGate` path is read, not executed.
- Prod: whether any `profiles` row holds foreign `birthInputRaw` (the query from the first gate still applies), and whether any device from before c3548f0 with an empty server blob exists.
- The session TTL and refresh cadence, which set how often the refresh re-pull clobber fires.

### Ledger lines (parent to append)
- 2026-10-08 | alt-ego (integ/gtm @4561ef0) | push-before-pull (P2-R1): _profileReady gate + pull retry + handoff bail | fixed | Web paths closed; shared-device.mjs 8/8 and race-probe R1/R2/R3 clean (ultron ran both). Supersedes the c3548f0 P2-R1 open line.
- 2026-10-08 | alt-ego (integ/gtm @4561ef0) | sync-arm flag scoped to page not session: in-page A->B switch (native refresh-401 store(null) / appUrlOpen store(B)) inherits A's armed sync; late in-flight pull applied under B's session | open | P2-R4 (P1 for any native build while deep-link fixation is open); alt-ego-app.html:15876,15889,15906,20435,20567; demonstrated R4/R4b/R5. Fix XS: disarm + gen/token check in onAltEgoSignedIn/pullProfile; S: server 409 on PUT owner != req.auth.sub.
- 2026-10-08 | alt-ego (integ/gtm @4561ef0) | gateSignOut flush hang (P3-R2 hang half) + reload loop on failed owner write (P3-R3) | fixed | 3s race + always signOut; one-shot sessionStorage altego_handoff, wipe-before-write.
- 2026-10-08 | alt-ego (integ/gtm @4561ef0) | unsynced data silently lost at sign-out: pushProfile res.ok unconsumed, failed PUT not re-dirtied | open | P3-R2 residual; alt-ego-app.html:15719,15812. Fix: re-dirty on !ok + confirm().
- 2026-10-08 | alt-ego (integ/gtm @4561ef0) | residual-close predicate keys on any non-skip altego.* key; altego.higher.trainingBlock is written pre-sign-in so every new user takes a wipe+reload | open | P3-R6; alt-ego-app.html:15824. Fix: test identity keys only.

## Re-gate: 3225d8d

**Verdict, web: SHIP.** **Verdict, native: SHIP for this delta, but BLOCK any native build on the pre-existing deep-link P1.** 3225d8d closes P2-R4 on both platforms. The appUrlOpen `#access_token` branch still stores a raw token with no check (`alt-ego-app.html:20621`). That is the 2026-10-02/10-03 fixation P1, which is outside this diff and still open. What changed is the blast radius. Before this commit, fixation also exfiltrated the victim's existing PII into the attacker's row. Now the switch disarms sync and the owner mismatch wipes and reloads, so I measured zero PUTs. The classic login-CSRF remains: whatever the victim types *after* being fixed lands in the attacker's account. No new P0, P1 or P2. There are three new P3s, listed below.

Scope: `git diff 4561ef0..3225d8d` (`alt-ego-app.html`, `server/routes/profile.js`), plus the seam (`:20384-20644`) and the `/api/auth/{session,refresh}` response shapes (`server/routes/auth.js:92-97,401-438`). The worktree was clean at 3225d8d, which equals `origin/integ/gtm-2026-10-08` after a fetch. No prod, no Neon. I didn't need the smoke branch, because the server check ran in local file-store dev mode with `server/data/profiles.json` backed up and restored. `git status` is empty after the runs.

### Runs
- **PRISM's `shared-device.mjs`** against 3225d8d (static 127.0.0.1:3093, `/api/**` aborted): **12/12 PASS**, no page errors. The R2 control (`putsTotal: 1`) shows the push path is live, so the R4 zeros are not vacuous.
- **My probe** `race-probe-3225.mjs` (Ultron scratchpad, not committed). The old `race-probe-4561.mjs` dies on 3225d8d with a goto interrupted by the previous case's handoff reload, which is a harness artifact, so I rewrote it with a fresh context per case. The mock enforces the server's 409 rule and maps bearer to user. Sessions are modelled in the seam's two real shapes: `user:null` for the hash or deep link, and `user:{id}` for a magic exchange, refresh, or `/session`.

| Case | Result |
|---|---|
| R4 (hash, `user:null`): A armed, flip to B, B's GET 4 s, B saves | `ready:false, dirty:true` right after the flip; **0 PUTs**; handoff reload. **Closed** |
| R4 (magic, `user:{id:B}`) | same, **0 PUTs**. **Closed** |
| R4b: A's debounce pending at the flip | **0 PUTs** (timer cleared by `_disarmProfileSync`). **Closed** |
| R5: A's GET in flight 3 s, flip to B | A's response is discarded as stale, B's pull mismatches and reloads, **0 PUTs**. **Closed** |
| RF1: refresh for the same user (`user:{id:A}`), save pending | stays armed, **0 GETs** (the refresh clobber from 4561ef0 is gone), 1 PUT `tokA2 ownerId=user-A` 200 |
| RF2: refresh with `user:null` | full reset (timer dropped, `ready:false`), re-pull, back to `ready:true owner:user-A`, 0 PUTs. **Safe** |
| X1: forged pairing, bearer B with `user.id:A` (the seam can't produce it) | refresh exception taken, pending PUT `tokB ownerId=user-A` → **409**, disarmed, no write |
| **L1**: A's PUT in flight, deep-link to B, A's PUT 401s, `refresh()` exchanges the *current* (B) session and retries | PUT `tokB2 ownerId=user-A` → 409 → `_disarmProfileSync()` **kills B's own pull**: `ready:false, pullInFlight:false`, B never loads (P3-L1) |
| Q2/P3-R5: session nulled mid-backoff | **0 GETs** after the null, 0 unauthenticated, loop gone. **Closed** |
| S1: sign-out with a failing PUT | `confirm()` fires once. Dismiss leaves the session and chart intact; accept wipes |
| Q4: fresh boot | keys `anonId`, `higher.trainingBlock`; `_hasUserLocalState()` = **false**. **P3-R6 closed** |

- **Server matrix** (`srv409.mjs`, the real `profile.js` router plus the real `_async-errors` handler, bearer `dev-B`): absent 200, `null` 200, `"dev-B"` 200, `"dev-A"` 409, `["dev-B"]` 200, `["dev-A"]` 409, `0`/`""`/`false`/`" dev-B"`/`"DEV-B"` 409, **`{"toString":"dev-B"}` 500** (no write, see P3-S1). `ownerId` is never persisted (`bodyToRowPatch` is a whitelist). Only the matching-owner bodies wrote.

### The five questions
1. **Refresh exception.** `/api/auth/refresh` and `/api/auth/session` both return `user:{id,email}` from the same DB row whose `sub` the token carries (`sessionResponse`, `auth.js:92`), so a refresh-sourced `session.user.id` is server-bound to its bearer. The only `user:null` producers are the web fragment (`:20447`) and the native hash (`:20621`). A missing or null user **falls into the full reset** (RF2), which is safe; the cost is one re-pull. **A different user's session cannot match `_profileOwner`** through the seam, because every `store()` pairs the token with the user from the same response, or with null. The boot path's offline keep (`:20469`) restores a pair `store()` wrote together. Only a forged pairing (XSS, or local tampering on an attacker-owned device, which is out of model) gets past, and the server 409 catches it (X1). Ids compare as strings on both sides (`String(p.userId)` from `row.user_id`, and the uuid string from `users.id`).
2. **Server 409. Correct.** The check comes before `bodyToRowPatch` and the upsert. The comparison is `String() !== String()`. `["dev-B"]` passing is not a bypass, because `ownerId` is a client-honesty assertion and the bearer is the authorization: no `ownerId` value lets a caller write a row other than `req.auth.sub`. The one defect is that an object with an own `toString` key throws inside `String()` and returns a 500. No write happens and `_async-errors` stops the crash, but it's sloppy (P3-S1). **Should absent `ownerId` be required?** The only client PUT call site is `pushProfile` (`:15819`), and since 3225d8d it refuses to send without `_profileOwner`. So the clients that send none are exactly the builds from before 3225d8d: (a) **web tabs opened before the deploy.** They are not exposed to R4, because every web sign-in is a navigation, so accepting them costs nothing. (b) **Native builds already installed.** These are the vulnerable population, and a static bundle on a device never updates itself. **Recommendation:** keep compat for the web rollout, then make `ownerId` required (428 `owner_required`; not 409, so new clients don't confuse it with a session switch) behind an env flag such as `PROFILE_REQUIRE_OWNER=1`. **Flip it before the first native build reaches any tester.** Flip it **now** if any build from before 3225d8d was ever installed through TestFlight, Play internal, or a sideload. I could not verify that, because I have no Codemagic or App Store Connect access. Effort XS. After the flip, it is also the backstop against a future second PUT call site that forgets the field.
3. **Probes.** R4, R4b and R5 are closed (table above), and PRISM's suite is 12/12. The fix is real: the gen check, the token check, and the 409 each stop the leak on their own path.
4. **`confirm()` in Capacitor 8.4.1** (versions pinned in `package.json`; source read from `node_modules/@capacitor`). **iOS:** `WebViewDelegationHandler.swift:247` implements `runJavaScriptConfirmPanelWithMessage` as a real `UIAlertController` with Cancel/Ok, so it is not auto-returned. **Android:** `BridgeWebChromeClient.onJsConfirm` shows an `AlertDialog`, and back or tap-outside counts as cancel. So on native it blocks for a genuine user answer. A falsy return only happens through an explicit Cancel, and it doesn't trap anyone: the gate's sign-out stays clickable, and the next attempt asks again, or skips the dialog if the PUT now succeeds. **The trap exists only where `confirm()` returns false without UI,** which is a web context, not native: an embedded WebView whose host doesn't implement the JS confirm panel (for example some in-app browsers, which matters because Instagram is the GTM channel), or a cross-origin frame. There, while PUTs keep failing, sign-out is impossible. That needs a shared device, an in-app browser without dialogs, and a failing backend at the same time, so it's P3-S2. Fix XS: time the call, and treat a false that returns in under ~50 ms as "no dialog UI" and proceed with sign-out, failing toward privacy. Or use the app's own modal.
5. **Web regressions vs 4561ef0: none found.** The SHIP web paths still hold: R1, R2 and R3 are in PRISM's 12, and R2's control push is live. Behavioral deltas on the web: (a) a same-user refresh no longer re-pulls, which removes the old clobber (RF1); (b) `_profileReady` now also requires `p.userId`, which the GET always returns (`row.user_id`); (c) sign-out now flushes when only `_profileDirty` is set; (d) the identity-key predicate no longer fires for new users. One narrowing to note, not a regression: the predicate is now an **allowlist** of six identity keys. Free-text PII in `altego.library.reflections.v1`, `altego.library.commonplace.v1`, `altego.modelRead`, `altego.shadowProfile` and `altego.higher.*` doesn't trigger the residual close on a device with no `altego.owner`. That population is devices last run before c3548f0 that still hold those keys but not `altego.session`. Onboarding writes `altego.session` first, so that set is around zero (P3-R7). An allowlist fails open when someone adds a new PII key, and a denylist of the known pre-sign-in caches would fail closed.

### Findings (new)

#### [P3-L1] A late 409 from the previous generation disarms the current one, so B's pull dies and B never loads
- **Where:** `alt-ego-app.html:15826`.
- **What:** `if (res.status === 409) _disarmProfileSync()` runs regardless of `myGen`. In L1, A's PUT is retried by `authFetch` after `refresh()` exchanged B's session. That retry gets a 409 after B's `onAltEgoSignedIn` has already started gen N+1, and the disarm bumps to N+2, which drops B's pull. Result: `ready:false`, no pull, B's later saves are only marked dirty, and the next relaunch's mismatch wipes them. **It fails closed (no leak). Liveness and integrity only, native only.**
- **Fix:** `if (res && res.status === 409 && myGen === _authGen) _disarmProfileSync();`. A stale generation's 409 is already handled by the newer generation's own disarm.
- **Effort:** XS. Regression: L1 from `race-probe-3225.mjs`.

#### [P3-S1] An object `ownerId` throws inside `String()` and returns a 500, not a 4xx
- **Where:** `server/routes/profile.js:253`.
- **What:** `{"ownerId":{"toString":"x"}}` gives `TypeError: Cannot convert object to primitive value`. `_async-errors` turns it into a 500 and nothing is written. Without that patch, it would be the 2026-10-03 P1-A process crash again.
- **Fix:** `if (ownerId != null && (typeof ownerId !== 'string' || ownerId !== userId)) return res.status(409)...`. Strings only, with no coercion of arrays, numbers or objects.
- **Effort:** XS

#### [P3-S2] A `confirm()` that returns false without UI makes sign-out impossible while PUTs fail
- **Where:** `alt-ego-app.html:15723-15724`.
- **What:** see question 4. Not reachable in the Capacitor shells. It can be reached in a dialog-less embedded WebView on the web.
- **Fix:** `const t = Date.now(); const yes = window.confirm(...); if (!yes && Date.now() - t > 50) return;`. Alternatively, use the app's own modal.
- **Effort:** XS

#### [P3-R7] Residual-close predicate is an allowlist (`_IDENTITY_KEYS`)
- **Where:** `alt-ego-app.html:15857`.
- **What / Fix:** see question 5. Invert it: any non-skip `altego.*` key except known pre-sign-in caches (`altego.higher.trainingBlock`, `altego.courses.cache.v1`, `altego.nativeCourses.cache.v1`, `altego.nativeCourse.detail.*`, `altego.eventLog`, `altego.eventDLQ`).
- **Effort:** XS

### Closed by 3225d8d
- **P2-R4** (R4, R4b, R5, plus PRISM's R4a-d), **P3-R5** (the retry stops without a token), **P3-Q1** (the mismatch clears dirty), **P3-R6** (new users take no wipe or reload), **P3-R2 residual** (a failed push re-marks dirty; sign-out asks). The refresh-pull clobber noted as a trade-off at 4561ef0 is also gone.

### Not checked
- On a device: real `appUrlOpen` delivery, `location.reload()` inside WKWebView, and the confirm sheet rendering. All four were read in source or stubbed.
- Whether any native build from before 3225d8d was ever installed by a tester (this decides when the required-`ownerId` flip happens).
- PRISM's `profile-409.mjs` and the signed-in e2e on the smoke branch were not re-run. The same logic was exercised locally (server matrix above).
- Instagram's in-app browser behavior for `confirm()`.
- Process note: during cleanup I ran a broad `taskkill` on `python.exe` filtered by window title. It matched nothing: my own server, PID 34928, was still alive afterwards, and four other python processes were intact. I then killed only PID 34928.

### Ledger lines (parent to append)
- 2026-10-08 | alt-ego (integ/gtm @3225d8d) | sync-arm flag scoped to page not session: in-page A->B switch inherits A's armed sync (P2-R4) | fixed | _authGen per sign-in + seam signed-out disarm + gen/token-checked pulls + server PUT 409 on ownerId != sub. R4/R4b/R5 0 PUTs (ultron race-probe-3225), shared-device.mjs 12/12. Supersedes the @4561ef0 P2-R4 open line.
- 2026-10-08 | alt-ego (integ/gtm @3225d8d) | P3-R5 retry without session, P3-Q1 dirty survives handoff, P3-R6 new-user wipe+reload, P3-R2 residual silent unsynced loss | fixed | Q2 0 GETs after null; fresh boot _hasUserLocalState=false; failed push re-dirties + confirm on sign-out. Supersedes the @4561ef0 P3-R2/R6 open lines.
- 2026-10-08 | alt-ego (integ/gtm @3225d8d) | stale-generation 409 disarms the current generation: B's pull killed, B never loads (fail-closed liveness) | open | P3-L1; alt-ego-app.html:15826. Fix XS: gate the 409 disarm on myGen === _authGen.
- 2026-10-08 | alt-ego (integ/gtm @3225d8d) | PUT ownerId coerced with String(): object ownerId throws, 500 via _async-errors (no write, no crash) | open | P3-S1; server/routes/profile.js:253. Fix: typeof string, strict compare.
- 2026-10-08 | alt-ego (integ/gtm @3225d8d) | sign-out confirm() auto-false in a dialog-less embedded WebView makes sign-out impossible while PUTs fail (Capacitor 8.4.1 iOS/Android both implement real confirm dialogs) | open | P3-S2; alt-ego-app.html:15724. Fix: treat a sub-50ms false as no-UI and proceed.
- 2026-10-08 | alt-ego (integ/gtm @3225d8d) | absent ownerId accepted for compat: pre-3225d8d native builds (the R4-vulnerable population) can still PUT without the backstop | open | P3; make required (428) behind PROFILE_REQUIRE_OWNER before the first native build ships to testers, immediately if any pre-3225d8d build is installed.
- 2026-10-08 | alt-ego (integ/gtm @3225d8d) | residual-close predicate is an allowlist of 6 identity keys; free-text PII keys (library reflections/commonplace, modelRead, shadowProfile) don't trigger it on owner-less legacy devices | open | P3-R7; alt-ego-app.html:15857. Fix: denylist known pre-sign-in caches instead.
- 2026-10-08 | alt-ego (integ/gtm @3225d8d) | native appUrlOpen still stores raw #access_token unchecked (:20621) | open | P1 (pre-existing 2026-10-02/10-03 line, re-confirmed present at 3225d8d). P2-R4 closed removes the PII-exfil amplifier; login-CSRF on new input remains. Native builds stay BLOCKED on it.
