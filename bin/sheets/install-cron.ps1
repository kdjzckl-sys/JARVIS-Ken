# Registers the recruiting-sheet sync: JARVIS-Sheet-Sync.
#
# Runs bin/sheets/sync.mjs TWICE a day, and the two times are the design:
#
#   07:15  after JARVIS-Career-Sweep (06:30, $0, deterministic) and before
#          JARVIS-Agent-Hunter (08:00). The morning read - deadlines, days-left
#          and the action queue recomputed against today's date.
#   12:30  after the hunter (08:00) and extro (10:00) LLM passes have landed
#          their new roles and drafts. The catch-up.
#
# One run would have to pick between the two, and picking 07:15 alone means
# every person and posting sourced today reaches the sheet tomorrow. Both runs
# are Class C and cost nothing, so there is no reason to choose.
#
# Class C: $0, no keys, no model, cannot be budget-skipped.
#
# It pushes only. It never writes to areas/, never submits an application, and
# never sends a message.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\sheets\install-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName JARVIS-Sheet-Sync -Confirm:$false
param([string]$Morning = "07:15", [string]$Afternoon = "12:30")
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Runner   = Join-Path $RepoRoot "bin\sheets\sync.mjs"
if (-not (Test-Path $Runner)) { Write-Error "sync script not found: $Runner" }

$node = (Get-Command node -ErrorAction SilentlyContinue).Source
if (-not $node) { Write-Error "node not found on PATH" }

$TaskName = "JARVIS-Sheet-Sync"
# Random delay so neither run lands in the same second as another scheduled wake.
# See memory: overnight loops wake fix - 28 tasks, 4 seconds, all 0xC0000142.
$triggers = @(
    (New-ScheduledTaskTrigger -Daily -At $Morning),
    (New-ScheduledTaskTrigger -Daily -At $Afternoon)
)
foreach ($t in $triggers) { $t.RandomDelay = "PT3M" }

$action = New-ScheduledTaskAction `
    -Execute $node `
    -Argument "`"$Runner`"" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun `
    -MultipleInstances IgnoreNew -RestartCount 1 -RestartInterval (New-TimeSpan -Minutes 20)
$settings.ExecutionTimeLimit = "PT15M"

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $triggers `
    -Settings $settings -Principal $principal `
    -Description "Daily `$0 push of the recruiting projection (people, messages, applications, action queue, alumni) into the Google Sheet. Read-only over areas/. Never sends, never submits." | Out-Null

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (daily @ {1} and {2}, WakeToRun={3})" -f $TaskName, $Morning, $Afternoon, $info.Settings.WakeToRun) -ForegroundColor Green
Write-Host "Verify with: Get-ScheduledTask -TaskName $TaskName" -ForegroundColor DarkGray
Write-Host "A registry entry is inert until this runs - confirm the task exists, do not assume it." -ForegroundColor DarkGray
