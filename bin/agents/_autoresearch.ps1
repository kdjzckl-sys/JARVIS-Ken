# Autoresearch improvement loop.
#
# Runs as one Task Scheduler task per tagged agent, staggered 3 min apart from
# 00:00 ET and re-firing every RefireEveryMinutes (120 = 2h). Window-mode agents
# fire only across the WindowDurationHours window (00:00 +6h); 247-mode agents
# fire all day. Schedule + budgets are defined in registry.ps1
# ($JarvisAutoresearchConfig); the tasks are registered by install-cron.ps1.
# For each agent with a scoring rubric, finds the most recent brief and tries
# to push its score higher. Karpathy-pattern: generate → score → keep if
# better → iterate.
#
# Differs from _score.ps1 (per-run scoring loop):
#   _score.ps1     — stops at FLOOR (12/20). "Hit quality bar, ship, done."
#                    Wraps each scheduled daytime run.
#   _autoresearch  — stops at CEILING (18/20). "Push beyond the bar."
#                    Stands alone as a scheduled job. Picks up where daytime
#                    runs left off.
#
# Stop conditions per agent (whichever fires first):
#   - Score >= $ScoreCeiling
#   - $MaxConsecutiveFlat consecutive non-improvements
#   - Per-agent spend >= $PerAgentBudgetUsd
#   - Per-agent wall clock >= $PerAgentWallMinutes
#   - Global per-fire spend >= $PerFireBudgetUsd (hard stop, exits the run)
#
# All numbers come from $global:JarvisAutoresearchConfig in registry.ps1.

[CmdletBinding()]
param(
    # If specified, only iterate this one agent. Otherwise iterates all
    # agents in the registry that have a scoring rubric and a recent brief.
    [string]$Agent,

    # Dry-run mode — score everything but never invoke the runner.
    # Useful for inspecting where each agent currently sits.
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
. "$PSScriptRoot\registry.ps1"

# Shared cost-ledger writer (see bin/lib/usage-ledger.ps1). This loop's own
# scoring calls were invisible to the ledger it reads to decide when to stop.
$LedgerLib = Join-Path (Split-Path -Parent $PSScriptRoot) "lib\usage-ledger.ps1"
if (Test-Path $LedgerLib) { . $LedgerLib } else { Write-Host "WARN: usage-ledger.ps1 not found; scoring spend will NOT be ledgered." }

$RepoRoot       = $global:JarvisRepoRoot
$Cfg            = $global:JarvisAutoresearchConfig
$Runner         = Join-Path $RepoRoot "bin\agents\_runner.ps1"
$LoopLog     = Join-Path $RepoRoot "runtime\autoresearch-loop.log"
$InboxPath      = Join-Path $RepoRoot "inbox.md"
$RunDir         = Join-Path $RepoRoot "runtime\autoresearch-loop"
if (-not (Test-Path $RunDir)) { New-Item -ItemType Directory -Path $RunDir -Force | Out-Null }

# ─── Helpers (defined before main loop — PS parses top-to-bottom) ─────────

function Write-LoopLog {
    param([string]$line, [string]$nightId)
    $stamped = "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') night=$nightId $line"

    # Several per-agent autoresearch tasks fire on the same window-start boundary
    # and all append to this one file. Add-Content takes an exclusive lock, so
    # simultaneous fires collide — and under $ErrorActionPreference='Stop' that
    # IOException is fatal (exit 1), killing the run before it logs anything.
    # Retry with jittered backoff so a lock collision is transient, never fatal.
    $maxAttempts = 8
    for ($attempt = 1; $attempt -le $maxAttempts; $attempt++) {
        try {
            Add-Content -Path $script:LoopLog -Value $stamped -Encoding utf8
            break
        } catch {
            if ($attempt -eq $maxAttempts) {
                Write-Host "WARN: night-log write dropped after $maxAttempts attempts: $($_.Exception.Message)"
                break
            }
            Start-Sleep -Milliseconds (50 * $attempt + (Get-Random -Maximum 100))
        }
    }
    Write-Host $stamped
}

function Get-BriefScore {
    param(
        [Parameter(Mandatory)][string]$BriefPath,
        [Parameter(Mandatory)][string]$RubricPath,
        # Cost-ledger attribution only. The overnight loop scores a brief at least
        # twice per iteration and, until 2026-08-17, recorded none of it -- so the
        # loop that reads spend to decide when to stop was blind to its own
        # scoring cost.
        [string]$Agent = ""
    )

    $rubric = Get-Content $RubricPath -Raw
    $brief  = Get-Content $BriefPath  -Raw

    $scorePrompt = @"
You are a strict, impartial brief evaluator. You are NOT the agent that wrote this brief.

Score the brief below using the rubric. Score each of the four dimensions 1-5 (integer). Total is the sum.

## Rubric
$rubric

## Brief to score
$brief

## Output format — exactly this JSON, no prose around it
{
  "specificity": <int 1-5>,
  "novelty": <int 1-5>,
  "actionability": <int 1-5>,
  "voice_fit": <int 1-5>,
  "total": <int 4-20>,
  "weakest_dimension": "<specificity|novelty|actionability|voice_fit>",
  "weakest_reason": "<one sentence why this dimension scored lowest>"
}
"@

    # Pipe via stdin — scoring prompts embed the full rubric + brief and
    # easily exceed Windows' 32KB command-line cap when passed as -p argument.
    $tempFile = [System.IO.Path]::GetTempFileName()
    Push-Location $script:RepoRoot
    try {
        Set-Content -Path $tempFile -Value $scorePrompt -Encoding utf8
        $raw = Get-Content -Raw $tempFile | & claude -p --output-format json --max-turns 5 --dangerously-skip-permissions --disallowedTools $(if (Get-Command Get-FleetDenyArg -ErrorAction SilentlyContinue) { Get-FleetDenyArg } else { 'mcp__claude_ai_Higgsfield,mcp__claude_ai_Higgsfield__*' }) 2>&1 | Out-String
    } finally {
        Pop-Location
        Remove-Item $tempFile -Force -ErrorAction SilentlyContinue
    }

    try {
        $envelope = $raw | ConvertFrom-Json
        if ($Agent -and (Get-Command Write-AgentUsage -ErrorAction SilentlyContinue)) {
            $st = if ($envelope.is_error) { "error" } else { "ok" }
            Write-AgentUsage -Agent $Agent -Lane "score" -Status $st `
                -CostUsd $envelope.total_cost_usd -Turns $envelope.num_turns `
                -DurationMs $envelope.duration_ms -Extra @{ src = "autoresearch" } `
                -RepoRoot $script:RepoRoot | Out-Null
        }
        $resultText = $envelope.result
        if ($resultText -match '\{[^{}]*"total"[^{}]*\}') {
            return $Matches[0] | ConvertFrom-Json
        }
    } catch {
        return $null
    }
    return $null
}

function Read-LatestSpendForAgent {
    param([string]$Agent, [string]$UsageLog)
    if (-not (Test-Path $UsageLog)) { return 0.0 }
    $todayPrefix = Get-Date -Format "yyyy-MM-dd"
    $sum = 0.0
    # EXACT agent token, not a substring. From 2026-08-17 the ledger also carries
    # lane rows (agent=<agent>-score, -judge, -reflect, -loop) written by
    # bin/lib/usage-ledger.ps1, and the old unanchored `agent=$Agent.*` matched
    # every one of them -- so an agent's per-agent cap here would silently start
    # including the cost of scoring and reflecting on its own output, while
    # _runner.ps1's guard (which compares with -eq) would not. Two guards
    # disagreeing about what an agent costs is worse than either policy.
    # Lane spend is deliberately OUTSIDE per-agent caps and inside the totals; to
    # fold it in, widen this back and make _runner.ps1's comparison match.
    Get-Content $UsageLog | ForEach-Object {
        if ($_ -match "^$todayPrefix.*\bagent=$Agent(\s|$).*cost_usd=([0-9.]+)") {
            $sum += [double]$Matches[2]
        }
    }
    return $sum
}

function Add-RevisionToFrontmatter {
    param(
        [string]$Content,
        [int]$PriorScore,
        [int]$NewScore,
        [int]$Iter
    )
    $ts = Get-Date -Format 'yyyy-MM-ddTHH:mm:ss'
    $newRevisionLine = "  - { iter: $Iter, prior_score: $PriorScore, new_score: $NewScore, ts: $ts, source: autoresearch_loop }"

    if ($Content -match "(?ms)^---\s*\n(.*?)^---\s*\n") {
        $fmBody = $Matches[1]
        if ($fmBody -match "(?m)^revisions:") {
            $updatedFm = $fmBody -replace "(?ms)(^revisions:\s*\n(?:^\s+-.*\n)*)", "`$1$newRevisionLine`n"
        } else {
            $updatedFm = $fmBody.TrimEnd() + "`nrevisions:`n$newRevisionLine`n"
        }
        return $Content -replace "(?ms)^---\s*\n.*?^---\s*\n", "---`n$updatedFm---`n"
    }
    return $Content
}

# ─── Main loop ────────────────────────────────────────────────────────────

$nightStart = Get-Date
$nightId    = $nightStart.ToString("yyyy-MM-ddTHH-mm")
$fireSpend = 0.0

Write-LoopLog "autoresearch_start" $nightId

# Pick agents to iterate. Only agents tagged with an Autoresearch field in the
# registry are eligible — everything else (extro, the reactive utility agents)
# is skipped silently.
$candidates = @()
foreach ($entry in $global:JarvisAgentRegistry) {
    if ($Agent -and $entry.Agent -ne $Agent) { continue }
    if (-not $entry.Autoresearch) { continue }

    $rubricPath = Join-Path $RepoRoot ".claude\scoring\$($entry.Agent).md"
    if (-not (Test-Path $rubricPath)) {
        Write-LoopLog "skip agent=$($entry.Agent) reason=no_rubric" $nightId
        continue
    }

    $agentWikiDir = Join-Path $RepoRoot "JARVIS\wiki\raw\agents\$($entry.Agent)"
    if (-not (Test-Path $agentWikiDir)) {
        Write-LoopLog "skip agent=$($entry.Agent) reason=no_briefs_yet" $nightId
        continue
    }
    $latest = Get-ChildItem -Path $agentWikiDir -Filter "*.md" -File |
        Sort-Object LastWriteTime -Descending |
        Select-Object -First 1
    if (-not $latest) {
        Write-LoopLog "skip agent=$($entry.Agent) reason=no_briefs_in_dir" $nightId
        continue
    }
    # 247-mode agents get a longer eligibility window (a weekly brief shouldn't
    # go stale 48h after it's written).
    $ageCap = if ($entry.Autoresearch.Mode -eq "247") { $Cfg.MaxBriefAgeHours247 } else { $Cfg.MaxBriefAgeHours }
    $ageHours = ((Get-Date) - $latest.LastWriteTime).TotalHours
    if ($ageHours -gt $ageCap) {
        Write-LoopLog "skip agent=$($entry.Agent) reason=brief_too_old hours=$([math]::Round($ageHours,1)) cap=$ageCap" $nightId
        continue
    }

    $candidates += @{
        Agent          = $entry.Agent
        BriefPath      = $latest.FullName
        BriefRelative  = "JARVIS/wiki/raw/agents/$($entry.Agent)/" + $latest.Name
        AgeHours       = $ageHours
        RubricPath     = $rubricPath
    }
}

if ($candidates.Count -eq 0) {
    Write-LoopLog "autoresearch_end no_candidates" $nightId
    return
}

Write-LoopLog "candidates=$($candidates.Count) agents=$(($candidates | ForEach-Object { $_.Agent }) -join ',')" $nightId

# Per-agent loop.
foreach ($c in $candidates) {
    $agentName = $c.Agent
    $agentStart = Get-Date
    $agentSpend = 0.0
    $iter = 0
    $consecutiveFlat = 0
    $usageLog = Join-Path $RepoRoot "runtime\agent-usage.log"

    # Per-day spend gate. With windowed / 24-7 re-firing, per-fire caps reset
    # each run, so this is what actually bounds daily spend. Sums all of today's
    # spend for the agent (daytime + prior fires) and skips if already at cap.
    $todaySpend = Read-LatestSpendForAgent -Agent $agentName -UsageLog $usageLog
    if ($todaySpend -ge $Cfg.PerAgentDailyBudgetUsd) {
        Write-LoopLog "agent=$agentName skip reason=daily_budget today_spend=$([math]::Round($todaySpend,2)) cap=$($Cfg.PerAgentDailyBudgetUsd)" $nightId
        continue
    }

    # Rolling 7-day group cap (registry.ps1 $JarvisWeeklyBudgetGroups). The runner
    # enforces it on every iteration regardless; checking first means an exhausted
    # group doesn't pay for an initial scoring call it cannot act on.
    $weekState = if (Get-Command Get-JarvisWeeklyBudgetState -ErrorAction SilentlyContinue) {
        Get-JarvisWeeklyBudgetState -ForAgent $agentName -LedgerPath $usageLog
    } else { $null }
    if ($weekState -and $weekState.SpentUsd -ge $weekState.CapUsd) {
        Write-LoopLog "agent=$agentName skip reason=weekly_group_budget group=$($weekState.Group) week_spend=$([math]::Round($weekState.SpentUsd,2)) cap=$($weekState.CapUsd)" $nightId
        continue
    }

    $currentScore = Get-BriefScore -BriefPath $c.BriefPath -RubricPath $c.RubricPath -Agent $agentName
    if (-not $currentScore) {
        Write-LoopLog "skip agent=$agentName reason=initial_score_failed" $nightId
        continue
    }

    Write-LoopLog "agent=$agentName start initial_score=$($currentScore.total) brief=$($c.BriefRelative)" $nightId

    if ($currentScore.total -ge $Cfg.ScoreCeiling) {
        Write-LoopLog "agent=$agentName skip reason=already_at_ceiling total=$($currentScore.total)" $nightId
        continue
    }

    $bestScore = $currentScore
    $bestBriefBackup = $c.BriefPath + ".best.bak"
    Copy-Item -Path $c.BriefPath -Destination $bestBriefBackup -Force

    while ($iter -lt $Cfg.PerAgentMaxIter) {
        $iter++

        # Stop guards.
        if ($fireSpend -ge $Cfg.PerFireBudgetUsd) {
            Write-LoopLog "agent=$agentName stop reason=fire_budget spend=$fireSpend" $nightId
            break
        }
        if ($agentSpend -ge $Cfg.PerAgentBudgetUsd) {
            Write-LoopLog "agent=$agentName stop reason=agent_budget spend=$agentSpend" $nightId
            break
        }
        $elapsedMin = ((Get-Date) - $agentStart).TotalMinutes
        if ($elapsedMin -ge $Cfg.PerAgentWallMinutes) {
            Write-LoopLog "agent=$agentName stop reason=wall_clock minutes=$([math]::Round($elapsedMin,1))" $nightId
            break
        }
        if ($consecutiveFlat -ge $Cfg.MaxConsecutiveFlat) {
            Write-LoopLog "agent=$agentName stop reason=converged flat_streak=$consecutiveFlat" $nightId
            break
        }
        $todaySpendNow = Read-LatestSpendForAgent -Agent $agentName -UsageLog $usageLog
        if ($todaySpendNow -ge $Cfg.PerAgentDailyBudgetUsd) {
            Write-LoopLog "agent=$agentName stop reason=daily_budget today_spend=$([math]::Round($todaySpendNow,2))" $nightId
            break
        }
        if ($weekState) {
            $weekNow = Get-JarvisWeeklyBudgetState -ForAgent $agentName -LedgerPath $usageLog
            if ($weekNow -and $weekNow.SpentUsd -ge $weekNow.CapUsd) {
                Write-LoopLog "agent=$agentName stop reason=weekly_group_budget week_spend=$([math]::Round($weekNow.SpentUsd,2)) cap=$($weekNow.CapUsd)" $nightId
                break
            }
        }

        # Improvement hint for the runner.
        $hintPath = Join-Path $RepoRoot "runtime\agents\$agentName\retry-hint.txt"
        $hintDir = Split-Path $hintPath -Parent
        if (-not (Test-Path $hintDir)) { New-Item -ItemType Directory -Path $hintDir -Force | Out-Null }
        $hint = @"
[Autoresearch improvement loop — iteration $iter of $($Cfg.PerAgentMaxIter)]

The current brief at $($c.BriefRelative) scored $($bestScore.total)/20.
Weakest dimension: $($bestScore.weakest_dimension).
Reason: $($bestScore.weakest_reason)

Your job is to produce a NEW brief on the same topic that scores higher than $($bestScore.total). Strengthen the $($bestScore.weakest_dimension) dimension specifically. Be concrete. Name actual companies, workflows, numbers, sources — anything the previous brief was vague about.

This is not a casual improvement pass. The brief replaces the prior one if (and only if) the new score beats $($bestScore.total). If you can't beat that score, the prior brief stays.
"@
        Set-Content -Path $hintPath -Value $hint -Encoding utf8

        if ($DryRun) {
            Write-LoopLog "agent=$agentName iter=$iter dry_run_would_invoke_runner" $nightId
            break
        }

        $spendBefore = Read-LatestSpendForAgent -Agent $agentName -UsageLog $usageLog

        # Re-invoke the runner. IgnoreBudget — we manage budget here.
        # SkipScoring — we do our own scoring loop.
        & $Runner -Agent $agentName -IgnoreBudget -SkipScoring

        $spendAfter = Read-LatestSpendForAgent -Agent $agentName -UsageLog $usageLog
        $iterSpend = if ($spendAfter -gt $spendBefore) { $spendAfter - $spendBefore } else { 0 }
        $agentSpend += $iterSpend
        $fireSpend += $iterSpend

        # Find the brief the runner wrote.
        $agentWikiDir = Join-Path $RepoRoot "JARVIS\wiki\raw\agents\$agentName"
        $newest = Get-ChildItem -Path $agentWikiDir -Filter "*.md" -File |
            Sort-Object LastWriteTime -Descending |
            Select-Object -First 1
        if (-not $newest -or $newest.FullName -eq $c.BriefPath) {
            Write-LoopLog "agent=$agentName iter=$iter result=no_new_brief" $nightId
            $consecutiveFlat++
            continue
        }

        $candidateScore = Get-BriefScore -BriefPath $newest.FullName -RubricPath $c.RubricPath -Agent $agentName
        if (-not $candidateScore) {
            Write-LoopLog "agent=$agentName iter=$iter result=score_failed" $nightId
            Remove-Item $newest.FullName -Force
            $consecutiveFlat++
            continue
        }

        $delta = $candidateScore.total - $bestScore.total
        Write-LoopLog "agent=$agentName iter=$iter candidate_score=$($candidateScore.total) prior=$($bestScore.total) delta=$delta spend=$([math]::Round($iterSpend,4))" $nightId

        if ($candidateScore.total -gt $bestScore.total) {
            # Improvement. Fold into the canonical brief at the original slug
            # (keeps any external references stable), append a revisions entry.
            $newContent = Get-Content $newest.FullName -Raw
            $newContent = Add-RevisionToFrontmatter `
                -Content $newContent `
                -PriorScore $bestScore.total `
                -NewScore $candidateScore.total `
                -Iter $iter
            Set-Content -Path $c.BriefPath -Value $newContent -Encoding utf8
            Remove-Item $newest.FullName -Force

            $bestScore = $candidateScore
            $consecutiveFlat = 0
            Copy-Item -Path $c.BriefPath -Destination $bestBriefBackup -Force

            $lastScorePath = Join-Path $RepoRoot "runtime\agents\$agentName\last-score.json"
            @{
                total = $bestScore.total
                specificity = $bestScore.specificity
                novelty = $bestScore.novelty
                actionability = $bestScore.actionability
                voice_fit = $bestScore.voice_fit
                scored_at = (Get-Date -Format 'yyyy-MM-ddTHH:mm:ss')
                brief = $c.BriefRelative
                source = "autoresearch_loop"
                iteration = $iter
            } | ConvertTo-Json | Set-Content -Path $lastScorePath -Encoding utf8

            if ($bestScore.total -ge $Cfg.ScoreCeiling) {
                Write-LoopLog "agent=$agentName stop reason=ceiling total=$($bestScore.total)" $nightId
                break
            }
        } else {
            Remove-Item $newest.FullName -Force
            $consecutiveFlat++
        }
    }

    if (Test-Path $bestBriefBackup) { Remove-Item $bestBriefBackup -Force }

    $totalMin = ((Get-Date) - $agentStart).TotalMinutes
    Write-LoopLog "agent=$agentName done iters=$iter final_score=$($bestScore.total) spend=$([math]::Round($agentSpend,4)) minutes=$([math]::Round($totalMin,1))" $nightId

    $deltaFromInitial = $bestScore.total - $currentScore.total
    if ($deltaFromInitial -gt 0) {
        $inboxLine = "[$(Get-Date -Format 'yyyy-MM-dd HH:mm')] autoresearch improved ${agentName}: $($currentScore.total)/20 -> $($bestScore.total)/20 ($iter iters, `$$([math]::Round($agentSpend,2)))"
        Add-Content -Path $InboxPath -Value $inboxLine -Encoding utf8
    }
}

Write-LoopLog "autoresearch_end total_spend=$([math]::Round($fireSpend,4)) candidates_processed=$($candidates.Count)" $nightId
