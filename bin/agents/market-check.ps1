# Class C watchdog for the Auctus market-learning lane. No model, no key.
#
# Runs `market.py check` (exit 1 = corpus stale > 21 days). On exit 1 it puts
# one line in inbox.md. It runs on its own trigger, not as a step of the spotter
# run: the corpus only goes stale when that run never happened, and a run that
# never happened cannot report itself.
#
# Exit codes: 0 fresh, 1 stale (noted to inbox.md), 2 the check itself failed.

$ErrorActionPreference = "Stop"
. "$PSScriptRoot\registry.ps1"

$RepoRoot = $global:JarvisRepoRoot
$Script   = Join-Path $RepoRoot "os\auctus\inbound\market\market.py"
$Inbox    = Join-Path $RepoRoot "inbox.md"
$utf8     = New-Object System.Text.UTF8Encoding($false)

if (-not (Test-Path $Script)) {
    [Console]::Error.WriteLine("market.py not found: $Script")
    exit 2
}

Push-Location $RepoRoot
try {
    $out  = & python $Script check 2>&1 | Out-String
    $code = $LASTEXITCODE
} finally {
    Pop-Location
}
$out = ($out -replace '\s+', ' ').Trim()

if ($code -eq 0) {
    Write-Host "market-lane fresh: $out"
    exit 0
}

$stamp = Get-Date -Format 'yyyy-MM-dd HH:mm'
if ($code -eq 1) {
    [System.IO.File]::AppendAllText($Inbox, "[$stamp] market-lane STALE: $out. The weekly spotter run (JARVIS-Agent-Spotter-Market) has not filed; check agent-usage.log for agent=spotter.`n", $utf8)
    exit 1
}

[System.IO.File]::AppendAllText($Inbox, "[$stamp] market-lane check FAILED (exit $code): $out`n", $utf8)
exit 2
