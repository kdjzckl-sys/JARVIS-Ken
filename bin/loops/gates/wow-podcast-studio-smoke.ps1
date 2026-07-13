# WOW Podcast Studio - smoke gate (content-intelligence + edit-spec engine)
# PowerShell 5.1 compatible, ASCII-only (PS 5.1 mis-decodes BOM-less UTF-8 -> no
# smart quotes / em-dashes here). Exit 0 = GO (all loopable code done), non-zero = keep working.
#
# HARD gates (deterministic on any box, no cloud, no keys):
#   1. tsc --noEmit clean (whole studio surface typechecks)
#   2. offline verifier: scripts/studio-check.ts  (profile aggregator + hook scorer + EDL builder
#      + SRT serializer + SSRF url-guard, all against fixtures - NO network, NO DB)
#   3. next build green
#
# BEST-EFFORT runtime block (only asserted when .env.local + a live Supabase are present;
#   a missing env is NOT a failure - it is Kenneth's deploy step, not a code gate):
#   4. app boots; GET /studio renders (200)
#   5. POST /api/studio/specs dry-run returns 200 (heuristic path reachable, keyless)
#
# Security surfaces (SSRF on reference-URL ingestion, RLS on the studio_* tables, prompt-injection
# on untrusted competitor text, requireUser on every route) are ULTRON's audit, not this gate.
#
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/wow-podcast-studio-smoke.ps1
#        [-AppDir <path>] [-Port 3120] [-SkipBuild]

[CmdletBinding()]
param(
  [string]$AppDir = "C:\Users\lionelke\Downloads\wow-cockpit",
  [int]$Port = 3120,
  [switch]$SkipBuild
)

$ErrorActionPreference = "Stop"
$failures = New-Object System.Collections.Generic.List[string]
$server = $null

function Pass($m) { Write-Host ("  [PASS] " + $m) -ForegroundColor Green }
function Fail($m) { Write-Host ("  [FAIL] " + $m) -ForegroundColor Red; $script:failures.Add($m) }
function Note($m) { Write-Host ("  [NOTE] " + $m) -ForegroundColor Yellow }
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
    # `cmd /c <gate> *> log` turns a benign notice into a terminating NativeCommandError that
    # kills the gate step before any iteration runs.
    & $exe @BinArgs 2>&1 | ForEach-Object { Write-Host ("    " + $_) }
    $code = $LASTEXITCODE
    return ($code -eq 0)
  }
  finally { $ErrorActionPreference = $prev; Pop-Location }
}

try {
  if (-not (Test-Path $AppDir)) { throw "App directory not found: $AppDir" }
  Write-Host "WOW Podcast Studio - smoke gate" -ForegroundColor White
  Write-Host ("App: " + $AppDir)

  Step "Typecheck (tsc --noEmit)"
  if (Invoke-Bin "tsc" @("--noEmit")) { Pass "typecheck clean" } else { Fail "typecheck errors" }

  Step "Offline verifier (scripts/studio-check.ts via tsx)"
  $srcCheck = Join-Path $AppDir "scripts\studio-check.ts"
  if (-not (Test-Path $srcCheck)) {
    Fail "scripts/studio-check.ts not built yet (required verifier: profile/hooks/EDL/SRT + SSRF guard)"
  } elseif (Invoke-Bin "tsx" @("scripts/studio-check.ts")) {
    Pass "profile aggregator + hook scorer + EDL builder + SRT serializer + SSRF guard all green"
  } else {
    Fail "studio-check.ts failed (a pure-logic or SSRF-guard assertion is red)"
  }

  if ($SkipBuild) { Step "Build (skipped)"; Pass "build skipped (-SkipBuild)" }
  else { Step "Build (next build)"; if (Invoke-Bin "next" @("build")) { Pass "build green" } else { Fail "build failed" } }

  if ($failures.Count -gt 0) { throw "Hard gates failed; skipping best-effort runtime checks." }

  # -- Best-effort runtime block. Requires .env.local + a reachable Supabase. A missing env is
  #    Kenneth's deploy step, NOT a code failure: skip with a NOTE, do not fail the gate.
  $envFile = Join-Path $AppDir ".env.local"
  $haveEnv = Test-Path $envFile
  if (-not $haveEnv) {
    Step "Runtime checks (skipped)"
    Note "no .env.local -> skipping boot/route checks (this is a deploy step, not a code gate)."
  } else {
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
        $r = Invoke-WebRequest -Uri ($base + "/studio") -UseBasicParsing -TimeoutSec 4 -MaximumRedirection 0
        # 200 = rendered; 3xx = auth redirect to /login (still proves the route mounted + middleware ran)
        if ($r.StatusCode -eq 200 -or ($r.StatusCode -ge 300 -and $r.StatusCode -lt 400)) { $booted = $true; break }
      } catch {
        # A 3xx with -MaximumRedirection 0 throws in PS 5.1 -> treat as "mounted".
        if ($_.Exception.Response -and [int]$_.Exception.Response.StatusCode -ge 300) { $booted = $true; break }
      }
    }
    if ($booted) { Pass ("app booted, /studio mounted in ~" + ($i + 1) + "s") } else { Fail "app did not boot / /studio not mounted in 45s" }

    if ($booted) {
      Step "Spec builder dry-run (POST /api/studio/specs, heuristic path, keyless)"
      try {
        $body = '{"dryRun":true,"transcript":"00:00 hello world\n00:05 the big idea","label":"smoke"}'
        $b = Invoke-WebRequest -Uri ($base + "/api/studio/specs") -Method POST -Body $body `
               -ContentType "application/json" -UseBasicParsing -TimeoutSec 60 -MaximumRedirection 0
        if ($b.StatusCode -eq 200) { Pass "spec route responded 200 (heuristic spec engine reachable)" }
        elseif ($b.StatusCode -ge 300 -and $b.StatusCode -lt 400) { Note "spec route 3xx (auth) - route mounted; DB/auth is a deploy concern" }
        else { Fail ("spec route returned HTTP " + $b.StatusCode) }
      } catch {
        $code = 0; if ($_.Exception.Response) { $code = [int]$_.Exception.Response.StatusCode }
        if ($code -ge 300 -and $code -lt 400) { Note "spec route 3xx (auth) - route mounted; DB/auth is a deploy concern" }
        elseif ($code -eq 401) { Note "spec route 401 (requireUser) - route mounted + guarded; a live session is a deploy concern" }
        else { Fail ("spec route not built / errored: " + $_.Exception.Message) }
      }
    }
  }
}
catch { Fail ("Gate aborted: " + $_.Exception.Message) }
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
  Write-Host "SMOKE GATE: GO  (all loopable code green)" -ForegroundColor Green
  Write-Host "Note: SSRF on reference ingest / RLS on studio_* / prompt-injection / route auth -> Ultron /audit." -ForegroundColor Yellow
  exit 0
} else {
  Write-Host ("SMOKE GATE: NO-GO  (" + $failures.Count + " failure(s))") -ForegroundColor Red
  $failures | ForEach-Object { Write-Host ("  - " + $_) -ForegroundColor Red }
  exit 1
}
