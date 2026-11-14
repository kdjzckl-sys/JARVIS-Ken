# Registers JARVIS-Auctus-Open-Today: daily 07:00 (box clock = ET) open-today ranking.
#
# Runs bin/loops/gates/open-today.ps1, which is deterministic and zero-token (no `claude` call):
# open_today.py -> hours.py --max 150 -> open_today.py. It writes areas/auctus/enrich/hours.json and
# areas/auctus/lambo/open-today.json and never touches deals.json. The cockpit (/pipeline, /dial)
# reads open-today.json only when its date is today in ET.
#
# Kenneth 2026-11-14: "keep this as a loop for the agents to do everyday"; install go in ANVIL's tab.
# NOT the bosch agent pass (an LLM loop): that one waits on a ratified routing workload.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-open-today-cron.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-open-today-cron.ps1 -At 07:00
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-open-today-cron.ps1 -Uninstall
[CmdletBinding()]
param(
    [string]$At = "07:00",
    [switch]$Uninstall
)
$ErrorActionPreference = "Stop"
$TaskName = "JARVIS-Auctus-Open-Today"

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

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$Gate     = Join-Path $RepoRoot "bin\loops\gates\open-today.ps1"
if (-not (Test-Path $Gate)) { Write-Error "gate not found: $Gate" }
foreach ($p in @("bin\enrich\hours.py", "bin\auctus\open_today.py")) {
    if (-not (Test-Path (Join-Path $RepoRoot $p))) { Write-Error "missing $p" }
}

$trigger = New-ScheduledTaskTrigger -Daily -At $At
$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Gate`"" `
    -WorkingDirectory $RepoRoot

# StartWhenAvailable + WakeToRun: a missed fire (box asleep) runs on wake. IgnoreNew: never stacks.
# 2 h cap: hours.py worst case is ~44 s a site (robots 8 s + 3 pages x 12 s), and it only adds coverage.
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun `
    -MultipleInstances IgnoreNew -RestartCount 1 -RestartInterval (New-TimeSpan -Minutes 5)
$settings.ExecutionTimeLimit = "PT2H"

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -Principal $principal `
    -Description "Auctus open-today ranking: open_today.py, hours.py --max 150, open_today.py. Deterministic, zero-token, deals.json read-only. Log: runtime\open-today.log" | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (daily @ {1}, WakeToRun={2})" -f $TaskName, $At, $info.Settings.WakeToRun) -ForegroundColor Green
Write-Host "  gate: $Gate"
Write-Host "Test it now:   Start-ScheduledTask -TaskName '$TaskName'"
