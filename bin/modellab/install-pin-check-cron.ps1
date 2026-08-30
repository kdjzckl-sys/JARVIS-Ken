# Registers the weekly fleet model pin check: JARVIS-Modellab-PinCheck.
#
# Runs bin/modellab/pin-check.ps1 every Monday at 06:30 - before the day's
# dispatches, after the overnight loops have finished. Free, read-only, ~40s.
#
# Why it exists: a dead model pin is silent. NVIDIA EOL'd the id eight Hermes
# seats used on 2026-08-26 and it was found on 2026-08-30, by a human noticing
# an agent had gone quiet. This is the alarm that should have gone off.
#
# WakeToRun per the 2026-06-27 Modern-Standby fix. Idempotent.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\modellab\install-pin-check-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName JARVIS-Modellab-PinCheck -Confirm:$false
param([string]$At = "06:30", [string]$Day = "Monday")
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Runner   = Join-Path $RepoRoot "bin\modellab\pin-check.ps1"
if (-not (Test-Path $Runner)) { Write-Error "pin-check not found: $Runner" }

$TaskName = "JARVIS-Modellab-PinCheck"
$trigger  = New-ScheduledTaskTrigger -Weekly -DaysOfWeek $Day -At $At

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`" -Quiet" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun `
    -MultipleInstances IgnoreNew -RestartCount 1 -RestartInterval (New-TimeSpan -Minutes 30)
$settings.ExecutionTimeLimit = "PT20M"   # a full pin sweep is under a minute; 20m is slack, not a budget

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -Principal $principal `
    -Description "Weekly liveness check on every Hermes model pin. Read-only; notes dead pins to inbox.md. Never repins." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  ({1} @ {2}, WakeToRun={3})" -f $TaskName, $Day, $At, $info.Settings.WakeToRun) -ForegroundColor Green
Write-Host "Verify with: Get-ScheduledTask -TaskName $TaskName" -ForegroundColor DarkGray
