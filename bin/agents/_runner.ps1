# Generic agent runner.
#
# Invokes `claude -p` headlessly with an agent-specific prompt template,
# captures the JSON response, logs token usage + cost, appends a one-line
# notification to inbox.md.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass `
#     -File bin/agents/_runner.ps1 -Agent mercedes
#
# Pre-flight:
#   - registry.ps1 must be loaded (dot-sourced first by install-cron.ps1, or
#     loaded here for ad-hoc invocations).
#   - claude CLI on PATH.
#   - $env:ANTHROPIC_API_KEY set (or claude logged in).

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Agent,

    # When set, skip the daily-budget check. Used by manual `Start-ScheduledTask`
    # invocations where Kenneth wants the run regardless of spend.
    [switch]$IgnoreBudget,

    # When set, do not invoke the autoresearch scoring loop even if a rubric
    # exists. Used by callers that already wrap their own scoring.
    [switch]$SkipScoring
)

$ErrorActionPreference = "Stop"
. "$PSScriptRoot\registry.ps1"

# Append a line to a shared log/inbox file, tolerating transient file locks.
# Batch triggers fire ~20 agents that all append to inbox.md / agent-usage.log at
# once; a raw Add-Content under $ErrorActionPreference='Stop' throws on a lock
# collision and — when that happens AFTER a successful research run — kills the
# task with a non-zero exit and loses the usage accounting (observed 2026-06-27:
# vision ran, brief + JSON saved, but no status=ok line and task exit 0x1). Retry
# briefly; never let a logging hiccup fail an otherwise-successful run.
function Add-LineSafe {
    param([string]$Path, [string]$Value)
    for ($i = 0; $i -lt 6; $i++) {
        try { Add-Content -Path $Path -Value $Value -Encoding utf8 -ErrorAction Stop; return }
        catch { Start-Sleep -Milliseconds (150 * ($i + 1)) }
    }
    Write-Host "WARN: could not append to $Path after retries: $Value"
}

# An agent may have multiple schedule entries (e.g. kenny runs six reads —
# pre-market/open/midday/pre-close/close/post-close — each a distinct TaskName
# but all firing `_runner.ps1 -Agent kenny`). Take the
# first match — entries for the same agent share the same PromptTemplate/limits.
$entry = $global:JarvisAgentRegistry | Where-Object { $_.Agent -eq $Agent } | Select-Object -First 1
if (-not $entry) {
    Write-Error "Unknown agent: $Agent. Check bin/agents/registry.ps1."
}

$RepoRoot     = $global:JarvisRepoRoot
$PromptPath   = Join-Path $RepoRoot "bin\agents\prompts\$($entry.PromptTemplate)"
$LogDir       = Join-Path $RepoRoot "runtime\agents\$Agent"
$UsageLog     = Join-Path $RepoRoot "runtime\agent-usage.log"
$AutoresearchLog = Join-Path $RepoRoot "runtime\autoresearch.log"
$InboxPath    = Join-Path $RepoRoot "inbox.md"
$Timestamp    = Get-Date -Format "yyyy-MM-ddTHH-mm-ss"
$RunLog       = Join-Path $LogDir "$Timestamp.log"
$RunJson      = Join-Path $LogDir "$Timestamp.json"

if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir -Force | Out-Null }
if (-not (Test-Path $PromptPath)) {
    Write-Error "Prompt template missing: $PromptPath"
}

# ─── Budget check ──────────────────────────────────────────────────────────
# Two pools:
#   - Shared pool: agents without their own cap draw down $JarvisDailyBudgetUsd
#     collectively.
#   - Dedicated sub-budgets: any agent with a `DailyBudgetUsd` field in the
#     registry is carved OUT of the shared pool and checked against its OWN
#     today spend only. This keeps a high-frequency agent (e.g. kenny, 6 reads/
#     day) from starving the others or being starved by them.
if (-not $IgnoreBudget -and (Test-Path $UsageLog)) {
    $todayPrefix = Get-Date -Format "yyyy-MM-dd"

    # Agents with a dedicated daily budget (agent → cap). Sourced from the whole
    # registry, not just $entry, so the shared-pool sum can exclude them.
    $carvedAgents = @{}
    foreach ($e in $global:JarvisAgentRegistry) {
        if ($e.DailyBudgetUsd -and -not $carvedAgents.ContainsKey($e.Agent)) {
            $carvedAgents[$e.Agent] = [double]$e.DailyBudgetUsd
        }
    }

    $thisAgentSpend = 0.0
    $sharedPoolSpend = 0.0
    Get-Content $UsageLog | ForEach-Object {
        if ($_ -match "^$todayPrefix") {
            $lineAgent = if ($_ -match "agent=(\S+)") { $Matches[1] } else { "" }
            $lineCost  = if ($_ -match "cost_usd=([0-9.]+)") { [double]$Matches[1] } else { 0.0 }
            if ($lineAgent -eq $Agent) { $thisAgentSpend += $lineCost }
            if (-not $carvedAgents.ContainsKey($lineAgent)) { $sharedPoolSpend += $lineCost }
        }
    }

    $overBudget = $false; $capLabel = ""; $spentLabel = ""
    if ($carvedAgents.ContainsKey($Agent)) {
        $cap = $carvedAgents[$Agent]
        if ($thisAgentSpend -ge $cap) { $overBudget = $true; $capLabel = $cap; $spentLabel = $thisAgentSpend }
    } else {
        if ($sharedPoolSpend -ge $global:JarvisDailyBudgetUsd) { $overBudget = $true; $capLabel = $global:JarvisDailyBudgetUsd; $spentLabel = $sharedPoolSpend }
    }

    if ($overBudget) {
        $skipMsg = "[$(Get-Date -Format 'yyyy-MM-dd HH:mm')] $Agent SKIPPED — daily budget `$$capLabel hit (today: `$$spentLabel)"
        Add-LineSafe -Path $InboxPath -Value $skipMsg
        Add-LineSafe -Path $UsageLog  -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=skipped reason=budget today_spend=$spentLabel"
        Write-Host $skipMsg
        return
    }
}

# ─── Concurrency guard ─────────────────────────────────────────────────────
# A wake-from-standby batch dump fires every missed trigger in the same second.
# On 2026-07-29 09:37 that spawned ~20 concurrent `claude -p` processes and nine
# tasks died on the spot — 0x2 (process failed to start) and 0xFFFF0000 (abnormal
# exit). -WakeToRun on the triggers is the primary fix; this is the backstop for
# the case it cannot cover: a machine that was fully powered off, where every
# missed trigger is still queued by StartWhenAvailable and lands at once on boot.
#
# Counts ONLY fleet runs — lock files this runner wrote — never Kenneth's
# interactive Claude Code sessions, so a busy desktop never stalls the fleet.
# Self-healing: a lock whose PID is gone, or one older than the 4h task cap, is
# ignored and deleted, so a hard-killed run cannot wedge the gate shut.
$LockDir = Join-Path $RepoRoot "runtime\locks"
if (-not (Test-Path $LockDir)) { New-Item -ItemType Directory -Path $LockDir -Force | Out-Null }
$MyLock = Join-Path $LockDir "$Agent-$PID.lock"

function Get-ActiveRunnerCount {
    $n = 0
    foreach ($f in (Get-ChildItem $LockDir -Filter '*.lock' -File -ErrorAction SilentlyContinue)) {
        $alive = $false
        if ($f.BaseName -match '-(\d+)$' -and $f.LastWriteTime -gt (Get-Date).AddHours(-4)) {
            $alive = [bool](Get-Process -Id ([int]$Matches[1]) -ErrorAction SilentlyContinue)
        }
        if ($alive) { $n++ } else { Remove-Item $f.FullName -Force -ErrorAction SilentlyContinue }
    }
    return $n
}

$MaxConcurrentRuns = 4
$waitedSec = 0
while ((Get-ActiveRunnerCount) -ge $MaxConcurrentRuns -and $waitedSec -lt 900) {
    # Jitter, so agents released from the gate together don't immediately re-collide.
    $sleepSec = Get-Random -Minimum 20 -Maximum 45
    # ${Agent} delimited for the same reason as ${apiStatus} below: a bare
    # "$Agent:" parses as a scope qualifier and fails the whole file.
    Write-Host "${Agent}: $MaxConcurrentRuns fleet runs already active - waiting ${sleepSec}s (waited ${waitedSec}s)"
    Start-Sleep -Seconds $sleepSec
    $waitedSec += $sleepSec
}
# After the 15-minute window, proceed regardless: a delayed run beats a lost one,
# and RestartCount on the task is the last line of defence.
Set-Content -Path $MyLock -Value "$Agent $(Get-Date -Format s)" -Encoding utf8

# ─── Compose prompt ───────────────────────────────────────────────────────
$prompt = Get-Content $PromptPath -Raw

# If the previous run produced a retry hint, prepend it so the agent knows
# which dimension to strengthen. _score.ps1 writes this file; either _score.ps1
# itself cleans it up on success/exhaustion, or this run consumes and deletes it.
$RetryHintPath = Join-Path $RepoRoot "runtime\agents\$Agent\retry-hint.txt"
if (Test-Path $RetryHintPath) {
    $hint = Get-Content $RetryHintPath -Raw
    $prompt = @"
## Retry hint from prior scoring

$hint

---

$prompt
"@
    Remove-Item $RetryHintPath -Force
}

# ─── Invoke claude headlessly ─────────────────────────────────────────────
# --output-format json so we can parse token usage; --max-turns bounded by registry.
# --dangerously-skip-permissions because the agent needs to write to JARVIS/wiki/
# without interactive prompts.
#
# The prompt is piped via STDIN (below), NOT passed as `-p $prompt`. Agent prompt
# templates embed literal CLI flags in their text (e.g. the Send-AgentDispatch
# `-From "vision" -To "ultron"` instructions). As an argv element a long prompt
# brushing the Windows ~32K command-line limit — or a prompt that arrives as a
# string[] — gets splat-flattened so those embedded `-From`/`--max-turns` tokens
# reach claude.exe as real options ("error: unknown option '-From'", observed
# 2026-06-20 killing vision + others). STDIN removes both the length ceiling and
# the flag-injection class entirely. Mirrors _autoresearch.ps1's claude call.
$claudeArgs = @(
    "-p",
    "--output-format", "json",
    "--max-turns", $entry.MaxTurns.ToString(),
    "--dangerously-skip-permissions"
)
# Optional per-agent model override (registry `Model` field). Absent → CLI default.
if ($entry.Model) { $claudeArgs += @("--model", $entry.Model) }

# Invoke with one retry. Concurrent `claude -p` fires (batch triggers, or the
# autoresearch window stacking) occasionally return EMPTY stdout or non-JSON —
# a transient rate-limit/spawn collision, not a real failure. Without a retry
# the runner logged these as dead runs (observed 2026-06-12: 5 BOM-only logs,
# incl. kenny+ford failing the same second). Back off and try once more before
# giving up. The success path is unchanged.
$started = Get-Date
$rawOutput = ""
$json = $null
$maxAttempts = 2
for ($attempt = 1; $attempt -le $maxAttempts; $attempt++) {
    Push-Location $RepoRoot
    # claude.exe writes warnings (e.g. "no stdin data received in 3s") to stderr.
    # Under $ErrorActionPreference='Stop', 2>&1 turns any such line into a fatal
    # NativeCommandError that kills the run. Drop to Continue around just this call
    # so a benign warning never aborts an otherwise-successful run; the $json check
    # below is the real success gate.
    $prevEAP = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try {
        $rawOutput = $prompt | & claude @claudeArgs 2>&1 | Out-String
        $finished = Get-Date
    } finally {
        $ErrorActionPreference = $prevEAP
        Pop-Location
    }

    if (-not [string]::IsNullOrWhiteSpace($rawOutput)) {
        # claude.exe stderr warnings get merged ahead of the JSON via 2>&1, so the
        # captured text can be "Warning: ...{json}". Extract the JSON object (first
        # '{' to last '}') before parsing so stderr noise can't fail an otherwise
        # successful run. Falls back to the raw text if no braces are found.
        $jsonText = $rawOutput
        $first = $jsonText.IndexOf('{'); $lastB = $jsonText.LastIndexOf('}')
        if ($first -ge 0 -and $lastB -gt $first) { $jsonText = $jsonText.Substring($first, $lastB - $first + 1) }
        try { $json = $jsonText | ConvertFrom-Json } catch { $json = $null }
    }

    # A transient server-side overload (529 / any 5xx) comes back as VALID JSON
    # with is_error:true — so $json is truthy and the old `if ($json) break` took
    # it as a finished run, leaving the agent with no brief (observed 2026-06-21
    # killing spotter twice during an API overload). Treat it as retryable, same
    # as empty/non-JSON output. The success path is unchanged: a non-error $json
    # still breaks immediately.
    #
    # 429 splits in two and the difference matters. A plain rate-limit clears on
    # its own and is worth retrying. A monthly SPEND limit will not clear for
    # days — retrying just burns wall clock before failing anyway, so it is
    # terminal. Distinguish on the message body (observed 2026-07-29: the
    # catch-up sweep exhausted the monthly limit and rolls/maybach/chairman each
    # 429'd; all three were recorded as status=ok because nothing below this
    # point checked is_error at all).
    $isSpendLimit = $json -and $json.is_error -and ($json.result -match 'spend limit|usage limit')
    $transientApiError = $json -and $json.is_error -and -not $isSpendLimit -and
                         ($json.api_error_status -ge 500 -or $json.api_error_status -eq 429)
    if ($json -and -not $transientApiError) { break }
    if ($attempt -lt $maxAttempts) {
        $why = if ($transientApiError) { "API $($json.api_error_status) overload" } else { "empty/non-JSON output" }
        Write-Host "$Agent attempt ${attempt}: $why — retrying in 20s..."
        Start-Sleep -Seconds 20
        # Don't carry the errored object into the next iteration's success check.
        if ($transientApiError) { $json = $null }
    }
}

# Save raw output for debugging.
Set-Content -Path $RunLog -Value $rawOutput -Encoding utf8

# ─── Parse JSON response (already parsed in the retry loop above) ──────────
if ($json) {
    $json | ConvertTo-Json -Depth 20 | Set-Content -Path $RunJson -Encoding utf8
} else {
    $errMsg = "[$(Get-Date -Format 'yyyy-MM-dd HH:mm')] $Agent FAILED — non-JSON output (see $RunLog)"
    Add-LineSafe -Path $InboxPath -Value $errMsg
    Add-LineSafe -Path $UsageLog  -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=error reason=parse_failure cost_usd=0"
    Write-Error "JSON parse failed for $Agent. Raw output saved to $RunLog."
}

# ─── Hard failure gate ─────────────────────────────────────────────────────
# The CLI returns subtype:"success" even on an API error, so `is_error` is the
# ONLY trustworthy signal. Without this gate a 429/4xx fell straight through to
# the status=ok line below with cost_usd=0 and no brief — a false green that
# made a dead run indistinguishable from a cheap one in agent-usage.log, and
# let the sweep report 18/19 clean when three agents had produced nothing.
# Fail loudly here instead.
if ($json.is_error) {
    $apiStatus = if ($json.api_error_status) { $json.api_error_status } else { "unknown" }
    $reason    = if ($json.result) { ($json.result -replace '\s+', ' ').Trim() } else { $json.terminal_reason }
    Add-LineSafe -Path $UsageLog  -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=error reason=api_$apiStatus cost_usd=0 detail=`"$reason`""
    # ${} around the name is required, not cosmetic: PowerShell reads "$apiStatus:"
    # as a scope/drive-qualified variable and fails to parse the whole file.
    Add-LineSafe -Path $InboxPath -Value "[$(Get-Date -Format 'yyyy-MM-dd HH:mm')] $Agent FAILED — API ${apiStatus}: $reason"
    Write-Error "$Agent failed with API ${apiStatus}: $reason"
    Remove-Item $MyLock -Force -ErrorAction SilentlyContinue
    exit 1
}

# Field names — claude CLI JSON shape:
#   result, total_cost_usd, num_turns, duration_ms, session_id, usage{...}
$cost = if ($json.total_cost_usd) { [double]$json.total_cost_usd } else { 0.0 }
$turns = if ($json.num_turns) { [int]$json.num_turns } else { 0 }
$durationMs = ($finished - $started).TotalMilliseconds
$briefPath = $null

# Detect the brief the agent wrote. Primary method: scan the agent's wiki
# brief dir for the newest .md written during this run. This is robust to how
# the agent phrases its closing line — the old "Brief landed at" regex broke
# whenever the model paraphrased ("Brief saved", etc.), and even when it matched
# it captured a bare "wiki/..." path that _score.ps1 then resolved to the wrong
# place (missing the JARVIS/ prefix). The dir scan fixes both.
$AgentWikiDir = Join-Path $RepoRoot "JARVIS\wiki\raw\agents\$Agent"
if (Test-Path $AgentWikiDir) {
    $freshBrief = Get-ChildItem -Path $AgentWikiDir -Filter "*.md" -File |
        Where-Object { $_.LastWriteTime -ge $started } |
        Sort-Object LastWriteTime -Descending |
        Select-Object -First 1
    if ($freshBrief) {
        $briefPath = "JARVIS/wiki/raw/agents/$Agent/" + $freshBrief.Name
    }
}

# Legacy fallback: trust the agent's closing line only if the dir scan found
# nothing (e.g. an agent that writes to a non-standard path). Normalize a bare
# "wiki/..." to the "JARVIS/wiki/..." the rest of the pipeline expects.
if (-not $briefPath -and $json.result -match "Brief landed at (\S+\.md)") {
    $claimed = $Matches[1]
    if ($claimed -match "^wiki/") { $claimed = "JARVIS/$claimed" }
    $briefPath = $claimed
}

# ─── Notify ────────────────────────────────────────────────────────────────
$briefLabel = if ($briefPath) { $briefPath } else { "(no wiki brief — see $RunLog)" }
# Write the durable usage accounting FIRST. The brief already succeeded; budget
# tracking must not depend on the inbox write or the scoring step that follow.
$usageLine = "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=ok cost_usd=$cost turns=$turns duration_ms=$([int]$durationMs) brief=$briefLabel"
Add-LineSafe -Path $UsageLog -Value $usageLine

$inboxLine = "[$(Get-Date -Format 'yyyy-MM-dd HH:mm')] $Agent ran — $briefLabel (turns=$turns, cost=`$$([math]::Round($cost, 4)))"
Add-LineSafe -Path $InboxPath -Value $inboxLine

Write-Host $inboxLine

# ─── Autoresearch scoring loop ────────────────────────────────────────────
# Layered here so a manual run gets scored too. The retry loop lives in
# bin/agents/_score.ps1 — this is just the trigger.
$ScoringRubric = Join-Path $RepoRoot ".claude\scoring\$Agent.md"
$ScorerScript  = Join-Path $RepoRoot "bin\agents\_score.ps1"

# Markets reads aren't scoreable research briefs — the rubric expects an
# analysis brief, so scoring a `*-markets-*` read always returns "invalid" and
# burns a model call every run. Skip them. (Kenny's durable quant models go
# through the interactive subagent path, not this runner, so this only ever
# skips the autonomous terminal reads.)
$isMarketsRead = $briefPath -and ($briefPath -match '-markets-')

if (-not $SkipScoring -and -not $isMarketsRead -and (Test-Path $ScoringRubric) -and (Test-Path $ScorerScript) -and $briefPath) {
    Write-Host "Scoring $Agent brief…"
    # The run already succeeded and is logged above. A scorer error must not flip
    # the task to a non-zero exit, so isolate it.
    try { & $ScorerScript -Agent $Agent -BriefRelativePath $briefPath -RunJsonPath $RunJson }
    catch { Write-Host "WARN: scoring failed for $Agent (run already logged ok): $_" }
}

# Release the concurrency slot. Best-effort only — Get-ActiveRunnerCount already
# treats a lock whose PID has exited as free, so a hard kill here costs nothing.
Remove-Item $MyLock -Force -ErrorAction SilentlyContinue
