# Build order: Alt. Ego R3/R6 fabricated state + four-screen token pass (stark)

- **Routed by:** PRISM on Kenneth's instruction. Source: `os/altego/routed/2026-10-17-app-store-taste-pass.md`, especially "Kenneth's decisions, 2026-10-18" at the bottom. That section sets the order and wins over anything earlier in the file.
- **Taste spec:** `os/altego/csuite/advisory/2026-10-17-memo.md` (Taste Director)
- **Store checklist:** `os/forge/audits/2026-10-17-altego-app-store-checklist.md` (vision, live 10-17). Read sections A (4.2) and C (HIG) for the four screens.
- **Repo:** `C:\Users\lionelke\Downloads\Alt.-Ego-` (PRISM's working checkout is on `feat/feedback-email`; never touch it)
- **Worktree:** create `C:\Users\lionelke\Downloads\altego-wt\appstore` on a new branch `feat/app-store-pass` from `origin/beta/friends-2026-10-05` @ `ef44b13` (`git -C <repo> worktree add -b feat/app-store-pass C:/Users/lionelke/Downloads/altego-wt/appstore ef44b13`). All work happens there.

## Scope for THIS run (two items, in order). Deletion and PKCE are later runs.

### 1. R3/R6: remove fabricated UI state (due Tue 2026-10-20; blocks the YC and speedrun demo capture)
- Strip "47 active members" (2 hits in live `/app`), "House standing: 3rd of 12", and `HOUSE_MEMBERS = [You]` outside demo mode (it leaves carry attestation with nobody to select).
- Replace each with the honest state: a real count from data the app actually has, or a truthful empty state ("You're the first in your House", invite path), or hide the element. Never a different invented number.
- Demo mode (if a demo flag exists) may keep sample data, but it must be visibly marked as a demo. Find how demo mode is gated before changing anything.
- grep the whole app for other hard-coded social-proof numbers (member counts, rankings, "N people", streak or leaderboard stubs) and list each one with file:line. Fix the ones in the same class and list the rest.

### 2. Four-screen token pass: Origin Card, then entry, then intake question, then reveal (this order)
- Define tokens ONCE (CSS custom properties in one block): a radius scale of 3 values, a type scale of 6-7 sizes, color roles (accents stay violet / cyan / gold, ratified), one shadow/elevation scale, one blur material.
- Apply them to these four screens only. Worlds and settings wait for the full pass. Zero glows (`0 0 Npx`), no ✦ glyph, at most one blur material on these screens.
- Don't add Motion or Zag. Add no new dependencies. CSP is `script-src 'self'`.
- Copy you touch on these screens: run `/slop` (bin/slop) and don't raise the score. Don't rewrite copy you don't need to touch.
- Mobile rules from the `webview-ui` skill (safe areas, 44pt targets, keyboard inset). Read that skill and the `apple-design-foundations` / `apple-design-materials` skills before restyling.

## Acceptance
- **Static count, scoped to the four screens, before and after:** distinct border-radius, font-size, hex colors outside the token block, backdrop-filter, `0 0 Npx` glows, gradients, inline `style=`, and ✦. Write the counter as a deterministic script (no model) in the worktree, e.g. `scripts/static-count.mjs`, and commit it. PRISM's whole-file baseline was 20 / 28 / 37 / 27 / 21 / 39 / 264 / ✦10. Targets on the four screens: radius ≤ 3, font sizes ≤ 7, hex only in the token block, blur ≤ 1, glows 0, ✦ 0.
- Re-run the existing suites that run locally without external services: `e2e-intake.mjs` (Chromium; WebKit too if installed), `server/scripts/test-origin-card.mjs`, plus anything else in package.json that needs no network or DB. List any that need Neon/network instead of running them against production. Never hit production data.
- Headless screenshots of the four screens at 390x844 and 1440x900, before and after, saved under the worktree's `.shots/` (gitignored) or the ANVIL scratchpad `C:\Users\lionelke\AppData\Local\Temp\claude\C--Users-lionelke-Downloads-JARVIS\90a06701-4ddf-4908-a8fe-28b839f3ec16\scratchpad\altego-shots\`. Desktop shots do NOT prove mobile; say so in the report. The real-phone look is Kenneth's.

## Rules
- Class A: Alt. Ego source never leaves Anthropic. No third-party model, code reader or generator. No `/revolver`.
- Branch only. Commit in logical commits (R3/R6 first, then tokens, then one commit per screen), each ending with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. **Don't push and don't merge.** Kenneth merges, pushes and deploys.
- No device builds, no Gradle, no Capacitor sync. Web only.
- Check free RAM before any browser or test run ((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024 > 700) and run heavy steps one at a time.
- Never `cd` persistently inside `C:\Users\lionelke\Downloads\JARVIS`. Use absolute paths and `git -C`.
- Nothing here touches auth, payments or secrets. If a change would, stop and list it for ultron instead of building it.

## Report
Worktree + branch, the commit list, the before/after static count table, test lines, screenshot paths, the full list of fabricated-state hits (fixed vs listed), and anything not met.
