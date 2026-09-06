# Registers the Alt. Ego reel re-render: JARVIS-Reels-Rerender.
#
# Two triggers a day, both in the only windows the scheduled fleet leaves free:
#
#   21:30  after JARVIS-EOD-Build-Loop (20:00), before the 00:00 autoresearch
#          cluster. The long window (~2.4h) and the one that does most of the work,
#          but only if Kenneth is not on the box -- the runner's memory gate will
#          stop rather than push a loaded machine over its commit limit.
#   03:45  after JARVIS-Reflect-All (03:30), before the 05:00 Chairman cluster.
#          Short (~70 min) but the box is reliably idle.
#
# The job is resumable and idempotent: it decides what is already done by probing
# each mp4's actual duration against the audit corpus, not by reading a ledger, so
# running it twice a day costs nothing and it converges over a night or two.
#
# WakeToRun per the 2026-06-27 Modern-Standby fix. MultipleInstances IgnoreNew
# because two concurrent renders is exactly what exhausted memory on 2026-09-05
# (the runner also holds a global mutex; this is the second lock).
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\reels\install-rerender-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName JARVIS-Reels-Rerender -Confirm:$false
param([string]$Evening = "21:30", [string]$Morning = "03:45")
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Runner   = Join-Path $RepoRoot "bin\reels\rerender-nightly.ps1"
if (-not (Test-Path $Runner)) { Write-Error "runner not found: $Runner" }

$TaskName = "JARVIS-Reels-Rerender"

$triggers = @(
    (New-ScheduledTaskTrigger -Daily -At $Evening),
    (New-ScheduledTaskTrigger -Daily -At $Morning)
)

$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`" -Quiet" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun `
    -MultipleInstances IgnoreNew -RestartCount 1 -RestartInterval (New-TimeSpan -Minutes 30)
$settings.ExecutionTimeLimit = "PT3H"   # the runner stops itself at its own window end well before this

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $triggers `
    -Settings $settings -Principal $principal `
    -Description "Re-render Alt. Ego reels whose burned-in outro predates the 2026-09-05 send-first spec pass. Memory-gated, resumable, verifies by mp4 duration. Renders and exports covers only; never posts." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (daily {1} and {2}, WakeToRun={3}, MultipleInstances={4})" -f `
    $TaskName, $Evening, $Morning, $info.Settings.WakeToRun, $info.Settings.MultipleInstances) -ForegroundColor Green
Write-Host "Verify with: Get-ScheduledTask -TaskName $TaskName" -ForegroundColor DarkGray
Write-Host "Log:         runtime\reels-rerender\nightly.log" -ForegroundColor DarkGray
