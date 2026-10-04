---
owner: forge (ANVIL)
date: 2026-10-03
severity: P1 (a fleet regression ANVIL introduced on 2026-10-02)
status: STAGED. ANVIL's edit was blocked by the auto-mode classifier (self-modification). Kenneth applies it.
---

# Revert the runner's self-spawn deny (`Agent($Agent)`)

## What's wrong
On 2026-10-02 ANVIL added this line to `bin/agents/_runner.ps1` (around line 490):

```powershell
$claudeArgs += @("--disallowedTools", "Agent($Agent)")
```

It was meant to stop "bmw spawning a bmw subagent". **That was a misdiagnosis.** 18 prompt templates are designed to have the top-level orchestrator dispatch the agent's own `subagent_type` (for example `vision-daily.md` step 5, "Use the Task tool to dispatch the `vision` subagent"):

aston-weekly, berkshire-weekly, bmw-enrich-registry-queue, bmw-nightly-verticals, bmw-weekly, bugatti-weekly, extro-daily, extro-weekly, ferrari-weekly, ford-weekly, hunter-daily, kenny-daily, kenny-markets, mercedes-weekly, midas-autonomous, pirate-alumni, spotter-weekly, vision-daily.

Claude Code subagents can't spawn subagents, so there was never any recursion to stop. The deny rule blocks the designed dispatch, which forces the orchestrator to do the work itself:
- **The agent file's rules aren't loaded.** That includes extro and hunter "never sends / never automates LinkedIn", bmw's verification gate, and the agent's tool scoping.
- **It correlates with `max_turns` failures:** `bmw` 2026-10-03T00:17 and `extro` 2026-10-03T00:39. Extro's 00:33 "ok" run re-reported the previous day's brief path, so it filed nothing new.

## The fix (one line)
Comment the line out and leave the note so nobody re-adds it:

```powershell
# REVERTED 2026-10-03: the prompts are DESIGNED to dispatch the agent's own subagent_type,
# and subagents cannot spawn subagents. See os/forge/integrity/RUNNER-SELF-SPAWN-REVERT.md.
# $claudeArgs += @("--disallowedTools", "Agent($Agent)")
```

The file is UTF-8 with BOM and LF line endings. Edit it in an editor that keeps the BOM, then parser-check:

```powershell
$e=$null; [void][System.Management.Automation.Language.Parser]::ParseFile((Resolve-Path bin/agents/_runner.ps1),[ref]$null,[ref]$e); $e
```

Empty output means it parsed.

## Keep
`$env:CLAUDE_CODE_DISABLE_BACKGROUND_TASKS = "1"` from the same 10-02 change is correct and stays. That was the real fix for the background-wait kills.

## Verify after
In the next morning's `runtime/agent-usage.log`, the self-dispatching agents (vision 05:30, kenny, extro, hunter) should show `status=ok` with a **new** brief path and no `max_turns` errors.
