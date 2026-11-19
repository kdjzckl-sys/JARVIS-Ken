# Registers the daily career autopilot: OUTCRY-Career-Autopilot. NOT RUN BY ITS AUTHOR.
#
# Runs os/career/autopilot/run-autopilot.ps1 (live) every day at 10:40 local (ET): after
# JARVIS-Career-Sweep (06:30) and JARVIS-Agent-Hunter (08:00), inside the st-autosend send
# window. Each run: rebuilds the 30-day plan, pulls verified postings, assembles packets,
# writes the S&T email pack for the transport, submits what needs no account and no CAPTCHA,
# queues the rest in os/career/autopilot/queue/APPLY-QUEUE.md, adds STAR cards to belfort's
# deck, and dispatches hunter (packets) and extro (doors) via bin/agents/spawn.py.
#
# This task does NOT send email. Sending is the transport's own task (os/forge/st-autosend
# README, "Going live"), pointed EXPLICITLY at areas/network/outbox/career-autopilot/autopilot-queue.json
# (see os/forge/audits/2026-11-18-st-autosend-regate4.md for the remaining steps). Mirrors
# bin/career/install-sweep-cron.ps1.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File os\career\autopilot\install-autopilot-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName OUTCRY-Career-Autopilot -Confirm:$false
param([string]$At = "10:40")
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..\..").Path
$Runner   = Join-Path $RepoRoot "os\career\autopilot\run-autopilot.ps1"
if (-not (Test-Path $Runner)) { Write-Error "autopilot launcher not found: $Runner" }

$TaskName = "OUTCRY-Career-Autopilot"
$trigger  = New-ScheduledTaskTrigger -Daily -At $At
# Random delay so it never lands in the same second as another task (0xC0000142 wake cluster).
$trigger.RandomDelay = "PT4M"

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`" -Quiet" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun `
    -MultipleInstances IgnoreNew -RestartCount 1 -RestartInterval (New-TimeSpan -Minutes 30)
# Two spawned seats at 1500 s each plus the Class C pass.
$settings.ExecutionTimeLimit = "PT75M"

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -Principal $principal `
    -Description "Daily career autopilot (OUTCRY): 30-day S&T plan, verified postings -> packets, S&T email pack for st-autosend, no-account/no-CAPTCHA submits, one-click apply queue, STAR cards, hunter/extro dispatch. Sends nothing itself." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (daily @ {1}, WakeToRun={2})" -f $TaskName, $At, $info.Settings.WakeToRun) -ForegroundColor Green
Write-Host "Verify with: Get-ScheduledTask -TaskName $TaskName" -ForegroundColor DarkGray
