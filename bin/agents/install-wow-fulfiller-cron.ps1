# Registers the WOW multi-tenant lead fulfiller: WOW-Lead-Fulfiller.
#
# Runs bin/agents/wow-fulfiller.ps1 every 10 minutes (daytime queue latency),
# draining pending lead_requests + running standing auto-growth. WakeToRun per
# the 2026-06-27 Modern-Standby fix. Idempotent.
#
# Deliberately SEPARATE from WOW-Nightly (01:30): the nightly chain ingests web
# content to grow the master pool; the fulfiller must NEVER share a process with
# web-sourced text while holding the service-role key (lethal-trifecta hygiene).
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\agents\install-wow-fulfiller-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName WOW-Lead-Fulfiller -Confirm:$false
param([int]$EveryMinutes = 10)
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Runner   = Join-Path $RepoRoot "bin\agents\wow-fulfiller.ps1"
if (-not (Test-Path $Runner)) { Write-Error "wow-fulfiller not found: $Runner" }

$TaskName = "WOW-Lead-Fulfiller"

# Daily anchor + repeat all day, so it fires roughly every $EveryMinutes minutes.
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).Date.AddMinutes(1) `
    -RepetitionInterval (New-TimeSpan -Minutes $EveryMinutes) `
    -RepetitionDuration ([TimeSpan]::FromDays(1))

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`"" `
    -WorkingDirectory $RepoRoot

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
    -Description "WOW multi-tenant lead fulfiller: drain lead_requests + auto-grow active users. Service-role, no web ingestion." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (every {1} min, WakeToRun={2})" -f $TaskName, $EveryMinutes, $info.Settings.WakeToRun) -ForegroundColor Green
