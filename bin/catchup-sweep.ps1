# catchup-sweep.ps1 -- one-pass fleet catch-up after a dark window.
#
# CONTEXT (2026-07-28): a repo restore wiped every gitignored file and the fleet
# went dark 2026-07-16 -> 2026-07-28. Nothing ran in that window, so there is no
# output to restore -- this runs each lane ONCE, scoped to "what changed across
# the dark window", rather than fabricating 12 days of back-dated briefs.
#
# Ordering is a dependency chain, not a preference:
#   wave 1-3  workers  -- produce the briefs everything downstream reads
#   wave 4    chiefs   -- rolls/maybach synthesize the worker briefs
#   wave 5    chairman -- reads the chiefs, issues the steer
#   wave 6    delivery -- daily-brief.ps1 bridges the steer into journal/daily/
#
# Waves cap concurrency at 4. Firing all 19 at once is what produced the
# batch-wake pileups in the past (inbox.md / agent-usage.log lock collisions,
# and agents reading briefs their upstream had not written yet).
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/catchup-sweep.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/catchup-sweep.ps1 -WhatIf

[CmdletBinding(SupportsShouldProcess = $true)]
param(
    # Per-agent wall-clock ceiling. Mercedes ran 17.2 min on 2026-07-28; 40 gives
    # headroom without letting a wedged agent hold its whole wave hostage.
    [int]$TimeoutMinutes = 40
)

$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent $PSScriptRoot
$Runner   = Join-Path $RepoRoot "bin\agents\_runner.ps1"
$SweepLog = Join-Path $RepoRoot "runtime\catchup-sweep.log"

if (-not (Test-Path $Runner)) { Write-Error "runner not found: $Runner" }

# Dependency waves. Within a wave, order does not matter.
$waves = @(
    @{ Name = "workers-a"; Agents = @("mercedes", "bugatti", "spotter", "kenny") },
    @{ Name = "workers-b"; Agents = @("bmw", "ferrari", "vision", "berkshire") },
    @{ Name = "workers-c"; Agents = @("aston", "midas", "ford", "extro") },
    @{ Name = "workers-d"; Agents = @("pirate", "dyno", "inbox-processor", "learned") },
    @{ Name = "chiefs";    Agents = @("rolls", "maybach") },
    @{ Name = "chairman";  Agents = @("chairman") }
)

function Write-Sweep {
    param([string]$Msg)
    $line = "{0} {1}" -f (Get-Date -Format "yyyy-MM-ddTHH:mm:ss"), $Msg
    Write-Host $line
    try { Add-Content -Path $SweepLog -Value $line -Encoding utf8 -ErrorAction Stop } catch { }
}

Write-Sweep "sweep_start waves=$($waves.Count) timeout_min=$TimeoutMinutes"

$results = @()

foreach ($wave in $waves) {
    Write-Sweep "wave_start name=$($wave.Name) agents=$($wave.Agents -join ',')"

    if ($WhatIfPreference) {
        foreach ($a in $wave.Agents) { Write-Sweep "  would_run agent=$a" }
        continue
    }

    $jobs = @()
    foreach ($agent in $wave.Agents) {
        $jobs += Start-Job -Name "sweep-$agent" -ScriptBlock {
            param($runner, $agent)
            $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $runner -Agent $agent -IgnoreBudget 2>&1
            [pscustomobject]@{ Agent = $agent; Exit = $LASTEXITCODE; Tail = ($out | Select-Object -Last 6) -join " | " }
        } -ArgumentList $Runner, $agent
    }

    $done = Wait-Job -Job $jobs -Timeout ($TimeoutMinutes * 60)

    foreach ($j in $jobs) {
        if ($j.State -eq "Running") {
            Write-Sweep "  TIMEOUT agent=$($j.Name -replace '^sweep-','') after ${TimeoutMinutes}m -- stopping"
            Stop-Job -Job $j -ErrorAction SilentlyContinue
            $results += [pscustomobject]@{ Agent = ($j.Name -replace '^sweep-',''); Status = "timeout" }
        } else {
            $r = Receive-Job -Job $j -ErrorAction SilentlyContinue
            $st = if ($r.Exit -eq 0) { "ok" } else { "fail(exit=$($r.Exit))" }
            Write-Sweep "  done agent=$($r.Agent) status=$st"
            $results += [pscustomobject]@{ Agent = $r.Agent; Status = $st }
        }
        Remove-Job -Job $j -Force -ErrorAction SilentlyContinue
    }

    Write-Sweep "wave_end name=$($wave.Name)"
}

# Delivery: bridge the Chairman steer into today's daily note. Deterministic,
# no LLM -- safe to run even if the chairman wave failed (it no-stomps).
if (-not $WhatIfPreference) {
    Write-Sweep "delivery_start daily-brief"
    try {
        & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $RepoRoot "bin\agents\daily-brief.ps1") 2>&1 |
            ForEach-Object { Write-Sweep "  $_" }
    } catch { Write-Sweep "  daily-brief FAILED: $($_.Exception.Message)" }
}

Write-Sweep "sweep_end"

if ($results.Count -gt 0) {
    Write-Host "`n===== CATCH-UP SWEEP SUMMARY ====="
    $results | Format-Table -AutoSize | Out-String -Width 120 | Write-Host
    $okCount = ($results | Where-Object { $_.Status -eq "ok" }).Count
    Write-Host "$okCount/$($results.Count) agents completed clean."
}
