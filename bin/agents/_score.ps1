# Autoresearch scoring loop. Called by _runner.ps1 after a brief lands.
#
# Process:
#   1. Read the rubric at .claude/scoring/<agent>.md
#   2. Read the brief the agent wrote
#   3. Invoke `claude -p` with rubric + brief, ask for 4-dim scores (1-5 each)
#   4. Parse score, compare to runtime/agents/<agent>/last-score.json
#   5. If below floor (12/20) AND retries remaining: re-invoke _runner.ps1 with
#      a hint note pointing at the weakest dimension. Max 3 retries.
#   6. If still below floor after 3 retries: stamp the brief frontmatter with
#      `quality_warning: true` and surface in inbox.md with a ⚠️ prefix.
#
# Loop log: runtime/autoresearch.log — one line per scoring attempt.

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$Agent,
    [Parameter(Mandatory = $true)][string]$BriefRelativePath,
    [Parameter(Mandatory = $true)][string]$RunJsonPath,

    # Internal — set by recursive invocations to bound retries.
    [int]$RetryCount = 0
)

$ErrorActionPreference = "Stop"
. "$PSScriptRoot\registry.ps1"

# COST LEDGER. This scorer runs after EVERY brief _runner.ps1 produces, and until
# 2026-08-17 it recorded nothing in runtime/agent-usage.log — so the ledger showed
# the agent's cost but never the cost of scoring it. The scoring call already asks
# for --output-format json, so the envelope carries total_cost_usd; only the write
# was missing. Attributed as agent=<agent>-score, NOT agent=<agent>, so the
# dedicated DailyBudgetUsd caps that were tuned against the old accounting are not
# silently retuned. See bin/lib/usage-ledger.ps1.
$LedgerLib = Join-Path (Split-Path -Parent $PSScriptRoot) "lib\usage-ledger.ps1"
if (Test-Path $LedgerLib) { . $LedgerLib } else { Write-Host "WARN: usage-ledger.ps1 not found; scoring spend will NOT be ledgered." }
# Neutral cwd for the self-contained scoring call (2026-10-15). See bin/lib/neutral-cwd.ps1.
$NeutralCwdLib = Join-Path (Split-Path -Parent $PSScriptRoot) "lib\neutral-cwd.ps1"
if (Test-Path $NeutralCwdLib) { . $NeutralCwdLib }
# In-run spend caps for -IgnoreBudget runner calls (2026-10-15). See bin/lib/spend-guard.ps1.
$SpendGuardLib = Join-Path (Split-Path -Parent $PSScriptRoot) "lib\spend-guard.ps1"
if (Test-Path $SpendGuardLib) { . $SpendGuardLib }

$RepoRoot          = $global:JarvisRepoRoot
$RubricPath        = Join-Path $RepoRoot ".claude\scoring\$Agent.md"
$BriefAbsPath      = if ([System.IO.Path]::IsPathRooted($BriefRelativePath)) {
    $BriefRelativePath
} else {
    Join-Path $RepoRoot $BriefRelativePath
}
$LastScorePath     = Join-Path $RepoRoot "runtime\agents\$Agent\last-score.json"
$AutoresearchLog   = Join-Path $RepoRoot "runtime\autoresearch.log"
$InboxPath         = Join-Path $RepoRoot "inbox.md"
$RetryHintPath     = Join-Path $RepoRoot "runtime\agents\$Agent\retry-hint.txt"

$Floor = 12   # out of 20
$MaxRetries = 3

if (-not (Test-Path $RubricPath))   { Write-Host "No rubric for $Agent — skipping scoring."; return }
if (-not (Test-Path $BriefAbsPath)) { Write-Host "Brief not found at $BriefAbsPath — skipping scoring."; return }

$rubric = Get-Content $RubricPath -Raw
$brief  = Get-Content $BriefAbsPath -Raw

# ─── Compose scoring prompt ────────────────────────────────────────────────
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

# ─── Invoke scoring call ──────────────────────────────────────────────────
# Pipe via stdin — scoring prompts embed the full rubric + brief and easily
# exceed Windows' 32KB command-line cap when passed as -p argument.
$tempFile = [System.IO.Path]::GetTempFileName()
# Neutral cwd (2026-10-15, ANVIL). This prompt is self-contained (rubric + brief
# inline), so starting at the repo root only added the project CLAUDE.md + .mcp.json
# tool definitions to every call: $0.299 vs $0.131 per-call floor
# (docs/jarvis-usage-control.md). Same model (no --model either way), same prompt,
# same JSON envelope. Project hooks don't load there, so the scorer is also denied
# the exec/write tools a text grader never needs. Falls back to the repo root.
$scoreCwd = if (Get-Command Get-NeutralCwd -ErrorAction SilentlyContinue) { Get-NeutralCwd } else { $null }
if (-not $scoreCwd) { $scoreCwd = $RepoRoot }
$scoreDenyAlso = if ($global:JarvisNeutralCwdDeny) { $global:JarvisNeutralCwdDeny } else { @('Bash', 'PowerShell', 'Write', 'Edit', 'NotebookEdit') }
$scoreDeny = if (Get-Command Get-FleetDenyArg -ErrorAction SilentlyContinue) { Get-FleetDenyArg -Also $scoreDenyAlso } else { (@($scoreDenyAlso) + @('mcp__claude_ai_Higgsfield', 'mcp__claude_ai_Higgsfield__*')) -join ',' }
Push-Location $scoreCwd
try {
    Set-Content -Path $tempFile -Value $scorePrompt -Encoding utf8
    # Guard hook (ultron RG5-P1-1): every skip-permissions launch carries bin/loops/guard.ps1.
    # No guard = no scoring call (the score reads as failed, never as an unguarded run).
    $scoreGuard = @()
    try { . (Join-Path (Split-Path -Parent $PSScriptRoot) 'loops\guard-settings.ps1'); $scoreGuard = @(Get-GuardSettingsArgs -Deny ($scoreDeny -split ',')) } catch { $scoreGuard = @() }
    if ($scoreGuard.Count -eq 2) {
        $scoreRaw = Get-Content -Raw $tempFile | & claude -p --output-format json --max-turns 5 --dangerously-skip-permissions --disallowedTools $scoreDeny @scoreGuard 2>&1 | Out-String
    } else { $scoreRaw = 'refused: no guard hook (bin/loops/guard-settings.ps1)' }
} finally {
    Pop-Location
    Remove-Item $tempFile -Force -ErrorAction SilentlyContinue
}

# Extract the result field from claude's JSON envelope, then parse the inner JSON.
$scoreJson = $null
try {
    $envelope = $scoreRaw | ConvertFrom-Json
    # Ledger the scoring spend the moment the envelope is readable, BEFORE the
    # inner-JSON parse. A malformed score is still a paid call, and the two
    # `return`s below would otherwise drop the accounting for it entirely.
    if (Get-Command Write-AgentUsage -ErrorAction SilentlyContinue) {
        $scoreStatus = if ($envelope.is_error) { "error" } else { "ok" }
        $scoreReason = if ($envelope.is_error) { if ($envelope.subtype) { "api_$($envelope.subtype)" } else { "api_error" } } else { "" }
        Write-AgentUsage -Agent $Agent -Lane "score" -Status $scoreStatus -Reason $scoreReason `
            -CostUsd $envelope.total_cost_usd -Turns $envelope.num_turns -DurationMs $envelope.duration_ms `
            -Extra @{ retry = $RetryCount } -RepoRoot $RepoRoot | Out-Null
    }
    $resultText = $envelope.result
    # The scoring response is JSON-only per the prompt; try direct parse.
    # [^{}] spans newlines. The old '\{.*\}' never matched pretty-printed JSON, so
    # 9 of 10 paid calls 10-10..10-15 ended score_invalid (same regex as _autoresearch).
    if ($resultText -match '\{[^{}]*"total"[^{}]*\}') {
        $jsonBlob = $Matches[0]
        $scoreJson = $jsonBlob | ConvertFrom-Json
    }
} catch {
    # Unreadable envelope: the call still ran and still cost money. Record it as
    # UNKNOWN cost rather than not at all — a silent skip here is the same blind
    # spot the ledger wiring exists to close.
    if (Get-Command Write-AgentUsage -ErrorAction SilentlyContinue) {
        Write-AgentUsage -Agent $Agent -Lane "score" -Status "error" -Reason "envelope_unreadable" `
            -CostUsd 0 -Extra @{ retry = $RetryCount } -RepoRoot $RepoRoot `
            -Detail "score envelope did not parse; cost UNKNOWN, not zero" | Out-Null
    }
    Add-Content -Path $AutoresearchLog -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=score_parse_error retry=$RetryCount" -Encoding utf8
    Write-Host "Score parse failed for $Agent — skipping retry logic."
    return
}

if (-not $scoreJson -or -not $scoreJson.total) {
    Add-Content -Path $AutoresearchLog -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=score_invalid retry=$RetryCount" -Encoding utf8
    Write-Host "Score result invalid for $Agent."
    return
}

$total = [int]$scoreJson.total
$weakest = $scoreJson.weakest_dimension
$weakestReason = $scoreJson.weakest_reason

# ─── Compare to last score ────────────────────────────────────────────────
$priorTotal = -1
if (Test-Path $LastScorePath) {
    try {
        $prior = Get-Content $LastScorePath -Raw | ConvertFrom-Json
        $priorTotal = [int]$prior.total
    } catch {
        $priorTotal = -1
    }
}

$delta = if ($priorTotal -ge 0) { $total - $priorTotal } else { "n/a" }
Add-Content -Path $AutoresearchLog -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent retry=$RetryCount total=$total prior=$priorTotal delta=$delta weakest=$weakest brief=$BriefRelativePath" -Encoding utf8

# Persist new score as "last" so the next non-retry run compares against it.
# For retries, only persist if we're keeping this attempt.
$shouldPersistScore = ($total -ge $priorTotal -and $total -ge $Floor) -or ($RetryCount -ge $MaxRetries)

if ($shouldPersistScore) {
    $scoreOut = @{
        total = $total
        specificity = [int]$scoreJson.specificity
        novelty = [int]$scoreJson.novelty
        actionability = [int]$scoreJson.actionability
        voice_fit = [int]$scoreJson.voice_fit
        scored_at = (Get-Date -Format 'yyyy-MM-ddTHH:mm:ss')
        brief = $BriefRelativePath
        retry_count = $RetryCount
    }
    $scoreOut | ConvertTo-Json | Set-Content -Path $LastScorePath -Encoding utf8
}

# ─── Retry decision ───────────────────────────────────────────────────────
if ($total -ge $Floor) {
    Write-Host "$Agent scored $total/20 (>= floor $Floor) — keeping."
    if (Test-Path $RetryHintPath) { Remove-Item $RetryHintPath -Force }
    return
}

if ($RetryCount -ge $MaxRetries) {
    # Stamp the brief with quality_warning, surface in inbox with ⚠️
    $briefContent = Get-Content $BriefAbsPath -Raw
    if ($briefContent -match '(?ms)^---\s*\n.*?^---\s*\n') {
        # Inject quality_warning into frontmatter
        $updated = $briefContent -replace '(?ms)(^---\s*\n.*?)(^---\s*\n)', "`$1quality_warning: true`nquality_score: $total`nquality_weakest: $weakest`n`$2"
        Set-Content -Path $BriefAbsPath -Value $updated -Encoding utf8
    }
    $warnLine = "[$(Get-Date -Format 'yyyy-MM-dd HH:mm')] ⚠️ $Agent shipped $BriefRelativePath at $total/20 after $MaxRetries retries — weakest: $weakest ($weakestReason)"
    Add-Content -Path $InboxPath -Value $warnLine -Encoding utf8
    if (Test-Path $RetryHintPath) { Remove-Item $RetryHintPath -Force }
    Write-Host $warnLine
    return
}

# Retry budget (2026-10-15). The retry runs -IgnoreBudget, so without a cap one
# retry could spend anything. Cap = the agent's remaining DailyBudgetUsd, or $2
# when it has none; skip the retry when its median run wouldn't fit. Checked
# BEFORE the hint write so a skipped retry leaves no stale retry-hint.txt.
$retryBudget = $null
if (Get-Command Get-ScoreRetryBudget -ErrorAction SilentlyContinue) {
    $retryBudget = Get-ScoreRetryBudget -Agent $Agent -UsageLog (Join-Path $RepoRoot "runtime\agent-usage.log")
}
if (-not $retryBudget -or -not $retryBudget.Afford) {
    $capTxt = if ($retryBudget) { "cap=$($retryBudget.HeadroomUsd) median=$($retryBudget.MedianUsd)" } else { "cap=unknown (spend-guard.ps1 missing)" }
    Add-Content -Path $AutoresearchLog -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=retry_unaffordable retry=$($RetryCount + 1) $capTxt" -Encoding utf8
    $warnLine = "[$(Get-Date -Format 'yyyy-MM-dd HH:mm')] ⚠️ $Agent shipped $BriefRelativePath at $total/20, retry skipped ($capTxt) - weakest: $weakest ($weakestReason)"
    Add-Content -Path $InboxPath -Value $warnLine -Encoding utf8
    if (Test-Path $RetryHintPath) { Remove-Item $RetryHintPath -Force }
    Write-Host $warnLine
    return
}

# Retry: write a hint file the runner reads on its next invocation, then
# re-invoke the runner. The runner template includes a line that reads the
# hint file if present.
$hint = @"
Previous attempt scored $total/20. Weakest dimension: $weakest. Reason: $weakestReason.
Strengthen the $weakest dimension on this retry. Be concrete — name specific companies, workflows, numbers, or sources that the previous attempt was vague about.
"@
Set-Content -Path $RetryHintPath -Value $hint -Encoding utf8

Add-Content -Path $AutoresearchLog -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=retry retry=$($RetryCount + 1) reason=$weakest" -Encoding utf8
Write-Host "$Agent scored $total/20 — retrying (attempt $($RetryCount + 1) of $MaxRetries)…"

# Re-invoke the runner. SkipScoring so this scorer doesn't recursively spawn;
# we'll explicitly re-score below.
$Runner = Join-Path $RepoRoot "bin\agents\_runner.ps1"
& $Runner -Agent $Agent -IgnoreBudget -SkipScoring -MaxBudgetUsd $retryBudget.HeadroomUsd

# Find the newest brief the retry produced (it lands at a fresh timestamp).
$AgentWikiDir = Join-Path $RepoRoot "JARVIS\wiki\raw\agents\$Agent"
$newBrief = Get-ChildItem -Path $AgentWikiDir -Filter "*.md" -File |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1
# The newest brief must be a NEW one. A retry the runner refused (a budget skip,
# the weekly group cap) leaves the brief just scored as the newest file, and
# recursing on it would pay to re-score the same text up to $MaxRetries times.
$isSameBrief = $newBrief -and
    ([System.IO.Path]::GetFullPath($newBrief.FullName) -eq [System.IO.Path]::GetFullPath($BriefAbsPath))
if ($newBrief -and -not $isSameBrief) {
    $newRel = "JARVIS/wiki/raw/agents/$Agent/" + $newBrief.Name
    # Recurse with bumped retry count.
    & $PSCommandPath -Agent $Agent -BriefRelativePath $newRel -RunJsonPath $RunJsonPath -RetryCount ($RetryCount + 1)
} else {
    Write-Host "$Agent retry produced no new brief — bailing out of scoring loop."
}
