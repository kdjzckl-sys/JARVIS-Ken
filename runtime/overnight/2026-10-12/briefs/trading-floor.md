# Worker: trading-floor (Derivatives Desks mode in Kenneth's Trading Floor sim)

Progress file: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\progress\trading-floor.md`
Rules: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\RULES.md` (read first).

## Your task spec

Read in full, this is your job: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\briefs\trading-floor-derivatives-desks.orig.md`
(the brief of the stark agent that died at 23:09 when its session closed).

## Overrides (these beat the original)

1. **Timing.** Ignore "away until 21:30". Kenneth is asleep; deliver by 07:30 ET 10-13.
2. **Ship in vertical slices**, each green before the next: (a) pricing library + tests for all instruments, (b) RATES desk
   end to end in the UI, (c) EXOTICS, (d) CONVERTIBLES, (e) XVA on every client trade, (f) role-play + AI counterparties,
   (g) product cards. Commit on the `derivatives-desks` branch after each slice and checkpoint the progress file, so a
   resumed run never loses a finished desk.
3. **Builds:** `npm install` / `next build` only under the build lock in RULES.md section 3. Another worker (auctus-page)
   builds a different Next.js app tonight; the lock keeps you from building at the same time on a box with ~4.8 GB of headroom.
4. The uber-nba worker writes only under `strategies\uber-nba\` in this repo. Don't touch that folder, and don't stage it
   in your commits (`git add` specific paths, never `git add -A`).
5. `os\career\desks\product-spec.json` exists (from the desks-pdf worker). Reconcile your instrument list and inputs against it.
6. Screenshots: playwright MCP at 1440 and 390 px. If the dev server can't start under the memory guard, run the tests and
   report the screenshots as skipped.

## What the dead run left

No code written. It had confirmed that the NY Fed SOFR API and FRED Treasury yields are reachable without a key.
