# spend-guard.ps1 -- in-run spend caps for callers that invoke _runner.ps1 with
# -IgnoreBudget (autoresearch iterations, _score.ps1 retries). Dot-source it;
# ASCII-only (PS 5.1). Needs registry.ps1 loaded first for Get-ScoreRetryBudget.
#
# Why (2026-10-15, ANVIL; Kenneth "yes" on
# os/forge/proposals/2026-10-15-score-cwd-and-fire-guard/README.md): every
# autoresearch guard was PRE-FLIGHT, and the runner went out with -IgnoreBudget and
# no -MaxBudgetUsd, so one iteration was bounded only by MaxTurns (extro 10-04:
# $11.25 against a $2 per-agent cap, for no new brief; bmw 10-09: $18.52 for a
# delta of 0). Two rules close it:
#   1. pass the remaining headroom as --max-budget-usd (a hard in-run stop);
#   2. don't START a run whose typical cost exceeds that headroom -- a run the cap
#      kills mid-way is pure waste.
#
# Ledger matching uses the EXACT agent token, like _autoresearch.ps1's
# Read-LatestSpendForAgent, so lane rows (agent=<agent>-score etc.) never count.

function Get-AgentRunCosts {
    param([string]$Agent, [string]$UsageLog, [int]$Days = 14)
    $costs = New-Object System.Collections.Generic.List[double]
    if (-not $Agent -or -not $UsageLog -or -not (Test-Path -LiteralPath $UsageLog)) { return $costs.ToArray() }
    $cutoff = (Get-Date).AddDays(-$Days).ToString('yyyy-MM-dd')
    $pat = '\bagent=' + [regex]::Escape($Agent) + '(\s|$)'
    foreach ($line in [System.IO.File]::ReadAllLines($UsageLog)) {
        if ($line.Length -lt 10 -or $line.Substring(0, 10) -lt $cutoff) { continue }
        if ($line -notmatch $pat) { continue }
        if ($line -match '\blane=' -or $line -match '\bstatus=skipped\b') { continue }
        if ($line -match '\bcost_usd=([0-9.]+)') {
            $c = 0.0
            if ([double]::TryParse($Matches[1], [System.Globalization.NumberStyles]::Float, [System.Globalization.CultureInfo]::InvariantCulture, [ref]$c) -and $c -gt 0) {
                $costs.Add($c)
            }
        }
    }
    return $costs.ToArray()
}

# Median cost of the agent's own runs. 0 when there is no history (then only the
# hard --max-budget-usd stop applies).
function Get-MedianRunCost {
    param([string]$Agent, [string]$UsageLog, [int]$Days = 14)
    $v = @(Get-AgentRunCosts -Agent $Agent -UsageLog $UsageLog -Days $Days | Sort-Object)
    if ($v.Count -eq 0) { return 0.0 }
    $mid = [int][math]::Floor($v.Count / 2)
    if ($v.Count % 2 -eq 1) { return [double]$v[$mid] }
    return ([double]$v[$mid - 1] + [double]$v[$mid]) / 2.0
}

function Get-AgentSpendToday {
    param([string]$Agent, [string]$UsageLog)
    if (-not $Agent -or -not $UsageLog -or -not (Test-Path -LiteralPath $UsageLog)) { return 0.0 }
    $today = Get-Date -Format 'yyyy-MM-dd'
    $pat = '\bagent=' + [regex]::Escape($Agent) + '(\s|$)'
    $sum = 0.0
    foreach ($line in [System.IO.File]::ReadAllLines($UsageLog)) {
        if (-not $line.StartsWith($today)) { continue }
        if ($line -notmatch $pat) { continue }
        if ($line -match '\bcost_usd=([0-9.]+)') {
            $c = 0.0
            if ([double]::TryParse($Matches[1], [System.Globalization.NumberStyles]::Float, [System.Globalization.CultureInfo]::InvariantCulture, [ref]$c)) { $sum += $c }
        }
    }
    return $sum
}

# One decision: can this run go, and with what hard cap?
#   HeadroomUsd -- the smallest remaining budget the caller passes in.
#   Afford      -- false if headroom < MinUsd, or the agent's median run > headroom.
function Test-RunAffordable {
    param([string]$Agent, [string]$UsageLog, [double]$HeadroomUsd, [double]$MinUsd = 0.10)
    $median = Get-MedianRunCost -Agent $Agent -UsageLog $UsageLog
    $afford = ($HeadroomUsd -ge $MinUsd) -and -not ($median -gt 0 -and $median -gt $HeadroomUsd)
    return [pscustomobject]@{
        Afford      = [bool]$afford
        HeadroomUsd = [math]::Round([math]::Max($HeadroomUsd, 0), 2)
        MedianUsd   = [math]::Round($median, 2)
    }
}

# _score.ps1 retry budget: the agent's remaining DailyBudgetUsd when it has one,
# else $DefaultCapUsd. (The runner still takes the smaller of this and the
# registry MaxBudgetUsd.)
function Get-ScoreRetryBudget {
    param([string]$Agent, [string]$UsageLog, [double]$DefaultCapUsd = 2.0)
    $entry = $global:JarvisAgentRegistry | Where-Object { $_.Agent -eq $Agent } | Select-Object -First 1
    $headroom = $DefaultCapUsd
    if ($entry -and $entry.DailyBudgetUsd) {
        $headroom = [double]$entry.DailyBudgetUsd - (Get-AgentSpendToday -Agent $Agent -UsageLog $UsageLog)
    }
    return Test-RunAffordable -Agent $Agent -UsageLog $UsageLog -HeadroomUsd $headroom
}
