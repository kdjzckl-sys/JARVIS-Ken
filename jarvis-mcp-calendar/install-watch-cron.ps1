<#
.SYNOPSIS
  Register the calendar change-watcher as a Windows scheduled task.

.DESCRIPTION
  Runs `node watch.mjs` on an interval so calendar changes are noticed even when
  no Claude session is open. WITHOUT this, changes are still detected — but only
  at the moment something calls `calendar_changes`, so the ledger has gaps
  between sessions.

  Read-only against every provider. Writes only to the watch dir (outside the
  repo). Holds no credentials of its own.

  A REGISTRY ENTRY IS NOT A SCHEDULED TASK. This script is the install step;
  until it is run, nothing polls. Verify with:
      Get-ScheduledTask -TaskName 'JARVIS-CalendarWatch'

.PARAMETER Minutes
  Poll interval. Default 30. Going below ~15 buys nothing on ICS feeds: the
  freshness ceiling is the PUBLISHER's regeneration interval, not our polling.

.PARAMETER Remove
  Unregister the task.
#>
param(
    [int]$Minutes = 30,
    [switch]$Remove
)

$ErrorActionPreference = 'Stop'
$TaskName = 'JARVIS-CalendarWatch'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path

if ($Remove) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
    Write-Host "Removed scheduled task $TaskName."
    return
}

$node = (Get-Command node).Source
$action = New-ScheduledTaskAction -Execute $node -Argument 'watch.mjs' -WorkingDirectory $here

# RandomDelay does NOT cover catch-up starts after the box wakes — see
# project_overnight_loops_wake_fix. A read-only poll is cheap enough that a
# clustered catch-up run is harmless, but keep the jitter anyway.
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) `
    -RepetitionInterval (New-TimeSpan -Minutes $Minutes)
$trigger.Repetition.Duration = 'P365D'

$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable `
    -DontStopIfGoingOnBatteries -AllowStartIfOnBatteries `
    -RandomDelay (New-TimeSpan -Minutes 2) `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 10)

Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -Description "Poll every calendar account and record what changed (JARVIS calendar MCP)." -Force | Out-Null

Write-Host "Registered $TaskName — every $Minutes min."
Write-Host "Verify:  Get-ScheduledTask -TaskName '$TaskName'"
Write-Host "History: node watch.mjs --log"
