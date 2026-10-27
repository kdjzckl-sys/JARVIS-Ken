# Proposal: a RAM floor on agent fan-out. Staged 2026-10-27 by ANVIL.

> **BUILT 2026-10-27 on Kenneth's yes.** Options 1 + 3: `bin/agents/ram-floor.py` + `ram-floor.json`, `_runner.ps1` admission gate, tests `bin/tests/test_ram_floor.py` (14). The hook goes live when Kenneth pastes `2026-10-27-ram-floor-settings-lines.md`. Option 2 (workflow-internal check) waits on the probe.

## What happened

On 10-27, between 00:04 and 04:32, one `/goals` workflow launched 223 agents on a box that already had about 1 GB free. Claude Code's low-memory reaper then killed every interactive seat and tab: 4 seats (ANVIL, OUTCRY, PRISM, TORQUE) and 4 tabs. ANVIL's U10 probe batch died mid-run after 6 of 58 cases. Nothing revived them, because the keeper tick was never installed (that's a separate fix, and the install is Kenneth's). The workflow was the newest, least important load, and it ran to completion. The seats were the oldest and most important, and they died.

Measured inputs: a seat costs about 1.4 GB at start and holds 400-550 MB after that (keeper `REVIVE_MB` = 550). The box has 15.4 GB of RAM, and commit sat at 27.2/28.4 GB on 10-27 at 13:00.

## The rule

A new agent does not launch when free physical RAM is below the floor. It waits, or the launch fails with a plain message. Agents that are already running are never killed. Proposed floor: **1,500 MB free**, so that one seat start (~1.4 GB) still fits after the launch.

## Where it can be enforced (ordered by what it actually covers)

1. **PreToolUse hook on `Agent|Workflow`** (`.claude/settings.json`, a Kenneth-owned file; ANVIL drafts the lines). It runs a 20-line script, `bin/agents/ram-floor.py` (ANVIL-owned), which calls `GlobalMemoryStatusEx`. Under the floor it prints the reason to stderr and exits 2. This covers a seat or a tab starting a subagent or a workflow. **Unknown, and it must be probed before it's trusted:** whether agents spawned *inside* a running workflow pass through PreToolUse. If they don't, this blocks the 223-agent launch only at the start, which is still most of the 10-27 failure, since the box was at ~1 GB at 00:04.
2. **Workflow scripts themselves.** `/goals` and every saved workflow call a `ramFloor()` check before each `agent()` batch and wait in a loop until the floor clears. This catches mid-run growth. It costs one edit per workflow, and `goals/` belongs to the kernel, so JARVIS makes that edit.
3. **`_runner.ps1` (headless `claude -p` dispatches).** The same check goes before each spawn, with a `ram_floor` skip reason written to the ledger. ANVIL owns this file.

Recommendation: build 1 and 3 now (both are cheap and Class C), probe whether workflow-internal spawns hit the hook, and only ask JARVIS for 2 if the probe says they don't.

## Kill condition

If the hook refuses an agent launch while free RAM was in fact >= 1.5 GB (a false refusal, checked against the `ram_floor` lines in `runtime/ram-floor.log`) more than 3 times in 14 days, or if any seat is reaped while the guard is on, the floor number is wrong. Re-measure it; don't just raise it. **Kill check: 2026-11-10.**

## Needs from Kenneth

A yes or no on building it. If yes, he pastes the two `.claude/settings.json` hook lines, which ANVIL will draft, because settings.json is outside ANVIL's walls.
