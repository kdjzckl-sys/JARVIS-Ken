# Registers JARVIS-Auctus-Call-Prep: os/auctus/dial/morning.ps1 daily at 07:20, repeating every 5 h to
# 17:20 (box clock = ET). Deterministic, zero-token: no `claude` call anywhere in it.
#
# 07:20 = after JARVIS-Auctus-Open-Today (07:00), so the DM-first sheet sees today's open hours.
# 12:20 / 17:20 = catch notes the save and dial hooks missed, and save drafts staged while Outlook was shut.
#
# Kenneth 2026-11-16: "these should be tasks that run every single day in the morning, or they should
# be autonomous." Owned by the auctus OS (os/auctus/os.json scheduled_tasks).
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\auctus\dial\install-cron.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\auctus\dial\install-cron.ps1 -At 07:20
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\auctus\dial\install-cron.ps1 -Uninstall
[CmdletBinding()]
param(
    [string]$At = "07:20",
    [switch]$Uninstall
)
$ErrorActionPreference = "Stop"
$TaskName = "JARVIS-Auctus-Call-Prep"

if ($Uninstall) {
    if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
        Write-Host "Unregistered $TaskName" -ForegroundColor Yellow
    } else {
        Write-Host "$TaskName not registered - nothing to do." -ForegroundColor DarkGray
    }
    return
}

$tz = (Get-TimeZone).Id
if ($tz -ne "Eastern Standard Time") { Write-Warning "Box timezone is '$tz', not Eastern: -At $At is local time, not ET." }

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..")).Path
$Gate = Join-Path $RepoRoot "os\auctus\dial\morning.ps1"
foreach ($p in @($Gate, (Join-Path $RepoRoot "os\auctus\outbound\email-them\build.py"), (Join-Path $RepoRoot "bin\trainer\mine.py"))) {
    if (-not (Test-Path $p)) { Write-Error "missing $p" }
}

$trigger = New-ScheduledTaskTrigger -Daily -At $At
$trigger.Repetition = (New-ScheduledTaskTrigger -Once -At $At -RepetitionInterval (New-TimeSpan -Hours 5) -RepetitionDuration (New-TimeSpan -Hours 10 -Minutes 5)).Repetition
$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Gate`"" `
    -WorkingDirectory $RepoRoot

# StartWhenAvailable + WakeToRun: a missed fire (box asleep) runs on wake. IgnoreNew: never stacks.
# Interactive principal: the Outlook COM draft step needs the logged-on desktop session.
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun `
    -MultipleInstances IgnoreNew -RestartCount 1 -RestartInterval (New-TimeSpan -Minutes 5)
$settings.ExecutionTimeLimit = "PT30M"

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -Principal $principal `
    -Description "Auctus call prep: note-actions sweep, email-them drafts (never sends), call-tape refresh, DM-first call sheet. Zero-token. Log: runtime\auctus-call-prep.log" | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (daily @ {1}, every 5h to 17:20, WakeToRun={2})" -f $TaskName, $At, $info.Settings.WakeToRun) -ForegroundColor Green
Write-Host "  gate: $Gate"
Write-Host "Test it now:   Start-ScheduledTask -TaskName '$TaskName'"
