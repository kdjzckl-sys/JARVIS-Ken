# Report: Alt. Ego R3/R6 + four-screen pass (stark, finish run)

- **Brief:** `os/forge/ventures/alt-ego/2026-10-18-stark-r3r6-finish.md`
- **Parent order:** `os/forge/ventures/alt-ego/2026-10-18-stark-r3r6-four-screen-pass.md`
- **Status:** IN PROGRESS

## Worktree and branch
- `C:\Users\lionelke\Downloads\altego-wt\appstore`, branch `feat/app-store-pass`, base `ef44b13`. Not pushed, not merged.

## Commits
On `ef44b13` (feedback: email every note to the team inbox):
- 5ad2b88 R3/R6: remove fabricated House state, mark demo mode
- 2e3856a tokens: one design-token block + the four-screen static counter
- 9908154 Origin Card
- 9743917 Entry
- a3a544c Intake question
- 3dc7cb4 Reveal
- 1e31f52 static-count: deterministic glow key, --app for before/after, robust load
- **2275af4 R3/R6: remove the hard-coded Elders standing line** (this run, the one fix commit)

## Diff review (`git diff ef44b13..HEAD`, 4 files, +964 / -94 before the fix)
- **Fabricated number swapped for another invented one?** No. Every replacement derives from data the app holds: `bhHouseCountLine()` counts `HOUSE_MEMBERS` (the real roster is `[You]`, so it reads "You're its first member."); the mission cards read `bhWeekMissionState()` (the deterministic weekly theme plus your own accepted challenges); the House tab feed preview reads `_houseFeedItems()`, which returns only `state.brotherhood.feed` events. The empty-roll invite shares `https://alt-ego.org/`, a real link, not the Circle box that stores a handle locally and sends nothing.
- **Demo mode visibly marked?** Yes. `markDemoMode()` adds a fixed gold badge, "Demo: sample answers, not a real person", on exactly the `?demo=1` gate that runs `seedDemoAndEnter()`. `pointer-events: none`, so it never covers a control. Top inset falls back to 8px when `env()` reports 0 (Chromium WebView < 140): cosmetic, not blocking.
- **Hex outside the token block, ✦, `0 0 Npx` glow on the four screens:** see the static count below. Source review: the leftover `drop-shadow(0 0 40px)` on `.entry-logo` (line ~4020) is overridden by `#entry .entry-logo { filter: none }`, so it never renders; the counter's rendered pass confirms it. The `0 0 0 1px` ring on `.origin-preview` has zero blur, so it is a hairline, not a glow. The Origin Card's `shadowBlur` halo is replaced by a hard knockout stroke. All remaining ✦ hits (lines 14249 to 14947) are in the Astra library, outside the four screens.
- **Real miss found and fixed (2275af4):** `alt-ego-app.html:6459`, the House Elders modal, still said "Your standing: Sovereign track · rising. Office hours and requests are open to you." The standing was hard-coded for every user (Sovereign whatever the archetype, computed by nothing), and "office hours are open" contradicted "No Elders yet", which `renderHouseElders()` renders right under it. Same class as the "House standing: rising" that 5ad2b88 removed. Removed the line, added no new copy, so the `/slop` score cannot rise. `server/check-html-js.mjs`: all inline scripts OK after the edit.

## Before/after static count
_pending_

## Test lines
_pending_

## Screenshot paths
_pending_

## Fabricated-state hits
_pending_

## Not met
_pending_

## For ultron (auth, payments, secrets)
_pending_
