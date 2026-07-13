# Alt. Ego smoke gate - exits 0 only when the app is non-broken, else 1.
# This is the SAFETY gate that makes goals/altego-beta.md loopable: it does NOT
# mean "beta is done" (that's the checklist), it means "this iteration didn't break
# the app." Two real checks, both using what the repo already ships:
#   1. Syntax-check the inline app JS via server/check-html-js.mjs (vm.Script each block)
#   2. Boot server.js in dev mode on a throwaway port and confirm GET /api/health -> ok
# ASCII-only (PS 5.1 / ANSI).
[CmdletBinding()]
param(
  [string]$RepoRoot = "C:\Users\lionelke\Downloads\Alt.-Ego-",
  [int]$Port = 3097,
  [int]$BootTimeoutSec = 20
)
$ErrorActionPreference = "Stop"
if (-not (Test-Path (Join-Path $RepoRoot "server\server.js"))) {
  Write-Output "altego-smoke: server.js not found under $RepoRoot"; exit 1
}
$server = Join-Path $RepoRoot "server"

# --- 1. JS syntax check -----------------------------------------------------
$prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
$jsOut = & node (Join-Path $server "check-html-js.mjs") 2>&1 | Out-String
$jsCode = $LASTEXITCODE
$ErrorActionPreference = $prev
if ($jsCode -ne 0) {
  Write-Output ("altego-smoke: JS syntax FAIL`n{0}" -f ($jsOut.Trim()))
  exit 1
}

# --- 2. Boot smoke (dev mode, throwaway port, never production) -------------
# Free the port if a prior run left it bound.
# Use netstat instead of Get-NetTCPConnection (that cmdlet hangs on some Windows builds).
$netstatLine = netstat -ano 2>$null | Select-String ":$Port\s.*LISTENING"
if ($netstatLine) {
  $pid_ = ($netstatLine -split '\s+' | Select-Object -Last 1).Trim()
  if ($pid_ -match '^\d+$') { Stop-Process -Id ([int]$pid_) -Force -ErrorAction SilentlyContinue; Start-Sleep 1 }
}

$env:PORT = "$Port"; $env:NODE_ENV = "development"; $env:SERVE_STATIC = "0"
$proc = Start-Process -FilePath "node" -ArgumentList "server.js" -WorkingDirectory $server `
        -WindowStyle Hidden -PassThru

$healthy = $false; $detail = ""
$extraChecks = @()
try {
  for ($i = 0; $i -lt $BootTimeoutSec; $i++) {
    Start-Sleep 1
    try {
      $r = Invoke-WebRequest "http://localhost:$Port/api/health" -UseBasicParsing -TimeoutSec 3
      $j = $r.Content | ConvertFrom-Json
      if ($j.ok) { $healthy = $true; $detail = "dataLayer=$($j.dataLayer) hasKey=$($j.hasKey)"; break }
    } catch { }
    if ($proc.HasExited) { $detail = "server exited early (code $($proc.ExitCode))"; break }
  }

  # --- 3. /api/courses/health (catalog + scraper status) --------------------
  if ($healthy) {
    try {
      $r2 = Invoke-WebRequest "http://localhost:$Port/api/courses/health" -UseBasicParsing -TimeoutSec 5
      $j2 = $r2.Content | ConvertFrom-Json
      if ($j2.ok -and $j2.catalog) {
        $extraChecks += "courses/health=ok(catalog=$($j2.catalog.course_count))"
      } else {
        $healthy = $false; $detail = "/api/courses/health responded but ok=$($j2.ok)"
      }
    } catch {
      $healthy = $false; $detail = "/api/courses/health threw: $_"
    }
  }

  # --- 4. /api/native-courses/all (native course store accessible) ----------
  if ($healthy) {
    try {
      $r3 = Invoke-WebRequest "http://localhost:$Port/api/native-courses/all" -UseBasicParsing -TimeoutSec 5
      $j3 = $r3.Content | ConvertFrom-Json
      if ($j3.ok) {
        $extraChecks += "native-courses/all=ok(count=$($j3.count))"
      } else {
        $healthy = $false; $detail = "/api/native-courses/all responded but ok=$($j3.ok)"
      }
    } catch {
      $healthy = $false; $detail = "/api/native-courses/all threw: $_"
    }
  }
} finally {
  if ($proc -and -not $proc.HasExited) { Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue }
  # clean up any lingering listener on the port (netstat, not Get-NetTCPConnection which hangs)
  $nb = netstat -ano 2>$null | Select-String ":$Port\s.*LISTENING"
  if ($nb) {
    $pid2 = ($nb -split '\s+' | Select-Object -Last 1).Trim()
    if ($pid2 -match '^\d+$') { Stop-Process -Id ([int]$pid2) -Force -ErrorAction SilentlyContinue }
  }
}

if ($healthy) {
  $extra = if ($extraChecks.Count) { " | " + ($extraChecks -join " | ") } else { "" }
  Write-Output ("altego-smoke: OK - js clean, /api/health up ({0}){1}" -f $detail, $extra)
  exit 0
} else {
  Write-Output ("altego-smoke: BOOT FAIL - {0}" -f $detail)
  exit 1
}
