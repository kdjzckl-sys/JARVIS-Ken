# Registers JARVIS-Auctus-ReviewMine: os/auctus/reviewmine/weekly.ps1 every Monday at 06:30 (box clock = ET).
# Deterministic, zero-token: no `claude` call anywhere in it. STAGE ONLY: never promotes into bmw's folder.
#
# 06:30 Monday = the week's review diagnoses are on disk before JARVIS-Auctus-Open-Today (07:00) and
# JARVIS-Auctus-Call-Prep (07:20). Owned by the auctus OS (os/auctus/os.json scheduled_tasks).
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\auctus\reviewmine\install-task.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\auctus\reviewmine\install-task.ps1 -At 06:30
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\auctus\reviewmine\install-task.ps1 -Uninstall
[CmdletBinding()]
param(
    [string]$At = "06:30",
    [switch]$Uninstall
)
$ErrorActionPreference = "Stop"
$TaskName = "JARVIS-Auctus-ReviewMine"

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
$Gate = Join-Path $RepoRoot "os\auctus\reviewmine\weekly.ps1"
foreach ($p in @($Gate, (Join-Path $RepoRoot "os\auctus\reviewmine\run.py"), (Join-Path $RepoRoot "os\auctus\reviewmine\targets.json"))) {
    if (-not (Test-Path $p)) { Write-Error "missing $p" }
}

$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday -At $At
$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Gate`"" `
    -WorkingDirectory $RepoRoot

# StartWhenAvailable + WakeToRun: a missed fire (box asleep) runs on wake. IgnoreNew: never stacks.
# No restart on failure: a run stopped by Google's sign-in wall must not retry into the same wall.
# 2 h limit: 3 targets x ~5 min plus 4-min gaps between them is ~25 min; the rest is headroom.
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun `
    -MultipleInstances IgnoreNew
$settings.ExecutionTimeLimit = "PT2H"

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -Principal $principal `
    -Description "Auctus review miner: Google Maps lowest-rated reviews -> four-leak diagnosis + CSLB owner (CA). STAGE ONLY, never promotes. Zero-token. Log: %LOCALAPPDATA%\jarvis\reviewmine\run.log" | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName | Get-ScheduledTaskInfo
Write-Host ("Registered {0}  (Mondays @ {1}, next run {2})" -f $TaskName, $At, $info.NextRunTime) -ForegroundColor Green
Write-Host "  gate: $Gate"
Write-Host "Test it now:   Start-ScheduledTask -TaskName '$TaskName'"
