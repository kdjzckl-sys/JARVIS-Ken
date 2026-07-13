# finish-loop-system.ps1 -- post-reboot finisher for the overnight loop reliability
# pass (2026-07-08). Idempotent: safe to run repeatedly. Run this AFTER a reboot,
# once the box has memory headroom, to complete what the memory-thrash blocked.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\finish-loop-system.ps1
#
# It (1) registers the nightly JARVIS-Reflect-All cron, (2) runs loop-health once to
# prove the JSON feed emits, (3) reconfirms the AC never-sleep + wake-timer fix, and
# (4) prints the health board so you can see the whole fleet's status at a glance.
$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
Push-Location $RepoRoot
try {
  Write-Host "`n=== 1. Register nightly self-improvement cron (JARVIS-Reflect-All) ===" -ForegroundColor Cyan
  & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'install-reflect-cron.ps1')

  Write-Host "`n=== 2. Confirm power/wake fix persisted ===" -ForegroundColor Cyan
  $standby = (powercfg /query SCHEME_CURRENT SUB_SLEEP STANDBYIDLE | Select-String 'Current AC Power Setting Index').ToString().Trim()
  $wake    = (powercfg /query SCHEME_CURRENT SUB_SLEEP RTCWAKE    | Select-String 'Current AC Power Setting Index').ToString().Trim()
  Write-Host ("  AC standby idle: {0}  (want 0x0 = never)" -f $standby)
  Write-Host ("  AC wake timers:  {0}  (want 0x1 = enabled)" -f $wake)
  if ($standby -notmatch '0x0+\s*$' -or $wake -notmatch '0x0*1\s*$') {
    Write-Host "  WARNING: power fix did not persist -- re-applying." -ForegroundColor Yellow
    powercfg -change -standby-timeout-ac 0
    powercfg -change -hibernate-timeout-ac 0
    powercfg /setacvalueindex SCHEME_CURRENT SUB_SLEEP RTCWAKE 1
    powercfg /setactive SCHEME_CURRENT
  }

  Write-Host "`n=== 3. Emit + show the loop health board ===" -ForegroundColor Cyan
  & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'loop-health.ps1') -Markdown

  $json = Join-Path $RepoRoot 'runtime\loop-health.json'
  Write-Host ""
  if (Test-Path $json) { Write-Host ("OK  health feed emitted -> {0}" -f $json) -ForegroundColor Green }
  else { Write-Host "FAIL  runtime\loop-health.json was not written -- check loop-health.ps1." -ForegroundColor Red }

  Write-Host "`n=== NEXT (needs a person / another step) ===" -ForegroundColor Cyan
  Write-Host "  - Cockpit 'Loop Activity' panel: ask JARVIS to dispatch Stark to build it against runtime\loop-health.json."
  Write-Host "  - Run the cockpit as a PROD build, not 'next dev', to cut baseline memory (see project_loading_perf_sub300)."
  Write-Host "  - Tomorrow ~05:50, open today's daily note: Top 3 + a '## Loop health' block should both be present."
}
finally { Pop-Location }
