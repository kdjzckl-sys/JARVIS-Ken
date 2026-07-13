# Registers the Auctus Pipeline V2 nightly refresh: JARVIS-Auctus-Boutique-Filter.
#
# Runs bin/loops/gates/boutique-queue.ps1 -Apply daily at 01:15 (before the
# 01:30 WOW chain + 02:00 goal-runner) -- re-derives independent-vs-corporate
# ownership tags and rewrites areas/auctus/lambo/cold-call-queue.csv so the
# dial sheet stays current as bmw adds/verifies leads through the day.
#
# The gate is deterministic + ZERO-TOKEN (no `claude` call) and only ever
# replaces the CSV atomically -- a tight nightly cadence is cheap and cannot
# corrupt deals.json (the engine treats it read-only). WakeToRun per the
# 2026-06-27 Modern-Standby wake fix. Idempotent registration.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-boutique-filter-cron.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-boutique-filter-cron.ps1 -At 01:15
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-boutique-filter-cron.ps1 -Uninstall
[CmdletBinding()]
param(
    [string]$At = "01:15",
    [switch]$Uninstall
)
$ErrorActionPreference = "Stop"
$TaskName = "JARVIS-Auctus-Boutique-Filter"

if ($Uninstall) {
    if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
        Write-Host "Unregistered $TaskName" -ForegroundColor Yellow
    } else {
        Write-Host "$TaskName not registered - nothing to do." -ForegroundColor DarkGray
    }
    return
}

# Repo root = two levels up from bin\loops\.
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$Gate     = Join-Path $RepoRoot "bin\loops\gates\boutique-queue.ps1"
if (-not (Test-Path $Gate)) { Write-Error "boutique gate not found: $Gate" }

$py = (Get-Command python -ErrorAction SilentlyContinue).Source
if (-not $py) { Write-Error "python not found on PATH - the engine is Python. Install it or add to PATH." }

$trigger = New-ScheduledTaskTrigger -Daily -At $At

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Gate`" -Apply" `
    -WorkingDirectory $RepoRoot

# StartWhenAvailable + WakeToRun so a missed fire (machine asleep) runs on wake.
# IgnoreNew so a slow run never stacks. 10-min cap - the run is ~1s, this is slack.
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun `
    -MultipleInstances IgnoreNew -RestartCount 1 -RestartInterval (New-TimeSpan -Minutes 5)
$settings.ExecutionTimeLimit = "PT10M"

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -Principal $principal `
    -Description "Auctus Pipeline V2: nightly boutique-filter refresh of the cold-call queue CSV. Deterministic, zero-token, deals.json read-only." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (daily @ {1}, WakeToRun={2})" -f $TaskName, $At, $info.Settings.WakeToRun) -ForegroundColor Green
Write-Host "  gate: $Gate -Apply"
Write-Host ""
Write-Host "Test it now:   Start-ScheduledTask -TaskName '$TaskName'"
Write-Host "Uninstall:     powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-boutique-filter-cron.ps1 -Uninstall"
