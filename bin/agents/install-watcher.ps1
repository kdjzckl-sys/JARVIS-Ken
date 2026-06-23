# Registers the Midas->Pagani brief watcher as a Scheduled Task that fires at
# user logon. Re-running this overwrites any prior registration (idempotent).
#
# This is the watcher that registry.ps1 (line 13-14) names as a TODO: pagani is
# event-triggered by a Midas brief landing, not by cron. midas-pagani-watcher.ps1
# polls JARVIS/wiki/raw/agents/midas/ and dispatches pagani once per fresh brief.
#
# Run:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/agents/install-watcher.ps1
#
# Uninstall:
#   Unregister-ScheduledTask -TaskName "JARVIS-Watcher-MidasPagani" -Confirm:$false

$ErrorActionPreference = "Stop"

$TaskName = "JARVIS-Watcher-MidasPagani"
$Script   = (Resolve-Path "$PSScriptRoot\midas-pagani-watcher.ps1").Path
$WorkDir  = Split-Path $Script -Parent

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Script`"" `
    -WorkingDirectory $WorkDir

$trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -RestartCount 3 `
    -RestartInterval (New-TimeSpan -Minutes 1)

# Task Scheduler's UnifiedSchedulingEngine enforces ExecutionTimeLimit=PT0S as a
# literal 0-second limit (killing the task with STATUS_CONTROL_C_EXIT on start)
# instead of "no limit." We use 999 hours -- effectively unbounded for any normal
# uptime, and dodges the PT0S bug. (Same as install-clipping-watcher.ps1.)
$settings.ExecutionTimeLimit = "PT999H"

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}

Register-ScheduledTask `
    -TaskName $TaskName `
    -Action $action `
    -Trigger $trigger `
    -Settings $settings `
    -Principal $principal `
    -Description "Watches JARVIS/wiki/raw/agents/midas/ for a fresh Midas brief and dispatches pagani once per brief (Canva design assets)." | Out-Null

Write-Host "Registered scheduled task '$TaskName' (logon trigger)."
Write-Host "Start it now with: Start-ScheduledTask -TaskName '$TaskName'"
