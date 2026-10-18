# Finish order: Alt. Ego R3/R6 + four-screen pass (verification and report only)

- **Parent order:** `os/forge/ventures/alt-ego/2026-10-18-stark-r3r6-four-screen-pass.md`. Read it in full; its Rules section binds here.
- **Why:** the first stark run hit the 600s stream watchdog during `smoke:browser`, after committing all of the build work. That run's transcript is gone, so this is a fresh run.
- **Worktree:** `C:\Users\lionelke\Downloads\altego-wt\appstore`, branch `feat/app-store-pass`. Seven commits are on ef44b13:
  - 5ad2b88 R3/R6: remove fabricated House state, mark demo mode
  - 2e3856a tokens: one design-token block + the four-screen static counter
  - 9908154 Origin Card
  - 9743917 Entry
  - a3a544c Intake question
  - 3dc7cb4 Reveal
  - 1e31f52 static-count: deterministic glow key, --app for before/after, robust load
- Existing artifacts: `.shots/after.json`, the `after-*.png` shots and `.shots/e2e/`. Known result: `test:archetype-read` 6/6 pass.

## Do
1. **Write the report skeleton first** at `os/forge/ventures/alt-ego/2026-10-18-stark-r3r6-report.md` (under the JARVIS repo). Fill in each section as its step finishes, so another stall loses nothing.
2. **Review your own diff** (`git diff ef44b13..HEAD`) against the parent order's scope:
   - Is any fabricated number swapped for another invented one?
   - Is demo mode visibly marked?
   - Hex colours outside the token block, any ✦, any `0 0 Npx` glow?
   - Fix only real misses, as one extra commit.
3. **Static count, before and after.** Run `node scripts/static-count.mjs` against ef44b13 (a temporary `git worktree add --detach` in `C:\Users\lionelke\Downloads\altego-wt\before`, or the script's `--app` flag) and against HEAD. Compare against the targets: radius ≤3, font sizes ≤7, hex only in the token block, blur ≤1, glows 0, ✦ 0. Remove the temporary worktree afterwards.
4. **Offline suites only, one at a time.**
   - Before each run, check free RAM is over 700 MB.
   - Give each run a hard timeout of 240 s at most.
   - Run `e2e-intake.mjs` (Chromium), `server/scripts/test-origin-card.mjs`, plus any other package.json script that needs no network, Neon or server.
   - If `smoke:browser` needs a running server, the network or Neon, don't run it: list it as not run, with the reason. A run that times out is recorded as TIMED OUT. Never retry in a loop.
5. **Screenshots.** Before and after, 390x844 and 1440x900, for all four screens. Reuse what's already in `.shots/` where it exists; fill only the gaps. Say plainly that desktop shots do not prove mobile.
6. **Clean up.** Kill every dev server and headless browser you started. Don't touch processes you didn't start.

## Report sections
- Worktree and branch.
- Commits.
- Before/after static-count table.
- Test lines.
- Screenshot paths.
- Fabricated-state hits, with file:line, marked fixed or listed.
- Anything not met.
- Anything that touches auth, payments or secrets, which goes to ultron and is not built.

## Rules (from the parent order)
- Class A: no third-party model, no revolver.
- Branch only. No push, no merge. No device builds.
- Never `cd` persistently into the JARVIS repo; use absolute paths and `git -C`.
