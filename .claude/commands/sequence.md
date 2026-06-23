---
description: Turn a Dyno-cleared cohort into a gated multi-channel cold sequence — Dyno routes to cruise/apex/paddock/spark; nothing auto-sends.
---

# /sequence [cohort]

Third move. Take a Dyno-cleared cohort and draft a multi-channel cold sequence: Dyno routes each lead to the right channel — cruise for cold email, apex/paddock for LinkedIn intro/ask-for-intro, spark for compliant SMS follow-up — each with a cohort-specific hook tied to the dated why-now. Everything sits behind the approval gate. Nothing sends until Kenneth releases it, by hand. If the argument is empty, ask once: "Which cleared cohort?"

## Read

1. `compass.md` then `memory.md` then today's daily note.
2. `areas/auctus/state.md` — booking target the sequence is meant to move.
3. `areas/auctus/dyno/state.md` and the cleared-lead output from the latest /target run — only cleared leads are eligible.
4. `areas/auctus/cruise/*-sequences.md` and the channel states (`apex`, `paddock`, `spark`) — the cohort→hook map and prior sequence framing, so messaging stays consistent.
5. Any Mercedes gap brief and Aston content angle for this segment — to inherit the proven hook rather than invent a new one.

## Steps

1. Confirm the cohort came through Dyno verification. If it didn't, refuse and route to /target first.
2. Dispatch the `dyno` subagent as router: split the cleared cohort by best channel (email / LinkedIn / SMS) given what's verified per lead (email-cleared → cruise; LinkedIn-present + mutual → paddock/apex; phone-cleared + opt-in basis → spark).
3. Dyno hands each sub-cohort to its channel agent — cruise (cold-email steps), apex/paddock (LinkedIn intro / ask-for-intro), spark (compliant SMS follow-up only for already-engaged leads). Each drafts a sequence with the cohort hook + dated signal as the opener.
4. Assemble the staged sequence map: cohort → channel → step cadence → hook. Mark the whole thing STAGED — awaiting approval.
5. Return the map inline with the staged-file paths. State explicitly that nothing has been or will be sent until Kenneth releases it.

## Rules

- HARD: nothing auto-sends. Outbound is draft-only behind the approval gate — the send verb is Kenneth's, by hand. Never wire an auto-send.
- Spark/SMS only for leads with a compliant basis (already-engaged / opted-in). No cold SMS blasts.
- No headless-scheduled LinkedIn actions — account risk. apex/paddock draft only; Kenneth sends in-session via extro.
- Refuse to sequence any lead not cleared by Dyno. Unverified in = refuse.
- Don't invent the hook — inherit it from the Mercedes/Cruise cohort map; if no hook exists for a cohort, say so rather than fabricate a signal.
- This skill does not track replies or task state — that's /front-door and /pipeline-rollup. JARVIS is not a task manager.
