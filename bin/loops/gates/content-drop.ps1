# Content-drop gate — exits 0 when >= Min posting-ready REELS for the given brand
# were produced in the last WindowDays, else 1. Gate for goals/auctus-content.md
# and goals/altego-content.md.
#
# A "reel" here is the real, countable artifact the fleet emits: a render-queue
# entry under areas/reels/queue/<id>/ with a status.json. enqueue.mjs writes one
# per drafted+rendered reel spec, tagged with its brand ("auctus" | "altego") and
# an ISO createdAt. The cockpit review pane reads the same folder, so this counts
# exactly what Kenneth would see queued for review — no proxy.
#
#   -Brand auctus|altego|both   which brand's reels to count (default both)
#   -Min N                       reels required in the window (default 5)
#   -WindowDays N                rolling window in days (default 1 -> "per day")
#
# Counts a queue entry when status.json.brand matches, status is "rendered" (a
# render_failed entry is not a deliverable reel and must NOT count), AND its
# createdAt (falling back to the folder's LastWriteTime) is within the window.
# ASCII-only (PS 5.1 / ANSI).
[CmdletBinding()]
param(
  [ValidateSet('auctus','altego','both')]
  [string]$Brand = 'both',
  [int]$Min = 5,
  [int]$WindowDays = 1,
  [string]$RepoRoot
)
$ErrorActionPreference = "Stop"
# Resolve in body — $PSScriptRoot is unreliable in PS 5.1 param defaults.
if (-not $RepoRoot) {
  $sd = $PSScriptRoot; if (-not $sd) { $sd = Split-Path -Parent $MyInvocation.MyCommand.Path }
  $RepoRoot = Join-Path $sd '..\..\..'
}
$RepoRoot = (Resolve-Path $RepoRoot).Path
$cutoff   = (Get-Date).AddDays(-$WindowDays)
$queue    = Join-Path $RepoRoot 'areas\reels\queue'

$wanted = if ($Brand -eq 'both') { @('auctus','altego') } else { @($Brand) }
$count  = 0
if (Test-Path $queue) {
  Get-ChildItem -Path $queue -Directory | ForEach-Object {
    $statusFile = Join-Path $_.FullName 'status.json'
    if (-not (Test-Path $statusFile)) { return }
    $b = $null; $st = $null; $created = $_.LastWriteTime
    try {
      $s = Get-Content $statusFile -Raw | ConvertFrom-Json
      if ($s.brand)     { $b  = "$($s.brand)".ToLower() }
      if ($s.status)    { $st = "$($s.status)".ToLower() }
      if ($s.createdAt) { $created = [datetime]$s.createdAt }
    } catch { }
    if ($null -eq $b) { return }
    if ($st -ne 'rendered') { return }   # only successfully rendered reels count
    if (($wanted -contains $b) -and ($created -ge $cutoff)) { $count++ }
  }
}

$verdict = if ($count -ge $Min) { "OK" } else { "SHORT" }
Write-Output ("content-drop[{0}]: {1} reels (<= {2}d) / min {3} [{4}]" -f $Brand, $count, $WindowDays, $Min, $verdict)
if ($count -ge $Min) { exit 0 } else { exit 1 }
