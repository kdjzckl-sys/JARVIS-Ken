---
description: Run a competitive-intel sweep on Auctus's space via Spotter — threats, tactics to steal, market signals; internal-only.
---

# /spotter-scan [competitor-or-segment]

Point Spotter at the done-for-you agentic-marketing / AI-automation consultancies that sell what Auctus sells — flagship target Sean Purvis / Sureflow, plus rotating peers — and get back their offers, pricing, positioning, lead-gen motion, content cadence, and proof. Every finding sorts into one of three buckets: competitive threat, tactic-to-steal, market signal. Internal-only — never contacts a competitor. Empty argument runs the standing watch (Sureflow + rotating peers).

## Read

- `areas/auctus/state.md` — north-star (qualified calls/wk) so the intel is read against Auctus's actual motion.
- `areas/auctus/spotter/memory.md` and recent `JARVIS/wiki/raw/agents/spotter/*.md` — so the scan tracks deltas, not the same standing facts every run.
- `JARVIS/wiki/index.md` and any candidate page on the named competitor — second brain first.

## Steps

1. Set the target. Default = the standing watch (Sureflow / Sean Purvis + this run's rotating peer). If Kenneth named a competitor or segment, scope to that and state it.
2. Dispatch the `spotter` subagent with the target, the prior-run memory for delta-tracking, and an instruction to dedup against the watchlist.
3. Spotter pulls live presence — offers, pricing, positioning, lead-gen motion, content cadence, proof — and sorts each finding into **threat / tactic-to-steal / market signal**.
4. Spotter writes one brief to `JARVIS/wiki/raw/agents/spotter/YYYY-MM-DD-<slug>.md`, feeding the Chairman's daily read.
5. Return inline: the sharpest threat, the single best tactic-to-steal Auctus could run this week, and the wiki path.

## Rules

- Internal-only. Spotter never contacts, DMs, or signs up under a competitor in a way that tips Auctus's hand — observation, not engagement.
- No fabricated pricing or claims — an unconfirmed number ships labeled "unconfirmed," not as fact.
- Don't re-log standing facts as new findings; track the change since last run.
- This is intel, not outreach — it does not generate leads (`/target`) or sequences (`/sequence`).
- If Spotter errors (rate limit / missing key), say which; don't fall back to main-thread guessing about a competitor.
