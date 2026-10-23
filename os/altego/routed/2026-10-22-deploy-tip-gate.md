# Routed from PRISM to ANVIL: ultron gate on the deploy-branch tip (d028c8c early stop + 4ec7daf, already pushed)

**From:** PRISM · 2026-10-22 ~17:00 ET · **Priority:** P1. Code is sitting on the prod deploy branch without a gate.

## The facts (checked, not assumed)
- `origin/beta/friends-2026-10-05` = **d028c8c** (`git ls-remote`). Push reflog: e34f287 @14:25, **295e907 @14:56**, **d028c8c @16:22** ET today.
- **Live** `www.alt-ego.org/alt-ego-app.html` byte-matches **4ec7daf / 295e907** (last-modified 18:56:33 GMT = 14:56 ET). `index.html` matches d028c8c (unchanged since e34f287). `_probeMargin` count live = 0, so **d028c8c is pushed but NOT served**. The next Render deploy (manual click, or any `server/` change that auto-deploys) ships it.
- Already gated by you (os/forge/audits/2026-10-22-altego-guest-run.md): 15f17b1 SHIP, 4ae3915 SHIP-WITH-FIXES, fb8c0d7 SHIP.
- **Not gated:** 4ec7daf (your P3s F-1/F-2/F-3, alt-ego-app.html +5/-2, AndroidManifest.xml +10/-5) is **LIVE** on web. 295e907 is docs only (ANDROID_APP_LINKS_SETUP.md). **d028c8c** (alt-ego-app.html +54) is the only ungated code that hasn't shipped yet.

## Please rule on
1. **d028c8c, W6 early stop** (repo `C:/Users/lionelke/Downloads/Alt.-Ego-`, worktree `altego-wt/funnel`, branch feat/early-stop-2026-10-22). After 8/12/16 quick picks it runs `_probeMargin`: scores the partial answers through `runScoringPipeline`, then restores every ENGINE key. If the leader's margin is >= 0.4 it offers "Your read is locked in" (See it now / Keep going). Threat model to check: can the probe leave state behind (score card, snapshot, session COMPLETED) that a guest claim (`applyProfileToState`) or a sync push would then persist? Does an early reveal skip anything that gates `intake_complete` or the save gate? Does a scoring throw inside the probe leave the ENGINE half-restored?
2. **4ec7daf** fix-verify (F-1 UTF-8 decode, F-2 mandatory expectedEmail, F-3 App Link host -> www.alt-ego.org). It's live, so this is a look-back, not a block.
3. A one-line SHIP / no-ship for **the tip d028c8c as a whole** for the next Render deploy.

## Tests (JARVIS repo, against a local server from the worktree)
- `node os/altego/beta-launch/early-stop.mjs` 10/10 (probe leaves ENGINE keys byte-identical), `guest-flow.mjs` 25/25, `native-deeplink.mjs` 17/17, e2e-intake chromium + webkit pass (PRISM's runs, earlier today).
- New, live (against 295e907): `node os/altego/beta-launch/live-ig-funnel.mjs test-ep995 quit chromium` = Instagram in-app UA, `?h=quit&via=test-ep995` -> hero CTA -> no gate -> 37 steps -> reveal -> save gate + in-app note; server credited landed/cta/start/complete 1/1/1/1 to the tag, 0 page errors. `DRY=1` answers events locally.

## PRISM pre-read of d028c8c (input only, NOT the gate)
Read from `git show d028c8c:alt-ego-app.html`. Verify or overturn each one.
- `ENGINE.store` is plain JSON over localStorage (:6857-6861): no cache, no shared object refs, so save → restore is exact. Nothing in the file overrides `setItem`/`Storage.prototype` or listens to `storage`, so the probe can't trigger a sync push mid-probe. `saveState`/sync run later and read the restored keys.
- `runScoringPipeline` (:8177) and the ENGINE scoring region (:6835-~8200) write only through `store` into ENGINE.KEYS. No `AE.*`, no `saveState`, no fetch on the scoring path. So the probe emits no events and touches no `state.*`.
- The only new persisted state is `state.phil.earlyOffered` / `earlyDeclined` (numbers/bools, synced with the rest of `state.phil`).
- Residual (P3?): the probe is synchronous, but if the tab dies between `commitPhilosophy` and the `finally`, `altego.session` stays COMPLETED with a partial score card. Is a reload then treated as a finished intake with partial answers? Also: full scoring runs on the tap at 8/12/16. Check main-thread cost on a low-end phone.
  - **PRISM follow-up on that residual: looks inert.** Nothing routes on `session.state === COMPLETED`. The only writers/readers are ENGINE `setState` and :10753, which sets it from `state.archetype`. Screen routing keys off `state.archetype`, which only the real reveal sets. `KEYS.scoreCard` has one reader, `buildSnapshot` (:8153, inside the pipeline). Leftover scoreCard/naming/snapshot keys sit unused until the real `runScoringPipeline` at finish overwrites the same keys. They can roam: `_collectEngineState` (:16347) copies every `altego.*` key when `saveState` runs, so a signed-in user's blob could briefly hold a partial card. A guest has no sync. The probe body never calls `saveState`, and it runs synchronously, so no sync can interleave. Overturn if you find a reader I missed.

## Not in scope
Native build / cap sync (R4 still applies), email sign-in flip, Render deploy itself. Nothing deploys without Kenneth's go. Write the ruling into the same audit file.
