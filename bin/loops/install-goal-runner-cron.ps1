# Registers the nightly goal-runner task: JARVIS-Goal-Runner.
#
# Fires the goal-runner LIVE overnight so each active goal in goals/ gets driven
# toward its gate while Kenneth sleeps. WakeToRun=$true is mandatory here - this is a
# Modern-Standby laptop and without it the task never fires (see the 2026-06-27 wake
# fix). Idempotent: re-running overwrites the registration.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-goal-runner-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName JARVIS-Goal-Runner -Confirm:$false
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Runner   = Join-Path $RepoRoot "bin\loops\goal-runner.ps1"
if (-not (Test-Path $Runner)) { Write-Error "goal-runner not found: $Runner" }

$TaskName = "JARVIS-Goal-Runner"
$At       = "02:00"   # after the autoresearch window opens, before the 05:00 Chairman

$trigger = New-ScheduledTaskTrigger -Daily -At $At

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`" -Live -Reap" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -WakeToRun `
    -MultipleInstances IgnoreNew `
    -RestartCount 1 `
    -RestartInterval (New-TimeSpan -Minutes 10)
# 3h -> 5h on 2026-10-28. The runner bounds DOLLARS per goal, not wall-clock: on 10-28 one
# slow iteration (131 min on a RAM-starved box) used up the 3h window, Task Scheduler killed
# the run (267014), and no goal after the first one ran. agent-loop.ps1 now allows 60 turns per
# iteration, so a night needs more headroom. 02:00 + 5h still ends before the day starts.
$settings.ExecutionTimeLimit = "PT5H"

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
    -Description "Nightly goal-runner - drives each active goal in goals/ toward its gate via agent-loop. Draft-only/internal; per-goal cost caps." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (daily @ {1}, WakeToRun={2})" -f $TaskName, $At, $info.Settings.WakeToRun) -ForegroundColor Green
