<#
.SYNOPSIS
  PropSignal free-leads + UI-redo smoke gate. Machine-checkable "done".

.DESCRIPTION
  Exits 0 ONLY when every blocking check is green:
    1. web typecheck   (npm run typecheck)   -- also proves the UI redo compiles
    2. web lint        (npm run lint)
    3. web unit tests  (npm run test, vitest)
    4. web build       (npm run build)        -- the machine bar for the UI redo
    5. API /healthz     returns HTTP 200 ok=true (boots the API)
    6. offline Python security suite (regression: JWT, require_user, discovery authz,
       org-isolation, discover-kwargs, rate limit, rentcast gate, raw-lead sanitization,
       agent LLM-search fencing) -- must not regress
    7. keyless-connector test (scripts/test_keyless_connectors.py): each new connector
       is_configured()==True with a CLEAN env and .discover() parses a bundled fixture
       into well-formed RawLeads. exit 0 = PASS. This is the real-leads proof.

  A smoke gate cannot judge visual taste -- the UI redo's machine bar is build-green +
  typecheck + lint; Ultron/Kenneth eyeball the aesthetic. Keyless means keyless: NOTHING
  here needs a Kenneth-supplied key (that was the failure mode of propsignal-enterprise).

.PARAMETER RepoRoot   Path to the Prop-Signal-AI (dash) repo.
.PARAMETER SkipBuild  Skip the slow build (fast inner loop ONLY; a real gate run builds).

.EXAMPLE
  powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/propsignal-freeleads-smoke.ps1
#>
[CmdletBinding()]
param(
  [string] $RepoRoot = $(if ($env:PROPSIGNAL_REPO) { $env:PROPSIGNAL_REPO } else { "C:\Users\lionelke\Downloads\Prop-Signal-AI" }),
  [switch] $SkipBuild
)

$ErrorActionPreference = "Stop"
$script:Failures = New-Object System.Collections.Generic.List[string]
$script:Warnings = New-Object System.Collections.Generic.List[string]

function Write-Step([string] $msg) { Write-Host ""; Write-Host "=== $msg ===" -ForegroundColor Cyan }
function Pass([string] $msg)       { Write-Host "  [PASS] $msg" -ForegroundColor Green }
function Fail([string] $msg)       { Write-Host "  [FAIL] $msg" -ForegroundColor Red; $script:Failures.Add($msg) | Out-Null }
function Warn([string] $msg)       { Write-Host "  [WARN] $msg" -ForegroundColor Yellow; $script:Warnings.Add($msg) | Out-Null }

# Native command in a working dir; $true iff exit 0.
function Invoke-Native([string] $workdir, [string] $exe, [string[]] $argv, [string] $label) {
  $ErrorActionPreference = "Continue"
  Push-Location $workdir
  try { & $exe @argv 2>&1 | ForEach-Object { Write-Host "    $_" }; $code = $LASTEXITCODE }
  finally { Pop-Location }
  if ($code -eq 0) { Pass $label; return $true }
  Fail "$label (exit $code)"; return $false
}

if (-not (Test-Path $RepoRoot)) { Write-Host "Repo not found: $RepoRoot" -ForegroundColor Red; exit 2 }
$web = Join-Path $RepoRoot "web"
$py  = Join-Path $RepoRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $web)) { Write-Host "web/ not found under $RepoRoot" -ForegroundColor Red; exit 2 }
if (-not (Test-Path $py))  { Write-Host ".venv python not found: $py" -ForegroundColor Red; exit 2 }

$npm = (Get-Command npm.cmd -ErrorAction SilentlyContinue)
if (-not $npm) { $npm = (Get-Command npm -ErrorAction SilentlyContinue) }
if (-not $npm) { Write-Host "npm not found on PATH" -ForegroundColor Red; exit 2 }
$npmExe = $npm.Source

Write-Host "PropSignal free-leads + UI smoke gate" -ForegroundColor White
Write-Host "  repo : $RepoRoot"

# 1-3. Web: typecheck, lint, unit tests
Write-Step "web typecheck";           [void](Invoke-Native $web $npmExe @("run","typecheck") "web typecheck")
Write-Step "web lint";                [void](Invoke-Native $web $npmExe @("run","lint") "web lint")
Write-Step "web unit tests (vitest)"; [void](Invoke-Native $web $npmExe @("run","test") "web unit tests")

# 4. Web build (the machine bar for the UI redo)
if ($SkipBuild) { Warn "web build SKIPPED (-SkipBuild) - not valid for a real gate run" }
else { Write-Step "web build (next build)"; [void](Invoke-Native $web $npmExe @("run","build") "web build") }

# 5. API /healthz
Write-Step "API /healthz"
try {
  $stale = Get-NetTCPConnection -LocalPort 8000 -State Listen -ErrorAction SilentlyContinue
  foreach ($c in $stale) { Stop-Process -Id $c.OwningProcess -Force -ErrorAction SilentlyContinue }
} catch { }
$apiProc = $null; $healthOk = $false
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
      if ($resp.StatusCode -eq 200) { $b = $resp.Content | ConvertFrom-Json; if ($b.ok -eq $true) { $healthOk = $true; break } }
    } catch { }
  }
} finally { if ($apiProc -and -not $apiProc.HasExited) { Stop-Process -Id $apiProc.Id -Force -ErrorAction SilentlyContinue } }
if ($healthOk) { Pass "GET /healthz -> 200 ok=true" } else { Fail "API /healthz did not return 200 ok=true (see smoke_api.err.log)" }

# 6. Offline Python security suite (regression, blocking)
Write-Step "Python security suite (offline, regression, blocking)"
$offline = @(
  "scripts.test_jwt_verifier","scripts.test_require_user","scripts.test_discovery_authz",
  "scripts.test_org_isolation_guard","scripts.test_discover_kwargs","scripts.test_rate_limit",
  "scripts.test_rentcast_exclusion_gate","scripts.test_raw_lead_sanitization","scripts.test_agent_llm_search_fencing"
)
foreach ($mod in $offline) {
  $ErrorActionPreference = "Continue"; Push-Location $RepoRoot
  try { & $py "-m" $mod 1>$null 2>$null; $code = $LASTEXITCODE } finally { Pop-Location }
  if ($code -eq 0) { Pass $mod } else { Fail "$mod (exit $code)" }
}

# 7. Keyless-connector test (the real-leads proof; keyless -> no Kenneth key needed)
Write-Step "Keyless-connector test (scripts/test_keyless_connectors.py)"
$kc = Join-Path $RepoRoot "scripts\test_keyless_connectors.py"
if (-not (Test-Path $kc)) {
  Fail "scripts/test_keyless_connectors.py not built yet (required proof the keyless connectors return real, well-formed leads)"
} else {
  $ErrorActionPreference = "Continue"; Push-Location $RepoRoot
  try { & $py "scripts/test_keyless_connectors.py" 2>&1 | ForEach-Object { Write-Host "    $_" }; $kcCode = $LASTEXITCODE }
  finally { Pop-Location }
  if ($kcCode -eq 0) { Pass "keyless connectors configured + parse fixtures into well-formed RawLeads" }
  else { Fail "keyless-connector test failed (exit $kcCode)" }
}

# Verdict
Write-Step "RESULT"
if ($script:Warnings.Count -gt 0) { Write-Host "Warnings ($($script:Warnings.Count)):" -ForegroundColor Yellow; foreach ($w in $script:Warnings) { Write-Host "  - $w" -ForegroundColor Yellow } }
if ($script:Failures.Count -eq 0) {
  Write-Host ""; Write-Host "GATE GREEN - all blocking checks passed." -ForegroundColor Green
  Write-Host "Note: SSRF on new connectors + RLS/isolation are Ultron's audit, not this gate." -ForegroundColor Yellow
  exit 0
} else {
  Write-Host ""; Write-Host "GATE RED - $($script:Failures.Count) blocking failure(s):" -ForegroundColor Red
  foreach ($f in $script:Failures) { Write-Host "  - $f" -ForegroundColor Red }
  exit 1
}
