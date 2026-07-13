# Rev Engine - smoke gate (self-sourcing + autonomous loop + Sheets export)
# PowerShell 5.1 compatible, ASCII-only (PS 5.1 mis-decodes BOM-less UTF-8 -> no
# smart quotes / em-dashes here). Exit 0 = GO (all loopable code done), non-zero = keep working.
#
# Verifies:
#   1. tsc --noEmit clean
#   2. next lint clean
#   3. seed dataset generates
#   4. next build green
#   5. app boots; /api/leads paginates (>= a real dataset, requested page size honored)
#   6. offline source-parser + dedupe + batch + sheets-payload suite (scripts/rev-sources-check.ts)
#   7. autonomous batch route exists and a small dry-run advances (POST /api/enrich/batch)
#   8. Sheets export route exists and is dry-run-safe when SHEETS_WEBHOOK_URL is unset
#
# Security surfaces (SSRF on the new outbound sources, Sheets egress, RLS on the new
# persist/dedupe path) are ULTRON's audit, not this gate. Kenneth's Apps Script webhook
# is NOT required here (the route is dry-run-safe without it).
#
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/rev-engine-smoke.ps1
#        [-AppDir <path>] [-Port 3110] [-SkipBuild]

[CmdletBinding()]
param(
  [string]$AppDir = "C:\Users\lionelke\Downloads\saas-lead-gen-enterprise",
  [int]$Port = 3110,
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
    # Swallow child stderr INSIDE the gate (2>&1 -> host writes). If it escapes, agent-loop's
    # `cmd /c <gate> *> log` turns a benign notice (e.g. "next lint is deprecated") into a
    # terminating NativeCommandError that kills the seed-gate step before any iteration runs.
    & $exe @BinArgs 2>&1 | ForEach-Object { Write-Host ("    " + $_) }
    $code = $LASTEXITCODE
    return ($code -eq 0)
  }
  finally { $ErrorActionPreference = $prev; Pop-Location }
}

try {
  if (-not (Test-Path $AppDir)) { throw "App directory not found: $AppDir" }
  Write-Host "Rev Engine - smoke gate" -ForegroundColor White
  Write-Host ("App: " + $AppDir)

  Step "Typecheck (tsc --noEmit)"
  if (Invoke-Bin "tsc" @("--noEmit")) { Pass "typecheck clean" } else { Fail "typecheck errors" }

  Step "Lint (next lint)"
  if (Invoke-Bin "next" @("lint")) { Pass "lint clean" } else { Fail "lint errors" }

  Step "Seed local dataset"
  if (Invoke-Bin "tsx" @("scripts/seed.ts")) { Pass "seed generated" } else { Fail "seed failed" }

  Step "Offline source-parser + dedupe + batch + sheets suite (scripts/rev-sources-check.ts)"
  $srcCheck = Join-Path $AppDir "scripts\rev-sources-check.ts"
  if (-not (Test-Path $srcCheck)) {
    Fail "scripts/rev-sources-check.ts not built yet (required verifier for the new sources)"
  } elseif (Invoke-Bin "tsx" @("scripts/rev-sources-check.ts")) {
    Pass "all source parsers + dedupe + batch walker + sheets payload assert green"
  } else {
    Fail "rev-sources-check.ts failed (a source parser / dedupe / batch / sheets assertion is red)"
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
  # Kill any stale listener from a prior gate run so each invocation starts fresh.
  $staleLines = netstat -ano 2>$null | Select-String (":$Port\s") | Select-String "LISTENING"
  foreach ($sl in $staleLines) {
    $stalePid = ($sl.Line.Trim() -split '\s+')[-1]
    if ($stalePid -match '^\d+$' -and $stalePid -ne '0') {
      try { Stop-Process -Id ([int]$stalePid) -Force -ErrorAction SilentlyContinue } catch {}
    }
  }
  Start-Sleep -Seconds 1

  # Force local backend so the runtime checks are deterministic (seed file, no Neon/Supabase).
  # The Neon/Supabase code paths are already proven by the offline unit-test suite above.
  $savedBackend = $env:LEADS_BACKEND; $savedDbUrl = $env:DATABASE_URL
  $env:LEADS_BACKEND = "local"; $env:DATABASE_URL = ""

  $env:PORT = "$Port"
  $startExe = Join-Path $AppDir "node_modules\.bin\next.cmd"
  $server = Start-Process -FilePath $startExe -ArgumentList @("start", "-p", "$Port") `
    -WorkingDirectory $AppDir -PassThru -WindowStyle Hidden
  $base = "http://localhost:$Port"
  $booted = $false
  for ($i = 0; $i -lt 45; $i++) {
    Start-Sleep -Seconds 1
    try {
      $r = Invoke-WebRequest -Uri ($base + "/api/leads?pageSize=1") -UseBasicParsing -TimeoutSec 4
      if ($r.StatusCode -eq 200) { $booted = $true; break }
    } catch { }
  }
  if ($booted) { Pass ("app booted in ~" + ($i + 1) + "s") } else { Fail "app did not boot in 45s" }

  if ($booted) {
    Step "Data source + pagination"
    $page = Invoke-RestMethod -Uri ($base + "/api/leads?pageSize=50") -TimeoutSec 20
    if ($page.rows.Count -eq 50) { Pass "pagination returns the requested page size (50)" }
    else { Fail ("page returned " + $page.rows.Count + " rows, expected 50") }

    Step "Autonomous batch route (POST /api/enrich/batch, small dry-run)"
    try {
      $body = '{"count":3,"dryRun":true}'
      $b = Invoke-WebRequest -Uri ($base + "/api/enrich/batch") -Method POST -Body $body `
             -ContentType "application/json" -UseBasicParsing -TimeoutSec 60
      if ($b.StatusCode -eq 200) { Pass "batch route responded 200 (autonomous driver reachable)" }
      else { Fail ("batch route returned HTTP " + $b.StatusCode) }
    } catch { Fail ("batch route not built / errored: " + $_.Exception.Message) }

    Step "Sheets export route (dry-run-safe when SHEETS_WEBHOOK_URL unset)"
    try {
      $sh = Invoke-WebRequest -Uri ($base + "/api/leads/export/sheets?dryRun=1") -UseBasicParsing -TimeoutSec 30
      if ($sh.StatusCode -eq 200) { Pass "sheets export route dry-run 200 (webhook-optional path works)" }
      else { Fail ("sheets route returned HTTP " + $sh.StatusCode) }
    } catch { Fail ("sheets export route not built / errored: " + $_.Exception.Message) }
  }
}
catch { Fail ("Gate aborted: " + $_.Exception.Message) }
finally {
  # Restore env vars that were overridden for the local-backend runtime checks.
  if ($null -ne $savedBackend) { $env:LEADS_BACKEND = $savedBackend }
  if ($null -ne $savedDbUrl)   { $env:DATABASE_URL   = $savedDbUrl   }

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
  Write-Host "Note: SSRF on new sources / Sheets egress / RLS on new persist -> Ultron /audit." -ForegroundColor Yellow
  exit 0
} else {
  Write-Host ("SMOKE GATE: NO-GO  (" + $failures.Count + " failure(s))") -ForegroundColor Red
  $failures | ForEach-Object { Write-Host ("  - " + $_) -ForegroundColor Red }
  exit 1
}
