---
description: Build a feature end-to-end in Claude Code across the full stack, then hand the security-sensitive surfaces to Ultron's audit. The build half of the build↔audit pair.
---

# /build [spec or feature]

The builder's entry point. Ultron audits; this builds. Take a spec or a feature description and ship it end to end in this Claude Code session — decompose it into vertical slices, build each across the stack (UI → route/server action → query → schema), test as you go, then route every security-sensitive surface to Ultron's `/audit` before calling it done. The pairing is the point: nothing this skill builds ships unaudited.

## Read

- The target repo — at least one sibling file per layer you'll touch (component, route, migration) to match conventions before writing.
- `acceptance.md` / `PLAN.md` if they exist (from `/spec`); otherwise the feature description is the contract.
- For data work: the current Supabase schema + RLS policies on the tables involved.
- The stack ground truth: Next.js (App Router) + React + TS + Tailwind, Node + Supabase. Prototype-vs-production rule applies — ask "throwaway demo or ships to users?" if unclear.

## Steps

1. Decompose the spec into vertical slices. State the slice list up front — what gets built, in what order. If it's one slice, say so and just build it (`/feature` territory — this skill is for multi-slice or spec-driven builds).
2. Build each slice across every layer it needs, matching existing patterns. Secure by default: auth at the top of every route, parameterized queries, validate at the boundary, no secret in the client bundle, RLS policy in the same change as any new table.
3. Run it after each slice — `rtk tsc`, `rtk lint`, the relevant test, and exercise the path (start the app or run the test). Show actual output; "should work" is not built.
   - Before any end-to-end check, rebuild after the last source edit in one chained command (clean, build, start, test) — never reuse an earlier build. If a CLI path and the server disagree on config, prove they're running the same build before debugging either.
   - Free the port by owner PID (`Get-NetTCPConnection`), not by process-name match. Grep the server log for its ready line and for `EADDRINUSE`, and assert one fingerprint only the new build has before taking any reading — the server you measured must be the server you built.
4. Inventory the security-sensitive surfaces you touched — auth, payments, secrets, RLS, new third-party integration. Hand that scoped surface to Ultron via `/audit`. Ultron's pass is required; don't self-certify security.
5. Report: what shipped, what's green (with the run output), what Ultron cleared or flagged, and the single next step. If anything is half-built, say so explicitly.

## Rules

- Build half of a pair — never the security authority. Every auth/payments/secrets/RLS surface goes through Ultron. If Ultron flags a P0/P1, it's not done.
- Ship complete in one pass — no `// TODO`, no stubbed functions, no "you'll wire X yourself."
- Match the codebase; don't introduce a framework, ORM, or state lib it already solves another way.
- Run what you write — real output, never assumed-passing.
- Don't `git push`, deploy, or apply a production migration against live Supabase without Kenneth's go-ahead in the same turn. For the full go/no-go before shipping, chain into `/predeploy`.
- For autonomous, many-iteration builds against a contract, use `/build-loop` instead. For a single scoped slice, `/feature`. This skill is the orchestrator between them.
