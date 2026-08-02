# Registers the hourly process reaper: JARVIS-Agent-Reaper.
#
# WHY THIS EXISTS (2026-07-30): nine `claude` processes from the previous day were
# still alive at 19-24h old, each holding ~700MB, pushing commit charge past 95% and
# starving the fleet that was trying to start. Fleet agents carry ExecutionTimeLimit
# PT4H, so anything older is definitionally orphaned - nothing legitimate outlives it.
#
# WakeToRun=$true is mandatory. Registered without it on 2026-07-30, the reaper was 1
# of only 4 fleet tasks that would not wake this Modern-Standby laptop while 43
# agent-SPAWNING tasks would. The janitor slept while the mess accumulated: the hourly
# trigger managed 7/9/3/2 runs on 07-30..08-02 instead of ~24, and the 08-02 14:09 run
# woke to six strays aged 17-19h holding 4GB. See the 2026-06-27 wake fix.
#
# Runs hourly rather than nightly on purpose - memory pressure is a same-day problem,
# and a nightly sweep would let the box thrash all afternoon.
#
# Idempotent: re-running overwrites the registration.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-reaper-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName JARVIS-Agent-Reaper -Confirm:$false
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Reaper   = Join-Path $RepoRoot "bin\loops\agent-reaper.ps1"
if (-not (Test-Path $Reaper)) { Write-Error "agent-reaper not found: $Reaper" }

$TaskName = "JARVIS-Agent-Reaper"

# Start a few minutes off the hour so the reaper is not competing with the :00
# dispatches it exists to protect.
#
# RandomDelay is set HERE rather than left to apply-jitter.ps1: that script owns
# the invariant and would heal a drop within one watchdog tick, but re-registering
# REPLACES trigger settings, so owning it in the installer closes the window
# entirely. PT15M matches apply-jitter's default, so it sees a delay already
# present and leaves this trigger alone.
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).Date.AddMinutes(17) `
    -RepetitionInterval (New-TimeSpan -Hours 1)
$trigger.RandomDelay = "PT15M"

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Reaper`"" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -WakeToRun `
    -MultipleInstances IgnoreNew
$settings.ExecutionTimeLimit = "PT10M"   # a sweep that runs longer than this is stuck

$principal = New-ScheduledTaskPrincipal `
    -UserId $env:USERNAME `
    -LogonType Interactive `
    -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask `
    -TaskName $TaskName `
    -Action $action `
    -Trigger $trigger `
    -Settings $settings `
    -Principal $principal `
    -Description "Hourly reaper - kills orphaned claude/fleet processes past their PT4H allowance before they starve the box. Never kills its own ancestor chain." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (hourly, WakeToRun={1}, limit={2})" -f `
    $TaskName, $info.Settings.WakeToRun, $info.Settings.ExecutionTimeLimit) -ForegroundColor Green
