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

    # Start-Job + Stop-Job is NOT sufficient here. Stop-Job kills the PowerShell
    # job wrapper but orphans the `claude -p` process it spawned, which keeps
    # running and keeps billing. On 2026-07-28 bmw was "stopped" at the 40m
    # timeout and went on to log $122.16 -- 71% of the entire sweep -- which
    # exhausted the monthly spend limit and 429'd the whole chiefs+chairman
    # layer for the rest of the run. Track real PIDs and tree-kill (taskkill /T)
    # so the child `claude` process dies with its parent.
    $running = @()
    foreach ($agent in $wave.Agents) {
        $outFile = Join-Path $env:TEMP "sweep-$agent.out"
        $errFile = Join-Path $env:TEMP "sweep-$agent.err"
        $p = Start-Process -FilePath "powershell" `
            -ArgumentList @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", $Runner, "-Agent", $agent, "-IgnoreBudget") `
            -PassThru -NoNewWindow -RedirectStandardOutput $outFile -RedirectStandardError $errFile
        $running += [pscustomobject]@{ Agent = $agent; Proc = $p; Out = $outFile; Err = $errFile }
    }

    $deadline = (Get-Date).AddMinutes($TimeoutMinutes)
    while ((Get-Date) -lt $deadline -and ($running | Where-Object { -not $_.Proc.HasExited })) {
        Start-Sleep -Seconds 5
    }

    foreach ($r in $running) {
        if (-not $r.Proc.HasExited) {
            Write-Sweep "  TIMEOUT agent=$($r.Agent) after ${TimeoutMinutes}m -- killing tree pid=$($r.Proc.Id)"
            # /T takes the descendants with it -- that is the entire point. Without
            # /T the `claude -p` child survives the kill and keeps spending.
            & taskkill /PID $r.Proc.Id /T /F 2>&1 | Out-Null
            $results += [pscustomobject]@{ Agent = $r.Agent; Status = "timeout" }
        } else {
            $r.Proc.WaitForExit()   # returns immediately; makes ExitCode readable
            $code = $r.Proc.ExitCode
            $st = if ($code -eq 0) { "ok" } else { "fail(exit=$code)" }
            Write-Sweep "  done agent=$($r.Agent) status=$st"
            # On failure the reason is in the captured streams, and those files are
            # about to be deleted -- fold the tail into the sweep log first.
            if ($code -ne 0) {
                foreach ($f in @($r.Err, $r.Out)) {
                    if (Test-Path $f) {
                        Get-Content $f -Tail 6 -ErrorAction SilentlyContinue |
                            ForEach-Object { if ($_.Trim()) { Write-Sweep "    | $_" } }
                    }
                }
            }
            $results += [pscustomobject]@{ Agent = $r.Agent; Status = $st }
        }
        foreach ($f in @($r.Out, $r.Err)) {
            Remove-Item $f -Force -ErrorAction SilentlyContinue
        }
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
