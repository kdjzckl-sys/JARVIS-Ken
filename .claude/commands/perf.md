---
description: Run a performance pass — measure first, find the real bottleneck, fix the biggest one, prove the win with numbers.
---

# /perf [what's slow]

Something is slow — a route, a query, a page render, a build. Measure before you touch anything, find where the time actually goes, fix the largest contributor, and prove the win with a before/after number. No guessing, no micro-optimizing a path that isn't hot. Premature optimization on a prototype is wasted founder time — confirm it ships to users before you spend a pass on it.

## Read

- The slow surface and how it's invoked — the route handler, the component tree, the Supabase query, the build step.
- For DB slowness: the table, its indexes, and the actual query (`EXPLAIN ANALYZE` via the Supabase MCP / `execute_sql`). Most app slowness is a missing index or an N+1, not the framework.
- Whether this is production (Alt. Ego / PropSignal / client) or a prototype — only production earns a real pass.

## Steps

1. Reproduce and measure. Get a concrete baseline number — request time, query ms, render time, bundle size, build duration. No baseline, no pass.
2. Locate the actual bottleneck with data — `EXPLAIN ANALYZE` for queries, the network/waterfall for routes, a profile or React render count for the client, `rtk next build` route metrics for bundles. Name the single biggest contributor.
3. Fix that one thing. Add the missing index, collapse the N+1 into one query, memoize the genuinely expensive render, server-render what shouldn't ship to the client, code-split the heavy import.
4. Re-measure the same way. Report before vs after as a number and a ratio. A 'feels faster' is not a result.
5. Note the next-biggest contributor in one line so the next pass starts with data, not a fresh hunt.

## Rules

- Measure first, always. An optimization without a before/after number is a guess wearing a lab coat.
- One bottleneck per pass. Don't shotgun ten micro-fixes and claim a win you can't attribute.
- Never trade correctness, auth, or RLS for speed. A faster query that leaks another user's rows is a breach, not a win — anything that loosens an access path goes to Ultron.
- Don't add a caching layer, queue, or read-replica to solve what an index fixes. Earn the complexity.
- Skip prototypes unless Kenneth says it ships — don't burn a pass optimizing a throwaway demo.
- No `git push` or deploy on the back of a perf change without go-ahead.