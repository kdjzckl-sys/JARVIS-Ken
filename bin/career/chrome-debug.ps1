# Launch Chrome with a CDP debug port so bin/career/attach.py can attach files to forms.
#
# WHY A SEPARATE PROFILE. Chrome refuses --remote-debugging-port on the default profile
# when an instance is already running, and pointing the port at your everyday profile
# leaves a live-credentialed browser open to any local process for as long as it runs.
# areas/learning/security-ledger.md (2026-07-29) already carries that shape as an open
# item. So this uses a dedicated profile directory instead.
#
# THE TRADE, STATED HONESTLY. A fresh profile has no cookies and no browsing history, so
# it looks more like a bot than your everyday Chrome does. Expect it to clear Greenhouse
# and Ashby (which is where the attach bug actually bites) and to be more likely to draw a
# challenge on sites behind Sucuri or reCAPTCHA v2. Sign in to the sites you care about
# once in this profile and it accumulates its own history, which closes most of that gap.
#
#   powershell -File bin/career/chrome-debug.ps1
#   powershell -File bin/career/chrome-debug.ps1 -Stop
#
# CLOSE IT WHEN DONE. Do not leave the port open as a standing configuration, and do not
# add it to a scheduled task without an ultron review first (CLAUDE.md section 6).

[CmdletBinding()]
param(
  [int]$Port = 9222,
  [string]$ProfileDir = "$env:LOCALAPPDATA\jarvis-chrome-apply",
  [switch]$Stop
)

$ErrorActionPreference = 'Stop'

if ($Stop) {
  $procs = Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" |
    Where-Object { $_.CommandLine -like "*--remote-debugging-port=$Port*" }
  if (-not $procs) { Write-Output "No debug Chrome on port $Port."; exit 0 }
  foreach ($p in $procs) { Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue }
  Write-Output "Stopped $($procs.Count) debug Chrome process(es) on port $Port."
  exit 0
}

$exe = @(
  "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
  "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
  "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1

if (-not $exe) { throw "chrome.exe not found in the usual locations." }

# Already up? Reuse it rather than starting a second instance on the same port.
$live = $false
try {
  $r = Invoke-WebRequest -Uri "http://127.0.0.1:$Port/json/version" -TimeoutSec 3 -UseBasicParsing
  if ($r.StatusCode -eq 200) { $live = $true }
} catch { }

if ($live) {
  Write-Output "Debug Chrome already listening on 127.0.0.1:$Port - reusing it."
} else {
  if (-not (Test-Path $ProfileDir)) { New-Item -ItemType Directory -Path $ProfileDir -Force | Out-Null }
  $chromeArgs = @(
    "--remote-debugging-port=$Port",
    "--remote-allow-origins=http://127.0.0.1:$Port",   # Chrome 111+ rejects the WS handshake without this
    "--user-data-dir=$ProfileDir",
    "--no-first-run",
    "--no-default-browser-check"
  )
  Start-Process -FilePath $exe -ArgumentList $chromeArgs | Out-Null

  $ok = $false
  foreach ($i in 1..20) {
    Start-Sleep -Milliseconds 500
    try {
      $r = Invoke-WebRequest -Uri "http://127.0.0.1:$Port/json/version" -TimeoutSec 2 -UseBasicParsing
      if ($r.StatusCode -eq 200) { $ok = $true; break }
    } catch { }
  }
  if (-not $ok) { throw "Chrome started but the debug port never came up on $Port." }
  Write-Output "Debug Chrome up on 127.0.0.1:$Port (profile: $ProfileDir)."
}

Write-Output ""
Write-Output "Next:"
Write-Output "  python bin/career/attach.py --url-contains <part-of-url> --list"
Write-Output "  python bin/career/attach.py --url-contains <part-of-url> --file `"<pdf>`" --index 0"
Write-Output ""
Write-Output "When finished: powershell -File bin/career/chrome-debug.ps1 -Stop"
