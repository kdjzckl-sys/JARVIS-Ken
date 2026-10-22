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
| A | Voice-call lane evaluation | vision | DONE: os/forge/research/2026-10-21-voice-call-lane.md. Pick = Twilio outbound call from the box, closed template, no ElevenLabs (TTS only, can't call) and no ACS (retiring; no new numbers without a resource made before 2026-10-23). Needs Kenneth's /decide (his number + call metadata at Twilio). |
| A | Off-box ruling | ultron | DONE: os/forge/audits/2026-10-21-cockpit-offbox-state-classes.md. Closed allowlist schemas only; counts/enums/numbers cross, text never; approvals never on Vercel; box pushes; Kenneth-only passkey auth. |
| A | send_cdp audit | ultron | DONE: os/forge/audits/2026-10-21-send-cdp.md. Email SHIP-WITH-FIXES (3 P1s); LinkedIn executor BLOCKED until a dedicated profile + P1-1. |
| A' | Remote floor + SHU override (Kenneth 2026-10-21: "run it through shu for now ... fix jarvis' restriction") | ANVIL | ultron gate: os/forge/audits/2026-10-21-remote-floor-and-shu.md; setup delta os/forge/teams-front-door/SETUP-SHU.md |
| A2 | **Phase A fix pass before Phase B** (ultron os/forge/audits/2026-10-21-command-channel-phase-a.md: 0 P0 / 3 P1 / 7 P2). P1-1 TOTP step-up on every approve/edit/kill-clear, shared single-use counter with the Teams TotpGate, plus a guard deny on the state dir and seed. P1-2 private claim(), with cap check + claim + CLICKING row under one lane-group lock. P1-3 SENT AS YOU since the last brief, one line per action, no cap, catch-up scheduling. P2-1..7 incl. kill state from the ledger, off-box chain anchor, `cc-enable:` line in audits, Gate 1 kills both channels, decide_by_prefix ≥16 hex, SHU cards pointer-only. Auto-reply 5-OS context shape APPROVED with 4 code-level tightenings (brief §"Five-OS context"). | stark | ultron. **Held: box RAM 648 MB free.** |
| A2 ✓ | **Phase A fix pass re-gated 2026-10-22: SHIP-WITH-FIXES** (MANIFEST 538f3dc8). All 3 P1s fixed; the P1-2 race holds live. New, before Phase B: **NEW-1 (P2)** every executor holds the raw TOTP seed, so it could approve or unlock; split a verify-only key, and do principal separation by day 30. **NEW-2 (P2)** `enable()` needs a step-up plus a MAC'd `.enabled` file plus an ENABLE ledger line. NEW-3 (P3) re-check the lock group inside the lock. Kenneth applies guard-deny with ultron's 3 additions: a `.env*` deny now; move the seed from jarvis-voice/.env to DPAPI and rotate it BEFORE anything calls decide(); deny agent-loop `lane enable`. Full precondition table: os/forge/audits/2026-10-21-command-channel-phase-a.md "Re-gate (fix pass)". | stark (NEW-1..3) / Kenneth (guard) | ultron |
| B | Teams card actions (invoke) + proactive send in teams_channel.py | stark | ultron re-gate |
| B | Cockpit approval queue (jarvis-ui) | stark | ultron |
| B | Auto-reply lane (classifier fails to DRAFT, excluded classes, 10/day, kill switch). **Kenneth 2026-10-21: the auto-reply lane may READ context from all five OSes.** ANVIL's proposed shape (ultron ruling pending in the Phase A audit): full OS context feeds DRAFTS Kenneth reviews; auto-SENT replies (scheduling/logistics classes) get only a narrow context (calendar availability), because the reply goes to the inbound sender, which makes it an exfil channel for Class A. | stark | ultron + adversarial corpus by a non-gated party |
| B | LinkedIn one-tap execution (Chrome, human pacing, <=5/day, checkpoint = permanent kill) | stark | ultron (send path) |
| B | 24/7 read-only cockpit on Vercel, last-known state | stark | ultron's state-class ruling, then deploy approval |

State that carries outbound text or recipients is Class A. It lives outside the repo (`%LOCALAPPDATA%\jarvis\command-channel\`), because os/forge is auto-committed and pushed.
