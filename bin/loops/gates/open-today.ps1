# Open-today ranking, daily (deterministic, Class C, zero-token: no model call).
#
# Kenneth, 2026-11-14 (via TORQUE): "all the leads in the pipeline where the business is open
# today put them at the top of the list and keep this as a loop for the agents to do everyday".
# His go to install it, in ANVIL's tab: "go".
#
# Order matters:
#   1. open_today.py FIRST, from the hours already on file, so today's ranking exists within
#      seconds of 07:00. The cockpit ignores a file whose date isn't today (ET), so without this
#      step the board would show no ranking until the slow fetch below finished.
#   2. hours.py --max 150: reads up to 150 leads' own sites for posted hours (robots.txt honored,
#      403/429/timeout = skip, 30-day refresh). Can take a while; it only adds coverage.
#   3. open_today.py again, so the new hours count today.
# The cockpit re-derives open-now / opens-later / closed against the ET clock on every request,
# so no midday re-run is needed.
#
# Scripts are TORQUE's (bin/enrich/hours.py, bin/auctus/open_today.py). This wrapper only runs them.
[CmdletBinding()]
param([int]$Max = 150)
$ErrorActionPreference = "Continue"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..")).Path
Set-Location $RepoRoot
$Log = Join-Path $RepoRoot "runtime\open-today.log"
function Stamp($msg) { Add-Content -Path $Log -Value ("{0}  {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $msg) -Encoding utf8 }

# Out-File -Encoding utf8, not *>>: PS 5.1's redirect writes UTF-16 and turns the log binary
# next to Add-Content's UTF-8 lines.
function Run($label, [string[]]$pyArgs) {
    $out = & py -3.14 @pyArgs 2>&1 | ForEach-Object { "$_" }
    $code = $LASTEXITCODE
    if ($out) { $out | Out-File -FilePath $Log -Append -Encoding utf8 }
    Stamp "$label exit $code"
}
Stamp "start (max=$Max)"
Run "open_today #1" @("bin\auctus\open_today.py")
Run "hours" @("bin\enrich\hours.py", "--max", "$Max")
Run "open_today #2" @("bin\auctus\open_today.py")
Stamp "done"
