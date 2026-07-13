---
description: Stark sets up or hardens CI — GitHub Actions that typecheck, lint, test, build, and scan every push, gated before merge/deploy. Secrets and the deploy surface route to Ultron.
---

# /ci [repo|surface]

CI is the gate that catches what a tired commit misses. Point this at a repo and Stark writes (or tightens) a GitHub Actions pipeline that runs the real checks on every push — typecheck, lint, test, build, dependency/secret scan — and fails closed. It mirrors the `/predeploy` layers so nothing red ever reaches a deploy.

## Read

- Existing `.github/workflows/` and the `package.json` scripts the pipeline should call.
- The `/predeploy` gate layers — CI enforces the same checks earlier, per-push.

## Steps

1. Dispatch `stark` (`[build]`) with the repo and what should block a merge.
2. Stark writes a workflow that runs on push/PR: install (with dependency cache for speed) → typecheck → lint → test → build → dependency + secret scan. Every step fails the run on error.
3. If a deploy job exists, it's gated on a green pipeline **and** Ultron clearance **and** an explicit trigger — CI never auto-deploys production.
4. Stark proves it: runs the workflow on a branch and shows it green (and shows a deliberate failure blocking, so the gate is real).

## Rules

- No secrets in workflow YAML — GitHub Actions encrypted secrets only. The pipeline config is a supply-chain surface: route it to Ultron `/audit`.
- Fail-closed — a red check blocks the merge; a check that only warns is theater.
- Pin action versions to a tag/SHA, never `@master` — same supply-chain rule as new MCP servers.
- Production deploy stays behind `/deploy`'s hard confirm, never inside an auto-trigger on push.
- No fabrication — show the actual run result, pass and the deliberate fail.
