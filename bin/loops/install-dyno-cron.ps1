# Registers a 24/7 Windows Scheduled Task that runs the dyno outbound dry-run on
# a repeating interval, all day. Keeps areas/auctus/bmw/outbound.json (the
# Outbound panel's data source) fresh as the pipeline board changes.
#
# The dry-run is deterministic + zero-token (no `claude` call) and only rewrites
# outbound.json when the routing actually changed, so a tight 24/7 cadence is
# cheap and won't churn git.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-dyno-cron.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-dyno-cron.ps1 -IntervalMinutes 15
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-dyno-cron.ps1 -Uninstall

[CmdletBinding()]
param(
    [int]$IntervalMinutes = 30,
    [switch]$Uninstall
)

$ErrorActionPreference = "Stop"
$TaskName = "JARVIS-Dyno-Outbound"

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
$Script   = Join-Path $RepoRoot "jarvis-ui\apps\web\scripts\dyno-dryrun.mjs"
$WorkDir  = Join-Path $RepoRoot "jarvis-ui\apps\web"
# The task runs the WRAPPER, not the node script directly: outbound.json is a
# snapshot that each refresh destroys, so ground-truth capture has to run in the
# same cycle, immediately after. See bin/loops/dyno-pass.ps1.
$Wrapper  = Join-Path $RepoRoot "bin\loops\dyno-pass.ps1"

if (-not (Test-Path $Script))  { Write-Error "dyno dry-run script not found: $Script" }
if (-not (Test-Path $Wrapper)) { Write-Error "dyno pass wrapper not found: $Wrapper" }

$node = (Get-Command node -ErrorAction SilentlyContinue).Source
if (-not $node) { Write-Error "node not found on PATH - install Node.js or add it to PATH." }

# Daily trigger at 00:00 carrying a repetition block: re-fire every
# $IntervalMinutes for 24h. This is the same "247" shape install-cron.ps1 uses
# for the autoresearch loop, so dyno re-runs around the clock.
$startAt  = "00:00"
$trigger  = New-ScheduledTaskTrigger -Daily -At $startAt
$trigger.Repetition = (New-ScheduledTaskTrigger -Once -At $startAt `
    -RepetitionInterval (New-TimeSpan -Minutes $IntervalMinutes) `
    -RepetitionDuration (New-TimeSpan -Hours 24)).Repetition

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$Wrapper`"" `
    -WorkingDirectory $RepoRoot

# IgnoreNew so a slow run never stacks; StartWhenAvailable so a missed fire
# (machine asleep) runs on wake. 10-min cap - the run is ~1s, this is slack.
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -MultipleInstances IgnoreNew `
    -RestartCount 1 `
    -RestartInterval (New-TimeSpan -Minutes 5)
$settings.ExecutionTimeLimit = "PT10M"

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
    -Description "Dyno outbound pass - refreshes areas/auctus/bmw/outbound.json then mirrors each verdict into the dyno ground-truth store, every $IntervalMinutes min, 24/7. Deterministic, zero-token, writes only on change." | Out-Null

Write-Host "Registered $TaskName  (every $IntervalMinutes min, 24/7 from $startAt)" -ForegroundColor Green
Write-Host "  wrapper: $Wrapper"
Write-Host "  node:    $node"
Write-Host "  script:  $Script"
Write-Host ""
Write-Host "Test it now:   Start-ScheduledTask -TaskName '$TaskName'"
Write-Host "Uninstall:     powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-dyno-cron.ps1 -Uninstall"
