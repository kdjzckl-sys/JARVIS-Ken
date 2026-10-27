# RAM floor: the settings.json lines (Kenneth pastes; `.claude/settings.json` is outside ANVIL's walls)

Built 2026-10-27 on Kenneth's "yes build the RAM guard". Add this object to the `"PreToolUse"` array in `.claude/settings.json`, next to the existing `Bash|PowerShell` entry:

```json
      {
        "matcher": "Agent|Task|Workflow",
        "hooks": [
          {
            "type": "command",
            "command": "python -I -c \"import os,runpy,sys;p=os.path.join(os.environ.get('CLAUDE_PROJECT_DIR') or 'C:/Users/lionelke/Downloads/JARVIS','bin','agents','ram-floor.py');sys.exit(0) if not os.path.isfile(p) else runpy.run_path(p,run_name='__main__')\"",
            "timeout": 60
          }
        ]
      },
```

Verified 10-27, with that exact command string run through a shell the way Claude Code runs it (`scratchpad e8997397.../hook_cmd_probe.py`):
- Agent, Workflow and Task under the floor exit 2 and return the reason.
- Bash passes.
- Agent above the floor passes.
- A missing script exits 0, so it fails open.

`timeout` is 60 because the hook waits up to 45 s (`wait_s`) for RAM to clear before it refuses.

## What it does once pasted

- A new subagent or workflow launch is refused when free RAM stays under 1,500 MB for 45 s. Agents that are already running are never touched.
- The refusal tells the model not to retry in a loop.
- Every check goes to `runtime/ram-floor.log`. Running `py -3 -I bin/agents/ram-floor.py --report` gives the counts, plus how many launches came from inside a subagent or workflow (that's the open question in the proposal).
- `--check` prints free RAM against the floor.

## Already live without the paste

`bin/agents/_runner.ps1` (headless `claude -p` dispatches) now waits in its existing 15-minute admission loop while free RAM is under the floor. If it's still under the floor at the end, it defers with `status=deferred reason=ram_floor` in `runtime/agent-usage.log`, the same way as the existing `commit_pressure` deferral.

**Trade-off to know:** on a night like 10-26/27 (~1 GB free for hours), scheduled loops will defer instead of running. That's the point (a headless run is 300-550 MB the seats don't have), but it means a quiet loop overnight may be the floor, not a fault. Check `reason=ram_floor` before debugging the agent.

## What the hook covers (docs, code.claude.com/docs/en/hooks, read 10-27)

- **Agents launched by a subagent: covered.** The docs say "When a subagent calls a tool, tool events such as `PreToolUse` ... fire the same configured hooks as in the main conversation", and the input carries `agent_id`/`agent_type`. `--report` counts those.
- **`SubagentStart` can't block.** Exit 2 is shown to the user only, so PreToolUse on the launching tool is the right place to block, and the only one that can.
- **Agents a running workflow launches itself (`agent()` in the script): UNKNOWN.** The docs don't mention workflows, and those launches aren't tool calls by any session. **The test:** the first workflow run after the paste. A workflow of N agents that produces one `tool=Workflow` row and nothing per agent means the runtime launches bypass the hook. In that case only the in-script check (proposal option 2, `goals/` = JARVIS) covers them.

## Other launch paths, same floor (10-27)

- `route.py` (opens an OS seat) refused below 350 MB until 10-27. It now refuses below the floor: `fleet.seat_room()` gives 0 under 1,500, then one extra seat per 1,400 MB above it.
- `fleet.py` counts the room the same way.
- The keeper waits for the floor before reviving a seat. It used to wait for 550 MB.
- **Not covered:** `jarvis-voice`'s own `claude -p` dispatches. The draft is in `2026-10-27-jarvis-voice-ram-floor-patch.md`, and it's blocked on who owns that code.

## Turning it off / changing the number

The number is in `bin/agents/ram-floor.json` and is read by both the hook and the runner. `floor_mb: 0` disables both. Remove the settings block to drop the hook. Kill check 2026-11-10 (proposal `2026-10-27-fanout-ram-guard.md`).
