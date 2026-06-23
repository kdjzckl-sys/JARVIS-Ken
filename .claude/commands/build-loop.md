---
description: Launch the autonomous plan→act→verify build harness on a target repo — one verified increment per iteration, Ultron's secure-coding discipline, gate-green = done.
---

# /build-loop [target-repo]

Hand a contract to the autonomous harness and let it build unattended. `bin/loops/agent-loop.ps1` drives the `ultron` BUILD-LOOP config — each iteration makes one verified increment against `PLAN.md`/`acceptance.md`, the harness runs the gate (typecheck/lint/test/build) and re-invokes with the result, and it stops when the gate is green AND `PLAN.md` has no unchecked items (or hits a cap and writes `ESCALATION-ultron.md`). This is the build surface for work that's too big for one pass; Ultron's secure-coding rules are baked into the loop prompt.

## Read

- The target repo must have `acceptance.md` + `PLAN.md` (from `/spec`) and be a git repo. If they're missing, run `/spec` first — don't launch a loop without a contract.
- `bin/loops/LOOPING.md` — the harness reference and guardrails.
- `bin/loops/configs/ultron.loop.json` — the reference code-loop config (caps: 25 iters / $15 / stallWindow 3; gate = typecheck/lint/test/build).

## Steps

1. Confirm the target repo has a fillable gate — the four gate commands actually exist and exit 0/non-0 honestly. No honest gate → don't loop; say so.
2. (Optional) start the dashboard: `python C:\Users\lionelke\Downloads\JARVIS\bin\loops\dashboard\loop_dashboard.py` → http://localhost:8350.
3. Launch:
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass `
     -File C:\Users\lionelke\Downloads\JARVIS\bin\loops\agent-loop.ps1 `
     -ConfigPath C:\Users\lionelke\Downloads\JARVIS\bin\loops\configs\ultron.loop.json `
     -ProjectDir C:\path\to\target-repo
   ```
4. Watch the gate trend (dashboard or `.loops/ultron/<runId>/`). The loop branches `loop/ultron-<runId>` and checkpoints per iteration.
5. On stop: if green + plan complete, summarize what landed and route the security-sensitive surfaces to `/audit`. If it escalated, read `ESCALATION-ultron.md` and report the blocker — don't paper over it.

## Rules

- **Never point a `gitCheckpoint:true` loop at the JARVIS repo root** — its auto-commit Stop hook collides with the loop's per-iteration commits. Loop on the target product repo (Auctus site, Alt. Ego, PropSignal). If you must build inside JARVIS, use a `/worktree`.
- The harness owns "done," not the model — the gate commands decide. Never weaken or delete a test to force the gate green; that destroys the whole point.
- The loop respects the guardrail (`guard.ps1`): protected paths and dangerous git are blocked per-run.
- Looping multiplies whatever the gate measures — a loose gate ships a loose product faster. If `/spec`'s gate was weak, fix the spec before looping.
- Security still gates through Ultron audit (`/audit`) before any loop output ships — green build ≠ secure.
- Past ~3 concurrent loops on one repo, give each a git worktree.
