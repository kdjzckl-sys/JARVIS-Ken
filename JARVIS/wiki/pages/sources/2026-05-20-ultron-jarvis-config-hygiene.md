---
title: Ultron — JARVIS .claude config + secrets hygiene audit
type: source
created: 2026-05-20
last_updated: 2026-05-20
sources: []
raw: JARVIS/wiki/raw/agents/ultron/2026-05-20-claude-config-hygiene.md
source_id: 2026-05-20-ultron-jarvis-config-hygiene
author: ultron (security audit agent, audit mode)
published: 2026-05-20
url: ""
tags: [jarvis, security, audit, baseline, ultron]
status: mature
---

# Ultron — JARVIS .claude config + secrets hygiene audit

First Ultron pass over JARVIS infra. Scope: `.claude/settings.json`, `.claude/settings.local.json`, `.claude/hooks/compass-protect.ps1`, tracked-file secret scan, git-history secret scan across all branches, `.gitignore` coverage at root + per-subproject. Out of scope this pass: jarvis-ui WebSocket bus on 8300, Supabase RLS for `web/`, user-global `~/.claude/`, the Google OAuth bootstrap script.

**Result: 0 P0 / 1 P1 / 3 P2 / 1 P3.** No committed secrets in any branch's history. All findings are XS-effort fixes.

## Key claims

- **No P0 findings.** No live high-severity vulnerabilities in JARVIS infra as of 2026-05-20. **load-bearing baseline.**
- **No committed secrets** found across `sk-`, `SUPABASE_SERVICE_ROLE_KEY=`, `ANTHROPIC_API_KEY=`, `service_role` patterns in any branch's git history.
- **P1-1 (top finding).** `.claude/settings.local.json:13` has `Bash(npm run *)` — wildcard matches any npm script across any `package.json` in the repo (`web/`, `jarvis-ui/`, `jarvis-ui-legacy/`, `jarvis-voice/prompt-optimizer/`). One approval covers a future postinstall injection, typo-squatted dep, or destructive script. **Fix**: enumerate specific scripts. Never re-introduce the `*`.
- **P2-1.** `.claude/settings.json:6-7` has `Bash(curl -s http://localhost:*)` — matches every port, not just JARVIS's 4 (8501, 3001, 3030, 8300). Enumerate.
- **P2-2.** `.claude/hooks/compass-protect.ps1:36-40` fails *open* on crash — `exit 0` in catch block. For a file CLAUDE.md calls "sacred," wrong default. Fix: fail closed with a clear bypass message pointing to the exact lines to comment out for intentional bypass.
- **P2-3.** `.claude/hooks/compass-protect.ps1:32` uses `$env:CLAUDE_SLASH_COMMAND -eq "compass"` for bypass — trustworthy on a single-user laptop, brittle as a model. Awareness fix only (inline comment documenting the trust assumption).
- **P3-1.** Root `.gitignore` doesn't cover `**/.env`. Each subproject ignores its own `.env*` (which is why nothing has leaked), but a new sub-directory without a `.gitignore` would not be covered. Belt-and-suspenders fix.
- **Threat model (durable, reused across future audits).** 4 realistic adversaries: opportunistic git scanner, malicious/compromised npm dep, future collaborator, future-Kenneth-in-tired-flow. Out of model: nation-state APTs, targeted insider threats, supply-chain attacks on Node itself.
- **Permission-pattern principle (durable).** Wildcards collapse intent. The permission system exists to *mark intent* — `npm run dev` is a different action than `npm run db:reset:prod`. Wildcards collapse that distinction. **Rule**: enumerate; never re-introduce `*` across action boundaries.
- **Service-role separation verified.** `web/src/lib/supabase/admin.ts` correctly server-only (lazy init, `server-only` import, env-based key). RLS policies themselves weren't audited this pass.

## Quotes worth preserving

> "Broad permissions compound by becoming invisible." — Ultron, threat model §

> "The point of the permission system is to mark intent — `npm run dev` is a different action than `npm run db:reset:prod`. The wildcard collapses that distinction." — Ultron, P1-1

> "For a file the CLAUDE.md calls 'sacred,' this is the wrong default — a malformed JSON payload or a Resolve-Path failure becomes a silent bypass." — Ultron, P2-2 on `compass-protect.ps1`

> "Environment variables are weak access tokens." — Ultron, P2-3

## Connections

- [[jarvis]] — the system audited (primary entity link, §4a)
- [[auctus-systems-and-ops]] — venture sharing the infra (RLS audit pending for healthcare/RE wedges that may ship behind it)
- [[alt-ego]] — venture sharing the infra (`web/` surface; Supabase RLS audit pending)
- [[kenneth]] — the operator (threat model adversary #4 is "future Kenneth in a tired flow state")

## Kenneth's reaction

_(not yet given — add verbatim if/when he reacts. Open follow-up: applying P1-1 + P2-2 fixes as a separate task.)_
