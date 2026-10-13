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
#
# BACKLOG HOLD (2026-10-09, ANVIL; the 09-29 proposal in memory
# project_volume_gates_vs_backlog). A volume gate measures PRODUCTION; the
# bottleneck is CONSUMPTION - Kenneth posting. On 09-29 the Auctus queue held 259
# rendered reels and 0 posted, and this gate still demanded 5 more a day; by
# 10-09 it was ~300. Every reel past the backlog is spend nobody consumes, and
# the loop burns max_turns fighting the AI-tell check to make it.
#
# So: when the brand's POSTING-READY backlog (status rendered or approved, i.e.
# everything a human could post right now and has not) exceeds -MaxBacklog, the
# gate prints a HOLD verdict with the numbers and exits 0. Exit 0 is deliberate:
# it is the only signal agent-loop.ps1 stops on, so a loop already in flight
# ends at its next gate check instead of rendering into the pile. It is NOT
# reported as green: goals-lib.ps1 Test-Gate reads the [HOLD] token, and
# goal-runner prints `[hold]` and writes a status=skipped reason=backlog_hold
# line to runtime/agent-usage.log, so the pause is never a silent no-op.
# Production resumes on its own once posting brings the backlog under the cap.
#
#   -MaxBacklog N   cap on posting-ready-but-unposted reels for the brand.
#                   -1 (default) = auto: Min x 7, one week of supply at the
#                   daily bar. 0 = backlog check off (pure volume gate).
#
# HARD CONSTRAINTS 1 + 2 (2026-10-13, ANVIL, Reel Studio). goals/auctus-content.md says
# a reel that breaks a hard constraint does not count toward the daily gate. Until now
# this gate counted every rendered entry, so invented $/hour figures (157 live Auctus
# reels) and the shared //workflow keyword (125 of 305 captions) met the bar daily. An
# Auctus reel in the window now counts only when os/forge/reel-studio/gates.py --hard
# says it is clean: (1) no $/%/time figure without stat.source or an illustrative label,
# (2) a //keyword in the caption that no other reel, packet or posted row uses. One
# implementation, shared with the studio's own gates. Fails CLOSED: if the check cannot
# run, the window's Auctus reels count 0. The BACKLOG count is deliberately unchanged
# (every posting-ready reel), so the hold stays engaged and volume cannot rise.
# ASCII-only (PS 5.1 / ANSI).
[CmdletBinding()]
param(
  [ValidateSet('auctus','altego','both')]
  [string]$Brand = 'both',
  [int]$Min = 5,
  [int]$WindowDays = 1,
  [int]$MaxBacklog = -1,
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

$wanted  = if ($Brand -eq 'both') { @('auctus','altego') } else { @($Brand) }
$count   = 0
$auctusCands = New-Object System.Collections.ArrayList   # in-window Auctus reels, counted after the hard check
$backlog = 0   # posting-ready (rendered|approved), never posted, any age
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
    if ($wanted -notcontains $b) { return }
    # Backlog: everything posting-ready that has not been marked posted. The
    # cockpit's mark_posted writes status "posted", so posted reels drop out.
    if ($st -eq 'rendered' -or $st -eq 'approved') { $backlog++ }
    if ($st -ne 'rendered') { return }   # only successfully rendered reels count
    if ($created -ge $cutoff) { if ($b -eq 'auctus') { [void]$auctusCands.Add($_.Name) } else { $count++ } }
  }
}

$cap = if ($MaxBacklog -lt 0) { $Min * 7 } else { $MaxBacklog }
if ($cap -gt 0 -and $backlog -gt $cap) {
  Write-Output ("content-drop[{0}]: HOLD - backlog {1} posting-ready reels unposted > cap {2}; production paused until posting brings it under the cap (today {3} / min {4}) [HOLD]" -f `
    $Brand, $backlog, $cap, ($count + $auctusCands.Count), $Min)
  exit 0
}

$hardNote = ""
if ($auctusCands.Count -gt 0) {
  $hc = Join-Path $RepoRoot 'os\forge\reel-studio\gates.py'
  $hcOut = $null; $hcExit = 99
  $prevEap = $ErrorActionPreference; $ErrorActionPreference = 'Continue'   # PS 5.1: redirected stderr under Stop throws
  try { $hcOut = & py -I -B $hc --hard @($auctusCands) 2>$null; $hcExit = $LASTEXITCODE } catch { $hcExit = 99 } finally { $ErrorActionPreference = $prevEap }
  $v = $null
  if ($hcExit -eq 0 -and $hcOut) { try { $v = ($hcOut | Out-String) | ConvertFrom-Json } catch { $v = $null } }
  if ($v) {
    $dirty = 0
    foreach ($rid in $auctusCands) { $r = $v.$rid; if ($r -and $r.clean) { $count++ } else { $dirty++ } }
    if ($dirty -gt 0) { $hardNote = " ($dirty in-window auctus reel(s) break HARD CONSTRAINT 1 or 2 and do not count)" }
  } else {
    $hardNote = " (hard-constraint check could not run, exit $hcExit; in-window auctus reels count 0, fail closed)"
  }
}
$verdict = if ($count -ge $Min) { "OK" } else { "SHORT" }
Write-Output (("content-drop[{0}]: {1} reels (<= {2}d) / min {3} [{4}]" -f $Brand, $count, $WindowDays, $Min, $verdict) + $hardNote)
if ($count -ge $Min) { exit 0 } else { exit 1 }
