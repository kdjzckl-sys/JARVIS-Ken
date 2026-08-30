# Launch Chrome with a CDP debug port so bin/career/attach.py can attach files to forms.
#
#   powershell -File bin/career/chrome-debug.ps1
#   powershell -File bin/career/chrome-debug.ps1 -Stop
#   powershell -File bin/career/chrome-debug.ps1 -IdleMinutes 20   (default 30; 0 disables)
#
# WHY A SEPARATE PROFILE. Chrome's DevTools endpoint is UNAUTHENTICATED by design - there
# is no token and none can be added. Any local process that reaches 127.0.0.1:<port> gets
# Runtime.evaluate, Network.getAllCookies (including HttpOnly), Storage.*, and Page.navigate
# against every tab. The dedicated profile means that process reaches the ATS session and
# nothing else. areas/learning/security-ledger.md (2026-07-29) carries this shape as an
# open item; the 2026-08-29 ultron audit re-confirmed it.
#
# DO NOT SIGN IN TO ANYTHING IN THIS PROFILE.
# An earlier version of this file advised signing in to "the sites you care about" here to
# look less like a bot. That advice was wrong and is retracted: following it migrates real
# credentials into the one profile with an open, unauthenticated debug port. Job-application
# forms (Greenhouse, Ashby, Lever) do not require a login. If a site demands one, do it in
# your everyday Chrome and finish that form by hand.
#
# Profile separation is a real reduction in blast radius, not a sandbox. Same user, same
# DPAPI key - a local process can still read this profile's cookie store off disk without
# touching the port. It bounds the damage; it does not prevent it.
#
# NOT FOR SCHEDULED USE. Do not register this in a scheduled task without another audit
# (CLAUDE.md section 6).

[CmdletBinding()]
param(
  [int]$Port = 9222,
  [string]$ProfileDir = "$env:LOCALAPPDATA\jarvis-chrome-apply",
  [int]$IdleMinutes = 30,
  [switch]$Stop
)

$ErrorActionPreference = 'Stop'
$resolvedProfile = [IO.Path]::GetFullPath($ProfileDir)

function Get-DebugChrome {
  param([int]$P, [string]$Profile)
  # Match on BOTH the port and the profile. Matching the port alone is how the old version
  # could adopt your everyday Chrome if it happened to be running with a debug flag.
  Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue |
    Where-Object {
      $_.CommandLine -and
      $_.CommandLine -like "*--remote-debugging-port=$P*" -and
      $_.CommandLine -like "*--user-data-dir=$Profile*"
    }
}

if ($Stop) {
  $procs = Get-DebugChrome -P $Port -Profile $resolvedProfile
  if (-not $procs) { Write-Output "No debug Chrome for this profile on port $Port."; exit 0 }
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

# Is something already answering on this port?
$live = $false
try {
  $r = Invoke-WebRequest -Uri "http://127.0.0.1:$Port/json/version" -TimeoutSec 3 -UseBasicParsing
  if ($r.StatusCode -eq 200) { $live = $true }
} catch { }

if ($live) {
  # A 200 on this port proves something is listening. It does NOT prove it is Chrome, a
  # browser, or THIS profile. Verify before handing it a resume, and refuse otherwise -
  # adopting an unknown listener was the failure mode the audit flagged.
  $owner = Get-DebugChrome -P $Port -Profile $resolvedProfile
  if (-not $owner) {
    throw ("Something is already listening on 127.0.0.1:$Port, but it is NOT a Chrome " +
           "process using the dedicated profile ($resolvedProfile). Refusing to reuse it - " +
           "it could be your everyday, fully-credentialed browser. Close it, or pass -Port.")
  }
  Write-Output "Debug Chrome already listening on 127.0.0.1:$Port (verified profile) - reusing."
} else {
  if (-not (Test-Path $resolvedProfile)) {
    New-Item -ItemType Directory -Path $resolvedProfile -Force | Out-Null
  }
  $chromeArgs = @(
    "--remote-debugging-port=$Port",
    "--remote-allow-origins=http://127.0.0.1:$Port",   # Chrome 111+ rejects the WS handshake without this
    "--user-data-dir=$resolvedProfile",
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
  Write-Output "Debug Chrome up on 127.0.0.1:$Port (profile: $resolvedProfile)."
}

# "Close it when you're done" was a comment, which is not a control. This is one: a
# detached job that stops the port on a timer whether or not anyone remembers.
if ($IdleMinutes -gt 0) {
  $existing = Get-Job -Name "chrome-debug-autostop-$Port" -ErrorAction SilentlyContinue
  if ($existing) { $existing | Remove-Job -Force -ErrorAction SilentlyContinue }
  Start-Job -Name "chrome-debug-autostop-$Port" -ScriptBlock {
    param($p, $prof, $mins)
    Start-Sleep -Seconds ($mins * 60)
    Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue |
      Where-Object {
        $_.CommandLine -and
        $_.CommandLine -like "*--remote-debugging-port=$p*" -and
        $_.CommandLine -like "*--user-data-dir=$prof*"
      } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
  } -ArgumentList $Port, $resolvedProfile, $IdleMinutes | Out-Null
  Write-Output "Auto-stop armed: this port closes in $IdleMinutes minute(s)."
}

Write-Output ""
Write-Output "Next:"
Write-Output "  python bin/career/attach.py --url-contains <host> --list"
Write-Output "  python bin/career/attach.py --url-contains <host> --index N --file `"<pdf>`""
Write-Output ""
Write-Output "When finished: powershell -File bin/career/chrome-debug.ps1 -Stop"
