# Registers JARVIS-Goal-Watch: bin\loops\goal-watch.ps1 -Live every 60 minutes.
#
# Refuses (exit 3) until bin\loops\goal-watch.json carries ratified_by_kenneth=true
# AND a numeric dailyGoalLoopCapUsd. The cap is a spend decision (Kenneth's); goal
# loops are not on the $30/day shared pool, so without it nothing bounds the day.
#
# No WakeToRun on purpose: an hourly task that wakes a Modern-Standby laptop 24x a
# night would drain the battery for goals the 02:00 JARVIS-Goal-Runner pass (which
# DOES wake) already covers. Missed ticks are simply skipped. Keep the nightly task.
# Idempotent: re-running overwrites the registration.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-goal-watch-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName JARVIS-Goal-Watch -Confirm:$false
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Watcher  = Join-Path $RepoRoot "bin\loops\goal-watch.ps1"
$Config   = Join-Path $RepoRoot "bin\loops\goal-watch.json"
if (-not (Test-Path $Watcher)) { Write-Host "goal-watch.ps1 not found: $Watcher"; exit 2 }

$cfg = Get-Content $Config -Raw | ConvertFrom-Json
if (($cfg.ratified_by_kenneth -ne $true) -or ($null -eq $cfg.dailyGoalLoopCapUsd)) {
    Write-Host ("REFUSED: {0} needs ratified_by_kenneth=true and a dailyGoalLoopCapUsd (now: ratified={1}, cap={2}). Nothing registered." -f `
        $Config, $cfg.ratified_by_kenneth, $(if ($null -eq $cfg.dailyGoalLoopCapUsd) { 'null' } else { $cfg.dailyGoalLoopCapUsd }))
    exit 3
}

$TaskName = "JARVIS-Goal-Watch"
# Start on the next whole hour, repeat hourly, indefinitely.
$start   = (Get-Date).Date.AddHours((Get-Date).Hour + 1).AddMinutes(7)   # :07 keeps clear of :00 task pile-ups
$trigger = New-ScheduledTaskTrigger -Once -At $start -RepetitionInterval (New-TimeSpan -Hours 1)

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Watcher`" -Live" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -MultipleInstances IgnoreNew
$settings.ExecutionTimeLimit = "PT4H"

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger -Settings $settings -Principal $principal `
    -Description ("Hourly goal gate watcher - drives a SHORT active goal via goal-runner -Only; green goals cost 0. Cap `${0}/day goal-loop spend. Draft-only/internal." -f $cfg.dailyGoalLoopCapUsd) | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0} (hourly from {1:HH:mm}, WakeToRun={2}, cap `${3}/day)" -f $TaskName, $start, $info.Settings.WakeToRun, $cfg.dailyGoalLoopCapUsd) -ForegroundColor Green
