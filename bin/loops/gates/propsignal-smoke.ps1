<#
.SYNOPSIS
  PropSignal AI pre-deploy smoke gate. Machine-checkable "done".

.DESCRIPTION
  Exits 0 ONLY when every blocking check is green:
    1. web typecheck   (tsc --noEmit)
    2. web lint        (next lint)
    3. web unit tests  (vitest run)
    4. web build       (next build)
    5. API /healthz    returns HTTP 200 with ok=true (boots the API itself)
    6. offline Python security suite (JWT verifier, require_user, discovery
       authz, org-isolation guard, rate limit, rentcast gate, rentcast spend
       chokepoint, raw-lead sanitization, agent LLM-search fencing,
       discover-kwargs)
    7. live Supabase tests (with -LiveTests only — RLS cross-tenant, isolation,
       scoring)
    8. connector schema-drift probe (scripts/test_connectors_schema.py): exit 0
       = live keys set + schema clean (PASS); exit 2 = no keys (advisory WARN,
       gate still green); exit 1 = schema drift detected (FAIL, blocking).
       NOTE: the RentCast probe spends one billable request per gate run (free
       tier is 50/month) and is now charged to the ledger in
       connectors/rentcast_budget.py. Set RENTCAST_DRY_RUN=1 to run the gate
       without spending it — the probe then reports SKIP and step 8 degrades to
       the advisory exit-2 WARN rather than failing.

  LIVE Supabase tests (RLS cross-tenant, per-org isolation, scoring) need a real
  project + service_role and so cannot gate a keyless run. They run ONLY when
  -LiveTests is passed (or PROPSIGNAL_LIVE_TESTS=1) AND creds are present; in
  that mode they are blocking. Otherwise the gate prints a prominent WARNING
  that they were skipped and MUST be run (by Kenneth/Ultron) before deploy.

.PARAMETER RepoRoot
  Path to the Prop-Signal-AI (dash) repo. Defaults to the known location or the
  PROPSIGNAL_REPO env var.

.PARAMETER LiveTests
  Also run the live Supabase suite as blocking checks.

.PARAMETER SkipBuild
  Skip the (slow) next build step. For fast inner-loop iteration ONLY. A real
  gate run must include the build.

.EXAMPLE
  powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/propsignal-smoke.ps1
#>
[CmdletBinding()]
param(
  [string] $RepoRoot = $(if ($env:PROPSIGNAL_REPO) { $env:PROPSIGNAL_REPO } else { "C:\Users\lionelke\Downloads\Prop-Signal-AI" }),
  [switch] $LiveTests,
  [switch] $SkipBuild
)

$ErrorActionPreference = "Stop"

# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
$script:Failures = New-Object System.Collections.Generic.List[string]
$script:Warnings = New-Object System.Collections.Generic.List[string]

function Write-Step([string] $msg) { Write-Host ""; Write-Host "=== $msg ===" -ForegroundColor Cyan }
function Pass([string] $msg)       { Write-Host "  [PASS] $msg" -ForegroundColor Green }
function Fail([string] $msg)       { Write-Host "  [FAIL] $msg" -ForegroundColor Red; $script:Failures.Add($msg) | Out-Null }
function Warn([string] $msg)       { Write-Host "  [WARN] $msg" -ForegroundColor Yellow; $script:Warnings.Add($msg) | Out-Null }

# Run a native command in a working dir; return $true iff exit code 0.
function Invoke-Native([string] $workdir, [string] $exe, [string[]] $argv, [string] $label) {
  # Localize: native tools (vite/next) write benign notices to stderr; under
  # ErrorActionPreference=Stop PS 5.1 would promote those to terminating errors.
  $ErrorActionPreference = "Continue"
  Push-Location $workdir
  try {
    & $exe @argv 2>&1 | ForEach-Object { Write-Host "    $_" }
    $code = $LASTEXITCODE
  } finally {
    Pop-Location
  }
  if ($code -eq 0) { Pass $label; return $true }
  Fail "$label (exit $code)"
  return $false
}

# --------------------------------------------------------------------------- #
# Resolve paths
# --------------------------------------------------------------------------- #
if (-not (Test-Path $RepoRoot)) { Write-Host "Repo not found: $RepoRoot" -ForegroundColor Red; exit 2 }
$web = Join-Path $RepoRoot "web"
$py  = Join-Path $RepoRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $web)) { Write-Host "web/ not found under $RepoRoot" -ForegroundColor Red; exit 2 }
if (-not (Test-Path $py))  { Write-Host ".venv python not found: $py" -ForegroundColor Red; exit 2 }

$npm = (Get-Command npm.cmd -ErrorAction SilentlyContinue)
if (-not $npm) { $npm = (Get-Command npm -ErrorAction SilentlyContinue) }
if (-not $npm) { Write-Host "npm not found on PATH" -ForegroundColor Red; exit 2 }
$npmExe = $npm.Source

Write-Host "PropSignal smoke gate" -ForegroundColor White
Write-Host "  repo : $RepoRoot"
Write-Host "  live : $($LiveTests.IsPresent)"

# --------------------------------------------------------------------------- #
# 1-3. Web: typecheck, lint, unit tests
# --------------------------------------------------------------------------- #
Write-Step "web typecheck"
[void](Invoke-Native $web $npmExe @("run","typecheck") "web typecheck")

Write-Step "web lint"
[void](Invoke-Native $web $npmExe @("run","lint") "web lint")

Write-Step "web unit tests (vitest)"
[void](Invoke-Native $web $npmExe @("run","test") "web unit tests")

# --------------------------------------------------------------------------- #
# 4. Web build
# --------------------------------------------------------------------------- #
if ($SkipBuild) {
  Warn "web build SKIPPED (-SkipBuild) - not valid for a real gate run"
} else {
  Write-Step "web build (next build)"
  [void](Invoke-Native $web $npmExe @("run","build") "web build")
}

# --------------------------------------------------------------------------- #
# 5. API /healthz
# --------------------------------------------------------------------------- #
Write-Step "API /healthz"
try {
  $stale = Get-NetTCPConnection -LocalPort 8000 -State Listen -ErrorAction SilentlyContinue
  foreach ($c in $stale) { Stop-Process -Id $c.OwningProcess -Force -ErrorAction SilentlyContinue }
} catch { }

$apiProc = $null
$healthOk = $false
try {
  $apiProc = Start-Process -FilePath $py -ArgumentList "_run_api.py" `
    -WorkingDirectory $RepoRoot -PassThru -WindowStyle Hidden `
    -RedirectStandardOutput (Join-Path $RepoRoot "smoke_api.log") `
    -RedirectStandardError  (Join-Path $RepoRoot "smoke_api.err.log")

  for ($i = 0; $i -lt 40; $i++) {
    Start-Sleep -Milliseconds 750
    if ($apiProc.HasExited) { break }
    try {
      $resp = Invoke-WebRequest -Uri "http://127.0.0.1:8000/healthz" -UseBasicParsing -TimeoutSec 3
      if ($resp.StatusCode -eq 200) {
        $body = $resp.Content | ConvertFrom-Json
        if ($body.ok -eq $true) { $healthOk = $true; break }
      }
    } catch { }
  }
} finally {
  if ($apiProc -and -not $apiProc.HasExited) {
    Stop-Process -Id $apiProc.Id -Force -ErrorAction SilentlyContinue
  }
}
if ($healthOk) { Pass "GET /healthz -> 200 ok=true" }
else { Fail "API /healthz did not return 200 ok=true (see smoke_api.err.log)" }

# --------------------------------------------------------------------------- #
# 6. Offline Python security suite (blocking)
# --------------------------------------------------------------------------- #
Write-Step "Python security suite (offline, blocking)"
$offline = @(
  "scripts.test_jwt_verifier",
  "scripts.test_require_user",
  "scripts.test_discovery_authz",
  "scripts.test_org_isolation_guard",
  "scripts.test_discover_kwargs",
  "scripts.test_rate_limit",
  "scripts.test_rentcast_exclusion_gate",
  "scripts.test_rentcast_budget",
  "scripts.test_raw_lead_sanitization",
  "scripts.test_agent_llm_search_fencing"
)
foreach ($mod in $offline) {
  $ErrorActionPreference = "Continue"
  Push-Location $RepoRoot
  try {
    & $py "-m" $mod 1>$null 2>$null
    $code = $LASTEXITCODE
  } finally { Pop-Location }
  if ($code -eq 0) { Pass $mod } else { Fail "$mod (exit $code)" }
}

# --------------------------------------------------------------------------- #
# 7. Live Supabase suite (blocking only with -LiveTests + creds)
# --------------------------------------------------------------------------- #
$wantLive = $LiveTests.IsPresent -or ($env:PROPSIGNAL_LIVE_TESTS -eq "1")
Write-Step "Python security suite (live Supabase)"
$live = @(
  "scripts.test_rls_cross_tenant",
  "scripts.test_isolation",
  "scripts.test_scoring"
)
if ($wantLive) {
  foreach ($mod in $live) {
    $ErrorActionPreference = "Continue"
    Push-Location $RepoRoot
    try {
      & $py "-m" $mod 2>&1 | ForEach-Object { Write-Host "    $_" }
      $code = $LASTEXITCODE
    } finally { Pop-Location }
    if ($code -eq 0) { Pass $mod } else { Fail "$mod (exit $code)" }
  }
} else {
  Warn "LIVE Supabase tests SKIPPED (no -LiveTests / PROPSIGNAL_LIVE_TESTS=1)."
  Warn ("Before deploy, Ultron/Kenneth MUST run: " + ($live -join ", "))
  Warn "against the real project (needs SUPABASE_URL + service_role + anon key)."
}

# --------------------------------------------------------------------------- #
# 8. Connector schema-drift probe (exit 0 = live+clean, 2 = no keys/skip, 1 = FAIL)
# --------------------------------------------------------------------------- #
Write-Step "Connector schema-drift probe"
$ErrorActionPreference = "Continue"
Push-Location $RepoRoot
try {
  & $py "scripts/test_connectors_schema.py" 2>&1 | ForEach-Object { Write-Host "    $_" }
  $schemaCode = $LASTEXITCODE
} finally { Pop-Location }
if     ($schemaCode -eq 0) { Pass "connector schema-drift probe (all configured connectors clean)" }
elseif ($schemaCode -eq 2) {
  Warn "connector schema-drift probe: no partner keys set - test SKIPPED."
  Warn "Before deploy: set partner keys (ATTOM_API_KEY, PROPERTYRADAR_API_KEY, etc.) and re-run."
}
else { Fail "connector schema-drift probe: schema drift detected (exit $schemaCode)" }

# --------------------------------------------------------------------------- #
# Verdict
# --------------------------------------------------------------------------- #
Write-Step "RESULT"
if ($script:Warnings.Count -gt 0) {
  Write-Host "Warnings ($($script:Warnings.Count)):" -ForegroundColor Yellow
  foreach ($w in $script:Warnings) { Write-Host "  - $w" -ForegroundColor Yellow }
}
if ($script:Failures.Count -eq 0) {
  Write-Host ""
  Write-Host "GATE GREEN - all blocking checks passed." -ForegroundColor Green
  if (-not $wantLive) { Write-Host "(Live RLS tests deferred - see warnings.)" -ForegroundColor Yellow }
  exit 0
} else {
  Write-Host ""
  Write-Host "GATE RED - $($script:Failures.Count) blocking failure(s):" -ForegroundColor Red
  foreach ($f in $script:Failures) { Write-Host "  - $f" -ForegroundColor Red }
  exit 1
}
