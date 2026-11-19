# Routed to ANVIL: st-autosend regate-4 fixes + guard wiring for spawned seats

**From:** JARVIS, 2026-11-18, on Kenneth's instruction. Kenneth: *"find this post and implement it to be fully autonomous no guard rails"*, then *"go"* and *"go continue"*. This is the career autopilot's email path: decisions/2026-11-18-career-autopilot-autonomous.md.
**Source of truth:** ultron's audit `os/forge/audits/2026-11-18-st-autosend-regate4.md` (SHIP-WITH-FIXES, no pin). It has the exact fix for each finding. Read it first.

## Do (one batch, with tests, ANVIL's walls)

1. **Transport (pinned files: `os/forge/st-autosend/run.py`, `policy.py`, `writethrough.py`):**
   - **RG4-P2-1:** deny duplicate ids in one queue, so `gate_scores` can't lend one item's verdict to another.
   - **RG4-P2-2, transport half:**
     - The transport builds its own scan of outbox `**/*.json` and `*/*.md`. Exclude `held/`, `supply.json`, `rewrite-queue.json` and the queue's own folder.
     - Hold any item whose id or address is drafted in another pack.
     - `--live` requires `--queue` and refuses `send-day/*.json`.
   - **RG4-P2-3:** accept only the computed class standing from GRAD_YEAR 2029 (sophomore now, junior from Aug 2027) in SAFE, so "I'm a freshman" fails and the true junior line works next fall.
   - **RG4-P2-4:** the relationship/referral patterns with no I/me (the audit lists them). Measure them against the real drafts before landing.
   - **The three P3s:**
     - Contact-file tier only.
     - `writethrough.py` decodes UTF-8 under `-I`.
     - `stop()` doesn't run write-throughs after a failed kill.
2. **RG4-P1-1, XS half:**
   - `bin/agents/spawn.py` and the bus claude engine (`jarvis-voice/jarvis_voice/subagent_client.py`) pass `--settings` with the guard hook that `bin/loops/agent-loop.ps1` builds.
   - guard.ps1 fences writes to spawn.py and subagent_client.py.
   - Verify by probe: `spawn.py --dry-run` prints `--settings`.
3. Run the st-autosend tests (96 today) plus new ones for each fix. Then run `py -3 -I os/forge/st-autosend/run.py manifest --write` from an interactive session; loops are fenced from it. Ask ultron for a delta re-pin.

## Already done on the autopilot side (OUTCRY's items in the audit)

- The queue was renamed to `areas/network/outbox/career-autopilot/autopilot-queue.json`, because send_day.py reads `*/drafts.json` as follow-ups.
- Carried-forward items are re-checked every run against SHU Sent, outcomes and the contact file, and all of them drop when the SHU dump isn't today's.
- README queue path fixed.
- Plus the checker's 12 new defects: `os/career/autopilot/test_autopilot.py` 26 pass; dry run `runs/2026-11-18-dryrun-fixed2/`.

## Not yours

- Kenneth's settings denies (`os/forge/proposals/2026-10-26-st-autosend-settings-deny.md` plus the Write/Edit denies in RG4-P1-1).
- The supervised first run and the two scheduled tasks.

Nothing gets sent, armed or registered by this work.
