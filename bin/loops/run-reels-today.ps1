# run-reels-today.ps1 — same-day driver for the two content goals.
#
# Runs the Auctus and Alt. Ego reel goals LIVE, each capped small so a single
# slot adds a couple reels and the daily gate (5/brand) stops each goal on its
# own once today's quota is met. Designed to be fired by a handful of self-
# deleting `schtasks /SC ONCE` slots across one day — NOT a permanent cron.
# Once a brand hits 5 reels for the day, goal-runner sees the gate green and
# skips it (no agent dispatch, no spend), so extra slots are cheap no-ops.
# ASCII-only (Windows PowerShell 5.1).
[CmdletBinding()]
param(
  # Headroom: aston (auctus) batches ~5 reels in one cheap iter, but ferrari
  # (altego) reads the vault and is pricier per iter, so give each goal room to
  # actually reach 5 before the cap bites. A green goal costs nothing here (the
  # runner skips it), so the cap only ever spends on a brand still short today.
  [int]$ItersPerGoal = 6,
  [double]$UsdPerGoal = 6.0,
  [string]$RepoRoot,
  # AUCTUS ONLY by default (Kenneth, 2026-07-30). Alt. Ego reels are a standing
  # manual lane, so goals/altego-content.md is paused and this driver no longer
  # spends iterations on it. Pass -Goals auctus-content,altego-content to include
  # it deliberately (that also requires un-pausing the goal).
  [string[]]$Goals = @('auctus-content')
)
$ErrorActionPreference = "Stop"
$sd = $PSScriptRoot; if (-not $sd) { $sd = Split-Path -Parent $MyInvocation.MyCommand.Path }
if (-not $RepoRoot) { $RepoRoot = (Resolve-Path (Join-Path $sd '..\..')).Path }
$runner = Join-Path $sd 'goal-runner.ps1'

foreach ($goal in $Goals) {
  Write-Output ("=== run-reels-today: {0} @ {1} ===" -f $goal, (Get-Date -Format 's'))
  & powershell -NoProfile -ExecutionPolicy Bypass -File $runner `
    -Live -Only $goal -MaxItersPerGoal $ItersPerGoal -MaxUsdPerGoal $UsdPerGoal -RepoRoot $RepoRoot
}
Write-Output ("=== run-reels-today: done @ {0} ===" -f (Get-Date -Format 's'))
