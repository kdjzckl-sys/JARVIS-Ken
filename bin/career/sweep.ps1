# Launcher for the daily career sweep (JARVIS-Career-Sweep). Class C: no LLM, no keys.
# Runs bin/career/sweep.py with the repo's pinned Python and logs to runtime/career-sweep.log.
# ASCII only on purpose - see the .ps1 BOM edit trap in memory.
param([switch]$Quiet)
$ErrorActionPreference = "Continue"
$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Py = "C:\Users\lionelke\AppData\Local\Python\bin\python.exe"
if (-not (Test-Path $Py)) { $Py = "python" }
$Script = Join-Path $RepoRoot "bin\career\sweep.py"
$LogDir = Join-Path $RepoRoot "runtime"
if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir | Out-Null }
$Log = Join-Path $LogDir "career-sweep.log"

Set-Location $RepoRoot
$stamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
$out = & $Py $Script 2>&1 | Out-String
$rc = $LASTEXITCODE
# Apply board (areas/career/apply-board/APPLY.html). Its failure is logged, never the sweep's rc.
$out += & $Py (Join-Path $RepoRoot "bin\career\apply_board.py") 2>&1 | Out-String
Add-Content -Path $Log -Value ("[{0}] rc={1}`n{2}" -f $stamp, $rc, $out.TrimEnd())
if (-not $Quiet) { Write-Host $out }
exit $rc
