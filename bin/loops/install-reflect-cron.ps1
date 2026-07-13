# Registers the NIGHTLY fleet-wide self-improvement task: JARVIS-Reflect-All.
#
# Runs reflect-all.ps1 daily at 03:30 - after the 02:00 goal-runner has produced
# the night's winning artifacts, before the 05:00 Chairman brief. reflect-all
# distills at most one new, deduped lesson per loop into that agent's ledger, which
# the loop reads before its NEXT run. That closes the compounding loop fleet-wide.
#
# Nightly (not weekly) is safe here BECAUSE reflect.ps1 is dedup + saturation-aware
# + capped: on a night with nothing new it writes nothing. So the ledger sharpens
# only when there's a genuinely new lesson - it can't overfit or bloat.
#
# WakeToRun=$true is mandatory (Modern-Standby laptop - see the 2026-06-27 wake fix)
# AND the machine must allow wake timers on AC (re-enabled 2026-07-08 after a
# regression to a 180s AC sleep silently killed every overnight fire).
# Idempotent: re-running overwrites the registration and retires the old weekly task.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-reflect-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName JARVIS-Reflect-All -Confirm:$false
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Driver   = Join-Path $RepoRoot "bin\loops\reflect-all.ps1"
if (-not (Test-Path $Driver)) { Write-Error "reflect-all not found: $Driver" }

# Retire the old weekly content-only task this supersedes.
if (Get-ScheduledTask -TaskName "JARVIS-Content-Reflect" -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName "JARVIS-Content-Reflect" -Confirm:$false
    Write-Host "Retired old JARVIS-Content-Reflect (superseded by nightly JARVIS-Reflect-All)." -ForegroundColor DarkYellow
}

$TaskName = "JARVIS-Reflect-All"
$At       = "03:30"

$trigger = New-ScheduledTaskTrigger -Daily -At $At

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
    -Description "Nightly fleet-wide self-improvement - distills each loop's winning artifact into that agent's lessons ledger via reflect-all.ps1. Internal; no sends." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (daily @ {1}, WakeToRun={2})" -f $TaskName, $At, $info.Settings.WakeToRun) -ForegroundColor Green
