---
title: JARVIS (Kenneth's chief-of-staff system)
type: entity
created: 2026-05-20
last_updated: 2026-05-20
sources: [2026-05-20-ultron-jarvis-config-hygiene, 2026-05-20-extro-weekly-empty-state]
tags: [jarvis, infrastructure, system, internal]
status: draft
---

# JARVIS

The system Kenneth runs. Chief-of-staff layer that hosts the wiki second brain, the subagent fleet (Mercedes / BMW / Aston / Bugatti / Ferrari / Extro / Ford / Ultron / others), the daily/weekly rituals, and the operating cadence. Sits beside [[auctus-systems-and-ops]] and [[alt-ego]] but serves both — JARVIS is the *operating environment*, not the ventures themselves.

## What JARVIS owns vs. what the wiki owns

(Per repo `CLAUDE.md` §3 and `JARVIS/wiki/CLAUDE.md` §7.)

- **JARVIS owns**: attention state (compass, focus contracts, daily notes, parking), area state, decisions, drift watch, agent invocations, scheduled tasks.
- **Wiki owns**: external knowledge (articles, papers, research), domain models (entities, concepts), saved syntheses, agent-brief ingests.
- **The compass is sacred.** Only `/compass refresh` modifies `compass.md`. Enforced by `.claude/hooks/compass-protect.ps1`.

## Architecture surfaces (as of 2026-05-20)

- **`.claude/`** — Claude Code config: agents, slash commands, settings (permissions + hooks), `compass-protect.ps1` hook.
- **`JARVIS/wiki/`** — Obsidian vault with `pages/`, `raw/`, `index.md`, `log.md`, `Home.md`.
- **`jarvis-ui/`** — Next.js cockpit (pre-launch).
- **`jarvis-voice/`** — voice runtime + prompt optimizer.
- **`web/`** — Alt. Ego frontend (Next.js + Supabase).
- **Ports in use**: 8501 (Streamlit), 3001 (cockpit), 3030 (Google OAuth redirect), 8300 (WebSocket bus).

## Security baseline (2026-05-20)

First Ultron audit ingested 2026-05-20. See [[2026-05-20-ultron-jarvis-config-hygiene]]. Result: **0 P0 / 1 P1 / 3 P2 / 1 P3** — no live vulnerabilities, mostly permission-tightening + hook-failure-mode + belt-and-suspenders `.gitignore`. **No committed secrets** found in any branch's git history.

### Threat model in use

Four realistic adversaries (per Ultron):
1. **Opportunistic git scanner** — bots scraping for `sk-*` patterns. Cost of a hit: $1k+ in API spend before key revocation.
2. **Malicious / compromised npm dependency** — transitive dep with postinstall or run-script exfil. Wildcard `npm run *` permission makes one approval cover it.
3. **Future collaborator** — anyone Kenneth grants pull access to inherits any committed secret + overly broad permission.
4. **Future Kenneth in a tired flow state** — auto-approving prompts because the permission was already set last month. Broad permissions compound by becoming invisible.

**Out of scope for current threat model**: nation-state APTs, targeted insider threats, supply-chain attacks on Node itself.

### Permission-pattern principle (durable)

**Wildcards collapse intent.** `Bash(npm run *)` looks like one permission but actually grants every script in every `package.json` across the repo. Enumerate specific commands instead — `npm run dev`, `npm run build`, etc. New scripts added explicitly when they come into rotation. Never re-introduce the `*`.

Same pattern for localhost ports: `curl -s http://localhost:*` covers every port; enumerate the 4 in use.

This is a wiki-grade rule, not a JARVIS-specific one — applies to any tool using scoped permissions.

### Findings still open (as of 2026-05-20)

| ID | Severity | Surface | Status |
|---|---|---|---|
| P1-1 | P1 | `.claude/settings.local.json` — `npm run *` wildcard | **closed 2026-05-21** — enumerated to dev/build/start/lint/typecheck/bootstrap:gcal |
| P2-1 | P2 | `.claude/settings.json:6-7` (curl localhost wildcards) | **closed 2026-05-21** — enumerated for 8501/3001/3030/8300 (both `-s` and `-sL`) |
| P2-2 | P2 | `.claude/hooks/compass-protect.ps1` catch block | **closed 2026-05-21** — fails closed (`exit 2`) with clear bypass message pointing to PreToolUse hook |
| P2-3 | P2 | `.claude/hooks/compass-protect.ps1:32` (env-var bypass — awareness only) | **closed 2026-05-21** — inline comment at lines 33-36 documenting the trust assumption |
| P3-1 | P3 | root `.gitignore` (missing `**/.env`) | **closed 2026-05-21** — added `**/.env`, `**/.env.local`, `**/.env.*.local` after the OS/IDE noise block |

**All 5 findings from the 2026-05-20 audit closed as of 2026-05-21.** Next Ultron passes (jarvis-ui WebSocket bus 8300, Supabase RLS for `web/`, user-global `~/.claude/`, Google OAuth bootstrap) remain queued.

## Audits scheduled / out-of-scope-this-pass

Next Ultron passes needed (per [[2026-05-20-ultron-jarvis-config-hygiene]]):

1. **jarvis-ui WebSocket bus on port 8300** — inter-process WS on a known port is an exposure if it leaves localhost or lacks auth check. Worth its own focused pass before UI lands in front of anyone but Kenneth.
2. **Supabase RLS policies for `web/`** — Alt. Ego data plane. Service-role client is correctly server-only per `web/src/lib/supabase/admin.ts`, but the RLS policies themselves weren't audited this pass.
3. **User-global `~/.claude/settings.json`** — out of repo scope, but permissions there apply to every project Kenneth opens. Permission-drift sweep.
4. **Google OAuth bootstrap** at `jarvis-ui/apps/web/scripts/bootstrap-google-oauth.mjs` — verify PKCE + token writes only to gitignored `.env.local`.

## Subagent baselines

First baselines from the JARVIS subagent fleet (ingested 2026-05-21):

- [[2026-05-20-ultron-jarvis-config-hygiene]] — security audit (0 P0 / 1 P1 / 3 P2 / 1 P3).
- [[2026-05-20-extro-weekly-empty-state]] — network CRM weekly, zero-state baseline (0 contacts tracked).

## Related

- [[kenneth]] — the operator
- [[auctus-systems-and-ops]] — venture served by JARVIS infra
- [[alt-ego]] — venture served by JARVIS infra (web/ surface)
