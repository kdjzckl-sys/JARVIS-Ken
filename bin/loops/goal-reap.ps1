<#
  goal-reap.ps1 — retire completed goals (check them off / remove them).

  Sweeps goals/*.md. Any ACTIVE goal whose gate is GREEN (its loop is done) gets
  checked off: frontmatter status -> done, a `completed: <date>` stamp added, and
  the file moved to goals/done/ so it drops out of the nightly goal-runner AND the
  HUD (both read goals/ non-recursively, .md only).

  DRY-RUN by default (reports what it WOULD retire). Pass -Apply to do it.

  Modes:
    -Only <slug>          target a single goal
    -Force (with -Only)   retire it regardless of the gate — the manual
                          "I've decided this is done" check-off, for a goal parked
                          on something only Kenneth can do (e.g. missing API keys).

  Usage:
    powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\goal-reap.ps1
    powershell ... -File bin\loops\goal-reap.ps1 -Apply
    powershell ... -File bin\loops\goal-reap.ps1 -Only propsignal-enterprise -Force -Apply

  ASCII-only (Windows PowerShell 5.1 / ANSI).
#>
[CmdletBinding()]
param(
  [switch]$Apply,
  [string]$Only,
  [switch]$Force,
  [string]$GoalsDir,
  [string]$RepoRoot
)
$ErrorActionPreference = "Stop"
$scriptDir = $PSScriptRoot
if (-not $scriptDir) { $scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path }
if (-not $RepoRoot)  { $RepoRoot  = Join-Path $scriptDir '..\..' }
$RepoRoot = (Resolve-Path $RepoRoot).Path
if (-not $GoalsDir)  { $GoalsDir  = Join-Path $RepoRoot 'goals' }
. (Join-Path $scriptDir 'lib\goals-lib.ps1')

if ($Force -and -not $Only) {
  Write-Output "goal-reap: -Force requires -Only <slug> (refusing to force-retire every goal)."
  exit 2
}

$doneDir = Join-Path $GoalsDir 'done'
$today   = (Get-Date).ToString('yyyy-MM-dd')

$files = Get-ChildItem -Path $GoalsDir -Filter '*.md' -File | Where-Object { $_.Name -ne 'README.md' }
if ($Only) { $files = $files | Where-Object { $_.BaseName -eq $Only } }
if (-not $files) { Write-Output "no goal files matched."; exit 0 }

Write-Output ("goal-reap {0} | {1} goal(s) | repo {2}" -f $(if($Apply){'APPLY'}else{'DRY-RUN'}), $files.Count, $RepoRoot)
Write-Output ("-" * 70)

$retired = 0
foreach ($f in $files) {
  $text   = Get-Content $f.FullName -Raw
  $slug   = $f.BaseName
  $status = Get-Field $text 'status'

  $forcing = ($Force -and $Only -and $slug -eq $Only)

  # Marked done/complete but STILL sitting in goals/ (finished, not yet archived).
  # The glob is goals/*.md non-recursive, so anything matched here is in the active
  # dir — sweep it to goals/done/ so it stops cluttering the dir + HUD. No gate check:
  # it was already declared done (by Kenneth or an earlier reap). Stamp completed: if
  # missing. -Force is unnecessary for these; they archive on any -Apply.
  if (($status -eq 'done' -or $status -eq 'complete') -and -not $forcing) {
    if (-not $Apply) {
      Write-Output ("[WOULD-ARCHIVE] {0,-16} status=$status -> goals/done/" -f $slug); $retired++; continue
    }
    if ($text -notmatch '(?m)^completed:\s*.+$') {
      $text = [regex]::Replace($text, '(?m)^(status:\s*.+)$', "`$1`r`ncompleted: $today", 1)
    }
    if (-not (Test-Path $doneDir)) { New-Item -ItemType Directory -Path $doneDir | Out-Null }
    $dest = Join-Path $doneDir $f.Name
    [System.IO.File]::WriteAllText($dest, $text, (New-Object System.Text.UTF8Encoding($false)))
    Remove-Item -LiteralPath $f.FullName -Force
    Write-Output ("[ARCHIVED] {0,-21} status=$status | goals/done/{1}" -f $slug, $f.Name); $retired++; continue
  }
  # Green-sweep only auto-retires ACTIVE goals (matches the runner's notion of
  # "live"); a paused/blocked goal was set aside deliberately. -Force overrides.
  if ($status -ne 'active' -and -not $forcing) {
    Write-Output ("[keep]    {0,-22} status=$status (not active; -Force to retire)" -f $slug); continue
  }
  # NEVER auto-retire a recurring goal: `review: weekly` re-opens its checklist
  # each week, so a momentary green does not mean done. Only `review: once` is
  # one-and-done and sweep-eligible. -Force still overrides (manual check-off).
  $review = Get-Field $text 'review'
  if ($review -ne 'once' -and -not $forcing) {
    Write-Output ("[keep]    {0,-22} recurring (review=$review); -Force to retire" -f $slug); continue
  }

  if ($forcing) {
    $green = $true; $why = 'FORCED (manual check-off)'
  } else {
    $gate  = Test-Gate $text $f.FullName $RepoRoot
    $green = $gate.green; $why = "gate $($gate.mode): $($gate.detail)"
  }

  if (-not $green) {
    Write-Output ("[keep]    {0,-22} SHORT | {1}" -f $slug, $why); continue
  }

  if (-not $Apply) {
    Write-Output ("[WOULD-RETIRE] {0,-17} {1} -> goals/done/" -f $slug, $why); $retired++; continue
  }

  # --- APPLY: stamp status/completed, then archive ---------------------------
  if ($text -match '(?m)^status:\s*.+$') {
    $text = [regex]::Replace($text, '(?m)^status:\s*.+$', 'status: done')
  } else {
    # no status line (unusual) -> add one right after the "# Goal:" header
    $text = [regex]::Replace($text, '(?m)^(#\s*Goal:.+)$', "`$1`r`nstatus: done", 1)
  }
  if ($text -match '(?m)^completed:\s*.+$') {
    $text = [regex]::Replace($text, '(?m)^completed:\s*.+$', "completed: $today")
  } else {
    $text = ([regex]'(?m)^(status: done)$').Replace($text, "`$1`r`ncompleted: $today", 1)
  }

  if (-not (Test-Path $doneDir)) { New-Item -ItemType Directory -Path $doneDir | Out-Null }
  $dest = Join-Path $doneDir $f.Name
  [System.IO.File]::WriteAllText($dest, $text, (New-Object System.Text.UTF8Encoding($false)))
  Remove-Item -LiteralPath $f.FullName -Force
  Write-Output ("[RETIRED] {0,-22} {1} | goals/done/{2}" -f $slug, $why, $f.Name)
  $retired++
}
Write-Output ("-" * 70)
Write-Output ("goal-reap done. {0} goal(s) {1}." -f $retired, $(if($Apply){'retired'}else{'would retire'}))
