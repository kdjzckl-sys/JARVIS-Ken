# Registers one Windows Scheduled Task per agent in the registry.
# Idempotent — re-running this overwrites prior registrations.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/agents/install-cron.ps1
#
# Uninstall: bin/agents/uninstall-cron.ps1

$ErrorActionPreference = "Stop"
. "$PSScriptRoot\registry.ps1"

$RepoRoot = $global:JarvisRepoRoot
$Runner   = Join-Path $RepoRoot "bin\agents\_runner.ps1"

if (-not (Test-Path $Runner)) {
    Write-Error "Runner not found: $Runner"
}

foreach ($entry in $global:JarvisAgentRegistry) {
    $TaskName = $entry.TaskName

    # Autoresearch-only entries (no daytime schedule, e.g. midas) get no daytime
    # task — they're driven solely by their autoresearch task below.
    if (-not $entry.Daily -and -not $entry.DaysOfWeek) {
        Write-Host "Skipped daytime task for $($entry.Agent) — autoresearch-only." -ForegroundColor DarkGray
        continue
    }

    # Day → DayOfWeek enum string. Task Scheduler expects array of [DayOfWeek].
    # ─── Jitter: the ONLY thing that survives a catch-up dump ─────────────
    # -WakeToRun (below) covers a SLEEPING box. It cannot cover a box that was
    # powered off or hibernated: nothing wakes it, StartWhenAvailable queues
    # every missed trigger, and on the next boot Task Scheduler releases them
    # ALL in the same second. Observed 2026-07-30 10:12:01-10:12:03 — 25 JARVIS
    # tasks fired inside three seconds; ten died 0xFFFF0000 and JARVIS-Agent-Dyno
    # died 0xC000012D (STATUS_COMMITMENT_LIMIT — the box ran out of commit
    # memory spawning ~25 powershell + claude processes at once). extro was in
    # the losing half on both 07-29 and 07-30, which is why its loop looked
    # individually broken when nothing about extro was wrong.
    #
    # RandomDelay applies to catch-up starts too, so the same dump spreads over
    # the window instead of one second. This is the fix the runner's own
    # concurrency-guard comment called for and never got.
    #
    # Per-entry override because the delay applies to EVERY fire, not just
    # catch-up: kenny's market reads are pinned to the tape (08:45 before the
    # open, 16:15 after the close) and must not drift 15 minutes.
    $delayMin = if ($null -ne $entry.RandomDelayMinutes) { [int]$entry.RandomDelayMinutes } else { 15 }
    $trigger = if ($entry.Daily) {
        New-ScheduledTaskTrigger -Daily -At $entry.At -RandomDelay (New-TimeSpan -Minutes $delayMin)
    } else {
        New-ScheduledTaskTrigger -Weekly -DaysOfWeek $entry.DaysOfWeek -At $entry.At -RandomDelay (New-TimeSpan -Minutes $delayMin)
    }

    # -PromptTemplate is passed EXPLICITLY, and it has to be. _runner.ps1 resolves
    # a multi-task agent with `Select-Object -First 1` (line ~174) and then falls
    # back to that first entry's PromptTemplate unless the arg overrides it. So
    # every second TaskName for an agent silently ran the FIRST entry's prompt.
    # That was not theoretical: JARVIS-Agent-Chairman-Digest (06:00) was declared
    # with chairman-morning-digest.md and had been executing chairman-daily.md --
    # the 05:00 steer prompt -- every morning since it was registered, because the
    # registry field was never handed to the runner. Found 2026-08-27 while adding
    # JARVIS-Agent-Bmw-Nightly, which would have run bmw-weekly.md for the same
    # reason. Passing it here makes each task self-describing and is a no-op for
    # every agent whose entries share one template (kenny's six market fires all
    # name kenny-markets.md).
    $argLine = "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`" -Agent $($entry.Agent)"
    if ($entry.PromptTemplate) {
        $argLine += " -PromptTemplate `"$($entry.PromptTemplate)`""
    }

    $action = New-ScheduledTaskAction `
        -Execute "powershell.exe" `
        -Argument $argLine `
        -WorkingDirectory $RepoRoot

    # -WakeToRun is load-bearing, not a nicety. This box sits in Modern Standby
    # overnight; without it a trigger does not wake the machine, StartWhenAvailable
    # queues the miss, and every skipped fire dumps at once the moment Kenneth opens
    # the lid. That batch-dump spawns ~20 concurrent `claude -p` processes which
    # collide and die (observed 2026-07-29 09:37: nine tasks failed 0x2/0xFFFF0000
    # in the same second). This was fixed once before and silently regressed --
    # re-registering a task REPLACES its settings, so the fix has to live here, in
    # the installer, or the next `install-cron` wipes it again.
    $settings = New-ScheduledTaskSettingsSet `
        -AllowStartIfOnBatteries `
        -DontStopIfGoingOnBatteries `
        -StartWhenAvailable `
        -WakeToRun `
        -RestartCount 2 `
        -RestartInterval (New-TimeSpan -Minutes 5)

    # 4-hour cap per run — generous; the runner's own max-turns is the real ceiling.
    $settings.ExecutionTimeLimit = "PT4H"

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
        -Description $entry.Description | Out-Null

    $schedLabel = if ($entry.Daily) { "daily @ $($entry.At)" } else { "$($entry.DaysOfWeek -join '/') @ $($entry.At)" }
    Write-Host "Registered $TaskName  ($schedLabel)" -ForegroundColor Green
}

# --- Daily brief delivery task ---------------------------------------------
#
# NOT a claude-agent run -- a plain deterministic PS script that lands the
# Chairman's 05:00 executive steer into journal/daily/<date>.md (the surface
# Kenneth actually opens). Registered here so the whole schedule lives in one
# auditable place. Fires at 05:45, after the Chairman's 05:00 run lands.
$DailyBriefScript = Join-Path $RepoRoot "bin\agents\daily-brief.ps1"
if (Test-Path $DailyBriefScript) {
    $dbTask    = "JARVIS-Daily-Brief"
    # Small jitter only: this writes the brief Kenneth reads at breakfast, and it
    # has to land after the Chairman's 05:00 run. 5 minutes is enough to break a
    # same-second collision without moving breakfast.
    $dbTrigger = New-ScheduledTaskTrigger -Daily -At "05:45" -RandomDelay (New-TimeSpan -Minutes 5)
    $dbAction  = New-ScheduledTaskAction `
        -Execute "powershell.exe" `
        -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$DailyBriefScript`"" `
        -WorkingDirectory $RepoRoot
    $dbSettings = New-ScheduledTaskSettingsSet `
        -AllowStartIfOnBatteries `
        -DontStopIfGoingOnBatteries `
        -StartWhenAvailable `
        -WakeToRun `
        -MultipleInstances IgnoreNew
    $dbSettings.ExecutionTimeLimit = "PT10M"
    $dbPrincipal = New-ScheduledTaskPrincipal `
        -UserId $env:USERNAME `
        -LogonType Interactive `
        -RunLevel Limited

    if (Get-ScheduledTask -TaskName $dbTask -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskName $dbTask -Confirm:$false
    }
    Register-ScheduledTask `
        -TaskName $dbTask `
        -Action $dbAction `
        -Trigger $dbTrigger `
        -Settings $dbSettings `
        -Principal $dbPrincipal `
        -Description "Delivers the Chairman 05:00 executive steer into journal/daily/<date>.md. Deterministic, no LLM call." | Out-Null
    Write-Host "Registered $dbTask  (daily @ 05:45)" -ForegroundColor Green
} else {
    Write-Host "Skipped JARVIS-Daily-Brief -- $DailyBriefScript not found." -ForegroundColor DarkGray
}

# ─── Autoresearch tasks (per-agent) ──────────────────────────────────────
#
# One task per agent tagged with an Autoresearch field in the registry. Each
# re-fires _autoresearch.ps1 -Agent <name> on RefireEveryMinutes:
#   window mode → WindowStart for WindowDurationHours (e.g. 00:00 +6h)
#   247 mode    → all day (24h)
# Replaces the old single JARVIS-Autoresearch-Overnight task. See
# bin/agents/_autoresearch.ps1.

$AutoresearchScript = Join-Path $RepoRoot "bin\agents\_autoresearch.ps1"
$arCfg = $global:JarvisAutoresearchConfig
$ti = (Get-Culture).TextInfo

# Retire the legacy single combined task if it's still registered.
if ($arCfg.LegacyTaskName -and (Get-ScheduledTask -TaskName $arCfg.LegacyTaskName -ErrorAction SilentlyContinue)) {
    Unregister-ScheduledTask -TaskName $arCfg.LegacyTaskName -Confirm:$false
    Write-Host "Retired legacy $($arCfg.LegacyTaskName)" -ForegroundColor Yellow
}

if (Test-Path $AutoresearchScript) {
    # Stagger per-agent start times so they don't all fire on the same instant
    # (the old behaviour: every task at 00:00, thrashing the shared log and the
    # claude CLI). The 2h repetition preserves each offset, so they never
    # realign. Paired with the lock-safe Write-NightLog in _autoresearch.ps1.
    $arStaggerMinutes = 3
    $arIndex = 0
    foreach ($entry in $global:JarvisAgentRegistry) {
        if (-not $entry.Autoresearch) { continue }
        $mode = $entry.Autoresearch.Mode
        $arTask = "JARVIS-Autoresearch-$($ti.ToTitleCase($entry.Agent))"
        $durationHours = if ($mode -eq "247") { 24 } else { $arCfg.WindowDurationHours }

        $arStartAt = ([datetime]::ParseExact($arCfg.WindowStart, "HH:mm", $null)).AddMinutes($arIndex * $arStaggerMinutes).ToString("HH:mm")
        $arIndex++

        # Daily trigger at the staggered start, carrying a repetition block so it
        # re-fires every RefireEveryMinutes for the window/day duration.
        # Jitter, same reason as the agent triggers above — autoresearch was 10 of
        # the 25 tasks in the 2026-07-30 10:12 dump. Safe to delay by more here:
        # these re-fire every RefireEveryMinutes anyway, so a shifted start costs
        # nothing while an unshifted one costs a dead run.
        $arTrigger = New-ScheduledTaskTrigger -Daily -At $arStartAt -RandomDelay (New-TimeSpan -Minutes 20)
        $arTrigger.Repetition = (New-ScheduledTaskTrigger -Once -At $arStartAt `
            -RepetitionInterval (New-TimeSpan -Minutes $arCfg.RefireEveryMinutes) `
            -RepetitionDuration (New-TimeSpan -Hours $durationHours)).Repetition

        $arAction = New-ScheduledTaskAction `
            -Execute "powershell.exe" `
            -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$AutoresearchScript`" -Agent $($entry.Agent)" `
            -WorkingDirectory $RepoRoot

        # IgnoreNew so a slow fire never stacks on the next interval.
        $arSettings = New-ScheduledTaskSettingsSet `
            -AllowStartIfOnBatteries `
            -DontStopIfGoingOnBatteries `
            -StartWhenAvailable `
            -WakeToRun `
            -MultipleInstances IgnoreNew `
            -RestartCount 1 `
            -RestartInterval (New-TimeSpan -Minutes 10)
        # Per-fire cap; the loop self-bounds at PerAgentWallMinutes (30m).
        $arSettings.ExecutionTimeLimit = "PT1H"

        $arPrincipal = New-ScheduledTaskPrincipal `
            -UserId $env:USERNAME `
            -LogonType Interactive `
            -RunLevel Limited

        if (Get-ScheduledTask -TaskName $arTask -ErrorAction SilentlyContinue) {
            Unregister-ScheduledTask -TaskName $arTask -Confirm:$false
        }

        Register-ScheduledTask `
            -TaskName $arTask `
            -Action $arAction `
            -Trigger $arTrigger `
            -Settings $arSettings `
            -Principal $arPrincipal `
            -Description "Autoresearch ($mode) for $($entry.Agent) — re-fires every $($arCfg.RefireEveryMinutes)min, day cap `$$($arCfg.PerAgentDailyBudgetUsd)." | Out-Null

        $label = if ($mode -eq "247") {
            "24/7 from $arStartAt every $($arCfg.RefireEveryMinutes)min"
        } else {
            "$arStartAt +$($durationHours)h every $($arCfg.RefireEveryMinutes)min"
        }
        Write-Host "Registered $arTask  ($label)" -ForegroundColor Cyan
    }
} else {
    Write-Host "Skipped autoresearch tasks — $AutoresearchScript not found." -ForegroundColor DarkGray
}

Write-Host ""
Write-Host "All agent tasks registered. Trigger a manual test with:"
Write-Host "  Start-ScheduledTask -TaskName 'JARVIS-Agent-Mercedes'"
Write-Host "  Start-ScheduledTask -TaskName 'JARVIS-Autoresearch-Kenny'"
Write-Host ""
Write-Host "Invoke runners directly without Task Scheduler:"
Write-Host "  powershell -NoProfile -ExecutionPolicy Bypass -File bin\agents\_runner.ps1 -Agent mercedes"
Write-Host "  powershell -NoProfile -ExecutionPolicy Bypass -File bin\agents\_autoresearch.ps1 -Agent kenny -DryRun"
Write-Host ""
Write-Host "Dry-run the autoresearch loop without spending tokens:"
Write-Host "  powershell -NoProfile -ExecutionPolicy Bypass -File bin\agents\_autoresearch.ps1 -DryRun"
