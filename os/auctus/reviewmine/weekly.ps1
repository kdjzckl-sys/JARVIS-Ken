# Weekly review-mine batch (JARVIS-Auctus-ReviewMine, Monday 06:30 ET). Deterministic, Class C, zero-token:
# no model call anywhere in this file or what it runs.
#
# STAGE ONLY. Runs os/auctus/reviewmine/run.py over targets.json, the 3 least recently read targets
# (--rotate 3), and writes the diagnosis reports to os/auctus/reviewmine/out/ and the bmw-format CSVs to
# os/auctus/leadsources/out/. It never passes --promote: moving rows into bmw's folder (which enters the
# pipeline) stays Kenneth's call. Nothing contacts anyone.
#
# Exit 3 from run.py = Google's sign-in wall stopped the batch (see gmaps.py). The un-run targets keep
# their old date in %LOCALAPPDATA%\jarvis\reviewmine\rotation.json, so they go first next Monday.
# Log: %LOCALAPPDATA%\jarvis\reviewmine\run.log
[CmdletBinding()]
param(
    [int]$Rotate = 3,
    [int]$Places = 6,
    [int]$Reviews = 30
)
$ErrorActionPreference = "Continue"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..")).Path
$Run = Join-Path $PSScriptRoot "run.py"
$Targets = Join-Path $PSScriptRoot "targets.json"
$StateDir = Join-Path $env:LOCALAPPDATA "jarvis\reviewmine"
New-Item -ItemType Directory -Force -Path $StateDir | Out-Null
$Log = Join-Path $StateDir "run.log"
function Stamp($m) { Add-Content -Path $Log -Value ("{0}  {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $m) -Encoding utf8 }

Stamp "start (rotate $Rotate, places $Places, reviews $Reviews, stage only)"

# One headless Chromium needs ~0.5 GB. Below 1 GB free, skip rather than push the box into paging.
$os = Get-CimInstance Win32_OperatingSystem
$freeMB = [int]($os.FreePhysicalMemory / 1KB)
if ($freeMB -lt 1000) {
    Stamp "skipped: only $freeMB MB free (needs 1000). Targets keep their dates; next Monday picks them up."
    exit 0
}

# cmd /c so python's UTF-8 stdout and stderr land in the log as bytes (PS 5.1 wraps native stderr in ErrorRecords).
$cmd = "py -3 -I `"$Run`" --batch `"$Targets`" --rotate $Rotate --places $Places --reviews $Reviews >> `"$Log`" 2>&1"
Push-Location $RepoRoot
try { cmd /c $cmd; $code = $LASTEXITCODE } finally { Pop-Location }

switch ($code) {
    0 { Stamp "done (exit 0)" }
    3 { Stamp "stopped by Google's sign-in wall (exit 3): un-run targets go first next week" }
    default { Stamp "FAILED (exit $code): see the lines above" }
}
exit $code
