# Registers the recruiting-sheet sync: JARVIS-Sheet-Sync.
#
# Runs bin/sheets/sync.mjs daily at 07:15 - 45 minutes AFTER JARVIS-Career-Sweep
# (06:30) and 45 minutes BEFORE JARVIS-Agent-Hunter (08:00). That ordering is the
# whole point: the sweep refreshes the board deterministically first, so the sheet
# Kenneth opens over breakfast is built from today's data, not yesterday's.
#
# Class C: $0, no keys, no model, cannot be budget-skipped.
#
# It pushes only. It never writes to areas/, never submits an application, and
# never sends a message.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\sheets\install-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName JARVIS-Sheet-Sync -Confirm:$false
param([string]$At = "07:15")
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Runner   = Join-Path $RepoRoot "bin\sheets\sync.mjs"
if (-not (Test-Path $Runner)) { Write-Error "sync script not found: $Runner" }

$node = (Get-Command node -ErrorAction SilentlyContinue).Source
if (-not $node) { Write-Error "node not found on PATH" }

$TaskName = "JARVIS-Sheet-Sync"
$trigger  = New-ScheduledTaskTrigger -Daily -At $At
# Random delay so this never lands in the same second as another scheduled wake.
# See memory: overnight loops wake fix - 28 tasks, 4 seconds, all 0xC0000142.
$trigger.RandomDelay = "PT3M"

$action = New-ScheduledTaskAction `
    -Execute $node `
    -Argument "`"$Runner`"" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun `
    -MultipleInstances IgnoreNew -RestartCount 1 -RestartInterval (New-TimeSpan -Minutes 20)
$settings.ExecutionTimeLimit = "PT15M"

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -Principal $principal `
    -Description "Daily `$0 push of the recruiting projection (people, messages, applications, action queue, alumni) into the Google Sheet. Read-only over areas/. Never sends, never submits." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (daily @ {1}, WakeToRun={2})" -f $TaskName, $At, $info.Settings.WakeToRun) -ForegroundColor Green
Write-Host "Verify with: Get-ScheduledTask -TaskName $TaskName" -ForegroundColor DarkGray
Write-Host "A registry entry is inert until this runs - confirm the task exists, do not assume it." -ForegroundColor DarkGray
