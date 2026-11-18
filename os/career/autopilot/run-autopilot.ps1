# Launcher for OUTCRY-Career-Autopilot (os/career/autopilot/autopilot.py). The script is Class C;
# in a live run it dispatches hunter/extro through bin/agents/spawn.py (RAM-guarded) and hands its
# email pack to the st-autosend transport, which sends on its own task. Logs to
# runtime/career-autopilot.log. ASCII only on purpose (the .ps1 BOM edit trap).
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\career\autopilot\run-autopilot.ps1 -DryRun
param([switch]$DryRun, [switch]$Quiet)
$ErrorActionPreference = "Continue"
$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..\..").Path
$Py = "C:\Users\lionelke\AppData\Local\Python\bin\python.exe"
$PyArgs = @()
if (-not (Test-Path $Py)) { $Py = "py"; $PyArgs = @("-3") }
$Script = Join-Path $RepoRoot "os\career\autopilot\autopilot.py"
$LogDir = Join-Path $RepoRoot "runtime"
if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir | Out-Null }
$Log = Join-Path $LogDir "career-autopilot.log"

Set-Location $RepoRoot
$PyArgs += @("-I", $Script, "run")
if ($DryRun) { $PyArgs += "--dry-run" }
$stamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
Add-Content -Path $Log -Value ("[{0}] career-autopilot START{1}" -f $stamp, $(if ($DryRun) { " (dry run)" } else { "" }))
$out = & $Py @PyArgs 2>&1 | Out-String
$rc = $LASTEXITCODE
Add-Content -Path $Log -Value ("[{0}] rc={1}`n{2}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $rc, $out.TrimEnd())
if (-not $Quiet) { Write-Host $out }
exit $rc
