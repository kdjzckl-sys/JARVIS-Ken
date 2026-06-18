# Parked: JARVIS agent capabilities expansion

Sibling park to `parked.md` (which holds the still-live hermes-mail/email-triage loop — don't conflate the two). This one is the autonomous-loop + capability-expansion initiative.

Last parked: 2026-06-18 15:30

## What I was about to do
Nothing forced — scope 1, 2, 3 all landed and verified. Optional next steps when I come back:
- Run a real Ultron BUILD-LOOP against an actual repo (Auctus site / Alt. Ego) to prove the harness in production (only smoke-tested so far — zero live `claude` iteration).
- Wire Exa + Firecrawl MCPs once I have paid keys (exa.ai + firecrawl.dev) — the #1 leverage add (turns mercedes/bugatti/ford from web_search guessers into real ingesters).
- Scheduled-use hardening for Playwright before ANY unattended browser job: `--allowed-origins` per job, Windows Firewall egress rule (loopback + RFC1918), lockfile pin instead of `npx -y`.

## What's worrying me
- Playwright flags (`--isolated`, `--blocked-origins`) are doc-sourced, NOT `--help`-verified — Ultron refused to fetch the package (the gated supply-chain action). Wrong flags fail loudly on first launch; not a silent weakening.
- Loop autonomy is `bypassPermissions` + guard.ps1 as the only safety net. Fine for code repos with a sharp gate; do NOT point a gitCheckpoint loop at JARVIS root (fights the auto-commit Stop hook).
- bmw loop gate checks lead STRUCTURE, not truth — keep bmw attended until Exa/Firecrawl enrichment is real, or plausible-but-fake phones pass.

## What I almost forgot
- Next Claude Code launch here throws a trust prompt for the new `.mcp.json` — approve it.
- 3 open P1s in `areas/learning/security-ledger.md`; 2 Vision topics queued under "From Ultron audits".
- Playwright MCP is dormant (not enabled, not used by any job) — that dormancy is the only thing keeping P1-1 off the P0 list.

## Threads I'm tracking
- Source docs still in Downloads/ (jarvis-capability-expansion.md, LOOPING.md, the loop scripts) — originals; can delete once comfortable.
- Durable state: memory `project_agent_loop_system.md`.
- Capability router (CLAUDE.md §6) lists Exa/Firecrawl as "planned, not wired" — update when they land.

## Notes
Scope 1+2 (loop harness `bin/loops/`, dashboard :8350, guard, 3 configs, validate-leads, Ultron BUILD-LOOP mode) done + verified. Scope 3: router in CLAUDE.md §6, Playwright wired + audited + interactive-hardened. Pivoting now to the Auctus outbound panel build (outbound-panel-build-prompt.md).
