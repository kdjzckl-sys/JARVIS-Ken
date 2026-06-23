---
description: Write or backfill tests on existing code — characterize real behavior, cover the risky paths, no green-for-green's-sake.
---

# /test [what]

Put tests around code that has too few. Backfill an untested module, characterize a function before refactoring it, or cover the edge case a bug just exposed. Tests assert what the code *should* do, derived from intent — not a snapshot of whatever it happens to do today. The goal is catching the next regression, not a coverage number.

## Read

- The code under test and its callers — what it's actually responsible for, what inputs it really sees.
- The repo's existing test setup: runner (Vitest/Jest/Playwright), folder convention, mocking style, how Supabase/auth gets stubbed. Match it; don't introduce a second test framework.
- For data/endpoint code, the RLS policy and auth check — those are behaviors worth a test, not just the happy path.

## Steps

1. Scope it: which unit/route/component, and the 3-5 behaviors that actually matter — happy path, the boundary, the auth/permission denial, the known failure mode. Don't test getters.
2. Pick the right level. Pure logic → unit. Route/server action → integration against a test DB or stubbed client. User flow → Playwright. Don't write an E2E test for what a unit test covers cheaper.
3. Write tests that would have caught a real bug. Assert intended behavior; if the code is wrong, the test should be red — flag it, don't bend the assertion to match the bug.
4. Run them with `rtk vitest` / `rtk jest` / `rtk playwright test`. They must actually pass (or fail honestly on a real bug). Show the run.
5. Name what's still uncovered in one line — don't imply full coverage you didn't write.

## Rules

- Tests assert intended behavior, not current behavior. A test that locks in a bug is worse than no test.
- No assertion-free tests, no `expect(true).toBe(true)`, no tests that pass because they don't actually exercise the code.
- Don't mock the thing under test into meaninglessness — mock the boundary (network, DB, clock), not the logic you're verifying.
- Deterministic only — no tests that depend on wall-clock, network flake, or ordering. Flaky tests get fixed or don't get written.
- If writing the test reveals a real bug, stop and surface it (route to `/debug`); don't paper over it with a lenient assertion.
- No coursework. This does not write or submit graded work.
