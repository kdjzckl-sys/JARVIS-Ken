# Autonomy Framework v1 — "JARVIS runs it, Kenneth reads one brief"

**Date:** 2026-10-21 · **Status:** STAGED — tiers 1–2 buildable now, tier 3 gated on /board
**Source:** Kenneth, verbatim intent: an agent with his voice that sends messages/emails as him; a morning recap of what every OS did; market updates and urgent pings; LinkedIn connections + the comments/outreach "he" left; calendar updates; what's needed on his end; reports on auto-loops (applications, programs, email in/out); KPIs (IG/LinkedIn); he talks mainly to JARVIS, JARVIS delegates; JARVIS can call him on Teams if necessary; the Vercel surface fast, good-looking, up 24/7.

---

## The architecture in one line

The box does the work (fleet, Class A state, logged-in Chrome). Teams is the command channel (inbound asks, outbound briefs, urgent pings, one-tap approvals). Vercel is the 24/7 read surface (cockpit fed by state the box pushes). Nothing about this moves the brain off the box.

## Tier 1 — exists, needs wiring (no rule changes)

| Ask | What exists | Gap |
|---|---|---|
| Morning per-OS recap | chairman daily run 05:00 → daily note 05:45; morning-brief-aggregator workflow; per-OS rollups (rolls/maybach) | Deliver over Teams, add "Needs Kenneth" + auto-loop status (hunter applications, programs, cruise in/out counts) + KPI block |
| Market updates | kenny /markets terminal, markets podcast lane 18:15, /fed | Fold headline block into morning brief; urgent tape moves = ping policy |
| Calendar updates | Calendar connector + Calendly MCP | Daily diff + changes into brief; urgent conflicts = ping |
| Urgent pings | bus escalate verb, chairman anomaly escalation | Route escalations → Teams channel with an URGENT class |
| KPIs (IG/LinkedIn/pipeline) | IG connector insights, pipeline KPIs (lambo), north-star metrics per OS | One KPI snapshot job → brief + cockpit |
| Talk to JARVIS, JARVIS delegates | This is the kernel + route.py, already law | Teams front door (ANVIL, in flight 2026-10-21) |

## Tier 2 — new builds (forge owns, no rule changes)

1. **Command brief over Teams** — one morning message: per-OS recap · markets · calendar · needs-you list · loop reports · KPIs. Assembled from existing rollups; no new research spend.
2. **Urgent ping policy** — what interrupts Kenneth: tape moves past thresholds, P0 escalations, calendar conflicts <24h, a reply from a named-priority contact. Everything else waits for the brief.
3. **One-tap approvals from Teams** — the existing flag-answer relay (cockpit decision → /api/flag-answer → agent.dispatch) gets a Teams rendering: approve / edit / skip buttons on staged drafts. This is the single biggest "stop rereading" lever that needs NO rule change: gates stay, approval latency collapses.
4. **Voice calls when urgent** — evaluate Teams bot calling (Azure Communication Services) vs the already-BUILT ElevenLabs voice lane (off). Default to whichever ships faster; likely ElevenLabs since it exists.
   4a. **Inbound Teams triage + task extraction** (added 2026-10-21, Kenneth: "also teams messages, taking care of that if there is a task mentioned"). Inbound Teams chats get the hermes-mail treatment: triage, classify, extract any task/commitment mentioned, and route it — tasks to Kenneth's external task tool / NEEDS-KENNETH section of the brief (JARVIS does not become a task manager, CLAUDE.md §3.8), drafts staged for anything needing a reply. Triage and drafting need no rule change; *auto-replying* as Kenneth on Teams is the same send-authority class as Gate 1 and rides its verdict.
5. **24/7 cockpit on Vercel** — read-only. Box pushes state snapshots (fleet status, briefs, KPIs, approval queue) on a cadence; Next.js app renders them. Loads <1s, shows last-known state + staleness banner if the box dies. Fixes today's remote UX (Tailscale → cold-compile timeouts). Ultron must rule on which state classes may be pushed off-box (briefs can carry client PII → Class A at rest).

## Tier 3 — hard-rule changes → /board, not config

1. **General auto-send in Kenneth's voice (email + Teams chat).** Precedent exists: Auctus auto-send ratified 2026-09-28 (blocked on physical_address), S&T Outlook backup auto-send ratified. The expansion — JARVIS replying to personal/inbound messages as Kenneth on email AND Teams — repeals a standing hard rule (drafts-only). Board agenda item with scope: which inbound classes, which never (anything legal/financial/relationship-sensitive), voice gate = human_voice.py + slop layer + spot-check ratio instead of full reread. Scope extended to Teams chat replies 2026-10-21 on Kenneth's instruction; same verdict governs both channels.
2. **LinkedIn actions executed as Kenneth.** Current law: NEVER automated, extro drafts + Kenneth sends — the rule exists because the account is the asset and bans are unrecoverable. Staged compromise for the board: drafts delivered to Teams with one-tap approve; on approve, the box executes via his real logged-in Chrome session, human-paced, capped/day. That is still automation under the rule, so it goes to the board with ultron in the adversary seat. Until ratified: JARVIS reports what's STAGED for LinkedIn each morning, Kenneth taps through sends himself.

## What "it did this as me" reporting requires regardless of tier

Every send/connect/comment from any lane writes to one append-only actions ledger (who, channel, text, lane, approved-by). The morning brief's "what I did as you" section reads the ledger — no lane self-reports prose. Without this, recap quality is whatever each agent remembers to say.

## Kill condition

If after 30 days of tier 1+2 Kenneth still rereads >50% of outbound drafts or the brief takes >5 min to act on, the framework failed its one job (attention) and gets redesigned. **Kill check:** 2026-11-21.

## Tier 3 outcome (2026-10-21)

The board voted DO NOT PROCEED on both gates (`decisions/2026-10-21-send-authority-gates.md`, now superseded). **Kenneth overrode it same-day: both gates PROCEED** — `decisions/2026-10-21-send-authority-override.md` governs. Guardrails that still bind: ultron audit before each lane's first live action, hash-bound approval cards (exact bytes, never a summary), caps (auto-reply 10/day; LinkedIn ≤5/day first 30 days), instant reply-handoff, actions-ledger logging, excluded classes incl. Auctus prospect replies, headless LinkedIn still forbidden. Kill check: 2026-11-04 (any LinkedIn checkpoint/warning = permanent revert to manual; one bad auto-reply = revert to drafts-only). Build routed to forge: `inbox/routed/2026-10-21-override-addendum.md`.
