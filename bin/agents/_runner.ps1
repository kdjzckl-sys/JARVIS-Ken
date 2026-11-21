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
    [switch]$SkipScoring,

    # When set, ignore any cached result and force a fresh run. The cache is
    # keyed on the composed prompt, so this is the escape hatch for "the inputs
    # look identical but the world moved" — a re-run after a data correction,
    # or verifying a brief you suspect is wrong.
    [switch]$NoCache,

    # Run this agent against a different prompt template for one invocation.
    # $entry is resolved by Agent and takes the FIRST match, so a scoped one-off
    # (e.g. "enrich the queue you already built" rather than bmw's full weekly
    # sweep) had no way in short of adding a registry entry — which would also
    # register a scheduled task nobody wants. Everything else still comes from
    # the registry: budget, turn cap, token cap, brief gate, cache window. The
    # cache keys on the composed prompt, so an override can never collide with
    # the scheduled run's entry.
    [string]$PromptTemplate,

    # Pin the model for one invocation, overriding the registry entry's Model.
    # Same first-match problem as PromptTemplate: a second lane for an agent
    # (spotter's market lane) inherits the FIRST entry's model unless the task
    # says otherwise. Opt-in: no caller passed it before 2026-10-07, so every
    # existing task resolves exactly as before. Pass a FULL model id, never an
    # alias (CLAUDE.md section 8).
    [string]$Model,

    # Lower the per-run dollar ceiling (--max-budget-usd) for one invocation.
    # A ceiling on the ceiling: when the registry entry carries MaxBudgetUsd, the
    # smaller of the two wins, so an override can tighten a run (a lane probe at
    # $0.50) and can never loosen one. 0 / absent = the registry value alone.
    [double]$MaxBudgetUsd = 0,

    # Pass the rolling 7-day group cap ($JarvisWeeklyBudgetGroups, registry.ps1).
    # -IgnoreBudget does NOT pass it, by design: the automated re-run paths
    # (_score.ps1 retries, _autoresearch.ps1) all use -IgnoreBudget, and the group
    # cap exists to hold a weekly line those paths would otherwise walk through.
    # Manual only; no task or script passes this.
    [switch]$IgnoreWeeklyCap
)

$ErrorActionPreference = "Stop"
. "$PSScriptRoot\registry.ps1"
# Fleet-wide tool denies (Higgsfield ban, 2026-06-20; enforced 2026-10-09). Fails
# closed to a built-in floor, so a missing json can never silently re-allow a tool.
. (Join-Path (Split-Path -Parent $PSScriptRoot) "lib\fleet-deny.ps1")

# Append a line to a shared log/inbox file, tolerating transient file locks.
# Batch triggers fire ~20 agents that all append to inbox.md / agent-usage.log at
# once; a raw Add-Content under $ErrorActionPreference='Stop' throws on a lock
# collision and — when that happens AFTER a successful research run — kills the
# task with a non-zero exit and loses the usage accounting (observed 2026-06-27:
# vision ran, brief + JSON saved, but no status=ok line and task exit 0x1). Retry
# briefly; never let a logging hiccup fail an otherwise-successful run.
function Add-LineSafe {
    param([string]$Path, [string]$Value)
    # ONE LOCK ACROSS BOTH WRITES (added 2026-08-17). Add-LedgerSeal below locks the
    # CHAIN append, but this function's LEDGER append was unlocked -- so two writers
    # in the same instant could land their lines in the file in one order and their
    # hashes in the chain in the other, after which every hash from that point on
    # diverges and ledger-seal.ps1 -Verify reports "TAMPERING DETECTED" for what was
    # only a race.
    #
    # That is what actually happened. The chain diverged at ledger line 56 and
    # lines 55/56 are a bmw and a dyno stall-error written in the SAME SECOND
    # (2026-07-31T09:51:50) -- the exact signature. It read as tampering for 17
    # days. Only the cost ledger needs this; inbox.md is narrative, not chained.
    $ledgerMtx = $null
    if ($script:UsageLog -and $Path -eq $script:UsageLog) {
        try {
            $ledgerMtx = New-Object System.Threading.Mutex($false, "Global\JarvisLedgerChain")
            [void]$ledgerMtx.WaitOne(5000)
        } catch { $ledgerMtx = $null }
    }
    try {
    # Add-Content does not add a leading newline, so appending to a file whose
    # last line has no trailing newline GLUES the new entry onto it. Observed
    # 2026-07-29 in inbox.md: "...no context for what status was being
    # requested)[2026-07-29 11:16] inbox-processor ran - ...". That silently
    # corrupts the previous entry and breaks the "^\[" line counting the daily
    # brief uses. Normalise the file ending first.
    try {
        if (Test-Path $Path) {
            $raw = [System.IO.File]::ReadAllText($Path)
            if ($raw.Length -gt 0 -and -not $raw.EndsWith("`n")) {
                [System.IO.File]::AppendAllText($Path, [Environment]::NewLine)
            }
        }
    } catch { }   # best-effort; the append below is what matters
    for ($i = 0; $i -lt 6; $i++) {
        # The seal MUST NOT sit inside this try. A throw from it would land in
        # the catch and re-run Add-Content on the next pass, double-writing the
        # ledger line it was supposed to be protecting.
        $appended = $false
        try { Add-Content -Path $Path -Value $Value -Encoding utf8 -ErrorAction Stop; $appended = $true }
        catch { Start-Sleep -Milliseconds (150 * ($i + 1)) }
        if ($appended) {
            # Only the cost ledger is chained. inbox.md is narrative, not an
            # audit trail, and sealing it would produce noise with no claim.
            # -NoLock: the mutex is already held across this whole append.
            if ($script:UsageLog -and $Path -eq $script:UsageLog) { Add-LedgerSeal -Line $Value -NoLock }
            return
        }
    }
    Write-Host "WARN: could not append to $Path after retries: $Value"
    } finally {
        if ($ledgerMtx) { try { $ledgerMtx.ReleaseMutex() } catch {}; $ledgerMtx.Dispose() }
    }
}

# ─── Tamper-evidence for the cost ledger ───────────────────────────────────
# agent-usage.log is append-only by contract. On 2026-07-29 it was rewritten
# retroactively anyway (a $122.16 bmw line became cost_usd=0) by an agent
# running with --dangerously-skip-permissions. The edit happened to be correct,
# which is the whole problem: a silent correct edit is indistinguishable from a
# silent self-serving one, and THIS FILE FEEDS THE BUDGET GUARD above that
# decides whether an agent may run. An agent editing it edits its own spend
# permission.
#
# ACLs are not available as a control -- agents run as Kenneth with the runner's
# own rights, so anything that locks them out locks the runner out. Detection is
# what is reachable: chain each line as h(n)=SHA256(h(n-1)+"\n"+line(n)) into a
# file kept OUTSIDE the repo, so a repo restore or an agent working the tree
# does not take the evidence with it. bin/ledger-seal.ps1 -Verify reports the
# first divergent line. Best-effort by design: a seal failure must never fail an
# otherwise-successful agent run.
function Add-LedgerSeal {
    param([string]$Line, [switch]$NoLock)
    try {
        $chainDir  = Join-Path $env:LOCALAPPDATA "jarvis\ledger"
        $chainPath = Join-Path $chainDir "agent-usage.chain"
        if (-not (Test-Path $chainDir)) { New-Item -ItemType Directory -Path $chainDir -Force | Out-Null }
        # Cross-process mutex: waves run up to 4 agents concurrently and an
        # interleaved read-tail/append would chain off a stale predecessor and
        # corrupt the ordering for every line after it.
        # -NoLock: Add-LineSafe already holds this mutex across the ledger append
        # too, which is the stronger guarantee. See the note there.
        $mtx = $null
        if (-not $NoLock) { $mtx = New-Object System.Threading.Mutex($false, "Global\JarvisLedgerChain") }
        try {
            if ($mtx) { [void]$mtx.WaitOne(5000) }
            $prev = ""
            if (Test-Path $chainPath) {
                $tail = Get-Content $chainPath -Tail 1 -Encoding UTF8 -ErrorAction SilentlyContinue
                if ($tail) { $prev = $tail.Trim() }
            }
            $sha = [System.Security.Cryptography.SHA256]::Create()
            try {
                $bytes = [Text.Encoding]::UTF8.GetBytes($prev + "`n" + $Line)
                $hash  = -join ($sha.ComputeHash($bytes) | ForEach-Object { $_.ToString("x2") })
            } finally { $sha.Dispose() }
            Add-Content -Path $chainPath -Value $hash -Encoding utf8 -ErrorAction Stop
        } finally { if ($mtx) { $mtx.ReleaseMutex(); $mtx.Dispose() } }
    } catch {
        # DURABLE, not just host output. Ledger line 56 (2026-07-31) lost its seal
        # here and the only notice was this Write-Host, inside a headless scheduled
        # task -- i.e. nowhere. -Verify then reported TAMPERING for 17 days with no
        # record of why. Kept best-effort: logging must never fail a good run.
        Write-Host "WARN: ledger seal failed (run continues): $($_.Exception.Message)"
        try {
            $failLog = Join-Path (Join-Path $env:LOCALAPPDATA "jarvis\ledger") "seal-failures.log"
            Add-Content -Path $failLog -Encoding utf8 -ErrorAction Stop `
                -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') seal_failed pid=$PID msg=`"$(($_.Exception.Message -replace '\s+',' ').Replace('"',''''))`" line=`"$(($Line -replace '\s+',' ').Replace('"',''''))`""
        } catch { }
    }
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
$templateName = if ($PromptTemplate) { $PromptTemplate } else { $entry.PromptTemplate }
$PromptPath   = Join-Path $RepoRoot "bin\agents\prompts\$templateName"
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
$remainingDailyUsd = 0.0   # what is left of whichever pool governs this agent; feeds the per-run cap below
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

    # Every agent the registry actually schedules. The shared pool is sized for
    # THESE and only these.
    $registryAgents = @{}
    foreach ($e in $global:JarvisAgentRegistry) { $registryAgents[$e.Agent] = $true }

    $thisAgentSpend = 0.0
    $sharedPoolSpend = 0.0
    Get-Content $UsageLog | ForEach-Object {
        if ($_ -match "^$todayPrefix") {
            # A ledger line carrying `lane=` is a LOOP or sub-lane fire (wow-source-*,
            # clipper-ingest, extro-loop, *-score), not a scheduled registry agent.
            # Those lanes are already bounded by their own loop configs, so counting
            # them here billed them TWICE: once against their own cap, and again as a
            # tax on the $JarvisDailyBudgetUsd pool they never drew from.
            #
            # That double-count is what starved the tail of the queue. On 2026-09-07
            # the pool read $46.93 against a $30 cap by 14:25 and skipped mercedes,
            # vision, spotter, ferrari, extro and pirate for the day — but $41.89 of
            # that $46.93 was wow-* / clipper-ingest / extro-loop lane spend. The
            # registry agents were locked out of their own budget by lanes that had
            # already paid for themselves elsewhere. mercedes has not completed a run
            # since 2026-08-29 as a direct result.
            #
            # $thisAgentSpend is deliberately NOT filtered: an agent's own carve-out
            # should still see everything logged under its exact name.
            $isLaneFire = $_ -match "\slane="
            $lineAgent = if ($_ -match "agent=(\S+)") { $Matches[1] } else { "" }
            $lineCost  = if ($_ -match "cost_usd=([0-9.]+)") { [double]$Matches[1] } else { 0.0 }
            if ($lineAgent -eq $Agent) { $thisAgentSpend += $lineCost }
            if (-not $isLaneFire -and $registryAgents.ContainsKey($lineAgent) -and
                -not $carvedAgents.ContainsKey($lineAgent)) { $sharedPoolSpend += $lineCost }
        }
    }

    $overBudget = $false; $capLabel = ""; $spentLabel = ""
    if ($carvedAgents.ContainsKey($Agent)) {
        $cap = $carvedAgents[$Agent]
        if ($thisAgentSpend -ge $cap) { $overBudget = $true; $capLabel = $cap; $spentLabel = $thisAgentSpend }
    } else {
        if ($sharedPoolSpend -ge $global:JarvisDailyBudgetUsd) { $overBudget = $true; $capLabel = $global:JarvisDailyBudgetUsd; $spentLabel = $sharedPoolSpend }
    }
    $remainingDailyUsd = if ($carvedAgents.ContainsKey($Agent)) { $carvedAgents[$Agent] - $thisAgentSpend }
                         else { $global:JarvisDailyBudgetUsd - $sharedPoolSpend }

    if ($overBudget) {
        $skipMsg = "[$(Get-Date -Format 'yyyy-MM-dd HH:mm')] $Agent SKIPPED — daily budget `$$capLabel hit (today: `$$spentLabel)"
        Add-LineSafe -Path $InboxPath -Value $skipMsg
        Add-LineSafe -Path $UsageLog  -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=skipped reason=budget today_spend=$spentLabel"
        Write-Host $skipMsg
        return
    }
}

# ─── Rolling 7-day group cap ───────────────────────────────────────────────
# Outside the -IgnoreBudget block on purpose (see the -IgnoreWeeklyCap param).
# Only agents in $JarvisWeeklyBudgetGroups are affected; for every other agent
# Get-JarvisWeeklyBudgetState returns $null. Same skip contract as the daily
# check above: a ledger line, an inbox line, exit 0, before any lock is taken.
if (-not $IgnoreWeeklyCap -and (Get-Command Get-JarvisWeeklyBudgetState -ErrorAction SilentlyContinue)) {
    $weekState = Get-JarvisWeeklyBudgetState -ForAgent $Agent -LedgerPath $UsageLog
    if ($weekState -and $weekState.SpentUsd -ge $weekState.CapUsd) {
        $weekSpent = [math]::Round($weekState.SpentUsd, 2)
        $weekMsg = "[$(Get-Date -Format 'yyyy-MM-dd HH:mm')] $Agent SKIPPED — weekly group cap `$$($weekState.CapUsd) hit for $($weekState.Group) (7-day spend: `$$weekSpent)"
        Add-LineSafe -Path $InboxPath -Value $weekMsg
        Add-LineSafe -Path $UsageLog  -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=skipped reason=weekly_budget group=$($weekState.Group) week_spend=$weekSpent cap=$($weekState.CapUsd)"
        Write-Host $weekMsg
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

# Per-agent mutex. The gate below is a FLEET concurrency cap (4 runs total); it
# counts every lock regardless of agent, so it has never stopped one agent from
# running against itself. Two triggers for the same agent — JARVIS-Agent-Extro
# and JARVIS-Autoresearch-Extro, or a backlog replayed on wake — both pass it.
#
# Observed 2026-07-31: three concurrent extro instances. The third rewrote the
# daily brief from a snapshot taken before the other two committed, so two of the
# three passes were destroyed and ~$21 bought one usable brief. Any agent that
# mutates shared state (kenny wrote markets-open.md four times over) has the same
# failure. Skip rather than queue: the next trigger picks the work up, and a
# delayed pass beats a corrupted one.
foreach ($f in (Get-ChildItem $LockDir -Filter "${Agent}-*.lock" -File -ErrorAction SilentlyContinue)) {
    if ($f.BaseName -notmatch '-(\d+)$') { continue }
    $otherPid = [int]$Matches[1]
    if ($otherPid -eq $PID) { continue }
    # Same self-healing rules as Get-ActiveRunnerCount: a lock whose process is
    # gone, or one past the 4h task cap, is debris and must not wedge the agent.
    if ($f.LastWriteTime -le (Get-Date).AddHours(-4)) {
        Remove-Item $f.FullName -Force -ErrorAction SilentlyContinue; continue
    }
    if (-not (Get-Process -Id $otherPid -ErrorAction SilentlyContinue)) {
        Remove-Item $f.FullName -Force -ErrorAction SilentlyContinue; continue
    }
    Add-LineSafe -Path $UsageLog -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=skipped reason=already_running pid=$otherPid"
    Write-Host "${Agent}: already running (pid $otherPid) - skipping this trigger"
    exit 0
}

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

# Commit charge, same counters and fail-open contract as agent-reaper.ps1's copy:
# -1 means "unreadable", and every caller must treat that as "do not block".
# Measured 2026-08-02: a claude run costs 671MB mean (min 636 / max 729) against a
# 39,068MB commit limit - so ONE agent is ~1.7% and harmless. The failure mode is
# never one agent; it is the 25-task catch-up dump, which is 43% of the limit
# arriving in the same second. This gate turns that stampede into a queue.
function Get-CommitPct {
    try {
        $c = (New-Object System.Diagnostics.PerformanceCounter("Memory","Committed Bytes")).RawValue
        $l = (New-Object System.Diagnostics.PerformanceCounter("Memory","Commit Limit")).RawValue
        if ($l -le 0) { return -1 }
        return [math]::Round(100.0 * $c / $l, 1)
    } catch { return -1 }
}

$MaxConcurrentRuns = 4
$AdmitCommitPct    = 88   # wait while at/above this; matches agent-reaper's PressurePct
$DeferCommitPct    = 95   # refuse to spawn at/above this; where 0xC000012D lives
# RAM floor (2026-10-27): a spawn under the floor can push Claude Code's low-memory reaper into
# killing every interactive seat and tab. Same number as the Agent|Workflow hook, one source:
# bin/agents/ram-floor.json. Proposal: os/forge/proposals/2026-10-27-fanout-ram-guard.md.
$RamFloorMb = 1500
try { $RamFloorMb = [int]((Get-Content (Join-Path $PSScriptRoot 'ram-floor.json') -Raw | ConvertFrom-Json).floor_mb) } catch { }
function Get-FreeMb {
    try { return [int](New-Object System.Diagnostics.PerformanceCounter("Memory","Available MBytes")).RawValue } catch { return -1 }
}

$waitedSec = 0
while ($waitedSec -lt 900) {
    $active = Get-ActiveRunnerCount
    $commit = Get-CommitPct
    $why = $null
    if ($active -ge $MaxConcurrentRuns) { $why = "$MaxConcurrentRuns fleet runs already active" }
    elseif ($commit -ge 0 -and $commit -ge $AdmitCommitPct) { $why = "commit charge ${commit}% >= ${AdmitCommitPct}%" }
    else {
        $free = Get-FreeMb
        if ($free -ge 0 -and $free -lt $RamFloorMb) { $why = "free RAM ${free} MB < ${RamFloorMb} MB floor" }
    }
    if (-not $why) { break }
    # Jitter, so agents released from the gate together don't immediately re-collide.
    $sleepSec = Get-Random -Minimum 20 -Maximum 45
    # ${Agent} delimited for the same reason as ${apiStatus} below: a bare
    # "$Agent:" parses as a scope qualifier and fails the whole file.
    Write-Host "${Agent}: $why - waiting ${sleepSec}s (waited ${waitedSec}s)"
    Start-Sleep -Seconds $sleepSec
    $waitedSec += $sleepSec
}

# After the 15-minute window, proceed regardless -- a delayed run beats a lost one,
# and RestartCount on the task is the last line of defence.
#
# EXCEPT under genuine commit exhaustion. The original "proceed regardless" rule
# assumed proceeding yields a run. Past $DeferCommitPct it does not: 2026-07-30 saw
# ten agents exit 0xFFFF0000 and JARVIS-Agent-Dyno exit 0xC000012D
# (STATUS_COMMITMENT_LIMIT) out of one 25-task dump. So proceeding here is not "a
# delayed run" -- it is a lost run PLUS collateral damage to every sibling that was
# going to succeed. Deferring loses strictly less. Logged as its own status so a
# deferral is never mistaken for an agent fault.
$finalCommit = Get-CommitPct
if ($finalCommit -ge 0 -and $finalCommit -ge $DeferCommitPct) {
    Add-LineSafe -Path $UsageLog -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=deferred reason=commit_pressure commit=$finalCommit"
    Write-Host "${Agent}: deferred - commit charge ${finalCommit}% >= ${DeferCommitPct}%, not spawning into an OOM"
    exit 0
}
# Same reasoning for the RAM floor: a spawn into a box below it risks the seats, not just this run.
$finalFree = Get-FreeMb
if ($finalFree -ge 0 -and $finalFree -lt $RamFloorMb) {
    Add-LineSafe -Path $UsageLog -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=deferred reason=ram_floor free=$finalFree floor=$RamFloorMb"
    Write-Host "${Agent}: deferred - free RAM ${finalFree} MB < ${RamFloorMb} MB floor, not spawning into the reaper"
    exit 0
}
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

# ─── Result cache ─────────────────────────────────────────────────────────
# Serve an existing brief instead of paying for the same work twice. Policy and
# the reasoning behind each window live in registry.ps1
# ($global:JarvisAgentCacheTtlMin); an agent with no window always runs.
#
# Keyed on the fully composed prompt — including any retry hint — so a retry run
# is always a miss and genuinely re-runs. Placed here rather than before the
# concurrency gate because the prompt has to exist to be hashed; a hit that waited
# on the gate still costs nothing but wall clock.
$CacheDir = Join-Path $RepoRoot "runtime\agent-cache\$Agent"
$cacheTtlMin =
    if ($entry.CacheTtlMinutes) { [int]$entry.CacheTtlMinutes }
    elseif ($global:JarvisAgentCacheTtlMin -and $global:JarvisAgentCacheTtlMin.ContainsKey($Agent)) {
        [int]$global:JarvisAgentCacheTtlMin[$Agent]
    } else { 0 }

$cacheKey = $null
if ($cacheTtlMin -gt 0) {
    $sha = [System.Security.Cryptography.SHA256]::Create()
    try {
        $cacheKey = ([System.BitConverter]::ToString(
            $sha.ComputeHash([System.Text.Encoding]::UTF8.GetBytes("$Agent`n$prompt"))
        ) -replace '-', '').Substring(0, 32).ToLower()
    } finally { $sha.Dispose() }
}

if ($cacheKey -and -not $NoCache) {
    $hitFile = Join-Path $CacheDir "$cacheKey.json"
    if (Test-Path $hitFile) {
        try { $hit = Get-Content $hitFile -Raw -Encoding utf8 | ConvertFrom-Json } catch { $hit = $null }
        $ageMin = if ($hit -and $hit.ts) { ((Get-Date) - [datetime]$hit.ts).TotalMinutes } else { [double]::MaxValue }
        # The brief must still be on disk. An entry pointing at a deleted or moved
        # brief is worse than a miss: it would report success and hand the pipeline
        # a path that resolves to nothing.
        $briefStillThere = $hit -and $hit.brief -and
                           (Test-Path (Join-Path $RepoRoot ($hit.brief -replace '/', '\')))
        if ($ageMin -lt $cacheTtlMin -and $briefStillThere) {
            $ageLabel = [int]$ageMin
            $savedLabel = if ($hit.cost) { $hit.cost } else { 0 }
            # status=cached is its own verdict, NOT ok and NOT error: the agent did
            # not run, so this is no evidence about its health. agent_bus.py's
            # _latest_ledger_runs matches only " status=ok"/" status=error" and
            # ignores this line, which is what keeps a cache hit from clearing a
            # real failure flag on the cockpit badge.
            Add-LineSafe -Path $UsageLog -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=cached cost_usd=0 age_min=$ageLabel saved_usd=$savedLabel brief=$($hit.brief)"
            Write-Host "${Agent}: cache hit (${ageLabel}m old, TTL ${cacheTtlMin}m) - serving $($hit.brief), skipped a `$$savedLabel run"
            Remove-Item $MyLock -Force -ErrorAction SilentlyContinue
            exit 0
        }
    }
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
if ($Model) { $claudeArgs += @("--model", $Model) }
elseif ($entry.Model) { $claudeArgs += @("--model", $entry.Model) }

# Run AS the agent (registry `RunAsAgent`, opt-in, 2026-10-09). `--agent <name>`
# loads .claude/agents/<name>.md as the session, the same engine subagent_client's
# claude path uses. Needed because the self-spawn deny below blocks Agent(<agent>):
# a template that says "dispatch the <agent> subagent" cannot, and the run falls
# back to a general-purpose subagent that never sees the agent definition. Under
# --agent that deny is still right; it stops recursion. Entries without the flag
# run exactly as before.
# A lane can opt in per PROMPT TEMPLATE ($JarvisTemplateRunAsAgent, registry.ps1),
# because first-match resolution gives every lane of an agent its first entry's flags.
# Reel Studio (2026-10-13): aston's weekly entry has no RunAsAgent, but its studio lane
# must run AS aston so .claude/agents/aston.md (voice, no-fabrication) loads.
$templateRunsAsAgent = $global:JarvisTemplateRunAsAgent -and ($global:JarvisTemplateRunAsAgent -contains $templateName)
if ($entry.RunAsAgent -or $templateRunsAsAgent) { $claudeArgs += @("--agent", $Agent) }

# ─── Foreground-only subagents ─────────────────────────────────────────────
# In print mode the model can launch subagents/shells with run_in_background,
# end its turn "waiting to be notified", and the CLI then idles up to
# CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS (600s) before killing the background work
# and exiting. The run reports a clean end_turn and files nothing. 16 runs
# 2026-07-31..10-02 (bmw 4, extro 6, hunter 6) carry the signature, $334.74
# total; 10 of them filed no deliverable ($173.23).
# CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1 removes run_in_background from the
# Agent AND Bash tool schemas (probed on CLI 2.1.287, 2026-10-02: the param is
# gone with the var set, present without). Do NOT "fix" this by raising the
# wait ceiling: CEILING=0 trades a kill for an unbounded hang under a 4h lock.
$env:CLAUDE_CODE_DISABLE_BACKGROUND_TASKS = "1"

# No self-spawn. The per-agent mutex above is keyed on runner lock files, so it
# only stops a second RUNNER dispatch; an Agent-tool spawn of the agent's own
# subagent_type happens inside this claude.exe and never touches it (bmw
# 2026-10-02 spawned a `bmw` subagent mid-run). A deny rule is enforced even
# under --dangerously-skip-permissions (docs: permission-modes, "Deny rules
# block in every mode, including bypassPermissions").
#
# The same flag carries the fleet-wide denies (bin/lib/fleet-deny.json: the
# Higgsfield connector, banned 2026-06-20). ONE comma-joined argument: the flag is
# variadic, and a second occurrence is not worth betting the self-spawn deny on.
$claudeArgs += @("--disallowedTools", (Get-FleetDenyArg -Also @("Agent($Agent)")))

# Guard hook (ultron RG5-P1-1, 2026-11-20). Until today this launcher ran extro, hunter, pirate
# and the rest of the daily fleet with --dangerously-skip-permissions and NO PreToolUse guard,
# while spawn.py and the bus engine already passed one. bin/loops/guard.ps1 now rides inline via
# --settings, built by bin/loops/guard-settings.ps1 (the same JSON as spawn.py, quoted so PS 5.1
# delivers it to claude.exe intact). No guard, no run: the lock is released and the run refused.
# The check is positive (is --settings in the arguments?), so no error path can skip it.
$gmsg = $null
try {
    . (Join-Path (Split-Path -Parent $PSScriptRoot) 'loops\guard-settings.ps1')
    $claudeArgs += @(Get-GuardSettingsArgs -Deny ((Get-FleetDenyArg -Also @("Agent($Agent)")) -split ','))
} catch { $gmsg = ("$($_.Exception.Message)" -replace '[\r\n"]+', ' ').Trim() }
if ($claudeArgs -notcontains '--settings') {
    if (-not $gmsg) { $gmsg = 'guard arguments missing' }
    Add-LineSafe -Path $UsageLog  -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=error reason=no_guard cost_usd=0 detail=`"$gmsg`""
    Add-LineSafe -Path $InboxPath -Value "[$(Get-Date -Format 'yyyy-MM-dd HH:mm')] $Agent REFUSED - no guard hook (bin/loops/guard-settings.ps1): $gmsg"
    Write-Host "${Agent}: refusing an unguarded run: $gmsg"
    Remove-Item $MyLock -Force -ErrorAction SilentlyContinue
    exit 2
}

# Optional PER-RUN dollar ceiling (registry `MaxBudgetUsd`). --max-budget-usd is
# print-mode-only and counts subagent spend toward the cap. This is the bound
# --max-turns cannot provide: turns get monotonically more expensive as context
# grows, so a turn cap bounds count, not spend (bmw, 2026-09-07: $22.08 in FIVE
# turns against a 20-turn cap).
#
# No retry/logging changes are needed for a budget stop. It returns is_error:true
# with a named terminal_reason and no api_error_status, so the classifier below
# scores it NOT-transient (it matches neither the 5xx/429 test nor the
# terminal_reason -eq 'api_error' stall test) and breaks without a second run,
# and the hard failure gate logs reason=api_<terminal_reason> with the real cost
# already paid. Verified by reading those two paths, NOT by triggering a cap —
# if a capped run ever shows up as reason=api_unknown, that assumption is what
# broke.
#
# -MaxBudgetUsd (param) can only lower it: the smaller of the two wins.
$runBudgetUsd = if ($entry.MaxBudgetUsd) { [double]$entry.MaxBudgetUsd } else { 0.0 }
if ($MaxBudgetUsd -gt 0) {
    $runBudgetUsd = if ($runBudgetUsd -gt 0) { [math]::Min($runBudgetUsd, $MaxBudgetUsd) } else { $MaxBudgetUsd }
}
# Default (2026-10-28): with no explicit cap, one run may spend at most what is left of
# the daily pool that governs it. The budget check above only gates the START of a run,
# so bmw's 2026-10-26 fire spent $18.70 against an $8/day carve-out and still died at
# max-turns. A run can no longer overshoot its own day.
if ($runBudgetUsd -le 0 -and $remainingDailyUsd -gt 0) { $runBudgetUsd = [math]::Round($remainingDailyUsd, 2) }
if ($runBudgetUsd -gt 0) { $claudeArgs += @("--max-budget-usd", $runBudgetUsd.ToString([System.Globalization.CultureInfo]::InvariantCulture)) }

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
    # A connection that dies mid-stream carries NO api_error_status — there is no
    # HTTP status line to report, so the field comes back $null and the numeric
    # tests below both read false ($null -ge 500 is False, not an error). That
    # classified an obviously transient failure as terminal and skipped the retry
    # entirely. Observed 2026-07-31 09:51:50: bmw AND dyno both died on "API Error:
    # Response stalled mid-stream", zero retries between them, and the Auctus
    # pipeline lost the whole morning. Absence of a status code is itself the
    # signal — a real 4xx (400/401/403 — bad request, bad key) always carries one
    # and stays terminal, so this does not resurrect unretryable failures.
    # ...but "no status code" alone is too broad: a run that exhausts its turn
    # budget also reports api_error_status $null, and retrying THAT just burns a
    # second full run into the same wall (dyno, 2026-07-31 15:23 — 21 turns,
    # $2.84, would have paid it twice). terminal_reason is the discriminator:
    # 'api_error' is the transport dying, 'max_turns'/'max_tokens' is a budget the
    # agent deterministically spent. Fall back to matching the message text for
    # payloads that carry no terminal_reason at all.
    $noStatusApiError = $json -and $json.is_error -and -not $isSpendLimit -and
                        (-not $json.api_error_status) -and
                        ($json.terminal_reason -eq 'api_error' -or
                         $json.result -match 'stalled mid-stream|Connection error|network error|socket hang up')
    $transientApiError = $json -and $json.is_error -and -not $isSpendLimit -and
                         ($json.api_error_status -ge 500 -or $json.api_error_status -eq 429 -or $noStatusApiError)
    if ($json -and -not $transientApiError) { break }
    if ($attempt -lt $maxAttempts) {
        $why = if ($noStatusApiError)   { "API error with no status (stream stall / dropped connection)" }
               elseif ($transientApiError) { "API $($json.api_error_status) overload" }
               else                        { "empty/non-JSON output" }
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
    # Prefer terminal_reason over the literal "unknown" when there is no HTTP
    # status. A turn-budget exhaustion carries api_error_status $null, so it used
    # to land in the ledger as `reason=api_unknown` — indistinguishable from a
    # dropped connection, and it sent this investigation chasing an API fault when
    # dyno had simply run out of turns. `reason=api_max_turns` says what happened.
    # 'api_error' itself is skipped — the label is already prefixed "api_", and
    # `reason=api_api_error` reads like a bug. Stalls keep reason=api_unknown and
    # carry their text in detail=; only a NAMED terminal reason earns the slot.
    $apiStatus = if ($json.api_error_status) { $json.api_error_status }
                 elseif ($json.terminal_reason -and $json.terminal_reason -ne 'api_error') { $json.terminal_reason }
                 else { "unknown" }
    $reason    = if ($json.result) { ($json.result -replace '\s+', ' ').Trim() } else { $json.terminal_reason }
    # Record what the failed run ACTUALLY cost, not 0. A run that dies mid-stream
    # has already paid for every turn it completed (bmw's 09:51:50 stall burned
    # $0.73 across 3 turns and was logged as $0.00). Hardcoding zero here made the
    # ledger understate real spend, which matters because the daily budget gate
    # above reads this same file — failures were invisible to the cap that exists
    # to stop runaway spend.
    # Fixed-point + invariant culture: the readers above match cost_usd=([0-9.]+),
    # which a scientific-notation double ("1E-05") or a comma decimal separator
    # would silently mis-parse into a wildly wrong number.
    $failCost = if ($json.total_cost_usd) {
        ([double]$json.total_cost_usd).ToString('0.########', [System.Globalization.CultureInfo]::InvariantCulture)
    } else { '0' }
    Add-LineSafe -Path $UsageLog  -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=error reason=api_$apiStatus cost_usd=$failCost detail=`"$reason`""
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

# ─── No-brief gate ─────────────────────────────────────────────────────────
# A brief-writing agent that filed nothing did NOT succeed, however cleanly the
# CLI exited. Without this the ledger recorded bmw's 2026-07-31 run — 25 minutes,
# $37.38, 125% of the daily fleet cap, ended on "resumed in the background to
# write the deliverables" for a process that did not exist — as status=ok, and
# nothing surfaced that the most expensive run of the day filed no output.
#
# Same false-green class as the API gate above, so it fails the same way: real
# cost on the ledger, inbox notified, non-zero exit. Opt-in via registry.ps1
# ($global:JarvisAgentRequiresBrief) — agents that legitimately file nothing
# (inbox-processor, the routing orchestrators) are absent and unaffected.
#
# Deliberately placed BEFORE the status=ok line and the cache write, so a run
# that produced nothing can neither report success nor be banked and served back.
# A lane may file its deliverable outside the wiki by declaration. The map lives
# in registry.ps1 ($JarvisTemplateDeliverable) and is keyed on the PROMPT TEMPLATE,
# because that is the only thing that distinguishes kenny's 18:15 podcast lane from
# his six market reads — First-1 entry resolution collapses them all to one $entry.
# Same freshness rule as the wiki scan above: the file must have been written
# during THIS run, so a lane that produced nothing still fails.
$deliverableOk   = $false
$deliverableName = $null
if ($global:JarvisTemplateDeliverable -and $global:JarvisTemplateDeliverable.ContainsKey($templateName)) {
    $deliverableName = $global:JarvisTemplateDeliverable[$templateName]
    $deliverableFull = Join-Path $RepoRoot $deliverableName
    if (Test-Path $deliverableFull) {
        if ((Get-Item $deliverableFull).LastWriteTime -ge $started) { $deliverableOk = $true }
    }
}

# Background-wait kill: the CLI printed its own termination notice. Classified
# separately so it is not buried under no_brief (same symptom, different cause,
# different fix). Should read zero now that background tasks are disabled above;
# a non-zero count means the switch stopped working on a CLI upgrade.
$bgKilled = $rawOutput -match 'Background tasks still running after \d+s; terminating'

if (-not $briefPath -and -not $deliverableOk -and $global:JarvisAgentRequiresBrief -contains $Agent) {
    $expectedLabel = if ($deliverableName) { $deliverableName } else { "JARVIS/wiki/raw/agents/$Agent" }
    $noBriefCost = ([double]$cost).ToString('0.########', [System.Globalization.CultureInfo]::InvariantCulture)
    $noBriefReason = if ($bgKilled) { "bg_wait_killed" } else { "no_brief" }
    Add-LineSafe -Path $UsageLog  -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=error reason=$noBriefReason cost_usd=$noBriefCost turns=$turns duration_ms=$([int]$durationMs) detail=`"ran clean but filed no deliverable at $expectedLabel`""
    Add-LineSafe -Path $InboxPath -Value "[$(Get-Date -Format 'yyyy-MM-dd HH:mm')] $Agent FAILED — no deliverable at $expectedLabel (cost `$$([math]::Round($cost,2)), turns=$turns, see $RunLog)"
    Write-Error "$Agent produced no deliverable at $expectedLabel despite exiting clean — see $RunLog"
    Remove-Item $MyLock -Force -ErrorAction SilentlyContinue
    exit 1
}

# ─── Notify ────────────────────────────────────────────────────────────────
$briefLabel = if ($briefPath) { $briefPath } elseif ($deliverableOk) { $deliverableName } else { "(no wiki brief — see $RunLog)" }
# Write the durable usage accounting FIRST. The brief already succeeded; budget
# tracking must not depend on the inbox write or the scoring step that follow.
# warn= sits BEFORE brief= so anything reading brief= to end-of-line is unaffected.
$bgWarn = if ($bgKilled) { " warn=bg_wait_killed" } else { "" }
$usageLine = "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') agent=$Agent status=ok cost_usd=$cost turns=$turns duration_ms=$([int]$durationMs)$bgWarn brief=$briefLabel"
Add-LineSafe -Path $UsageLog -Value $usageLine

# Bank this run for the cache. Only a run that actually produced a brief is
# cacheable — storing a "(no wiki brief)" result would let a later hit serve
# nothing at all, which is strictly worse than re-running. Written after the
# ledger line so cache bookkeeping can never cost us the spend record.
if ($cacheKey -and $briefPath) {
    if (-not (Test-Path $CacheDir)) { New-Item -ItemType Directory -Path $CacheDir -Force | Out-Null }
    $cacheEntry = [ordered]@{
        agent = $Agent
        ts    = (Get-Date -Format s)
        brief = $briefPath
        cost  = [math]::Round($cost, 6)
        turns = $turns
        key   = $cacheKey
    }
    # tmp + Move -Force so a reader never sees a half-written entry.
    $cacheTmp = Join-Path $CacheDir "$cacheKey.json.tmp"
    $cacheEntry | ConvertTo-Json | Set-Content -Path $cacheTmp -Encoding utf8
    Move-Item -Path $cacheTmp -Destination (Join-Path $CacheDir "$cacheKey.json") -Force
}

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
