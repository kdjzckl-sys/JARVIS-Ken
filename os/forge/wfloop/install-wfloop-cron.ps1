# Registers one Scheduled Task per APPROVED wfloop config (os/*/loops/*.wfloop.json). Kenneth runs this himself:
# the auto-mode classifier denies Register-ScheduledTask from an agent session (keeper, 10-27), and an approval is his.
# Refuses unless: the global switch is approved with a weekly budget, the loop is approved with a per-run cap, and the
# headless smoke test passed within 7 days. Interactive-only loops (outcry-focus) never get a task.
# Each task fires hourly inside its window on its cadence days; wfloop.py decides whether that fire does anything,
# so a missed or failed fire heals on the next one. Verifies NextRunTime after registering (a registry entry is not a task).
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\wfloop\install-wfloop-cron.ps1            (install approved loops)
#   ... -WhatIf                                                                                               (show, register nothing)
#   ... -Uninstall                                                                                            (remove every JARVIS-WF-* task)
param([switch]$WhatIf, [switch]$Uninstall)
$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..\..").Path
$Launcher = Join-Path $PSScriptRoot "run-wfloop.ps1"

if ($Uninstall) {
    Get-ScheduledTask -TaskName 'JARVIS-WF-*' -ErrorAction SilentlyContinue | ForEach-Object {
        if ($WhatIf) { Write-Host "would remove $($_.TaskName)" } else { Unregister-ScheduledTask -TaskName $_.TaskName -Confirm:$false; Write-Host "removed $($_.TaskName)" }
    }
    exit 0
}

$g = Get-Content (Join-Path $PSScriptRoot "wfloop.json") -Raw | ConvertFrom-Json
if (-not $g.approved_by_kenneth -or -not $g.weekly_budget_usd) { Write-Host "REFUSED: os/forge/wfloop/wfloop.json is not approved or has no weekly_budget_usd (wfloop.py approve ... --weekly-usd N)"; exit 3 }
$smokeFile = Join-Path $RepoRoot "runtime\wfloop\smoke.json"
if (-not (Test-Path $smokeFile)) { Write-Host "REFUSED: no smoke test on record. Run: run-wfloop.ps1 -Smoke"; exit 3 }
$smoke = Get-Content $smokeFile -Raw | ConvertFrom-Json
$age = ((Get-Date) - [datetime]::ParseExact($smoke.date, 'yyyy-MM-dd', $null)).TotalDays
if (-not $smoke.ok -or $age -gt 7) { Write-Host "REFUSED: smoke test failed or is older than 7 days (ok=$($smoke.ok), $($smoke.date)). Run: run-wfloop.ps1 -Smoke"; exit 3 }

$cfgs = Get-ChildItem -Path (Join-Path $RepoRoot "os") -Recurse -Filter "*.wfloop.json" | Where-Object { $_.FullName -match '\\loops\\' }
foreach ($f in $cfgs) {
    $c = Get-Content $f.FullName -Raw | ConvertFrom-Json
    $name = "JARVIS-WF-$($c.id)"
    if ($c.interactive_only) { Write-Host ("skip   {0,-34} interactive only (run it from the OUTCRY tab)" -f $c.id); continue }
    if (-not $c.approved_by_kenneth -or -not $c.max_budget_usd) { Write-Host ("skip   {0,-34} not approved or no max_budget_usd" -f $c.id); continue }
    $rel = $f.FullName.Substring($RepoRoot.Length + 1)
    $at = [datetime]::ParseExact($c.cadence.at, 'HH:mm', $null)
    if ($c.cadence.daily) { $t = New-ScheduledTaskTrigger -Daily -At $at }
    else { $t = New-ScheduledTaskTrigger -Weekly -DaysOfWeek ([string[]]$c.cadence.days) -At $at }
    $rep = New-ScheduledTaskTrigger -Once -At $at -RepetitionInterval (New-TimeSpan -Hours 1) -RepetitionDuration (New-TimeSpan -Hours ([int]$c.cadence.window_hours))
    $t.Repetition = $rep.Repetition
    $act = New-ScheduledTaskAction -Execute "powershell.exe" -Argument ("-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"{0}`" -Config `"{1}`"" -f $Launcher, $rel) -WorkingDirectory $RepoRoot
    $limit = New-TimeSpan -Minutes ([int]$c.wall_clock_min + 30)
    $set = New-ScheduledTaskSettingsSet -WakeToRun -StartWhenAvailable -MultipleInstances IgnoreNew -ExecutionTimeLimit $limit -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
    if ($WhatIf) { Write-Host ("would  {0,-34} {1} {2} +{3}h hourly, cap {4} min" -f $name, $(if ($c.cadence.daily) { 'daily' } else { ($c.cadence.days -join ',') }), $c.cadence.at, $c.cadence.window_hours, $limit.TotalMinutes); continue }
    Register-ScheduledTask -TaskName $name -Trigger $t -Action $act -Settings $set -Description ("wfloop: {0} ({1}). Approved by Kenneth {2}." -f $c.id, $c.what, $c.approved_at) -Force | Out-Null
    $info = Get-ScheduledTaskInfo -TaskName $name
    Write-Host ("ok     {0,-34} next run {1}" -f $name, $info.NextRunTime)
}
