# Registers the EVENING goal-drive task: JARVIS-EOD-Build-Loop.
#
# Second bounded crank of the day on every active goal, complementing the 02:00
# JARVIS-Goal-Runner. goal-runner caps each goal at MaxItersPerGoal per invocation,
# so a single nightly pass is a slow crank on a long build goal - unfinished work
# just waits ~24h. Two passes roughly doubles throughput toward "finishes without
# supervision", bounded by tighter caps (6 iters / $5 vs the nightly 8 / $8) and a
# single-flight lock inside the script.
#
# WHY THIS EXISTS: the task of this name was originally a one-day construct with a
# trigger that expired 2026-07-05 and was never renewed. It last fired that day and
# then sat "Ready" with no next-run time for three weeks - looking healthy, doing
# nothing. This installer gives it a real recurring trigger.
#
# WakeToRun=$true is mandatory - Modern-Standby laptop, see the 2026-06-27 wake fix.
# Idempotent: re-running overwrites the registration.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-evening-drive-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName JARVIS-EOD-Build-Loop -Confirm:$false
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Runner   = Join-Path $RepoRoot "bin\loops\eod-build-loop.ps1"
if (-not (Test-Path $Runner)) { Write-Error "eod-build-loop not found: $Runner" }

$TaskName = "JARVIS-EOD-Build-Loop"
$At       = "20:00"   # evening pass; the nightly runner takes over at 02:00

$trigger = New-ScheduledTaskTrigger -Daily -At $At

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`"" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -WakeToRun `
    -MultipleInstances IgnoreNew `
    -RestartCount 1 `
    -RestartInterval (New-TimeSpan -Minutes 10)
$settings.ExecutionTimeLimit = "PT3H"   # matches the script's own 3h stale-lock horizon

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
    -Description "Evening goal-drive - second bounded pass over every active goal in goals/. Draft-only/internal; per-goal cost caps." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (daily @ {1}, WakeToRun={2})" -f $TaskName, $At, $info.Settings.WakeToRun) -ForegroundColor Green
