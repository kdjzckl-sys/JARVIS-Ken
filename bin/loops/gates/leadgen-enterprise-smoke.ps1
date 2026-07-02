# LeadSignal Enterprise - smoke gate (SPEC Acceptance)
# PowerShell 5.1 compatible. Verifies: typecheck + lint + build green, the app
# boots, /leads data source returns >= 50,000 rows, and search/filter/sort/export
# all work. Exit 0 = GO, non-zero = NO-GO. Security surfaces (RLS/auth/secrets/
# export-authz) are Ultron's audit, NOT this gate. (ASCII-only on purpose: PS 5.1
# mis-decodes BOM-less UTF-8, so no smart-quotes or em-dashes in this file.)
#
# Usage:  powershell -ExecutionPolicy Bypass -File leadgen-enterprise-smoke.ps1
#         -AppDir <path>  (defaults to the sibling saas-lead-gen-enterprise repo)
#         -Port 3100      -SkipBuild   (re-use an existing build for a fast re-run)

[CmdletBinding()]
param(
  [string]$AppDir = "C:\Users\lionelke\Downloads\saas-lead-gen-enterprise",
  [int]$Port = 3100,
  [switch]$SkipBuild
)

$ErrorActionPreference = "Stop"
$failures = New-Object System.Collections.Generic.List[string]
$server = $null

function Pass($m) { Write-Host ("  [PASS] " + $m) -ForegroundColor Green }
function Fail($m) { Write-Host ("  [FAIL] " + $m) -ForegroundColor Red; $script:failures.Add($m) }
function Step($m) { Write-Host ""; Write-Host ("== " + $m) -ForegroundColor Cyan }

# Call a locally-installed binary from node_modules\.bin directly. Avoids npm-run
# indirection, whose child script-shell on this box drops local .bin from PATH.
function Invoke-Bin([string]$Bin, [string[]]$BinArgs) {
  $exe = Join-Path $AppDir ("node_modules\.bin\" + $Bin + ".cmd")
  if (-not (Test-Path $exe)) { Fail ("missing binary: " + $exe); return $false }
  Push-Location $AppDir
  # PS 5.1: do NOT merge native stderr (2>&1) under Stop, or the .cmd shim's
  # benign stderr becomes a terminating NativeCommandError. Judge by exit code.
  $prev = $ErrorActionPreference
  $ErrorActionPreference = "Continue"
  try {
    & $exe @BinArgs
    return ($LASTEXITCODE -eq 0)
  } finally {
    $ErrorActionPreference = $prev
    Pop-Location
  }
}

try {
  if (-not (Test-Path $AppDir)) { throw "App directory not found: $AppDir" }
  Write-Host "LeadSignal Enterprise - smoke gate" -ForegroundColor White
  Write-Host ("App: " + $AppDir)

  Step "Typecheck (tsc --noEmit)"
  if (Invoke-Bin "tsc" @("--noEmit")) { Pass "typecheck clean" } else { Fail "typecheck errors" }

  Step "Lint (next lint)"
  if (Invoke-Bin "next" @("lint")) { Pass "lint clean" } else { Fail "lint errors" }

  Step "Seed local dataset"
  if (Invoke-Bin "tsx" @("scripts/seed.ts")) { Pass "seed generated" } else { Fail "seed failed" }

  if ($SkipBuild) {
    Step "Build (skipped)"
    Pass "build skipped (-SkipBuild)"
  } else {
    Step "Build (next build)"
    if (Invoke-Bin "next" @("build")) { Pass "build green" } else { Fail "build failed" }
  }

  if ($failures.Count -gt 0) { throw "Static gates failed; skipping runtime checks." }

  Step ("Boot app on port " + $Port)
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
    Step "Data source scale"
    $page = Invoke-RestMethod -Uri ($base + "/api/leads?pageSize=50") -TimeoutSec 20
    if ($page.totalAll -ge 50000) { Pass ("totalAll = " + $page.totalAll + " (>= 50,000)") }
    else { Fail ("totalAll = " + $page.totalAll + " (< 50,000)") }
    if ($page.rows.Count -eq 50) { Pass "pagination returns the requested page size (50)" }
    else { Fail ("page returned " + $page.rows.Count + " rows, expected 50") }

    Step "Server-side search"
    $needle = $page.rows[0].company.Substring(0, [Math]::Min(5, $page.rows[0].company.Length))
    $s = Invoke-RestMethod -Uri ($base + "/api/leads?pageSize=10&search=" + [uri]::EscapeDataString($needle)) -TimeoutSec 20
    if ($s.total -ge 1 -and $s.total -le $page.totalAll) { Pass ("search '" + $needle + "' -> " + $s.total + " matches") }
    else { Fail "search returned an implausible total" }

    Step "Server-side filter (phone verified)"
    $f = Invoke-RestMethod -Uri ($base + "/api/leads?pageSize=10&verified=verified") -TimeoutSec 20
    if ($f.total -gt 0 -and $f.total -lt $page.totalAll) { Pass ("verified filter -> " + $f.total + " of " + $page.totalAll) }
    else { Fail "verified filter did not narrow the set" }
    $allVerified = $true
    foreach ($row in $f.rows) { if (-not $row.phone_verified) { $allVerified = $false } }
    if ($allVerified) { Pass "every filtered row is phone_verified" } else { Fail "filter leaked unverified rows" }

    Step "Server-side sort (score desc)"
    $so = Invoke-RestMethod -Uri ($base + "/api/leads?pageSize=20&sort=score&dir=desc") -TimeoutSec 20
    $sorted = $true
    for ($j = 1; $j -lt $so.rows.Count; $j++) { if ($so.rows[$j].score -gt $so.rows[$j - 1].score) { $sorted = $false } }
    if ($sorted) { Pass "score desc is correctly ordered" } else { Fail "sort order is wrong" }

    Step "CSV export"
    $csvPath = Join-Path $env:TEMP ("leadsignal-export-" + $Port + ".csv")
    Invoke-WebRequest -Uri ($base + "/api/leads/export?verified=verified") -OutFile $csvPath -UseBasicParsing -TimeoutSec 90
    $lines = (Get-Content $csvPath | Measure-Object -Line).Lines
    $header = (Get-Content $csvPath -TotalCount 1)
    if ($lines -gt 1000 -and $header -match "dm_name") { Pass ("export wrote " + $lines + " lines with a valid header") }
    else { Fail ("export produced only " + $lines + " lines") }
    Remove-Item $csvPath -ErrorAction SilentlyContinue

    Step "Pages render"
    $homePage = Invoke-WebRequest -Uri ($base + "/") -UseBasicParsing -TimeoutSec 20
    $leads = Invoke-WebRequest -Uri ($base + "/leads") -UseBasicParsing -TimeoutSec 20
    if ($homePage.StatusCode -eq 200) { Pass "/ renders (200)" } else { Fail "/ did not render" }
    if ($leads.StatusCode -eq 200) { Pass "/leads renders (200)" } else { Fail "/leads did not render" }
  }
}
catch {
  Fail ("Gate aborted: " + $_.Exception.Message)
}
finally {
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
  Write-Host "SMOKE GATE: GO  (all checks green)" -ForegroundColor Green
  Write-Host "Note: RLS/auth/secrets/export-authz are NOT certified here -> route to Ultron /audit." -ForegroundColor Yellow
  exit 0
} else {
  Write-Host ("SMOKE GATE: NO-GO  (" + $failures.Count + " failure(s))") -ForegroundColor Red
  $failures | ForEach-Object { Write-Host ("  - " + $_) -ForegroundColor Red }
  exit 1
}
