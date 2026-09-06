# Registers the daily career sweep: JARVIS-Career-Sweep.
#
# Runs bin/career/sweep.ps1 every day at 06:30 - 90 minutes before JARVIS-Agent-Hunter
# (08:00), so hunter's LLM pass starts from areas/career/leads/latest.md instead of from
# zero. Class C: $0, no keys, cannot be budget-skipped. Never submits anything.
#
# Why it exists: the hunter LLM pass was budget-skipped on 4 of the 5 days before
# 2026-09-03 (shared $30 pool spent overnight). Sourcing that depends on a pass that does
# not run is not sourcing. Mirrors bin/modellab/install-pin-check-cron.ps1.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\career\install-sweep-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName JARVIS-Career-Sweep -Confirm:$false
param([string]$At = "06:30")
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Runner   = Join-Path $RepoRoot "bin\career\sweep.ps1"
if (-not (Test-Path $Runner)) { Write-Error "sweep launcher not found: $Runner" }

$TaskName = "JARVIS-Career-Sweep"
$trigger  = New-ScheduledTaskTrigger -Daily -At $At
# 4-minute random delay so it never lands in the same second as the other 06:30 tasks
# (the 0xC0000142 same-second wake cluster, memory: overnight loops wake fix).
$trigger.RandomDelay = "PT4M"

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`" -Quiet" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun `
    -MultipleInstances IgnoreNew -RestartCount 1 -RestartInterval (New-TimeSpan -Minutes 30)
$settings.ExecutionTimeLimit = "PT30M"

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -Principal $principal `
    -Description "Daily $0 career sweep: first-party board scan (net-new postings), apply-URL drift check, resume routing, review drafts. Writes areas/career/leads/latest.md. Never submits." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (daily @ {1}, WakeToRun={2})" -f $TaskName, $At, $info.Settings.WakeToRun) -ForegroundColor Green
Write-Host "Verify with: Get-ScheduledTask -TaskName $TaskName" -ForegroundColor DarkGray
