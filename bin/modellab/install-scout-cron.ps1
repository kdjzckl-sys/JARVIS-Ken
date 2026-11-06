# Registers the DAILY model scout: JARVIS-Modellab-Scout (bin/modellab/scout.ps1).
#
# Kenneth, 2026-11-06: "a feature where everyday you're updated on the best
# models (open source for the public)". Daily at 06:15, before the day's
# dispatches. Free endpoints only, ~1-3 min, read-only, never repins.
#
# It supersedes the weekly JARVIS-Modellab-PinCheck (same pin sweep, plus the
# cockpit routes and discovery), so that task is removed here to stop two
# alarms for one dead pin. Put it back with install-pin-check-cron.ps1.
#
# WakeToRun per the 2026-06-27 Modern-Standby fix. Idempotent.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\modellab\install-scout-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName JARVIS-Modellab-Scout -Confirm:$false
param([string]$At = "06:15")
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Runner   = Join-Path $RepoRoot "bin\modellab\scout.ps1"
if (-not (Test-Path $Runner)) { Write-Error "scout not found: $Runner" }

$TaskName = "JARVIS-Modellab-Scout"
$trigger  = New-ScheduledTaskTrigger -Daily -At $At

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`" -Quiet" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun `
    -MultipleInstances IgnoreNew -RestartCount 1 -RestartInterval (New-TimeSpan -Minutes 30)
$settings.ExecutionTimeLimit = "PT20M"

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -Principal $principal `
    -Description "Daily free-lane model scout: dead pins (fleet + cockpit), new models, open-weight leaderboard. Read-only; notes to inbox.md. Never repins." | Out-Null

$old = "JARVIS-Modellab-PinCheck"
if (Get-ScheduledTask -TaskName $old -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $old -Confirm:$false
    Write-Host "Removed the weekly $old (superseded by the daily scout)." -ForegroundColor DarkGray
}

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (daily @ {1}, WakeToRun={2})" -f $TaskName, $At, $info.Settings.WakeToRun) -ForegroundColor Green
