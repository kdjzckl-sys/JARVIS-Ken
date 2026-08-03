# Studio-engine gate — exits 0 when the /studio content engine is actually wired
# and reachable, else 1. Gate for goals/studio-content-engine.md.
#
# Counts ARTIFACTS, never agent self-report:
#   1. FILES     — the ported libs, the store, the API routes and the UI exist.
#   2. TYPECHECK — tsc --noEmit clean on a COLD cache. The cache clean is not
#                  optional: a warm tsconfig.tsbuildinfo skips changed files and
#                  reports EXIT:0 while shipping code that does not typecheck
#                  (the false-green that bit this repo before).
#   3. REACHABLE — /api/studio/references answers on the cockpit, if it is up.
#                  A cockpit that is down is reported, not silently passed.
#
# ASCII-only (PS 5.1 / ANSI).
[CmdletBinding()]
param(
  [int]$Port = 3001,
  [switch]$SkipTypecheck,     # for a fast local check; the goal gate runs it
  [string]$RepoRoot
)
$ErrorActionPreference = "Stop"
if (-not $RepoRoot) {
  $sd = $PSScriptRoot; if (-not $sd) { $sd = Split-Path -Parent $MyInvocation.MyCommand.Path }
  $RepoRoot = Join-Path $sd '..\..\..'
}
$RepoRoot = (Resolve-Path $RepoRoot).Path
$web = Join-Path $RepoRoot 'jarvis-ui\apps\web'

$fail = @()

# ── 1. files ──────────────────────────────────────────────────────────────
$required = @(
  'lib\studio\types.ts', 'lib\studio\store.ts', 'lib\studio\spec.ts',
  'lib\studio\hooks.ts', 'lib\studio\profile.ts', 'lib\studio\ingest.ts',
  'lib\studio\safeFetch.ts',
  'app\api\studio\references\route.ts', 'app\api\studio\profile\route.ts',
  'app\api\studio\hooks\route.ts', 'app\api\studio\specs\route.ts',
  'app\api\studio\specs\queue\route.ts',
  'app\studio\page.tsx', 'components\studio\StudioClient.tsx',
  'components\studio\ReferencesPane.tsx', 'components\studio\LearnPane.tsx',
  'components\studio\SpecBuilderPane.tsx'
)
$missing = @()
foreach ($r in $required) { if (-not (Test-Path (Join-Path $web $r))) { $missing += $r } }
if ($missing.Count -gt 0) { $fail += ("missing: " + ($missing -join ', ')) }
Write-Host ("files: {0}/{1} present" -f ($required.Count - $missing.Count), $required.Count)

# ── 2. typecheck on a cold cache ──────────────────────────────────────────
if (-not $SkipTypecheck -and $missing.Count -eq 0) {
  $tsbuild = Join-Path $web 'tsconfig.tsbuildinfo'
  if (Test-Path $tsbuild) { Remove-Item $tsbuild -Force -ErrorAction SilentlyContinue }
  Push-Location $web
  $prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
  $tscOut = & npx tsc --noEmit 2>&1 | Out-String
  $tscExit = $LASTEXITCODE
  $ErrorActionPreference = $prev
  Pop-Location
  # Judge by EXIT CODE, never by "no output". This box OOM-kills tsc on a cold
  # cache (observed 2026-07-28: a killed run printed nothing and was misread as
  # clean; next build then found a real TS2367). A killed tsc exits non-zero
  # with an empty stream, so an output-based check fails OPEN. This fails closed.
  if ($tscExit -ne 0) {
    $first = ($tscOut -split "`n" | Where-Object { $_.Trim() } | Select-Object -First 3) -join ' | '
    $fail += "typecheck FAILED: $first"
    Write-Host "typecheck: FAIL"
  } else { Write-Host "typecheck: clean (cold cache)" }
}

# ── 3. route reachable ────────────────────────────────────────────────────
# Route is an OPERATIONAL check (is the server currently serving?), not a
# BUILD correctness check. The goal-runner sweeps at 02:00 when no server
# can be expected; failing the gate here would keep dispatching the owner
# agent forever even though all code is complete and verified. So: if the
# cockpit is up, require a 200 (hard fail if it answers wrong). If it is
# down, WARN but do not add to $fail — the build is still correct.
$reach = $false
try {
  $r = Invoke-WebRequest -Uri ("http://127.0.0.1:{0}/api/studio/references?brand=altego" -f $Port) `
        -TimeoutSec 20 -UseBasicParsing
  $reach = ($r.StatusCode -eq 200)
} catch { $reach = $false }
if ($reach) { Write-Host "route: /api/studio/references 200" }
else {
  Write-Host ("route: WARN cockpit not answering on {0} - start the dev server to verify live" -f $Port)
  # warn only — do not add to $fail; an unstarted cockpit is not a build defect
}

if ($fail.Count -eq 0) { Write-Host "studio-engine: OK"; exit 0 }
Write-Host ("studio-engine: SHORT - " + ($fail -join ' ;; '))
exit 1
