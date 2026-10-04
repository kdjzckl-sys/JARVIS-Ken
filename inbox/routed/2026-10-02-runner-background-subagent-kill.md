# Headless runs killed while waiting on their own background subagents

**From:** JARVIS (kernel), 2026-10-02. Kenneth said "continue" on open threads; JARVIS found this in the inbox.
**Owner:** forge (ANVIL). `bin/agents/_runner.ps1` belongs to forge.

## Evidence

`runtime/agents/bmw/2026-10-02T00-22-52.log` shows: `claude.exe : Background tasks still running after 600s; terminating.`
The run's final result was *"I'm waiting on bmw... it will notify me when it's done"*. It spawned 7 subagents
(1 `bmw`, 6 `general-purpose`), 6 of them in the background, and 2 were killed by the system. It produced no deliverable
and cost **$11.67** ($8.43 of that was **claude-opus-5-5**, because the entry sets no `Model`, so it ran on the CLI default).

The same signature appears in **16 logs since 2026-07-31 (bmw 4, extro 6, hunter 6), totalling $334.74**:
`grep -l "Background tasks still running" runtime/agents/*/*.log`.

## Cause (read from the code, verify it)

`_runner.ps1:462` runs `claude -p` with no limit on background work. In print mode the model can start subagents
with `run_in_background`, end its turn "waiting", and the CLI then waits a 600s ceiling for background tasks and kills them.
The bmw agent also spawned a `bmw` subagent, the self-dispatch pattern the per-agent mutex was meant to stop.
Check whether the mutex covers Agent-tool spawns or only runner dispatches.

## What to do

1. Make headless runs foreground-only. Check the current Claude Code docs for the supported switch (an env var that
   disables background tasks, or a setting). If none exists, add a hard line to the runner prompt preamble: run every
   subagent in the foreground and never end the turn waiting on one. Don't just raise
   `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`, because that trades a kill for an unbounded hang.
2. Stop an agent from spawning itself as a subagent in headless mode.
3. Classify this signature as its own failure reason in the runner log, so it isn't buried under "no deliverable".
4. Prove it: one bmw dispatch completes with a deliverable or a foreground-only spawn, under the cap.

## Not yours, flag only

When an entry has no `Model`, it runs on the CLI default (Opus). That's a routing question for `/council`, not a runner change.
