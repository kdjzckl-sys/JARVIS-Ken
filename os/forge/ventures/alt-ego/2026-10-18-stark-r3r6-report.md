# Report: Alt. Ego R3/R6 + four-screen pass (stark, finish run)

- **Brief:** `os/forge/ventures/alt-ego/2026-10-18-stark-r3r6-finish.md`
- **Parent order:** `os/forge/ventures/alt-ego/2026-10-18-stark-r3r6-four-screen-pass.md`
- **Status:** DONE (see end)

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
Each run once, one at a time, `timeout 240`, with free RAM checked over 700 MB immediately before launch. RAM swung between 300 and 1,500 MB during the run from other seats' work (a Python Playwright session, a `wall-street-os` tsc). Two validators were skipped at the gate the first time and run once the gate cleared. No test was retried.

| suite | result |
|---|---|
| `server/scripts/test-origin-card.mjs --out .shots/origin-test` (Chromium) | **PASS, 13/13 ok, "all passed"**, EXIT 0. Includes: themes exactly ink + paper; every palette colour resolves from the tokens; byte-identical PNG across two real charts and no chart, per theme (the birth-chart leak guard); stored "glow" loads as ink; no Glow button; no page errors. |
| `e2e-intake.mjs http://127.0.0.1:3077 chromium` (390x844) | **PASS**, EXIT 0. Birth-optional flow, `REACHED reveal after 49 steps`, archetype The Creator, unlock keeps the archetype (`unchanged: true`), fit-check sent, all four worlds rendered via the tab bar, `ERRORS console [] page []`, `fakeNames: []`. |
| `e2e-intake.mjs http://127.0.0.1:3077 webkit` (Playwright WebKit, iPhone 13 profile) | **PASS**, EXIT 0. `REACHED reveal after 50 steps`, same archetype, unlock unchanged, `ERRORS console [] page []`, `fakeNames: []`. |
| `server/scripts/test-archetype-read.mjs` | **PASS, 6/6**, 4 stubbed model calls, 0 real, EXIT 0. |
| `scripts/validate-philosophy.mjs` (offline) | **PASS**: frameworks=12 quotes=29 secondary=20 items=20, failures=0 warnings=0. |
| `scripts/validate-higher-self.mjs` | **FAIL, 4 problems, PRE-EXISTING.** Course-seed hours vs catalog: `gwb_m5` 5≠24, `pop_m2` 6≠52, `onu_m2` 6≠13, `sap_m5` 25≠23. Run on a `git archive ef44b13` export of the same paths, it gives the identical 4 failures. This branch touches no data file. Not fixed here (out of scope). |
| `server/check-html-js.mjs <worktree>/alt-ego-app.html` | **PASS**: 7 inline scripts parse. Note: with no argument this script checks the MAIN checkout (`Alt.-Ego-`), not the worktree, so pass the path. |
| `smoke:browser` | **NOT RUN.** Needs a running server (`SERVE_STATIC=1`); the brief says don't run it in that case. |
| `smoke:auth` | **NOT RUN.** Needs Neon `DATABASE_URL` + `AUTH_SESSION_SECRET`. |
| `validate-philosophy --online`, e2e `E2E_PROD=1` | **NOT RUN.** Network, or production Neon. |
| `db:push`, `seed:*`, `import:*`, `generate:course`, `metrics:beta`, `gen:archetype-defs` | **NOT RUN.** Write paths, DB or model calls, not tests. |

How e2e was run: a scratchpad copy of `os/altego/beta-launch/e2e-intake.mjs`, with ONE line changed (`OUT` → `appstore/.shots/e2e/`; diffed, nothing else differs), so it did not overwrite PRISM's `e2e-chromium-*.png` in the JARVIS repo. The base was the real `server.js` from the worktree on :3077: `SERVE_STATIC=1`, no `.env`, `NODE_ENV` unset (flat-file, no DB, no API keys), serving the prod CSP `script-src 'self' 'unsafe-inline'`. It binds all interfaces (LAN + Tailscale) for the ~5 minutes it was up; it's now killed and the port is confirmed free. The worktree is clean after the run (`git status` empty). Outputs: `C:\Users\lionelke\Downloads\altego-wt\appstore\.shots\e2e\e2e-{chromium,webkit}-*.png` (13 each); logs in `...\scratchpad\e2e-run\{chromium,webkit,server}.log`.

e2e diagnostics, not assertions: `settingsTabVisible: false` on both engines (the Astra mentor subnav tab; this branch doesn't touch the Astra subnav). The file named `e2e-*-brotherhood-after.png` actually shows Higher-Self → Hexagon, because of the script's shot ordering; the Brotherhood evidence is the DOM check (`bh.roll "01 You 0"`, `feed "Nothing here yet..."`, `fakeNames []`).

Copy (`/slop`, `bin/slop/score.py`, deterministic): the fabricated copy removed scores 84.8, the replacement copy scores 0.0. Both samples are short, and the 84.8 comes entirely from paragraph-length CV, so read this as "did not rise", not as an improvement claim.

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
Line numbers are `ef44b13` for the fixed hits and HEAD for the listed ones.

**Fixed (5ad2b88):**
- `alt-ego-app.html:5324`, Home "Active mission" card: "House of Iron · 14-day Discipline Forge. Day 6 of 14. Your contribution: 5/5. House standing: 3rd of 12." Now the real weekly theme plus your own accepted count (`renderBrotherhoodMissionCards`).
- `:6207` static markup, and `:12129` the `enterApp` template: "47 active members. House standing: rising." Now `bhHouseCountLine()`, a count of `HOUSE_MEMBERS` ("You're its first member.").
- `:6252-6265`, House tab mission card: "Day 6 of 14", "Your contribution 5 / 5", "House total 211 / 235", "House rank 3rd of 12". Now the theme, the vow and standard, and "Your challenges this week: N" (yours only).
- `:6273-6285`, House tab "Recent signal": three hard-coded posts (Marcus, House of Iron vs Spear, an elder's office hours). Now `_houseFeedItems()` (real events only), with an honest empty state.
- `:19255`, `renderHouseMissions`: `170 + week*37` proofs and "rank 3 of 12" (generated flavour). Now "You accepted N this week." / "Nothing accepted yet this week."
- `HOUSE_MEMBERS = [You]` (`:19835` HEAD): the carry-attest picker opened with nobody to name. Now hidden for an empty-roll state ("You're the first in your House...") plus a real share-link invite path.
- Demo mode (`?demo=1`): now visibly badged.

**Fixed (2275af4, this run):**
- `:6459` (HEAD before fix), House Elders modal: "Your standing: Sovereign track · rising. Office hours and requests are open to you." Removed.

**Listed, not fixed (different class, or not rendered):**
- `:6442, 6456, 6470, 6519, 6570` (HEAD): five modal eyebrows hard-code "House of the Iron Throne" (the Sovereign's House) for every user. This is a wrong label, not an invented number. Fix with the House name `enterApp` already sets on `#brotherhood-house`.
- Dead reference data that still ships in the bundle: `HOUSE_FEED_SEED_DEMO_UNUSED` (`:19073`, includes "211/235 proofs logged, rank 3 of 12"), `BH_CARRY_SEED_DEMO_UNUSED` (`:19482`), `HOUSE_MEMBERS_DEMO_UNUSED` (`:19836`, 46 invented names), `HOUSE_ELDERS` (`:19215`, 5 invented elders with bios). None is rendered: `renderHouseElders` shows "No Elders yet", and `requestElder(i)` reads `HOUSE_ELDERS` but has no live caller in the rendered UI. They're still readable in a shipped static bundle, so delete them in the full pass.
- `:13533-13565` "14-day streak", "60-day streak" etc. are tier *criteria*, not claims. Fine as is.
- ✦ ×10 remains in the Astra library (`:14249-14947`). Out of this pass (worlds wait).

## Not met / caveats
- `validate-higher-self` fails with 4 course-hours mismatches. Pre-existing at ef44b13, not this branch, but it's red and somebody owns it.
- `smoke:browser` and `smoke:auth` were not run (server, or Neon). The CSP/luxon class of failure that `smoke:browser` guards is partly covered here, since e2e ran under the real server's prod CSP with zero console errors, but it is not the same gate.
- The whole-file count went up (override layer, see the static count). Not an acceptance miss, but the full pass must delete the overridden rules rather than add a third layer.
- The touch-target audit (`areas/learning/app-ui/touch-target-audit.js`) was not run this pass. The tokens set `--hit: 48px` and the new rules use it, but the boxes were not measured screen by screen.
- Mobile is unproven: no device, no WebView, no `env()` < 140 behaviour, no iOS. Desktop and Playwright-WebKit shots are evidence about the engine, not the phone.
- `.he-note` CSS (`:6615`) is now unused. Harmless; remove it in the full pass.

## For ultron (auth, payments, secrets)
- Nothing in this branch touches auth, payments or secrets; nothing was built there. The new `bhShareInvite()` shares a constant public URL (`https://alt-ego.org/`) through `navigator.share`/clipboard, with no user data.
- Worth knowing for the gate: `server.js` with `SERVE_STATIC=1` listens on all interfaces and prints LAN + Tailscale URLs. That's fine for its stated local-testing purpose, but anyone running it on an untrusted network exposes a dev-auth server.

**Status: DONE.** Branch `feat/app-store-pass` @ 2275af4, not pushed, not merged. No device builds, no Capacitor sync.

## Addendum: ANVIL, 2026-10-18 (Kenneth: "remove the fake data and start test touch targets")
- **eccb85f.** Deleted the invented House data that still shipped in the bundle:
  - HOUSE_MEMBERS_DEMO_UNUSED (46 names).
  - HOUSE_ELDERS (5), plus requestElder(), which had 0 callers.
  - HOUSE_FEED_SEED_DEMO_UNUSED and BH_CARRY_SEED_DEMO_UNUSED.
  - "House of the Iron Throne" was hard-coded in 5 modal eyebrows and the House card's default text. These now read "Your House" and are filled from `u.house` on hydrate.
  - 82 lines out, 14 in. check-html-js shows all inline scripts parse, and test-origin-card passes.
- **a15267b.** Added `scripts/touch-targets.mjs`, which measures against Apple 44pt and WCAG 2.5.8 24px in Playwright WebKit at iPhone 13 size. Result: 19 targets across entry, intake (prompt, choice, shadow) and reveal/Origin Card. 0 are under 44pt, 0 are under 24px, and there were 0 page errors. JSON is in `.shots/touch-webkit.json`. The smallest targets are Ink/Paper at 96x48 and Back at 72.6x48.
- **a15267b.** Added `scripts/iphone-preview.mjs`, a headed WebKit window at iPhone 13 size bound to 127.0.0.1 with /api aborted. It is not iOS Safari: there is no notch, no real safe-area insets and no keyboard.
- **Left in place:** `_combined.js` at the repo root, a 495 KB tracked file from commit b2d8e3f. Nothing references it, but it still holds the old fake data. Delete it or keep it; PRISM or Kenneth decides.
