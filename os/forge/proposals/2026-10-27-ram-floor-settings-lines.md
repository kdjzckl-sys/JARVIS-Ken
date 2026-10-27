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

## Turning it off / changing the number

The number is in `bin/agents/ram-floor.json` and is read by both the hook and the runner. `floor_mb: 0` disables both. Remove the settings block to drop the hook. Kill check 2026-11-10 (proposal `2026-10-27-fanout-ram-guard.md`).
