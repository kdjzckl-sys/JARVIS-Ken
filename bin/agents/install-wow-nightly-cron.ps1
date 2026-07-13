# Registers the WOW Brand nightly chain: WOW-Nightly.
#
# Runs bin/agents/wow-nightly.ps1 daily at 01:30 (before the 02:00 goal-runner) —
# source (NY, NEW) -> merge -> package -> load to Supabase -> report. WakeToRun per the
# 2026-06-27 Modern-Standby fix. Idempotent.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\agents\install-wow-nightly-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName WOW-Nightly -Confirm:$false
param([string]$At = "01:30")
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Runner   = Join-Path $RepoRoot "bin\agents\wow-nightly.ps1"
if (-not (Test-Path $Runner)) { Write-Error "wow-nightly not found: $Runner" }

$TaskName = "WOW-Nightly"
$trigger  = New-ScheduledTaskTrigger -Daily -At $At

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`"" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun `
    -MultipleInstances IgnoreNew -RestartCount 1 -RestartInterval (New-TimeSpan -Minutes 15)
$settings.ExecutionTimeLimit = "PT4H"   # 6 headless agent runs + deterministic steps

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -Principal $principal `
    -Description "WOW Brand nightly chain: source NY (new) -> merge -> package -> load Supabase -> report. Draft-only." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (daily @ {1}, WakeToRun={2})" -f $TaskName, $At, $info.Settings.WakeToRun) -ForegroundColor Green
