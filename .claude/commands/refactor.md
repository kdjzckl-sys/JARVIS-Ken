---
description: Refactor code safely — behavior frozen, tests/types green before and after, smallest reversible steps.
---

# /refactor [what]

Change the shape of code without changing what it does. Extract, rename, dedupe, split a god-file, pull a pattern into a hook or util — structure only. The whole job is proving behavior didn't move: green before you start, green after every step, same observable output. Distinct from `/debug` (fixes a known failure) and `/feature` (adds behavior) — a refactor that changes behavior is a bug you shipped on purpose.

## Read

- The file(s) you're refactoring and every caller. A rename or signature change that misses a call site is a silent break — find them all first (`rtk grep` the symbol).
- The existing tests covering this code. If there are none, that's the first finding — say so before touching anything.
- For prototype code, `feedback_vibecoding_stack` — don't over-engineer a throwaway page into an abstraction it'll never need.

## Steps

1. Establish green. Run `rtk tsc`, `rtk lint`, and the relevant tests first and capture the baseline. If it's already red, stop — that's a `/debug`, not a refactor.
2. State the target shape in one line and why it's better (less duplication, clearer ownership, testable seam). If you can't name the win, don't refactor.
3. Move in the smallest reversible steps — extract, then rename, then inline-remove — re-running tsc/lint between steps, not all at once at the end.
4. Update every call site you found. No orphaned imports, no dead code left behind.
5. Re-run the exact baseline commands. Same green, same observable behavior. Show before/after output side by side.

## Rules

- Behavior is frozen. Same inputs, same outputs, same side effects. If you find a bug mid-refactor, stop and flag it — don't silently fix it inside the refactor (it hides in the diff).
- **Never weaken, skip, or delete a test to make a refactor pass.** A test going red means behavior moved — that's the signal, not the obstacle.
- No new dependency, framework, or state lib smuggled in under "cleanup." Match what the repo already does.
- If there are zero tests on the code, say so and offer `/test` first — refactoring untested code is flying blind.
- If the refactor touches auth, RLS, payments, or secret handling, hand the diff to Ultron before it lands on a production surface.
- No `git push`, no deploy. Local and green is the finish line.