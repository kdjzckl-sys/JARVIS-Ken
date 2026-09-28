---
description: Stark executes a deploy AFTER /predeploy says go and Ultron has cleared it — env parity, the deploy, post-deploy smoke check. Outward-facing: always confirms first.
---

# /deploy [surface]

The last mile, and the one that's hard to take back. `/predeploy` is the gate that says go; `/audit` is Ultron's security clearance; this is the skill that actually ships — but only after both pass and Kenneth gives the word in the same turn. Stark confirms env parity, runs the deploy, and smoke-checks the live surface. A deploy is outward-facing, so it never happens on autopilot.

## Read

- The `/predeploy` verdict for this surface — a GO is a precondition. No green gate, no deploy.
- The deploy target's config (Vercel project, Supabase edge functions, env var parity between local and the target).
- The branch/commit going out.

## Steps

1. Confirm the preconditions out loud: `/predeploy` returned GO, Ultron `/audit` cleared the security surfaces, and Kenneth has said deploy in this turn. If any is missing, stop and say which.
2. Dispatch `stark` to verify env parity — every var the build needs exists in the target, no secret missing, no local-only value assumed. Mismatch = stop.
3. Run the deploy (the target's real command — `vercel`, edge function deploy, etc.). Migrations against production run only if explicitly part of the go and confirmed separately.
4. Post-deploy smoke check — hit the live surface, confirm the critical path works, watch for errors in the first minutes.
   - Exit 0 means the upload succeeded, not that the change shipped. Resolve the user-facing hostname back to a deployment id and confirm it matches the new deployment and is ready.
   - Verify as the audience: run the smoke check unauthenticated, with no cookies and no admin session. When an unprivileged probe disagrees with a privileged one, the unprivileged one wins. Re-run it before anything external claims the surface is public.
5. Report: what shipped, the live URL, smoke-check result, and how to roll back if it goes wrong.

## Rules

- Hard confirm before shipping — `/predeploy` GO + Ultron clear + Kenneth's word, all three, same turn. Missing one = stop.
- Never deploy a red gate or an un-audited security surface "because it's a small change."
- Production migrations are a separate, separately-confirmed step — bundling them into a deploy silently is the rule's exact failure mode.
- Have the rollback ready before you ship; name it in the report.
- No fabrication — the smoke check is a real request against the live surface, not an assumption it's up.
