---
description: Reproduce a failing build / test / runtime error, trace it to root cause, fix it, and verify green.
---

# /debug [what's broken]

Take a failing build, red test, stack trace, or "X is broken" and drive it to a verified green. Reproduce first, find the actual root cause, make the smallest correct fix, then prove it's fixed by re-running the thing that was red. Distinct from `/code-review` (which reviews a diff) — this fixes a known failure.

## Read

- The actual error — run the failing command yourself (`rtk` it to keep output tight); don't theorize from the description alone.
- The file(s) in the trace and their immediate callers.

## Steps

1. Reproduce. Run the failing build/test/route and capture the real error output.
   - Diagnose your own footprint before the environment. Before blaming OOM, port or disk failures on the box, list the processes matching your own work by command line and reap strays, then re-measure. "Stopped" is proven by a command-line match, not by the stop call's return value.
2. Trace to root cause — the actual broken line and why. Name the cause before touching anything.
   - Before calling a previously fixed bug a recurrence, run the test that pinned the fix. If it passes, report it as a question about inputs or the operator, not as a code defect.
3. Smallest correct fix. No drive-by refactors unless the refactor *is* the cause.
4. Re-run the exact command that was red. Confirm it's clean — show the passing output.
   - A parsing fix is done only when every entry point that accepts that input (CLI arg, config, DB column, env var, API body) has been proven with a no-network harness that prints the built query. Collapse duplicate parsers. An empty filter match raises instead of returning success.
5. If the bug exposed a genuine knowledge gap (a missing mental model, not a one-off slip), name it in one line for Vision's queue.

## Rules

- Verify green — "should be fixed" is not a fix. Show the command and its now-clean output.
- Don't mask the symptom (swallowed exception, weakened test, retry-until-pass). Fix the cause.
- **Never weaken or delete a failing test to turn it green.**
- If the root cause is a security flaw, flag it for Ultron rather than just patching past it.
- No fabrication — if you can't reproduce it, say so and say what you'd need.
