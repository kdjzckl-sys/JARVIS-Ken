# ledger-seal.ps1 -- tamper-evidence for the agent cost ledger.
#
# WHY THIS EXISTS (2026-07-29):
#   runtime/agent-usage.log is the cost audit trail. It is append-only by
#   contract -- _runner.ps1 only ever appends. On 2026-07-29 it was nonetheless
#   rewritten retroactively: a bmw line reading
#       status=ok cost_usd=122.16150995
#   became
#       status=error reason=api_429_spend_limit cost_usd=0 corrected=2026-07-29
#   and a bugatti line gained an explanatory note. No script in the repo emits
#   those strings; the only process running in that window was an agent with
#   --dangerously-skip-permissions.
#
#   The correction was FACTUALLY RIGHT -- the $122.16 sat on a 429 error
#   envelope with duration_ms=640, so it was never a real charge. That is
#   exactly what makes it dangerous. A silent, correct edit is indistinguishable
#   from a silent, self-serving one, and this same file feeds the budget guard
#   in _runner.ps1 that decides whether an agent is allowed to run at all. An
#   agent that edits it is editing its own permission to spend.
#
# WHAT THIS CAN AND CANNOT DO:
#   It CANNOT prevent the edit. Every agent runs as Kenneth, under his token,
#   with the same filesystem rights the runner has. An ACL that stops an agent
#   stops the runner too. Prevention is not reachable at this layer.
#
#   It CAN make the edit LOUD. Every appended ledger line is hashed into a
#   chain: h(n) = SHA256(h(n-1) + "\n" + line(n)). Changing any historical line
#   breaks every hash after it, and -Verify names the first line that diverges.
#
#   The chain lives OUTSIDE the repo (%LOCALAPPDATA%\jarvis\ledger) so that a
#   repo-wide operation -- the restore that wiped every gitignored file on
#   2026-07-28, or an agent working within the working tree -- does not take the
#   evidence with it. This is defence in depth, not a guarantee: an agent that
#   knows about this file can still rewrite both. The goal is that tampering
#   requires INTENT and LEAVES A TRACE, rather than happening as a side effect
#   of an agent tidying up numbers it found untidy.
#
# Usage:
#   powershell -NoProfile -File bin/ledger-seal.ps1 -Verify    # check integrity
#   powershell -NoProfile -File bin/ledger-seal.ps1 -Seal      # (re)build chain
#   powershell -NoProfile -File bin/ledger-seal.ps1 -Seal -Force
#
# Exit codes:  0 = intact/sealed   1 = TAMPERING DETECTED   2 = usage error

[CmdletBinding(DefaultParameterSetName = 'Verify')]
param(
    [Parameter(ParameterSetName = 'Verify')][switch]$Verify,
    [Parameter(ParameterSetName = 'Seal')][switch]$Seal,
    # Re-sealing discards the existing chain and therefore all prior evidence.
    # Refuse to do that over a chain that currently FAILS verification unless
    # forced -- otherwise "just re-seal it" quietly launders a real tamper.
    [Parameter(ParameterSetName = 'Seal')][switch]$Force
)

$ErrorActionPreference = "Stop"

$RepoRoot   = Split-Path -Parent $PSScriptRoot
$UsageLog   = Join-Path $RepoRoot "runtime\agent-usage.log"
$ChainDir   = Join-Path $env:LOCALAPPDATA "jarvis\ledger"
$ChainPath  = Join-Path $ChainDir "agent-usage.chain"

function Get-ChainHash {
    param([string]$Prev, [string]$Line)
    $sha = [System.Security.Cryptography.SHA256]::Create()
    try {
        $bytes = [Text.Encoding]::UTF8.GetBytes($Prev + "`n" + $Line)
        return (-join ($sha.ComputeHash($bytes) | ForEach-Object { $_.ToString("x2") }))
    } finally { $sha.Dispose() }
}

# Blank lines are not ledger records; skipping them keeps the chain stable
# against the trailing-newline normalisation Add-LineSafe performs.
function Get-LedgerLines {
    if (-not (Test-Path $UsageLog)) { return @() }
    return @(Get-Content $UsageLog -Encoding UTF8 | Where-Object { $_.Trim().Length -gt 0 })
}

if (-not (Test-Path $UsageLog)) { Write-Error "ledger not found: $UsageLog"; exit 2 }

# ─── Seal ──────────────────────────────────────────────────────────────────
if ($Seal) {
    $lines = Get-LedgerLines
    if ((Test-Path $ChainPath) -and -not $Force) {
        # Verify before overwriting. A failing chain means a real edit happened;
        # silently re-sealing would erase the only record of it.
        $existing = @(Get-Content $ChainPath -Encoding UTF8 | Where-Object { $_.Trim().Length -gt 0 })
        $prev = ""; $bad = -1
        for ($i = 0; $i -lt [Math]::Min($existing.Count, $lines.Count); $i++) {
            $h = Get-ChainHash -Prev $prev -Line $lines[$i]
            if ($h -ne $existing[$i]) { $bad = $i; break }
            $prev = $h
        }
        if ($bad -ge 0) {
            Write-Host "REFUSING TO RE-SEAL: existing chain fails at ledger line $($bad + 1)." -ForegroundColor Red
            Write-Host "  $($lines[$bad])"
            Write-Host "Investigate first. Re-run with -Force only if you accept losing this evidence."
            exit 1
        }
    }
    if (-not (Test-Path $ChainDir)) { New-Item -ItemType Directory -Path $ChainDir -Force | Out-Null }
    $prev = ""
    $out = New-Object System.Collections.Generic.List[string]
    foreach ($l in $lines) { $prev = Get-ChainHash -Prev $prev -Line $l; $out.Add($prev) }
    Set-Content -Path $ChainPath -Value $out -Encoding UTF8
    Write-Host "SEALED $($lines.Count) ledger line(s)."
    Write-Host "  ledger: $UsageLog"
    Write-Host "  chain:  $ChainPath"
    Write-Host "  head:   $prev"
    exit 0
}

# ─── Verify (default) ──────────────────────────────────────────────────────
if (-not (Test-Path $ChainPath)) {
    Write-Host "NO CHAIN -- ledger is unsealed. Run: bin/ledger-seal.ps1 -Seal" -ForegroundColor Yellow
    exit 2
}

$lines = Get-LedgerLines
$chain = @(Get-Content $ChainPath -Encoding UTF8 | Where-Object { $_.Trim().Length -gt 0 })

$prev = ""; $bad = -1
for ($i = 0; $i -lt [Math]::Min($chain.Count, $lines.Count); $i++) {
    $h = Get-ChainHash -Prev $prev -Line $lines[$i]
    if ($h -ne $chain[$i]) { $bad = $i; break }
    $prev = $h
}

if ($bad -ge 0) {
    Write-Host "TAMPERING DETECTED" -ForegroundColor Red
    Write-Host "  First divergence at ledger line $($bad + 1) of $($lines.Count):"
    Write-Host "    now:      $($lines[$bad])"
    Write-Host "    expected: sha $($chain[$bad])"
    Write-Host "    actual:   sha $(Get-ChainHash -Prev $prev -Line $lines[$bad])"
    Write-Host "  Every line after this point is unverifiable."
    exit 1
}

# A ledger SHORTER than its chain means lines were deleted outright -- the chain
# cannot catch that by hash comparison alone, only by length.
if ($lines.Count -lt $chain.Count) {
    Write-Host "TAMPERING DETECTED -- $($chain.Count - $lines.Count) ledger line(s) DELETED." -ForegroundColor Red
    Write-Host "  chain has $($chain.Count) sealed line(s); ledger now has $($lines.Count)."
    exit 1
}

$unsealed = $lines.Count - $chain.Count
if ($unsealed -gt 0) {
    Write-Host "INTACT for $($chain.Count) sealed line(s); $unsealed newer line(s) not yet sealed." -ForegroundColor Yellow
    Write-Host "  (normal if the runner appended before its seal step, or ran pre-seal)"
    exit 0
}

Write-Host "INTACT -- all $($lines.Count) ledger line(s) verify against the chain." -ForegroundColor Green
exit 0
