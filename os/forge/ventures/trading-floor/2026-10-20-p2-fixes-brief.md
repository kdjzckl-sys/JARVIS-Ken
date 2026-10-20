# Trading Floor: P2 follow-up fixes (build brief for stark)

- **Asked by:** Kenneth, 2026-10-20: "put stark on the three fixes"
- **Source of truth:** os/forge/audits/2026-10-20-trading-floor-public-deploy.md, findings P2-1, P2-2 and P2-3 (lines 84-181). Read them first. Each one gives the fix, the test and the effort.
- **Repo:** C:/Users/lionelke/Downloads/trading-floor, branch `deploy/vercel-public`, head 6559621. That commit is what's live at https://trading-floor-black.vercel.app.

## The work (one follow-up commit, or one commit per fix, on deploy/vercel-public)
1. **P2-1, /api/rates canonical URL:** any query string (even a bare `?`) gets a 400 with `Vercel-CDN-Cache-Control: no-store` and no fetch. Cache the all-failed answer in-process for 60 s. Tests: `?x=1` gives 400 with no fetch; `?` gives 400; two all-failed calls inside 60 s make one round of fetches.
2. **P2-2, /api/market failure backoff:** a per-symbol negative cache with a 15 s backoff, keyed only by allowlisted symbols. Serve degraded from cache inside DEGRADED_MAX_AGE_MS, or 502 with edgeNever. Clear on success. Test: two requests inside 15 s after a mocked 429 make one fetch. Update the route doc comment so the bound covers the failure case.
3. **P2-3, next@15.5.28:** `npm install next@15.5.28 --save-exact`, changing package.json and the lockfile only. Optionally bump the postcss devDep to the current 8.5.x.

## Constraints
- **The box is short on RAM and disk** (about 700 MB free RAM, about 0.2 GB on C: at 15:20 ET). Don't run `next build` or a dev server. Time-box each tsc and vitest run to 240 s. Check free RAM before a heavy step. If npm install fails on disk, stop and report; don't clean anything outside the repo.
- **Write the report incrementally** to os/forge/ventures/trading-floor/2026-10-20-stark-p2-report.md, appending after each fix. A watchdog stall must not lose the tail.
- **Don't push, deploy, or touch Vercel.** The production deploy is Kenneth's step.
- No new endpoints, no new dependencies besides the next and postcss bumps, and no changes to the symbol allowlist or the edge-cache headers beyond what the fixes need.
- Don't self-certify. ultron re-gates the diff as a read.

## Done means
- All existing tests plus the new ones pass. Report the counts. 369 was the baseline at 6559621.
- tsc is clean. Delete any stale tsconfig.tsbuildinfo before trusting EXIT 0 (the false-green gate).
- The report lists the commit hash(es), the files changed, each new test and what it asserts, and anything left open.
