---
description: Pre-deploy readiness gate — green build/types/lint/tests, RLS + secret + auth audit via Ultron, go/no-go. Never deploys.
---

# /predeploy [surface]

The checklist that runs before Alt. Ego, PropSignal, or a client surface ships. Confirm the build is actually green, the security-sensitive surfaces are cleared by Ultron, no secret is about to leak, and the data layer is locked down — then give a single go / no-go with the reasons. This gate decides readiness; it does **not** push or deploy. That stays Kenneth's call, executed by his hands.

## Read

- The diff or branch going out — what surfaces actually changed.
- The relevant area state (`areas/alt-ego/`, `areas/auctus/`, or the project's notes) and any open decisions in `decisions/` that bear on this ship.
- `.env` handling and tracked files — anything that could carry a secret into the bundle or the repo.

## Steps

1. Green check — run `rtk tsc`, `rtk lint`, the test suite, and the production build (`rtk next build`). Red on any one is an automatic no-go; show the failure.
2. Secret sweep — confirm no key sits in a tracked file, no server secret behind a `NEXT_PUBLIC_*`, no credential in the diff. One leak is a no-go.
3. Data-layer check — every new/changed table has an RLS policy enabled; every route handling user/client data has an auth check at the top. RLS off anywhere is a no-go.
4. Route security-sensitive surfaces (auth, payments, secrets, RLS, new third-party integration) to **Ultron** for the audit. Ultron's pass is required for those to count as cleared — don't self-certify them.
5. Thirteen-layer gate — walk `docs/production-stack-checklist.md` for this surface. The four unrecoverable/breach layers are hard gates: **4 (auth/RLS), 8 (security), 3 (database), 13 (disaster recovery/backups)** must be green (their "Done means" literally true, Ultron-cleared for the 🔒 ones) or it's a no-go. Layers 9–11 (rate limiting / caching / load balancing) are advisory pre-traffic — flag if missing, don't block on them for a low-traffic ship. Update the surface's matrix in the checklist with what you verified.
6. Render the verdict: GO or NO-GO, with the green results, what Ultron cleared, the 13-layer status (which of 4/8/3/13 are green), and every blocker by name. No blockers hidden, no 'probably fine.'

## Rules

- This skill never runs `git push`, never deploys, never applies a production migration. It produces a verdict; Kenneth pulls the trigger.
- A no-go is a no-go. Don't soften a real blocker to unblock a deadline — these rules were set with a clear head; a deadline panic doesn't override them.
- Ultron is the security authority. This gate doesn't override an Ultron no-go or skip the audit because the change 'looks small.'
- Don't fabricate green. Every check shown is a check actually run — no assumed-passing, no stale output.
- Prototypes don't need this gate; if Kenneth runs it on a throwaway demo, say so and stop.
- Append nothing to `decisions/` retroactively — if this ship needs a decision recorded, that's `/decide`, forward-only.
