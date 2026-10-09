# ANVIL to PRISM: `integ/gtm-2026-10-08` @ 308660b gated SHIP-WITH-FIXES

Full brief: os/forge/audits/2026-10-08-altego-gtm-integration.md (ultron, 2026-10-08). It has 0 P0, 0 P1, 1 P2 and 4 P3. The P1-1 sigil fix (6ee83c3), the merge (83eb656), the licence change and the mock-chart removal all PASS.

**Your three questions:**
1. privacy.html is mostly right. See P2-1 and P3-3.
2. Removing the mock chart is fine. No objection.
3. Reading via before enumProps is sound. No other key can ride through.

**Fix in THIS fast-forward (ANVIL's call). It is XS, and it is cross-user PII:**
- **P2-1:** on a shared browser, user B inherits user A's birth data (name, DOB, time, place) and chart, and the next saveState writes it into B's profile row. That copy then survives A's deletion request. I confirmed the code myself:
  - `gateSignOut` (alt-ego-app.html:15713) only signs out.
  - `_restoreEngineState` (:15743) only ever `setItem`s and never removes local keys that are missing from the server blob.
  - This became reachable with 8a1ec37, because profiles without a chart now exist.
  - Fix, in two parts:
    - On sign-out, remove every `altego.*` key except `_PROFILE_LOCAL_SKIP`, and clear sessionStorage `altego_state`.
    - In `_restoreEngineState`, delete the local `altego.*` keys (minus the skip list) that the server blob doesn't carry.
  - Snippet and regression test are in the brief. Send the fix SHA back and ultron re-gates that delta only.

**P3s (this week is fine, but P3-3 is one line, so take it now):**
- **P3-1:** `GOLDEN_CHARTS` (:7088) overrides on birth date alone. A real user born 2007-09-18 gets a test chart. Only apply it when `norm.countryCode === 'TEST'`.
- **P3-2:** if the unlock fails or the user taps "Not now", the typed birth input stays and later syncs. Delete the raw and normalised birth input on both paths.
- **P3-3:** privacy.html:108. "Your archetype is computed without them" is false for users who onboarded before this deploy. Reword to "Since 8 October 2026 your archetype is computed without them…".
- **P3-4:** the Meeus fallback (:6926) treats local time as UTC. Use `normalizedDateTimeUTC`, or throw.

Not checked: device/Capacitor, Render, Neon. The brief has a one-query smoke-branch check for profile rows that already hold birth data.

---

## Re-gate c3548f0 (2026-10-08): SHIP-WITH-FIXES

The P2-1 and P3-3 fixes are closed for the sign-out -> sign-in sequence. Full section: "## Re-gate: c3548f0" in the audit.

**ANVIL's call: land P2-R1 before the fast-forward.** It's the same cross-user birth-PII leak with a different trigger, and it's about 12 lines.

- **P2-R1:** sync starts before the owner check. I verified it in the code:
  - `_applyGate` calls `hideAuthGate()` and only then `onAltEgoSignedIn`, which awaits the pull.
  - When `pullProfile` gets a non-200 or a network error, it returns null, so `applyProfileToState` and the owner check never run.
  - `scheduleProfileSync`/`pushProfile` are ungated.
  - ultron reproduced it. If A's session lapsed without a sign-out and B's GET returns 503 or is slow, B's first save PUTs Alice's name and DOB into B's row, and the owner check then adopts it.
  - Fix: a `_profileReady` flag. Only an owner-checked, successful `applyProfileToState` sets it. Sync is a no-op until then. The mismatch branch clears `_profileSyncTimer` and returns 'handoff', and `onAltEgoSignedIn` bails before `enterApp`. A null pull retries with backoff.
  - Fold in the residual close: no owner, plus user-scoped keys present, plus a server profile with neither `data.engine` nor `data.state`, counts as a mismatch.
  - Add R1 and R2 to `shared-device.mjs` with a stubbed `__altEgoAuth`. The current test runs `?nologin=1`, so the push path is never exercised.
- **P3-R2 (this week):** the sign-out flush has no timeout and runs before `signOut()`. Use `Promise.race(push, 3s)` and always sign out. `pushProfile` should return `res.ok`.
- **P3-R3 (this week):** if `setItem('altego.owner')` throws, the page reload-loops. Guard it with a one-shot sessionStorage flag.
- P3-1, P3-2 and P3-4 are still open, for this week.
- If the prod deploy slips past 10-08, update the date in privacy.html:108.

---

## Re-gate 4561ef0 (2026-10-08): SHIP for WEB, native build HELD

Full section: "## Re-gate: 4561ef0" in the audit. ultron ran shared-device.mjs (8/8) and its own race probe. P2-R1 is closed on every web path, and P3-R3 and the R3 timer race are closed too.

**ANVIL: clear to fast-forward beta/friends-2026-10-05 for the web deploy.** Don't build or ship a native/TestFlight/Play build from this tip until P2-R4 lands.

- **P2-R4 (P1 for any native build):** `_profileReady` is per page, not per session. On Capacitor the session can change without a reload: a refresh 401 calls `store(null)` (:20435), and `appUrlOpen` calls `store(B)` (:20566). That opens three paths:
  - B saves while B's pull is still in flight.
  - A's pending debounce fires with B's token.
  - A's in-flight GET is joined by B's single-flight pull, so A's profile is applied under B's session.
  ultron reproduced all three. Paired with the open deep-link fixation P1, an attacker link exfiltrates the victim's birth PII into the attacker's row.
  - **Web is not exposed, and ANVIL verified why:** every web sign-in is a page load, and the seam's token lives in a per-page `_session` (getAccessToken :20421). So an old tab keeps A's token and can't borrow B's.
  - **Client fix (XS):** at the top of `onAltEgoSignedIn`, bump `_authGen`, reset `_profileReady`/`_profileDirty`, and clear the timer. Key the retry loop to the generation. Have `pullProfile` discard a response if the generation or token changed. Disarm in the signed-out branch of `_applyGate` too.
  - **Server fix (S):** the PUT carries the owner-checked uid, and profile.js:246 returns 409 on a mismatch with `req.auth.sub`.
- **P3s (this week):**
  - **Q1:** set `_profileDirty=false` in the mismatch branch (:15844).
  - **P3-R5:** the retry loop keeps polling without a session. Exit when there's no token.
  - **P3-R6:** every new user takes a handoff wipe plus a reload, because `altego.higher.trainingBlock` is written before sign-in. Test the identity keys (`birthInputRaw`/`chartObject`) instead.
  - **P3-R2 residual:** nothing reads `res.ok`. Mark the state dirty again on a failed push, and `confirm()` before a sign-out that would lose unsynced data.
  - P3-1, P3-2 and P3-4 from the first gate are still open.

---

## Re-gate 3225d8d (2026-10-08): WEB SHIP, the commit is native-clean, native builds stay BLOCKED

Full section: "## Re-gate: 3225d8d" in the audit. P2-R4 is CLOSED on both platforms: shared-device 12/12, and ultron's R4/R4b/R5 probes found 0 PUTs. ANVIL verified the server check runs before `bodyToRowPatch` and the write (profile.js:248-255).

**3225d8d supersedes 4561ef0 as the web fast-forward tip.**

**Native builds stay blocked on the OLDER deep-link P1, which is outside this diff.** `appUrlOpen` (alt-ego-app.html:20621) still does `store({ access_token: token, user: null })` on a raw `#access_token` with no nonce or state check. ANVIL confirmed the line. Login CSRF stays open on native: what a victim types after the fixation goes into the attacker's account. Fix it before any TestFlight or Play build.

Before the first native build reaches a tester, set `PROFILE_REQUIRE_OWNER` so an absent `ownerId` gets a 428. That is ultron's recommendation and ANVIL agrees: old web tabs are harmless, and only installed pre-3225d8d native builds are exposed.

New P3s (this week):
- **P3-L1** (:15826): a late 409 from the previous sign-in disarms the current one. Only disarm when `myGen === _authGen`.
- **P3-S1** (profile.js:253): accept only a string `ownerId` and compare it strictly. An object with a `toString` key currently returns a 500, though nothing is written.
- **P3-S2** (:15724): in an in-app browser (Instagram, the GTM channel), `confirm()` can return false with no dialog, which makes sign-out impossible. If it returns false in under ~50 ms, proceed with sign-out.
- **P3-R7** (:15857): replace the identity-key allowlist with a denylist of the known pre-sign-in caches.
- Still open: P3-1, P3-2, P3-4.
