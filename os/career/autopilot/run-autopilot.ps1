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
# 1. SHU Sent Items -> touched list (read-only). If it fails the autopilot holds all outreach (fails closed).
$dump = & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot "shu_sent_dump.ps1") 2>&1 | Out-String
Add-Content -Path $Log -Value ("[{0}] {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $dump.Trim())
# 2. Live only: refresh the S&T supply file for today. The transport denies every item when supply.json is
#    dated another day (verifier #6). send_day.py is offline and sends nothing.
if (-not $DryRun) {
    $sd = & $Py @PyArgs (Join-Path $RepoRoot "bin\career\send_day.py") 2>&1 | Out-String
    Add-Content -Path $Log -Value ("[{0}] send_day rc={1} {2}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $LASTEXITCODE, ($sd.Trim() -split "`n" | Select-Object -Last 2) -join " | ")
}
$PyArgs += @("-I", $Script, "run")
if ($DryRun) { $PyArgs += "--dry-run" }
$stamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
Add-Content -Path $Log -Value ("[{0}] career-autopilot START{1}" -f $stamp, $(if ($DryRun) { " (dry run)" } else { "" }))
$out = & $Py @PyArgs 2>&1 | Out-String
$rc = $LASTEXITCODE
Add-Content -Path $Log -Value ("[{0}] rc={1}`n{2}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $rc, $out.TrimEnd())
if (-not $Quiet) { Write-Host $out }
exit $rc
