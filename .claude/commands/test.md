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
   - A new regression test is unproven until it fails. Revert the fix and watch it fail with a message that names the defect, then restore the fix and watch it pass. Record both runs. Assert the defect, not its cause.
5. Name what's still uncovered in one line — don't imply full coverage you didn't write.

## Rules

- Tests assert intended behavior, not current behavior. A test that locks in a bug is worse than no test.
- No assertion-free tests, no `expect(true).toBe(true)`, no tests that pass because they don't actually exercise the code.
- A negative assertion passes vacuously. Pair every "X is filtered out" assertion with a "Y survives" assertion over the same data, and before asserting an input is exempt, assert it would otherwise match.
- Don't mock the thing under test into meaninglessness — mock the boundary (network, DB, clock), not the logic you're verifying.
- Prove a test is keyless by patching the secret resolver, not by unsetting an env var. For metered APIs, assert the usage-ledger line count is unchanged across the offline suite — an "offline" test that spends real quota isn't offline.
- Deterministic only — no tests that depend on wall-clock, network flake, or ordering. Flaky tests get fixed or don't get written.
- The harness must survive the failure it reports. Read each response body once, as text, and parse it defensively; never call `.json()` before branching on status. One failing check never aborts the run.
- If writing the test reveals a real bug, stop and surface it (route to `/debug`); don't paper over it with a lenient assertion.
- When a comment or docstring names a way the code can fail, write that assertion in the same edit.
- Test each anchored classifier rule against the single field it was written for — a record whose field is exactly that token must classify, and concatenated fields defeat anchored rules. Report "no rule matched" separately from "unclassifiable".
- Copy redaction fixtures verbatim from the production store and test both sentence-initial and mid-sentence casing. The cleanliness assertion checks the same categories the redactor claims to remove.
- For any matcher over prose notes, run it on the real corpus before trusting it and print every match with about 100 characters of evidence, grouped by class. Name each false-positive class you see, pin one fixture per class as a regression test, and repeat until a pass surfaces no new class. Restrict the read to text that describes the subject, never the author's own drafts or framing.
- No coursework. This does not write or submit graded work.
