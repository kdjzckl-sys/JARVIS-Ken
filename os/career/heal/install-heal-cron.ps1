# Registers OUTCRY-Career-Heal: the career OS self-healing loop, twice a day. NOT RUN BY ITS AUTHOR:
# Kenneth runs this himself (that is his approval of the loop).
#
# Runs os/career/heal/run-heal.ps1 (heal.py run) at 09:10 and 15:10 local (ET):
#   09:10 = after OUTCRY-ST-Tracker-Daily (07:30) and JARVIS-Career-Sweep, so a missed tracker gets caught;
#   15:10 = after most of a day's hand-sending, so SHU sends get logged the same day.
# Class C: no model call, no network beyond what the build scripts already do, nothing outward-facing.
# Until policy.json is ratified it only refreshes os/career/heal/HEAL.md; nothing fixes itself.
# No WakeToRun: a sleeping laptop is not woken for this.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File os\career\heal\install-heal-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName OUTCRY-Career-Heal -Confirm:$false
param([string]$Morning = "09:10", [string]$Afternoon = "15:10")
$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..\..").Path
$Runner = Join-Path $RepoRoot "os\career\heal\run-heal.ps1"
if (-not (Test-Path $Runner)) { Write-Error "heal launcher not found: $Runner" }

$TaskName = "OUTCRY-Career-Heal"
$t1 = New-ScheduledTaskTrigger -Daily -At $Morning
$t2 = New-ScheduledTaskTrigger -Daily -At $Afternoon
# Random delay so it never lands in the same second as another task (0xC0000142 wake cluster).
$t1.RandomDelay = "PT4M"
$t2.RandomDelay = "PT4M"
$action = New-ScheduledTaskAction -Execute "powershell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`" -Quiet" `
    -WorkingDirectory $RepoRoot
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable `
    -MultipleInstances IgnoreNew
# A tracker rebuild (up to ~15 min) plus one resume rebuild (Word) plus the test suites.
$settings.ExecutionTimeLimit = "PT60M"
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger @($t1, $t2) -Settings $settings -Principal $principal `
    -Description "Career OS self-healing loop (OUTCRY, Class C): finds the failures this OS has hit (missed tracker, stale resume PDFs, retired facts in packets, unlogged SHU sends, unresolved SHU draft recipients, stale temp files, sender-pin drift, red tests), fixes only what Kenneth ratified, queues the rest on os/career/heal/HEAL.md. Sends nothing." | Out-Null
$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0} (daily @ {1} and {2})" -f $TaskName, $Morning, $Afternoon) -ForegroundColor Green
Write-Host "Board: os\career\heal\HEAL.md   Log: os\career\heal\heal.log" -ForegroundColor DarkGray
