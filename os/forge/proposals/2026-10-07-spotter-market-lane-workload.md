# Proposal (staged, NOT ratified): `agent:spotter-market` workload

**From:** ANVIL, 2026-10-07. Routed by TORQUE on Kenneth's instruction (`os/auctus/routed/2026-10-07-market-lane-schedule.md`).
**Owner OS:** auctus. **Operator:** spotter. **Needs:** a `/council` ratification (routing table) and one manifest line (auctus `os.json`). ANVIL is walled out of both.

Kenneth's words: "I want an agent to be learning about marketing ai consulting companies etc."

## What is built and waiting (forge paths, all fail-closed)

| file | what it does |
|---|---|
| `bin/agents/prompts/spotter-market.md` | Orchestrator prompt. Fills the last line of `os/auctus/inbound/market/lane-prompt.md` with the ET date, hands it to spotter verbatim (it's the cache prefix), then runs `market.py check` and confirms `patterns.jsonl` changed. Either check failing writes one line to `inbox.md`. |
| `bin/agents/market-check.ps1` | Class C watchdog on its own trigger. `market.py check` exit 1 (corpus > 21 days stale) writes one line to `inbox.md`. It runs separately because a run that never happened can't report itself. |
| `bin/agents/install-market-lane.ps1` | Registers both tasks. **Refuses (exit 3)** unless `routing/policy.json` carries `agent:spotter-market` with status `ratified` or `applied`. Dry run by default. Verified 2026-10-07: refuses, nothing registered. |
| `bin/agents/_runner.ps1` | New opt-in `-Model` flag. No existing task passes it, so nothing else moves. Without it, this lane would inherit the first spotter registry entry (`claude-sonnet-4-6`). |

## Proposed table entry (paste on ratification)

```json
"agent:spotter-market": {
  "type": "agent-task",
  "config": "bin/agents/install-market-lane.ps1 -> JARVIS-Agent-Spotter-Market (+ JARVIS-Check-Market-Lane, Class C)",
  "agent": "spotter",
  "class": "A",
  "class_reason": "Reads and writes Auctus files (inbound/market corpus, queue, reports). The research input is public web, but the run sits inside Auctus context. Default A; no revolver.",
  "current": { "model": "claude-sonnet-5", "maxTurns": 25, "maxInputTokens": 400000 },
  "route": "sonnet-5",
  "effort": "medium",
  "optimize": false,
  "rationale": "Production research under routing law (Sonnet 5). One firm per run, 2-8 rows. The model is pinned per-task with _runner.ps1 -Model. MaxTurns and the input cap are inherited from JARVIS-Agent-Spotter (first-match resolution), and a steady-state run fits them. The seed cost two passes (~290k subagent tokens) because it covered 12 firms.",
  "status": "ratified"
}
```

## Schedule: Wednesday, not Monday

The brief suggested Mon 06:30. **That collides.** `JARVIS-Agent-Spotter` already owns Mon 06:30 (verified in Task Scheduler, next run 2026-10-12 06:40). Its real finish times wander: the last six Monday fires logged at 09:59, 14:10, 12:05, 14:07, 19:14 and 14:11 (`runtime/agent-usage.log`), and completed runs took 13-27 min. A later slot on the same day doesn't fix that.

**The bigger risk is reliability, not collision.** Those six Monday fires broke down as 2 ok, 2 `api_unknown` errors, 1 `skipped reason=budget` (shared pool, $46.93 spent that day) and 1 `deferred reason=commit_pressure` (10-05). The market lane uses the same runner, so it inherits all four failure modes. That's why the Thursday watchdog exists, and why it measures the corpus age, not the run's own exit. Expect roughly 1 in 3 weeks to come back empty until those causes are fixed; the 21-day staleness line tolerates two misses in a row.

- `JARVIS-Agent-Spotter-Market`: **Wed 06:30** ±15 min, WakeToRun, StartWhenAvailable.
- `JARVIS-Check-Market-Lane`: **Thu 07:30** ±15 min. No model.

## Manifest line (auctus `os.json`, TORQUE or Kenneth)

Add the lane under auctus with `"operator": "spotter"`, pointing at `bin/agents/install-market-lane.ps1`. Then run `python os/registry.py check --strict`. If the registry wants a `loop:` key, not `agent:`, then routing wins: rename the manifest id, never the table key.

## Kill condition

**Kill condition:** three consecutive weekly runs ingest 0 rows (pages unreadable, queue exhausted with no sourceable buyer firm). Pause the lane with `install-market-lane.ps1 -Uninstall`.
**Kill check:** 2026-12-09

## Order of operations after ratification

1. `/council` ratifies the entry above into `routing/policy.json`.
2. The auctus manifest gets the lane line, and `registry.py check --strict` comes back clean.
3. `powershell -File bin/agents/install-market-lane.ps1` (dry run, should print "Ratified"), then `... -Apply`.
4. First live run Wed 2026-10-14. ANVIL reads `runtime/agent-usage.log` for `agent=spotter` and the staging file that afternoon.

## Found while doing this (not part of the ask)

- `JARVIS-Agent-Spotter` (the Monday competitive-intel run) **has no workload in `routing/policy.json` at all**, and its registry entry pins `claude-sonnet-4-6`, while the table moved production work to Sonnet 5. It's a live Class A lane running outside the routing table. It belongs in the same `/council` sitting.
- Nothing in this lane sends anything. spotter never contacts a firm, never logs in, and never scrapes LinkedIn behind a session.
