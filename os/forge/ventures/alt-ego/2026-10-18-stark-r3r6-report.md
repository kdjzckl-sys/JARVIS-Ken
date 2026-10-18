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
Fresh runs this session, same instrument both sides: `node scripts/static-count.mjs` on HEAD (2275af4), and `--app` on `git show ef44b13:alt-ego-app.html` (serves the same assets, so the instrument doesn't change). Both EXIT 0, page errors none. No temp worktree needed, so none was left behind. Raw output: `C:\Users\lionelke\AppData\Local\Temp\claude\C--Users-lionelke-Downloads-JARVIS\90a06701-4ddf-4908-a8fe-28b839f3ec16\scratchpad\altego-count\{before,after}.{txt,json}`.

Cells are before → after, per screen: Origin Card / Entry / Intake question / Reveal.

| metric | Origin Card | Entry | Intake | Reveal | target | met |
|---|---|---|---|---|---|---|
| distinct border-radius (rendered) | 3 → 2 | 1 → 1 | 3 → 2 | 5 → 2 | ≤ 3 | yes |
| distinct font-size, max per viewport | 3 → 2 | 4 → 3 | 7 → 4 | 10 → 5 | ≤ 7 | yes |
| distinct font-size, union 390+1440 | 3 → 2 | 4 → 3 | 9 → 5 | 12 → 6 | n/a | n/a |
| hex outside token block (source) | 11 → 0 | 1 → 0 | 3 → 0 | 1 → 0 | 0 | yes |
| distinct backdrop-filter (rendered) | 1 → 0 | 1 → 0 | 1 → 0 | 2 → 1 | ≤ 1 | yes |
| glows `0 0 Npx` (rendered + forced hover/focus + canvas) | 2 → 0 | 2 → 0 | 4 → 0 | 6 → 0 | 0 | yes |
| gradients painted | 2 → 0 | 1 → 0 | 0 → 0 | 3 → 1 | n/a | n/a |
| inline `style=` elements | 4 → 0 | 0 → 0 | 0 → 0 | 2 → 1 | n/a | n/a |
| ✦ | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 | 0 | yes |

- The Reveal's one blur is `blur(16px) saturate(1.1)` (`--mat-blur`), the one material, used on the plate and the meta grid over the portrait. Its one gradient is the `#reveal-portrait::after` legibility scrim, kept on purpose. Its one inline style is `#reveal-portrait`'s `background-image`, set by JS from the archetype (data, not styling).
- Origin Card canvas: gradients 1 → 0, shadowBlur 1 → 0, themes ink/paper/glow → ink/paper.
- **Whole-file text count (reference only, not the acceptance number) went UP:** radius 20 → 23, font-size 42 → 48, backdrop 27 → 37, glow 55 → 57; hex 40 → 39, inline 264 → 245, ✦ 10 → 10. Cause: the pass is an override layer (`#ae-screens`, scoped by screen id, last in the document). The older rules for these screens are still in the file, and the override adds declarations like `backdrop-filter: none`, which a text grep counts. Nothing the four screens render is affected (the rendered counts above). The full pass should delete the overridden rules instead of layering on them, or the file keeps two sources of truth.
- PRISM's 2026-10-17 baseline (20 / 28 / 37 / 27 / 21 / 39 / 264 / ✦10) was a whole-file count in a different shape, so it isn't comparable to the per-screen columns.

## Test lines
_pending_

## Screenshot paths
All under `C:\Users\lionelke\Downloads\altego-wt\appstore\.shots\` (gitignored). Complete set, so no gaps to fill this run:

| screen | before 390x844 | before 1440x900 | after 390x844 | after 1440x900 |
|---|---|---|---|---|
| Origin Card | before-origin-card-390x844.png | before-origin-card-1440x900.png | after-origin-card-390x844.png | after-origin-card-1440x900.png |
| Entry | before-entry-390x844.png | before-entry-1440x900.png | after-entry-390x844.png | after-entry-1440x900.png |
| Intake (prompt) | before-intake-prompt-390x844.png | before-intake-prompt-1440x900.png | after-intake-prompt-390x844.png | after-intake-prompt-1440x900.png |
| Intake (choice) | before-intake-choice-390x844.png | before-intake-choice-1440x900.png | after-intake-choice-390x844.png | after-intake-choice-1440x900.png |
| Reveal | before-reveal-390x844.png | before-reveal-1440x900.png | after-reveal-390x844.png | after-reveal-1440x900.png |
| Card PNG export | before-card-{ink,paper,glow}.png | | after-card-{ink,paper}.png | |

- **Freshness:** the before shots (15:33 to 15:37) were taken after 5ad2b88, which touches only Brotherhood, Home and the `?demo=1` gate, none of the four screens, so for these screens they show ef44b13. The after shots (15:59) postdate the last screen commit (3dc7cb4 Reveal, 15:58). The two later commits don't change these screens: 1e31f52 is the counter script only, and 2275af4 is the Elders modal.
- **Desktop shots do not prove mobile.** 390x844 is a Chromium viewport, not a phone: no WebView, no real safe-area insets, no keyboard, no notch, no iOS WebKit. The real-phone look is Kenneth's call on a device.

## Fabricated-state hits
_pending_

## Not met
_pending_

## For ultron (auth, payments, secrets)
_pending_
