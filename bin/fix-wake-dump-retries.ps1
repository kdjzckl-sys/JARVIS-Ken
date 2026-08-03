# Wake-dump retry spacing.
#
# THE BUG (measured 2026-07-30):
#   The box wakes from standby. StartWhenAvailable=True means every trigger
#   missed while it was asleep fires at once — ~43 tasks in the same second
#   (10:12:02 today). RandomDelayMinutes=15 spreads that initial dump over a
#   15-minute band, which is the fix that already landed and it is NOT enough:
#   43 tasks / 15 min is still ~3 launches/min, each one a `claude -p` node
#   process. Peak memory blows out and processes die with 0xFFFF0000 (abnormal
#   termination) rather than 0x2 (failed to start).
#
#   Task Scheduler's restart-on-failure is supposed to cover exactly this. It
#   doesn't, because every retry in the fleet was scheduled INSIDE the same
#   stampede it was retrying out of:
#
#     25 tasks  RestartCount=2  RestartInterval=PT5M   -> retries at +5, +10 min
#     14 tasks  RestartCount=1  RestartInterval=PT10M  -> retry   at +10 min
#      1 task   RestartCount=1  RestartInterval=PT5M   -> retry   at +5 min
#      2 tasks  RestartCount=3  RestartInterval=PT1M   -> retries at +1, +2, +3
#      3 tasks  RestartCount=0                         -> no retry at all
#
#   The dump band is 15 minutes. Every single retry above lands inside it and
#   re-collides with the tail of the wave that just killed the first attempt.
#   Observed cost today: JARVIS-Goal-Runner and JARVIS-Auctus-Boutique-Filter
#   both burned their one retry into the stampede and are now dark until
#   ~02:00 tomorrow — a full day lost on the goals layer.
#
# THE FIX
#   RestartCount=3, RestartInterval=PT30M. Retries land at +30/+60/+90 minutes,
#   well clear of the 15-minute dump band, and the third attempt is ~90 minutes
#   out — past any plausible catch-up wave. Costs nothing on a healthy day:
#   restart-on-failure only fires when the task exits non-zero.
#
#   This is a settings-only change. It does not re-register triggers, so it
#   cannot half-apply the way the 2026-07-21 extro migration did.
#
# ROLLBACK
#   .\bin\fix-wake-dump-retries.ps1 -Rollback
#   Restores from the snapshot written next to this script on first apply.
#
# Daemons (JarvisVoice / JarvisTTS / JarvisCockpit / JarvisWatchdog / JARVIS-MCP)
# are excluded — they are boot-triggered supervisors, not cron work, and the
# watchdog already heals them every 5 minutes.

[CmdletBinding()]
param(
    [switch]$Rollback,
    [switch]$WhatIfOnly,
    [int]$RestartCount = 3,
    [string]$RestartInterval = 'PT30M'
)

$ErrorActionPreference = 'Stop'
$DaemonPattern = 'JarvisVoice|JarvisTTS|JarvisCockpit|JarvisWatchdog|JARVIS-MCP'
$SnapshotPath  = Join-Path $PSScriptRoot 'wake-dump-retries.snapshot.json'

function Get-TargetTasks {
    Get-ScheduledTask -TaskName 'JARVIS*' | Where-Object { $_.TaskName -notmatch $DaemonPattern }
}

if ($Rollback) {
    if (-not (Test-Path $SnapshotPath)) { throw "No snapshot at $SnapshotPath - nothing to roll back to." }
    $snap = Get-Content $SnapshotPath -Raw | ConvertFrom-Json
    $n = 0
    foreach ($row in $snap) {
        $t = Get-ScheduledTask -TaskName $row.TaskName -ErrorAction SilentlyContinue
        if (-not $t) { Write-Host "SKIP (gone): $($row.TaskName)"; continue }
        $s = $t.Settings
        $s.RestartCount = $row.RestartCount
        # An empty interval is legal only when RestartCount is 0.
        if ([string]::IsNullOrWhiteSpace($row.RestartInterval)) { $s.RestartInterval = $null }
        else { $s.RestartInterval = $row.RestartInterval }
        Set-ScheduledTask -TaskName $row.TaskName -Settings $s | Out-Null
        $n++
    }
    Write-Host "Rolled back $n task(s) from $SnapshotPath"
    return
}

$targets = Get-TargetTasks
Write-Host "Target tasks: $($targets.Count) (daemons excluded)"
Write-Host ""
Write-Host "BEFORE:"
$targets | Group-Object { "RestartCount=$($_.Settings.RestartCount) Interval=$($_.Settings.RestartInterval)" } |
    ForEach-Object { "  {0,-42} {1} tasks" -f $_.Name, $_.Count }

if ($WhatIfOnly) { Write-Host "`n-WhatIfOnly set - no changes written."; return }

# Snapshot first, and never overwrite an existing one (that would destroy the
# original values on a second apply and make rollback a no-op).
if (-not (Test-Path $SnapshotPath)) {
    $targets | ForEach-Object {
        [pscustomobject]@{
            TaskName        = $_.TaskName
            RestartCount    = $_.Settings.RestartCount
            RestartInterval = $_.Settings.RestartInterval
        }
    } | ConvertTo-Json -Depth 4 | Set-Content -Path $SnapshotPath -Encoding utf8
    Write-Host "`nSnapshot written: $SnapshotPath"
} else {
    Write-Host "`nSnapshot already exists (keeping original): $SnapshotPath"
}

$changed = 0; $failed = @()
foreach ($t in $targets) {
    $s = $t.Settings
    $s.RestartCount    = $RestartCount
    $s.RestartInterval = $RestartInterval
    try {
        Set-ScheduledTask -TaskName $t.TaskName -Settings $s -ErrorAction Stop | Out-Null
        $changed++
    } catch {
        $failed += "$($t.TaskName): $($_.Exception.Message)"
    }
}

Write-Host ""
Write-Host "Updated $changed / $($targets.Count) task(s) -> RestartCount=$RestartCount RestartInterval=$RestartInterval"
if ($failed.Count) { Write-Host "FAILURES:"; $failed | ForEach-Object { "  $_" } }

Write-Host ""
Write-Host "AFTER:"
Get-TargetTasks | Group-Object { "RestartCount=$($_.Settings.RestartCount) Interval=$($_.Settings.RestartInterval)" } |
    ForEach-Object { "  {0,-42} {1} tasks" -f $_.Name, $_.Count }
