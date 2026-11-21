# Registers JARVIS-Auctus-Desk: os/auctus/outreach/morning.ps1, Monday-Friday at 07:00 (box clock = ET).
# Deterministic, zero-token. Drafts only: the run never sends, posts or connects anything.
# Interactive (logged-on user only), because Outlook COM needs Kenneth's session. Owned by the auctus OS.
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\auctus\outreach\install-task.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\auctus\outreach\install-task.ps1 -Uninstall
[CmdletBinding()]
param([string]$At = "07:00", [switch]$Uninstall)
$ErrorActionPreference = "Stop"
$TaskName = "JARVIS-Auctus-Desk"
if ($Uninstall) {
    if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false; Write-Host "Unregistered $TaskName"
    } else { Write-Host "$TaskName not registered - nothing to do." }
    return
}
$tz = (Get-TimeZone).Id
if ($tz -ne "Eastern Standard Time") { Write-Warning "Box timezone is '$tz', not Eastern: -At $At is local time." }
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..")).Path
$Run = Join-Path $RepoRoot "os\auctus\outreach\morning.ps1"
if (-not (Test-Path $Run)) { Write-Error "missing $Run" }
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday, Tuesday, Wednesday, Thursday, Friday -At $At
$action = New-ScheduledTaskAction -Execute "powershell.exe" `
    -Argument "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$Run`"" -WorkingDirectory $RepoRoot
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 20) -MultipleInstances IgnoreNew
$principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited
Register-ScheduledTask -TaskName $TaskName -Trigger $trigger -Action $action -Settings $settings -Principal $principal `
    -Description "Auctus outreach desk + follow-up drafts (TORQUE). Drafts only, never sends." -Force | Out-Null
Write-Host "Registered $TaskName (weekdays $At). Log: %LOCALAPPDATA%\jarvis\auctus-desk.log"
