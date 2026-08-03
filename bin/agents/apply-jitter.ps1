# apply-jitter.ps1 — stamp RandomDelay onto every time-scheduled JARVIS task.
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
# memory event. RandomDelay is the only lever that acts before the process exists
# -- and it applies to catch-up starts, so the dump spreads over the window.
#
# WHY IT IS A SEPARATE, IDEMPOTENT SCRIPT
# ---------------------------------------
# install-cron.ps1 sets RandomDelay on the tasks IT owns, and that is the right
# place for those. But nine JARVIS tasks are registered by six other installers
# (goal-runner, boutique-filter, feed-puller, eod-build-loop, reflect, watcher).
# Re-registering a task REPLACES its settings, so any of those can silently drop
# the jitter -- exactly how the -WakeToRun fix regressed once before.
#
# So this runs from jarvis-watchdog.ps1 every 5 minutes and re-asserts the
# invariant. A regression heals itself within one watchdog tick instead of
# surviving until the next stampede.
#
# WHAT IT DELIBERATELY SKIPS
# --------------------------
#   - Triggers that already carry a RandomDelay. Never overwritten: install-cron
#     pins kenny's market reads to PT2M because they are tied to the tape (08:45
#     before the open, 16:15 after the close) and must not drift.
#   - Logon/boot/registration triggers. JARVIS-MCP, JARVIS-ClippingWatcher and
#     JARVIS-Watcher-MidasPagani start at logon; they are services and delaying
#     them by a quarter hour breaks the thing they exist to do. They also are not
#     part of this failure mode -- a logon trigger is not "missed and queued", so
#     it never contributes to a catch-up dump.
[CmdletBinding()]
param(
    # Jitter applied to a time-scheduled trigger that has none.
    [int]$Minutes = 15,
    # Print one line per change. The watchdog calls this quiet.
    [switch]$VerboseOutput
)

$ErrorActionPreference = "Continue"

# ISO 8601 duration — the form the Task Scheduler CIM object expects.
$delay = "PT${Minutes}M"

# Only these trigger classes are queued-and-dumped by StartWhenAvailable.
$timeScheduled = @(
    "MSFT_TaskDailyTrigger",
    "MSFT_TaskWeeklyTrigger",
    "MSFT_TaskMonthlyTrigger",
    "MSFT_TaskMonthlyDOWTrigger",
    "MSFT_TaskTimeTrigger"
)

$changed = 0
$tasks = Get-ScheduledTask -TaskName "JARVIS-*" -ErrorAction SilentlyContinue

foreach ($task in $tasks) {
    if (-not $task.Triggers) { continue }

    $touched = $false
    foreach ($trigger in $task.Triggers) {
        $class = $trigger.CimClass.CimClassName
        if ($timeScheduled -notcontains $class) { continue }
        # Already jittered — leave it exactly as the owning installer set it.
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

if ($VerboseOutput) { Write-Host "apply-jitter: $changed task(s) updated" }
exit 0
