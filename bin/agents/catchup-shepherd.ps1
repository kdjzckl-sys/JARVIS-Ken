# catchup-shepherd.ps1 - serialize the catch-up path so a long outage can never
# stampede the fleet again.
#
# WHY THIS EXISTS
# ---------------
# -StartWhenAvailable queues every missed trigger and Task Scheduler releases the
# whole queue in the same second when the box comes back. Measured twice:
#
#   2026-07-30 10:12:01-10:12:03  25 tasks, 10 died 0xFFFF0000, dyno 0xC000012D
#   2026-08-16 13:36:52-13:36:55  28 tasks, ALL died 0xC0000142
#
# The 08-16 dump happened with PT15M/PT20M RandomDelay fully intact, which proved
# jitter does not apply to catch-up starts -- it randomizes the SCHEDULED time
# only. See bin/agents/apply-jitter.ps1 for the full write-up.
#
# So Windows cannot be trusted to release the backlog. This script takes it over:
#
#   1. Clears -StartWhenAvailable on every managed task, so Windows never queues
#      a backlog at all and no dump is possible.
#   2. Each watchdog tick (5 min), works out which managed tasks missed their
#      window, and releases exactly ONE - oldest miss first, and only while the
#      box has commit headroom.
#
# A parallel dump becomes a serial queue. Nothing is skipped; nothing stampedes.
# Draining ~21 tasks takes ~105 min of wall clock, which is the correct trade
# against losing the runs outright.
#
# WHAT IS MANAGED
# ---------------
# JARVIS-* tasks whose trigger is Daily or Weekly with NO repetition interval.
# Deliberately excluded:
#   - Repeating triggers (dyno-outbound /30m, reaper hourly). A miss self-heals
#     within one interval, so queueing them adds risk for nothing.
#   - Logon/boot triggers (MCP, ClippingWatcher, MidasPagani). Never "missed and
#     queued", so they never contribute to a dump.
#   - kenny's six tape-pinned market reads. For those a replayed run is WRONG,
#     not late -- it writes a stale session read into /markets and the wiki as if
#     it were live. They are skip-on-miss by design; apply-jitter.ps1 owns that
#     flag and this script must never release them.
#
# GRACE WINDOW
# ------------
# A task carrying PT15M jitter may legitimately start 15 minutes after its
# nominal time. Releasing at minute 1 would race the scheduler and double-run it.
# So a task is only "missed" once now > occurrence + RandomDelay + 5 min buffer.
#
# PS 5.1 / ASCII-only. Fail-safe: never throws, always exit 0.
[CmdletBinding()]
param(
    # Report what would be released, change nothing.
    [switch]$DryRun,
    # Stamp every current miss as handled WITHOUT running it - the operator's
    # "no, let this backlog go" switch. Used once on 08-16 to decline replaying
    # 13 stampede victims after Kenneth chose a targeted backfill instead. Never
    # called by the watchdog; a backlog is only ever declined deliberately.
    [switch]$MarkSeen,
    # Print one line per decision. The watchdog calls this quiet.
    [switch]$VerboseOutput,
    # Do not release while committed memory is at or above this percentage.
    [int]$CommitCeiling = 88
)

$ErrorActionPreference = "Continue"

$RepoRoot  = (Resolve-Path "$PSScriptRoot\..\..").Path
$StatePath = Join-Path $RepoRoot "runtime\catchup-state.json"

# Tape-pinned. A replayed run is wrong, not late. Never released by this script.
$neverReplay = @(
    "JARVIS-Agent-Kenny",
    "JARVIS-Agent-Kenny-Open",
    "JARVIS-Agent-Kenny-Midday",
    "JARVIS-Agent-Kenny-Preclose",
    "JARVIS-Agent-Kenny-Close",
    "JARVIS-Agent-Kenny-Postclose"
)

function Write-Line($msg) { if ($VerboseOutput) { Write-Host $msg } }

# --- launch failures count as MISSED, not as ran ---------------------------
# LastRunTime advances even when the process image never initializes, so a
# stampede victim looks "ran" while having produced nothing. Measured:
#
#   0xC0000142 STATUS_DLL_INIT_FAILED   - all 28 tasks, 08-16 13:36
#   0xC000012D STATUS_COMMITMENT_LIMIT  - dyno, 07-30
#   0xFFFF0000 / 0xC0000017             - the 07-30 cohort
#   0x800710E0 ERROR_OPERATOR_OR_ADMINISTRATOR_HAS_REFUSED_THE_REQUEST
#                                       - ~20 tasks, 08-17 11:22:47, added 08-17
#
# The 08-17 cohort is why this list gained a fifth code. Chairman, Daily-Brief,
# Goal-Runner, Reflect-All, Inbox, Lambo, Vision and ~13 more all stamped
# 11:22:47 with 0x800710E0 and this script reported "nothing missed" all day,
# because an unlisted code takes the `continue  # it ran` branch. Nothing was
# replayed: there is no daily note for 2026-08-17 and no chairman brief.
# 0x800710E0 is HRESULT_FROM_WIN32(4320) -- the SCHEDULER refusing to start the
# task. It is a refusal to launch, not an app exit, so it satisfies the
# "image never started" rule below rather than bending it.
#
# Safe against the one ambiguous case: Windows also returns 0x800710E0 when it
# refuses a second instance of an already-running task. Releasing that would be
# wrong, but the `$task.State -eq "Running"` guard in the scan loop already
# skips those before the result code is ever read.
#
# Deliberately narrow: ONLY codes that mean the image never started. A nonzero
# APP exit (a script that ran and failed) is a different problem with a
# different owner -- replaying it would just re-run a failure on a loop.
# The state stamp below still bounds this to one release per occurrence.
# Compared as formatted hex on purpose. PS 5.1 parses an 8-digit hex literal as a
# NEGATIVE Int32 (0xC0000142 -> -1073741502) and Get-ScheduledTaskInfo may hand
# back either sign, so numeric comparison is a trap. "{0:X8}" is two's-complement
# for both, which makes the two representations compare equal.
$launchFailure = @('C0000142', 'C000012D', 'FFFF0000', 'C0000017', '800710E0')

function Get-ResultCode($result) {
    if ($null -eq $result) { return $null }
    # Widen to Int64 first, then mask to 32 bits: [int32]3221225794 overflows and
    # throws, while [int64]-1073741502 -band 0xFFFFFFFF lands on the same value.
    try { return ('{0:X8}' -f ([int64]$result -band 0xFFFFFFFFL)) } catch { return $null }
}

# --- commit headroom -------------------------------------------------------
# Fails OPEN (returns -1) when the counters are unreadable, matching _runner.ps1:
# a shepherd that stops releasing because a perf counter hiccuped is worse than
# one that releases a single task under load.
function Get-CommitPct {
    try {
        $m = Get-CimInstance Win32_PerfRawData_PerfOS_Memory -ErrorAction Stop
        if (-not $m.CommitLimit -or $m.CommitLimit -eq 0) { return -1 }
        return [math]::Round(100.0 * $m.CommittedBytes / $m.CommitLimit, 1)
    } catch { return -1 }
}

# --- most recent scheduled occurrence at or before $now --------------------
# Returns $null when the trigger class is not one we manage.
function Get-LastOccurrence($trigger, $now) {
    $class = $trigger.CimClass.CimClassName
    # A repetition block means the trigger re-fires on its own; not our problem.
    if ($trigger.Repetition -and $trigger.Repetition.Interval) { return $null }
    if (-not $trigger.StartBoundary) { return $null }

    try { $start = [datetime]::Parse($trigger.StartBoundary) } catch { return $null }
    $tod = $start.TimeOfDay

    if ($class -eq "MSFT_TaskDailyTrigger") {
        $interval = 1
        if ($trigger.DaysInterval -and $trigger.DaysInterval -gt 0) { $interval = [int]$trigger.DaysInterval }
        $cand = $now.Date.Add($tod)
        if ($cand -gt $now) { $cand = $cand.AddDays(-1) }
        # Walk back to a day that actually lands on the interval.
        for ($i = 0; $i -lt 40; $i++) {
            $delta = ($cand.Date - $start.Date).Days
            if ($delta -ge 0 -and ($delta % $interval) -eq 0) { return $cand }
            $cand = $cand.AddDays(-1)
        }
        return $null
    }

    if ($class -eq "MSFT_TaskWeeklyTrigger") {
        # DaysOfWeek is a bitmask: Sun=1 Mon=2 Tue=4 Wed=8 Thu=16 Fri=32 Sat=64.
        $mask = 0
        if ($trigger.DaysOfWeek) { $mask = [int]$trigger.DaysOfWeek }
        if ($mask -eq 0) { return $null }
        $cand = $now.Date.Add($tod)
        if ($cand -gt $now) { $cand = $cand.AddDays(-1) }
        for ($i = 0; $i -lt 8; $i++) {
            $bit = [int][math]::Pow(2, [int]$cand.DayOfWeek)
            if (($mask -band $bit) -ne 0 -and $cand -ge $start) { return $cand }
            $cand = $cand.AddDays(-1)
        }
        return $null
    }

    return $null
}

# --- state: which occurrence have we already released? ---------------------
$state = @{}
if (Test-Path $StatePath) {
    try {
        $raw = Get-Content $StatePath -Raw -ErrorAction Stop
        if ($raw -and $raw.Trim()) {
            ($raw | ConvertFrom-Json).PSObject.Properties | ForEach-Object { $state[$_.Name] = $_.Value }
        }
    } catch {
        # Corrupt state is recoverable: worst case we re-release one occurrence.
        Write-Host "WARN catchup-shepherd: unreadable state, starting clean - $($_.Exception.Message)"
        $state = @{}
    }
}

$now      = Get-Date
$tasks    = Get-ScheduledTask -TaskName "JARVIS-*" -ErrorAction SilentlyContinue
$missed   = @()
$flagged  = 0

foreach ($task in $tasks) {
    if (-not $task.Triggers) { continue }

    # Most recent occurrence across all of this task's managed triggers, plus
    # the largest jitter any of them carries (FeedPuller has two daily triggers).
    $occ = $null
    $jitterMin = 0
    foreach ($tr in $task.Triggers) {
        $o = Get-LastOccurrence $tr $now
        if ($null -eq $o) { continue }
        if ($null -eq $occ -or $o -gt $occ) { $occ = $o }
        if ($tr.RandomDelay -and $tr.RandomDelay -match 'PT(\d+)M') {
            $m = [int]$Matches[1]
            if ($m -gt $jitterMin) { $jitterMin = $m }
        }
    }
    if ($null -eq $occ) { continue }   # not a managed trigger shape

    # --- invariant: a managed task must never queue its own backlog ---------
    if ($task.Settings.StartWhenAvailable) {
        if ($DryRun) {
            Write-Line "would clear StartWhenAvailable -> $($task.TaskName)"
        } else {
            try {
                $task.Settings.StartWhenAvailable = $false
                Set-ScheduledTask -TaskName $task.TaskName -Settings $task.Settings -ErrorAction Stop | Out-Null
                $flagged++
                Write-Line "no-queue -> $($task.TaskName)"
            } catch {
                Write-Host "WARN catchup-shepherd: cannot clear queue flag on $($task.TaskName): $($_.Exception.Message)"
            }
        }
    }

    if ($neverReplay -contains $task.TaskName) { continue }   # skip-on-miss by design
    if ($task.State -eq "Running") { continue }

    # Grace: jitter can legitimately delay a real start. Do not race it.
    $dueBy = $occ.AddMinutes($jitterMin + 5)
    if ($now -lt $dueBy) { continue }

    $info = $task | Get-ScheduledTaskInfo
    $why  = "no run since $occ"
    if ($info.LastRunTime -and $info.LastRunTime -ge $occ) {
        $code = Get-ResultCode $info.LastTaskResult
        if ($null -eq $code -or $launchFailure -notcontains $code) { continue }   # it ran
        $why = "launch failure 0x$code - LastRunTime advanced but nothing ran"
    }

    # Already released this exact occurrence? Do not loop on a failing task.
    # Checked BEFORE logging, so a suppressed miss never reads as an open one.
    $stamp = $occ.ToString("s")
    if ($state[$task.TaskName] -eq $stamp) { continue }

    Write-Line "missed -> $($task.TaskName) ($why)"
    $missed += [PSCustomObject]@{ Task = $task.TaskName; Occurrence = $occ; Stamp = $stamp }
}

if ($flagged -gt 0) { Write-Line "catchup-shepherd: cleared queue flag on $flagged task(s)" }

if ($missed.Count -eq 0) {
    Write-Line "catchup-shepherd: nothing missed"
    exit 0
}

# @() is load-bearing: Sort-Object unrolls a one-element array to a scalar, which
# has no .Count in PS 5.1 (prints blank) and only supports [0] by PS3 grace.
$missed = @($missed | Sort-Object Occurrence)
Write-Line "catchup-shepherd: $($missed.Count) missed -> $(($missed | ForEach-Object { $_.Task }) -join ', ')"

# --- operator declines the whole backlog -----------------------------------
if ($MarkSeen) {
    foreach ($m in $missed) { $state[$m.Task] = $m.Stamp; Write-Line "marked seen (NOT run) -> $($m.Task) @ $($m.Stamp)" }
    Write-Line "catchup-shepherd: $($missed.Count) occurrence(s) declined"
}

# --- release exactly one, oldest miss first --------------------------------
# Skipped entirely under -MarkSeen: the point of declining a backlog is that
# nothing runs. Falls through to the persist block so the stamps actually land.
$commit = Get-CommitPct
if (-not $MarkSeen) {
    if ($commit -ge $CommitCeiling) {
        Write-Line "catchup-shepherd: holding, commit ${commit}% >= ${CommitCeiling}%"
        exit 0
    }

    $next = $missed[0]
    if ($DryRun) {
        Write-Line "would release $($next.Task) (missed $($next.Occurrence), commit ${commit}%)"
        exit 0
    }

    try {
        Start-ScheduledTask -TaskName $next.Task -ErrorAction Stop
        $state[$next.Task] = $next.Stamp
        Write-Line "released $($next.Task) (missed $($next.Occurrence), commit ${commit}%)"
    } catch {
        Write-Host "WARN catchup-shepherd: release failed for $($next.Task): $($_.Exception.Message)"
        # Stamp anyway: a task that cannot be started must not block the queue
        # head forever. The next tick moves on to the next-oldest miss.
        $state[$next.Task] = $next.Stamp
    }
}

# --- persist state ---------------------------------------------------------
try {
    $dir = Split-Path $StatePath -Parent
    if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
    ($state | ConvertTo-Json -Depth 3) | Set-Content -Path $StatePath -Encoding ASCII
} catch {
    Write-Host "WARN catchup-shepherd: cannot persist state: $($_.Exception.Message)"
}

exit 0
