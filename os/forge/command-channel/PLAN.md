# Command channel v1 + send-authority override: build program

**Owner:** forge (ANVIL). **Briefs:** `inbox/routed/2026-10-21-command-channel-v1.md`, `inbox/routed/2026-10-21-override-addendum.md`.
**Governing decision:** `decisions/2026-10-21-send-authority-override.md` (Kenneth, ratified 2026-10-21). Kill check 2026-11-04.
**Framework:** `docs/autonomy-framework-v1.md` (Tier 2 + the overridden Tier 3).

## Blockers outside this build (named up front)

1. **Teams transport cannot go live yet.** The only M365 tenant on the box is SHU's, which the channel refuses in code (P1-2). New Azure Bots are single-tenant, so the bot needs a tenant Kenneth owns. His call.
2. **Remote capability floor (P1-1)** is JARVIS's change in jarvis-voice (`os/forge/routed/2026-10-21-remote-channel-capability-floor.md`). Funnel stays off until it lands.
3. **Teams v1 is reply-only.** The morning brief and pings are proactive messages, which need a stored conversation reference and a proactive send. That is a change to `teams_channel.py` and re-opens ultron's gate on it.

Until 1-3 clear, everything below writes to a local outbox, and the cockpit (tailnet) is the read surface.

## Sequence

| Phase | Item | Operator | Gate |
|---|---|---|---|
| A | Hash-bound approvals core (stage, render, decide, claim, single-use, edit = new item) | stark | ultron before any surface uses it |
| A | Actions ledger (append-only, hash-chained, read-only importers from existing send logs) | stark | ultron |
| A | Lane controls: kill switches, caps from the ledger, kill conditions as code | stark | ultron |
| A | Urgent ping policy (rules file + evaluator) + bus `escalate` patch (staged, jarvis-voice is unowned) | stark | ultron on the patch |
| A | Morning brief assembler, Class C, live lane state with source timestamps (freshness fix) | stark | none (read-only) |
| A | send_cdp.py audit (owed since 09-28) | ultron | |
| A | Off-box state-class ruling for the Vercel cockpit | ultron | blocks item B4 |
| A | Voice-call lane evaluation (Teams/ACS vs the ElevenLabs lane) | vision | recommend one |
| B | Teams card actions (invoke) + proactive send in teams_channel.py | stark | ultron re-gate |
| B | Cockpit approval queue (jarvis-ui) | stark | ultron |
| B | Auto-reply lane (classifier fails to DRAFT, excluded classes, 10/day, kill switch) | stark | ultron + adversarial corpus by a non-gated party |
| B | LinkedIn one-tap execution (Chrome, human pacing, <=5/day, checkpoint = permanent kill) | stark | ultron (send path) |
| B | 24/7 read-only cockpit on Vercel, last-known state | stark | ultron's state-class ruling, then deploy approval |

State that carries outbound text or recipients is Class A. It lives outside the repo (`%LOCALAPPDATA%\jarvis\command-channel\`), because os/forge is auto-committed and pushed.
