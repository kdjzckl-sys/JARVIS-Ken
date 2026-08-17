# apply-jitter.ps1 - re-assert the two schedule invariants that keep a boot from
# stampeding the fleet: trigger jitter, and no-catch-up on tape-pinned tasks.
#
# WHY THIS EXISTS
# ---------------
# When this box is powered off or hibernated, -WakeToRun cannot wake it. Every
# missed trigger is queued by -StartWhenAvailable and Task Scheduler releases
# them ALL in the same second on the next boot.
#
# Observed 2026-07-30 10:12:01-10:12:03: twenty-five JARVIS tasks fired inside
# three seconds. Ten died 0xFFFF0000 and JARVIS-Agent-Dyno died 0xC000012D --
# STATUS_COMMITMENT_LIMIT, i.e. the box ran out of commit memory spawning ~25
# powershell + claude processes at once. extro lost that race on 07-29 and again
# on 07-30, which made its loop look individually broken when nothing about extro
# was wrong.
#
# _runner.ps1 has a concurrency guard, but it cannot help: all 25 processes must
# START and load before any of them reaches the guard, and that startup IS the
# memory event. RandomDelay acts before the process exists, which is why it is
# the lever for a NORMAL scheduled start.
#
# RandomDelay DOES NOT COVER THE CATCH-UP PATH  (measured 2026-08-16)
# -------------------------------------------------------------------
# This script's own header used to claim RandomDelay "applies to catch-up starts,
# so the dump spreads over the window." That is FALSE, and the 08-16 event proves
# it. The box slept 08-15 15:30 -> 08-16 13:36. On wake:
#
#   TWENTY-EIGHT tasks fired inside FOUR SECONDS, 13:36:52-13:36:55, and every
#   one of them died 0xC0000142 (STATUS_DLL_INIT_FAILED) -- while carrying a
#   fully intact PT15M / PT20M / PT2M RandomDelay.
#
# RandomDelay randomizes the SCHEDULED start time. When -StartWhenAvailable
# releases a MISSED run, the delay is not re-applied, so jitter buys exactly
# nothing on the path that actually stampedes. Do not "fix" a catch-up dump by
# adding more jitter -- it has already been tried and it does not work.
#
# The only Task Scheduler lever that acts on the catch-up path is
# -StartWhenAvailable itself: a task that does not queue cannot dump.
#
# INVARIANT 2 - no catch-up on tape-pinned tasks
# ----------------------------------------------
# kenny's six market reads are pinned to the tape (08:45 pre-open, 09:45 open,
# 12:30 midday, 15:00 pre-close, 16:15 close, 17:30 post-close). A missed
# pre-market read replayed at 13:36 does not produce a late brief -- it produces
# a WRONG one, written into /markets and the wiki as though it were that
# session's read. For these, skipping is strictly correct and replaying is a
# correctness bug, so catch-up is disabled outright. That also removes six
# processes from any future dump.
#
# Deliberately NOT in the list: the autoresearch lane (re-fires anyway, a
# shifted start is free), goal-runner, reflect-all, feed-puller, eod-build-loop
# and boutique-filter. Those are idempotent and time-insensitive -- a late run
# is a real run, so their catch-up is worth keeping.
#
# WHY IT IS A SEPARATE, IDEMPOTENT SCRIPT
# ---------------------------------------
# install-cron.ps1 sets RandomDelay on the tasks IT owns, and that is the right
# place for those. But -StartWhenAvailable is hard-set by TEN different
# installers, and re-registering a task REPLACES its settings, so any of them
# can silently revert both invariants -- exactly how the -WakeToRun fix
# regressed twice before.
#
# So this runs from jarvis-watchdog.ps1 every 5 minutes and re-asserts both.
# A regression heals itself within one watchdog tick instead of surviving until
# the next stampede.
#
# WHAT IT DELIBERATELY SKIPS
# --------------------------
#   - Triggers that already carry a RandomDelay. Never overwritten: install-cron
#     pins kenny's market reads to PT2M because they are tied to the tape and
#     must not drift.
#   - Logon/boot/registration triggers. JARVIS-MCP, JARVIS-ClippingWatcher and
#     JARVIS-Watcher-MidasPagani start at logon; they are services and delaying
#     them by a quarter hour breaks the thing they exist to do. They also are not
#     part of this failure mode -- a logon trigger is not "missed and queued", so
#     it never contributes to a catch-up dump.
#
# PS 5.1 / ASCII-only.
[CmdletBinding()]
param(
    # Jitter applied to a time-scheduled trigger that has none.
    [int]$Minutes = 15,
    # Print one line per change. The watchdog calls this quiet.
    [switch]$VerboseOutput
)

$ErrorActionPreference = "Continue"

# ISO 8601 duration - the form the Task Scheduler CIM object expects.
$delay = "PT${Minutes}M"

# Only these trigger classes are queued-and-dumped by StartWhenAvailable.
$timeScheduled = @(
    "MSFT_TaskDailyTrigger",
    "MSFT_TaskWeeklyTrigger",
    "MSFT_TaskMonthlyTrigger",
    "MSFT_TaskMonthlyDOWTrigger",
    "MSFT_TaskTimeTrigger"
)

# Tape-pinned: a replayed run is wrong, not merely late. See INVARIANT 2 above.
$noCatchUp = @(
    "JARVIS-Agent-Kenny",
    "JARVIS-Agent-Kenny-Open",
    "JARVIS-Agent-Kenny-Midday",
    "JARVIS-Agent-Kenny-Preclose",
    "JARVIS-Agent-Kenny-Close",
    "JARVIS-Agent-Kenny-Postclose"
)

$changed = 0
$tasks = Get-ScheduledTask -TaskName "JARVIS-*" -ErrorAction SilentlyContinue

# --- invariant 1: every time-scheduled trigger carries jitter ---------------
foreach ($task in $tasks) {
    if (-not $task.Triggers) { continue }

    $touched = $false
    foreach ($trigger in $task.Triggers) {
        $class = $trigger.CimClass.CimClassName
        if ($timeScheduled -notcontains $class) { continue }
        # Already jittered - leave it exactly as the owning installer set it.
        if ($trigger.RandomDelay) { continue }
        $trigger.RandomDelay = $delay
        $touched = $true
    }

    if (-not $touched) { continue }

    try {
        # -Trigger takes the whole collection; passing the mutated objects back
        # preserves every other trigger property (repetition blocks included).
        Set-ScheduledTask -TaskName $task.TaskName -Trigger $task.Triggers -ErrorAction Stop | Out-Null
        $changed++
        if ($VerboseOutput) { Write-Host "jitter $delay -> $($task.TaskName)" }
    } catch {
        # Never fatal. A task we cannot amend is strictly better than a watchdog
        # tick that dies partway and leaves the rest unprocessed.
        Write-Host "WARN apply-jitter failed for $($task.TaskName): $($_.Exception.Message)"
    }
}

# --- invariant 2: tape-pinned tasks never queue a catch-up run -------------
# Set-ScheduledTask -Settings replaces the settings object wholesale, so mutate
# the task's OWN settings and hand the same object back. Anything else would
# silently reset ExecutionTimeLimit / WakeToRun / restart policy.
foreach ($name in $noCatchUp) {
    $task = $tasks | Where-Object { $_.TaskName -eq $name }
    if (-not $task) { continue }                          # not installed on this box
    if (-not $task.Settings.StartWhenAvailable) { continue }  # already correct
    try {
        $task.Settings.StartWhenAvailable = $false
        Set-ScheduledTask -TaskName $task.TaskName -Settings $task.Settings -ErrorAction Stop | Out-Null
        $changed++
        if ($VerboseOutput) { Write-Host "no-catch-up -> $($task.TaskName)" }
    } catch {
        Write-Host "WARN apply-jitter catch-up failed for $($task.TaskName): $($_.Exception.Message)"
    }
}

if ($VerboseOutput) { Write-Host "apply-jitter: $changed task(s) updated" }
exit 0
