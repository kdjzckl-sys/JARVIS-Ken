---
description: Run a dependency/CVE + secrets-hygiene sweep on a repo — Dependabot, secret-scanning, git-history secret scan, lockfile integrity.
---

# /sweep [repo]

The fast hygiene loop, not a full audit. Sweep one repo for two failure modes that keep biting Kenneth's stack: vulnerable/unpinned dependencies and secrets that leaked into git. Pull what GitHub already knows (Dependabot, secret-scanning, code-scanning), then verify locally — secrets live in *history*, not just HEAD, and a current-tree grep misses them. Output is a triaged list mapped to Ultron's P-scale, not a surface brief. Run it before a deploy and on a cadence across JARVIS, Auctus, and Alt. Ego.

## Read

- `areas/learning/security-ledger.md` — the supply-chain and secrets lines already tracked (unpinned MCP npx, typosquat forks, the GROQ key that was scrubbed-from-history-but-never-rotated). Don't re-flag what's open; do verify whether the open ones are still open.
- `memory.md` for any known exposed-but-unrotated credential so the sweep confirms status rather than re-discovering it cold.
- The repo's lockfile and manifest (`package.json` + lockfile, `requirements.txt`, `.mcp.json`) to know what's pinned vs floating.

## Steps

1. Resolve the repo. If empty, default to the current repo; confirm `owner/repo` via `gh repo view --json nameWithOwner -q .nameWithOwner` before any `gh api` call. Stay inside Kenneth's repos.
2. Spawn the `ultron` subagent in **audit mode**, scoped to dependency + secrets hygiene only (not the full surface). Hand it the repo, the lockfiles, and the ledger's supply-chain/secrets lines.
3. Ultron pulls live GitHub alerts: open Dependabot alerts (pkg + severity + reachability), open secret-scanning alerts (an open secret alert is **P0, always** — a live credential is exposed), and open code-scanning alerts. If an endpoint 404s, that alert type is off on the repo — note it under "Not checked," don't report zero.
4. Ultron scans git **history** for secrets, not just the current tree (`git log -p -S<pattern>` on key/token shapes), and checks lockfile integrity + pinning — unpinned ranges and `npx -y`/`@latest` in scheduled paths are findings, per the standing MCP supply-chain risk.
5. Ultron maps each finding to the P-scale (don't copy GitHub's severity blindly — a high Dependabot alert on unreachable code may be P2; an open secret is P0), with the exact remediation: pin this, rotate that, move this to `.env.local`.
6. Report the triaged list and write the brief to `JARVIS/wiki/raw/agents/ultron/YYYY-MM-DD-<repo>-sweep.md`. Escalate any P0/P1 on the bus.

## Rules

- A secret found in git history is not fixed by removing it from HEAD — the remediation is always **rotate the credential**, then scrub. Flag any "scrubbed but not rotated" as still-live (the GROQ key precedent).
- Read-only on GitHub alerts — never dismiss or resolve a Dependabot/secret-scanning alert on Kenneth's behalf.
- Never print, echo, or write a token/secret value into a file or the brief — reference it by type and location only.
- Don't `npm audit fix` or bump dependencies automatically — a sweep reports; fixing a dependency is a build-mode change Kenneth approves (and pinned, not floated).
- If `gh` is unauthenticated, say so and stop — don't try to fix auth.
- This is hygiene scope only. If Kenneth wants the full surface threat-modeled, that's `/audit`.
