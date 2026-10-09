# Daily forward-record tick for the ai-trading-firm lab (Class C: no LLM, no keys, no orders).
# Run by the JARVIS-Forge-TradingLab scheduled task, weekdays 16:45, catch-up on a missed start.
# Order: today -> mark -> verify -> news collector. paper.py refuses to extend a broken chain,
# and a failed verify is logged loudly. Signals only; Kenneth places every order himself.
param([string]$Python = "")

$ErrorActionPreference = "Continue"
$Lab = Split-Path -Parent $MyInvocation.MyCommand.Path
$CacheDir = Join-Path $Lab ".cache"
if (-not (Test-Path $CacheDir)) { New-Item -ItemType Directory -Force -Path $CacheDir | Out-Null }
$Log = Join-Path $CacheDir "daily.log"

function Write-Tick([string]$Message) {
    Add-Content -LiteralPath $Log -Value ((Get-Date -Format "yyyy-MM-dd HH:mm:ss") + " " + $Message)
}

if (-not $Python -or -not (Test-Path $Python)) {
    $cmd = Get-Command python -ErrorAction SilentlyContinue
    if ($cmd) { $Python = $cmd.Source }
}
if (-not $Python) { Write-Tick "ERROR python not found - nothing ran"; exit 2 }

# --refresh: the cache otherwise lives 24h, so a 16:45 tick could reuse a pre-close pull and
# record a signal one session late (seen on the first run, 2026-10-09).
$steps = @(
    @("run.py", "today", "--refresh"),
    @("run.py", "mark"),
    @("run.py", "verify"),
    @("news\collect.py")
)
$failed = 0
Push-Location $Lab
try {
    foreach ($step in $steps) {
        $out = (& $Python @step 2>&1 | Out-String)
        $code = $LASTEXITCODE
        $flat = (($out -replace "\s+", " ").Trim())
        if ($flat.Length -gt 300) { $flat = $flat.Substring(0, 300) + "..." }
        Write-Tick ("{0} exit={1} {2}" -f ($step -join " "), $code, $flat)
        if ($code -ne 0) { $failed++ }
        if ($code -ne 0 -and $step.Count -gt 1 -and $step[1] -eq "verify") {
            Write-Tick "ERROR ledger verify FAILED - the forward record is broken; investigate before the next tick"
        }
    }
} finally {
    Pop-Location
}
if ($failed -gt 0) { exit 1 }
exit 0
