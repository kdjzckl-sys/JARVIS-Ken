# dyno-pass.ps1 - one full Auctus cycle: refresh the routing record, then capture
# ground truth for BOTH lanes that read it (dyno's routing call, bmw's sourcing call).
#
# WHY A WRAPPER:
#   areas/auctus/bmw/outbound.json is a SNAPSHOT - dyno.md's contract is "one snapshot
#   per run, not a log" - so every refresh destroys the previous verdicts. Ground-truth
#   capture must therefore run immediately after the refresh, in the same cycle.
#
#   Registering gt-dyno.ps1 as its own offset task would race: a verdict that flips and
#   flips back between two polls is never recorded, and the lane silently under-reports
#   exactly the gate instability it exists to measure. One task, ordered, no race.
#
#   Capture failure never fails the pass. Refreshing the Outbound panel is the job;
#   observing it is the bonus. Same rule as the clipper hook.
#
# Deterministic, zero-token. Safe on a tight interval.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/dyno-pass.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/dyno-pass.ps1 -NoWrite
#
# PS 5.1 / ASCII-only.
[CmdletBinding()]
param(
  [string]$Root,
  [switch]$NoWrite,      # pass through to the dry-run: print, do not write outbound.json
  [switch]$SkipRefresh   # capture only (useful when something else just refreshed it)
)
$ErrorActionPreference = "Continue"

if (-not $Root) { $Root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot) }
$Script  = Join-Path $Root "jarvis-ui\apps\web\scripts\dyno-dryrun.mjs"
$WorkDir = Join-Path $Root "jarvis-ui\apps\web"
$LogFile = Join-Path $Root "runtime\logs\dyno-pass.log"

function Say([string]$m) {
  $line = "[{0}] {1}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $m
  Write-Output $line
  try {
    $dir = Split-Path $LogFile -Parent
    if (-not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
    Add-Content -LiteralPath $LogFile -Value $line -Encoding utf8
  } catch { }
}

# --- 1. refresh the routing record ---------------------------------------------
if (-not $SkipRefresh) {
  if (-not (Test-Path -LiteralPath $Script)) {
    Say "dyno-pass: dry-run script missing ($Script) - skipping refresh, capturing what is on disk."
  } else {
    $node = (Get-Command node -ErrorAction SilentlyContinue).Source
    if (-not $node) {
      Say "dyno-pass: node not on PATH - skipping refresh, capturing what is on disk."
    } else {
      try {
        Push-Location $WorkDir
        $out = if ($NoWrite) { & $node $Script --no-write 2>&1 } else { & $node $Script 2>&1 }
        Pop-Location
        $tail = (@($out) | Select-Object -Last 1)
        Say ("dyno-pass: refresh exit={0} {1}" -f $LASTEXITCODE, $tail)
      } catch {
        try { Pop-Location } catch { }
        Say ("dyno-pass: refresh FAILED (non-fatal): {0}" -f $_.Exception.Message)
      }
    }
  }
}

# --- 2. capture ground truth ----------------------------------------------------
# BOTH Auctus lanes run here, in this order, because they read the same two files
# and the refresh that just ran is the only moment both are consistent:
#   gt-dyno - dyno's routing verdict, resolved later from lambo's deals.json
#   gt-bmw  - bmw's sourcing call, resolved BY dyno's verdict
# gt-bmw second is deliberate: it consumes the verdict gt-dyno just captured.
#
# Never let capture break the pass. Each lane is isolated - one failing does not
# stop the other.
foreach ($lane in @("gt-dyno.ps1","gt-bmw.ps1")) {
  try {
    $gt = Join-Path $PSScriptRoot $lane
    if (-not (Test-Path -LiteralPath $gt)) { Say ("dyno-pass: {0} missing - skipped." -f $lane); continue }
    # No switch params through -File: PowerShell's -File binder cannot take the
    # `-Switch:$false` form and errors out on it (same trap as the [string[]] -File
    # binding bug). Both are verbose by default, which is what the log wants anyway.
    $res = & powershell -NoProfile -ExecutionPolicy Bypass -File $gt -Root $Root 2>&1
    foreach ($ln in @($res)) { if ($ln) { Say ("  {0}" -f $ln) } }
  } catch {
    Say ("dyno-pass: {0} FAILED (non-fatal): {1}" -f $lane, $_.Exception.Message)
  }
}

exit 0
