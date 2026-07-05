# Registers the weekly self-improvement task: JARVIS-Content-Reflect.
#
# Runs reflect-content.ps1 Sunday 04:00 - after Sunday's 02:00 goal-runner has
# produced a fresh winning post, before the 05:00 Chairman and the /weekly review.
# Weekly (not nightly) on purpose: a lesson a day overfits; a weekly distillation
# of the week's best post keeps the ledger sharp. reflect.ps1 no-ops when there's
# nothing new, so this is safe to run often.
#
# WakeToRun=$true is mandatory (Modern-Standby laptop - see the 2026-06-27 wake fix).
# Idempotent: re-running overwrites the registration.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-reflect-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName JARVIS-Content-Reflect -Confirm:$false
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Driver   = Join-Path $RepoRoot "bin\loops\reflect-content.ps1"
if (-not (Test-Path $Driver)) { Write-Error "reflect-content not found: $Driver" }

$TaskName = "JARVIS-Content-Reflect"
$At       = "04:00"

$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At $At

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Driver`"" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -WakeToRun `
    -MultipleInstances IgnoreNew `
    -RestartCount 1 `
    -RestartInterval (New-TimeSpan -Minutes 10)
$settings.ExecutionTimeLimit = "PT1H"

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
    -Description "Weekly content self-improvement - distills winning eval-loop posts into agent lessons ledgers via reflect.ps1. Internal; no sends." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (Sunday @ {1}, WakeToRun={2})" -f $TaskName, $At, $info.Settings.WakeToRun) -ForegroundColor Green
