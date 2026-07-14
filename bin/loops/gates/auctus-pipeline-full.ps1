<#
  auctus-pipeline-full.ps1 — combined gate for the merged Auctus pipeline goal.

  Collapses the former 3-loop dyno chain (auctus-pipeline + auctus-drafts +
  auctus-boutique) into ONE goal-runner loop without losing any deterministic
  check:
    - verified-100  → auctus-pipeline.ps1 -Target 100 -VerifiedOnly
    - drafted-all   → auctus-drafts.ps1
    - the cold-call queue (boutique) is NOT checked here — it is maintained
      deterministically (no LLM) by JARVIS-Auctus-Boutique-Filter @ 01:15,
      which runs boutique-queue.ps1 -Apply. Folding it in would double the work.

  Exits 0 only when BOTH sub-gates pass. Emits one summary line so the
  goal-runner detail stays clean. Applied 2026-07-14 (usage control).
#>
$ErrorActionPreference = 'Continue'

$vOut  = & (Join-Path $PSScriptRoot 'auctus-pipeline.ps1') -Target 100 -VerifiedOnly 2>&1 | Out-String
$vExit = $LASTEXITCODE
$dOut  = & (Join-Path $PSScriptRoot 'auctus-drafts.ps1') 2>&1 | Out-String
$dExit = $LASTEXITCODE

$vLine = ($vOut -split "`n" | Where-Object { $_.Trim() } | Select-Object -Last 1)
$dLine = ($dOut -split "`n" | Where-Object { $_.Trim() } | Select-Object -Last 1)
if ($vLine) { $vLine = $vLine.Trim() }
if ($dLine) { $dLine = $dLine.Trim() }

if ($vExit -eq 0 -and $dExit -eq 0) {
    Write-Output "auctus-pipeline-full: OK | verify[$vLine] | drafts[$dLine]"
    exit 0
} else {
    Write-Output "auctus-pipeline-full: SHORT | verify(exit $vExit)[$vLine] | drafts(exit $dExit)[$dLine]"
    exit 1
}
