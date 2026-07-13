---
description: Stark writes the technical docs a surface needs to be handed off — README, API reference, or an architecture note — accurate to the code, no aspirational fiction.
---

# /document [surface]

Docs are where a project's knowledge stops living only in Kenneth's head — the difference between a repo Cursor (or future-Kenneth) can pick up cold and one that needs re-reverse-engineering. Point this at a surface and Stark writes the doc it needs: how to run it, how to call it, or why it's built the way it is — written from the actual code, not from intentions.

## Read

- The code/surface being documented — real commands, signatures, env var names.
- Existing docs to match tone and structure (and `decisions/` if writing an architecture note).

## Steps

1. Dispatch `stark` with the surface and the doc type — README (clone → run), API reference (endpoints, params, errors, auth), or an architecture/decision note (what, why, tradeoffs).
2. Stark writes from the code as it is: real run commands, real signatures, real env var **names** (never values), and the gotcha a future reader will actually hit.
3. Stark verifies every command/example runs before it goes in the doc.

## Rules

- Accurate to the code as it exists, not as planned — if it isn't built, don't document it as done.
- Env var names only, never secret values.
- Runnable — every command and code example actually works; a doc that lies is worse than no doc.
- Match the existing doc conventions and the founder-direct voice (no filler).
- No fabrication — verify commands run before documenting them.
