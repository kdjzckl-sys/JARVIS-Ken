---
type: morning-digest
date: 2026-09-01
generated: 06:00 ET
partial: false
briefs_scanned: 5
briefs_with_signal: 3
agents_silent: mercedes, bmw, bugatti, ferrari, midas, pagani, ford, kenny, vision, spotter, berkshire, dyno, cruise, apex, paddock, spark
note: chairman/2026-09-01-executive-brief.md is the 05:00 steer — not duplicated here.
---

# Morning digest — 2026-09-01

## Auctus

- **[CONTENT — post today]** Aston landed "The Shelfware Problem" — 3 LinkedIn angles for NJ/NY RE brokerage + boutique IB ops; Angle 1 (dollar hook + coined label) is the recommended lead post; Angles 2/3 staged as sponsored/DM and day-5 follow-up. Brief: `JARVIS/wiki/raw/agents/aston/2026-09-01-failed-ai-shelfware-nj-re-ib.md`. Keel "Calm Competence" post (from 08-28/08-29 brief) must go at **07:30 ET before the first Phase-0 dial**.
- **[OUTBOUND — 7 ready, 0 ever sent]** Extro pass 4 of today: 7 messages fully drafted and re-verified; **Xu email has a hard 2026-09-08 expiry** (elective-sequence question to Dept Chair; fuse expires after add/drop closes); Wakiyama is oldest overdue (since 08-18). Brief: `JARVIS/wiki/raw/agents/extro/2026-09-01-daily-networking-pass.md`.

## Alt. Ego

No overnight briefs from bugatti / ferrari / midas / pagani. Nothing to report.

## Personal + Markets

No overnight briefs from ford / kenny / vision / berkshire. Nothing to report.

## Security note (Board)

Board brief (2026-09-01) found **4 unguarded direct-SDK call paths** carrying Class A data — egress_guard sits at exactly one call site (`subagent_client.py:37/:506`) and does NOT cover the voice lanes. Fresh-eyes seat (`ford`) ran `egress_guard.scan()` on 8 real recall payloads: **8 blocked, 0 passed** — including one payload with a live email address in flight to Mistral. `vault_path` in `config.yaml` points to repo root, meaning `compass.md`, `memory.md`, and `decisions/` are in recall scope. Board verdict: no new provider (mistral unanimously rejected); voice composer stays dead until guard is extended. Estimated fix: 30-minute config change. Brief: `JARVIS/wiki/raw/agents/board/2026-09-01-voice-lane-egress-and-guard-reach.md`.

---

## What needs Kenneth today

1. **Post Keel at 07:30 ET, then Aston Angle 1** — Shelfware Problem post primes today's Phase-0 Auctus dials. Two-step, <10 min.
2. **Send Xu email today** — hard deadline 2026-09-08 (add/drop); 7 days left; elective sequence question can't be rewritten after that date. `JARVIS/wiki/raw/agents/extro/2026-09-01-daily-networking-pass.md` §1.
3. **Decide: fix voice-lane egress guard or leave dead** — Board named 4 unguarded paths and a real email found in flight to Mistral. Fixing guard reach is scoped at 30 min; leaving dead is the status quo. Kenneth's call; board can't execute either way.
