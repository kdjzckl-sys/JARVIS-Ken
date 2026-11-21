# Launcher for OUTCRY-Career-Heal (os/career/heal/heal.py run). Class C: no model, nothing outward-facing.
# heal.py logs its own result to os/career/heal/heal.log and rewrites os/career/heal/HEAL.md; this file only
# adds a START/rc line so a run killed mid-way (a restart, a sleep) still leaves a trace. ASCII only on
# purpose (the .ps1 BOM edit trap).
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\career\heal\run-heal.ps1 [-DryRun] [-ScanOnly]
param([switch]$DryRun, [switch]$ScanOnly, [switch]$Quiet)
$ErrorActionPreference = "Continue"
$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..\..").Path
Set-Location $RepoRoot
$Py = "C:\Users\lionelke\AppData\Local\Python\bin\python.exe"
$PyArgs = @()
if (-not (Test-Path $Py)) { $Py = "py"; $PyArgs = @("-3") }
$Log = Join-Path $RepoRoot "os\career\heal\heal.log"
function Note($m) { Add-Content -Path $Log -Value ("{0}  {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm"), $m) -Encoding utf8 }
$verb = "run"
if ($ScanOnly) { $verb = "scan" }
$PyArgs += @((Join-Path $RepoRoot "os\career\heal\heal.py"), $verb)
if ($DryRun -and -not $ScanOnly) { $PyArgs += "--dry-run" }
Note ("launcher START " + $verb + $(if ($DryRun) { " (dry run)" } else { "" }))
$env:PYTHONDONTWRITEBYTECODE = "1"
$out = & $Py @PyArgs 2>&1 | Out-String
$rc = $LASTEXITCODE
Note ("launcher rc=" + $rc)
if (-not $Quiet) { Write-Host $out }
exit $rc
