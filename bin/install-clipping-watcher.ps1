# Registers the clipping watcher as a Scheduled Task that fires at user logon.
# Re-running this overwrites any prior registration.
#
# Run:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/install-clipping-watcher.ps1
#
# Uninstall:
#   Unregister-ScheduledTask -TaskName "JARVIS-ClippingWatcher" -Confirm:$false

$ErrorActionPreference = "Stop"

$TaskName  = "JARVIS-ClippingWatcher"
$Script    = (Resolve-Path "$PSScriptRoot\clipping-watcher.ps1").Path
$WorkDir   = Split-Path $Script -Parent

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

# Task Scheduler's UnifiedSchedulingEngine enforces ExecutionTimeLimit=PT0S as
# a literal 0-second limit (killing the task with STATUS_CONTROL_C_EXIT on
# start) instead of "no limit." Set the XML value directly to PT0S only after
# also setting the no-stop semantics, OR just leave the default (72h) and
# rely on the logon trigger to restart it. We use 999 hours -- effectively
# unbounded for any normal uptime, and dodges the PT0S bug.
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
    -Description "Watches JARVIS/wiki/raw/web/ for new clippings and drafts ingest briefs." | Out-Null

Write-Host "Registered scheduled task '$TaskName' (logon trigger)."
Write-Host "Start it now with: Start-ScheduledTask -TaskName '$TaskName'"
