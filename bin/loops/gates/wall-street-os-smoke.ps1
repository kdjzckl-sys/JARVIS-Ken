# Wall Street OS - smoke gate (deal-origination + CRM + capital-advisory + verified sourcing)
# PowerShell 5.1 compatible, ASCII-only (PS 5.1 mis-decodes BOM-less UTF-8 -> no smart
# quotes / em-dashes here). Exit 0 = GO (all loopable code green), non-zero = keep working.
#
# Verifies:
#   1. tsc --noEmit clean
#   2. next lint clean
#   3. seed dataset generates (scripts/seed.ts)
#   4. offline logic suite (scripts/wso-check.ts): DPI formula, demo classification,
#      financeability gate, lender matcher, source parsers, dedupe key, verify funnel
#   5. next build green
#   6. app boots; GET /api/companies paginates (requested pageSize honored)
#   7. GET /api/health -> ok
#   8. POST /api/advisory/score: 404 while the advisory line is parked, 200 when enabled
#
# Security surfaces (SSRF on outbound connectors, OAuth scopes, mailbox draft/send seam,
# RLS on any Neon/Supabase persist) are ULTRON's audit, not this gate. No real OAuth or
# mailbox creds are required here (auth providers + mail seam are env-guarded / draft-only).
#
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/wall-street-os-smoke.ps1
#        [-AppDir <path>] [-Port 3120] [-SkipBuild]

[CmdletBinding()]
param(
  [string]$AppDir = "C:\Users\lionelke\Downloads\wall-street-os",
  [int]$Port = 3120,
  [switch]$SkipBuild
)

$ErrorActionPreference = "Stop"
$failures = New-Object System.Collections.Generic.List[string]
$server = $null

function Pass($m) { Write-Host ("  [PASS] " + $m) -ForegroundColor Green }
function Fail($m) { Write-Host ("  [FAIL] " + $m) -ForegroundColor Red; $script:failures.Add($m) }
function Step($m) { Write-Host ""; Write-Host ("== " + $m) -ForegroundColor Cyan }

# Call a locally-installed binary from node_modules\.bin directly (npm-run indirection
# drops local .bin from PATH on this box). Judge by exit code; do NOT merge native
# stderr under Stop or a benign .cmd-shim stderr line becomes a terminating error.
function Invoke-Bin([string]$Bin, [string[]]$BinArgs) {
  $exe = Join-Path $AppDir ("node_modules\.bin\" + $Bin + ".cmd")
  if (-not (Test-Path $exe)) { Fail ("missing binary: " + $exe); return $false }
  Push-Location $AppDir
  $prev = $ErrorActionPreference
  $ErrorActionPreference = "Continue"
  try {
    & $exe @BinArgs 2>&1 | ForEach-Object { Write-Host ("    " + $_) }
    $code = $LASTEXITCODE
    return ($code -eq 0)
  }
  finally { $ErrorActionPreference = $prev; Pop-Location }
}

try {
  if (-not (Test-Path $AppDir)) { throw "App directory not found: $AppDir (skeleton not scaffolded yet)" }
  Write-Host "Wall Street OS - smoke gate" -ForegroundColor White
  Write-Host ("App: " + $AppDir)

  Step "Typecheck (tsc --noEmit)"
  if (Invoke-Bin "tsc" @("--noEmit")) { Pass "typecheck clean" } else { Fail "typecheck errors" }

  Step "Lint (next lint)"
  if (Invoke-Bin "next" @("lint")) { Pass "lint clean" } else { Fail "lint errors" }

  Step "Seed local dataset"
  if (Invoke-Bin "tsx" @("scripts/seed.ts")) { Pass "seed generated" } else { Fail "seed failed" }

  Step "Offline logic suite (scripts/wso-check.ts)"
  $chk = Join-Path $AppDir "scripts\wso-check.ts"
  if (-not (Test-Path $chk)) {
    Fail "scripts/wso-check.ts not built yet (required verifier: DPI/classification/financeability/sources/dedupe/verify)"
  } elseif (Invoke-Bin "tsx" @("scripts/wso-check.ts")) {
    Pass "DPI + classification + financeability + lender-match + source parsers + dedupe + verify funnel all green"
  } else {
    Fail "wso-check.ts failed (a logic/parse/verify assertion is red)"
  }

  if ($SkipBuild) { Step "Build (skipped)"; Pass "build skipped (-SkipBuild)" }
  else {
    Step "Build (next build)"
    $savedNodeOpts = $env:NODE_OPTIONS
    $env:NODE_OPTIONS = "--max-old-space-size=4096"
    $buildOk = Invoke-Bin "next" @("build")
    $env:NODE_OPTIONS = $savedNodeOpts
    if ($buildOk) { Pass "build green" } else { Fail "build failed" }
  }

  if ($failures.Count -gt 0) { throw "Static gates failed; skipping runtime checks." }

  Step ("Boot app on port " + $Port)
  $staleLines = netstat -ano 2>$null | Select-String (":$Port\s") | Select-String "LISTENING"
  foreach ($sl in $staleLines) {
    $stalePid = ($sl.Line.Trim() -split '\s+')[-1]
    if ($stalePid -match '^\d+$' -and $stalePid -ne '0') {
      try { Stop-Process -Id ([int]$stalePid) -Force -ErrorAction SilentlyContinue } catch {}
    }
  }
  Start-Sleep -Seconds 1

  # Force local backend so runtime checks are deterministic (seed file, no Neon/Supabase).
  # AUTH_SECRET: NextAuth v5 requires a secret even with zero providers configured; supply a
  # gate-only dummy so /api/auth/providers mounts cleanly without real OAuth creds.
  $savedBackend = $env:WSO_BACKEND; $savedDbUrl = $env:DATABASE_URL
  $savedAuthSecret = $env:AUTH_SECRET
  $env:WSO_BACKEND = "local"; $env:DATABASE_URL = ""
  $env:AUTH_SECRET = "gate-test-secret-not-for-production-use"

  $env:PORT = "$Port"
  $startExe = Join-Path $AppDir "node_modules\.bin\next.cmd"
  $server = Start-Process -FilePath $startExe -ArgumentList @("start", "-p", "$Port") `
    -WorkingDirectory $AppDir -PassThru -WindowStyle Hidden
  $base = "http://localhost:$Port"
  $booted = $false
  for ($i = 0; $i -lt 45; $i++) {
    Start-Sleep -Seconds 1
    try {
      $r = Invoke-WebRequest -Uri ($base + "/api/health") -UseBasicParsing -TimeoutSec 4
      if ($r.StatusCode -eq 200) { $booted = $true; break }
    } catch { }
  }
  if ($booted) { Pass ("app booted in ~" + ($i + 1) + "s") } else { Fail "app did not boot in 45s" }

  if ($booted) {
    Step "Companies data source + pagination"
    try {
      $page = Invoke-RestMethod -Uri ($base + "/api/companies?pageSize=25") -TimeoutSec 20
      if ($page.rows.Count -eq 25) { Pass "pagination returns the requested page size (25)" }
      else { Fail ("page returned " + $page.rows.Count + " rows, expected 25") }
    } catch { Fail ("/api/companies not built / errored: " + $_.Exception.Message) }

    # Capital advisory is a PARKED line of business (v1 = M&A origination only; flag
    # WSO_FEATURE_ADVISORY in config/features.ts). 404 = parked as designed, 200 = enabled.
    # Anything else (5xx, timeout) is a real failure.
    Step "Capital-advisory route (POST /api/advisory/score): parked 404 or enabled 200"
    try {
      $body = '{"ebitda":6000000,"ebitdaMarginPct":22,"cashConversionPct":85,"debtToEbitda":1.8,"cleanFinancials":true,"equityCushionPct":35,"ebitdaMonthsPositive":30}'
      $adv = Invoke-WebRequest -Uri ($base + "/api/advisory/score") -Method POST -Body $body `
               -ContentType "application/json" -UseBasicParsing -TimeoutSec 30
      if ($adv.StatusCode -eq 200) { Pass "advisory enabled: score route responded 200" }
      else { Fail ("advisory route returned HTTP " + $adv.StatusCode) }
    } catch {
      $code = $null
      if ($_.Exception.Response) { $code = [int]$_.Exception.Response.StatusCode }
      if ($code -eq 404) { Pass "advisory parked: route returns 404 as designed" }
      else { Fail ("advisory score route errored: " + $_.Exception.Message) }
    }

    Step "Login page (GET /login) - auth shell renders with no provider creds"
    try {
      $login = Invoke-WebRequest -Uri ($base + "/login") -UseBasicParsing -TimeoutSec 20
      if ($login.StatusCode -eq 200) { Pass "GET /login returned 200 (no-provider mode renders correctly)" }
      else { Fail ("GET /login returned HTTP " + $login.StatusCode) }
    } catch { Fail ("/login errored or unreachable: " + $_.Exception.Message) }

    Step "Auth.js handler mounted (GET /api/auth/providers)"
    try {
      $prov = Invoke-WebRequest -Uri ($base + "/api/auth/providers") -UseBasicParsing -TimeoutSec 10
      if ($prov.StatusCode -eq 200) { Pass "/api/auth/providers responded 200 (Auth.js route handler mounted)" }
      else { Fail ("/api/auth/providers returned HTTP " + $prov.StatusCode) }
    } catch { Fail ("/api/auth/providers errored or not mounted: " + $_.Exception.Message) }
  }
}
catch { Fail ("Gate aborted: " + $_.Exception.Message) }
finally {
  if ($null -ne $savedBackend)     { $env:WSO_BACKEND = $savedBackend }
  if ($null -ne $savedDbUrl)       { $env:DATABASE_URL = $savedDbUrl }
  if ($null -ne $savedAuthSecret)  { $env:AUTH_SECRET = $savedAuthSecret } else { Remove-Item Env:\AUTH_SECRET -ErrorAction SilentlyContinue }

  if ($server -and -not $server.HasExited) {
    Step "Teardown"
    try { Stop-Process -Id $server.Id -Force -ErrorAction SilentlyContinue } catch {}
    Get-CimInstance Win32_Process -Filter "Name='node.exe'" -ErrorAction SilentlyContinue |
      Where-Object { $_.CommandLine -like "*next*start*$Port*" } |
      ForEach-Object { try { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue } catch {} }
    Pass "server stopped"
  }
}

Write-Host ""
if ($failures.Count -eq 0) {
  Write-Host "SMOKE GATE: GO  (all loopable code green)" -ForegroundColor Green
  Write-Host "Note: SSRF on connectors / OAuth scopes / mailbox send seam / RLS -> Ultron /audit." -ForegroundColor Yellow
  exit 0
} else {
  Write-Host ("SMOKE GATE: NO-GO  (" + $failures.Count + " failure(s))") -ForegroundColor Red
  $failures | ForEach-Object { Write-Host ("  - " + $_) -ForegroundColor Red }
  exit 1
}
