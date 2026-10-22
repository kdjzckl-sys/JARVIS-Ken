<#
  goal-watch.ps1 -- event-driven goal driving ("every active goal works nonstop").

  Origin: os/career/proposals/2026-10-22-goals-nonstop.md (OUTCRY, option C), built by
  ANVIL 2026-10-22. Runs hourly. For each ACTIVE goal it evaluates the gate with the
  same shared lib goal-runner uses (Class C, no model). Green goals cost $0 and are
  left alone: re-firing a green goal either no-ops or invents work. A SHORT goal is
  driven at once by calling goal-runner.ps1 -Live -Only <slug>, so the cadence check,
  halt breaker, ratified route, per-owner lock and agent-loop harness are reused, not
  copied.

  WHY IT CARRIES ITS OWN DOLLAR CAP. Goal-loop spend is NOT on the $30/day shared pool:
  agent-loop ledgers every iteration with lane=loop, and _runner.ps1's pool sum skips
  every lane= line. The only ceiling a loop had was its per-run maxUsd. A loop fired
  24x a day would therefore be bounded by nothing. This watcher refuses to fire once
  today's total lane=loop spend (nightly pass included) reaches dailyGoalLoopCapUsd, and
  hands each drive at most min(maxUsdPerDrive, cap - spent) so one drive cannot jump
  the cap by more than its own rounding.

  Guards, in order, per short goal:
    hold          gate printed [HOLD] (backlog over cap) -> never fired
    fires/day     drives today >= maxFiresPerGoalPerDay
    cooldown      last loop iteration OR last watcher fire < cooldownHours ago
    error streak  the last <errorStreak> iterations today all ended status=error
                  (extro, week of 10-14: 14 of 15 max_turns failures, $35.89, 0 output)
    cap           today's goal-loop spend leaves less than minDriveUsd
  cap and error-streak skips are ledgered once per goal per day (agent=<owner>-goalwatch).
  Every tick is logged to runtime/goal-watch.log (gitignored), one line per goal, which
  is what -Report reads for the kill condition.

  SAFE BY DEFAULT: without -Live nothing is dispatched. -Live refuses (exit 3) until
  bin/loops/goal-watch.json has ratified_by_kenneth=true AND a dailyGoalLoopCapUsd.
  The cap is a spend decision and it is Kenneth's. ASCII-only (PS 5.1 reads BOM-less
  files as ANSI).

  Usage:
    powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\goal-watch.ps1            # dry-run
    powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\goal-watch.ps1 -Live      # what the task runs
    powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\goal-watch.ps1 -Report    # 7-day kill-condition readout
  Exit: 0 ok / nothing to do; 3 refused (not ratified, no cap, or another watcher running).
#>
[CmdletBinding()]
param(
  [switch]$Live,
  [switch]$Report,
  [string]$Only,
  [string]$RepoRoot,
  [string]$GoalsDir,
  [string]$ConfigPath,
  [string]$UsageLog,
  [string]$LogPath,
  [string]$RunnerPath,                 # test seam; default goal-runner.ps1 next to this file
  [int]$ReportDays = 7
)
$ErrorActionPreference = "Stop"
$scriptDir = $PSScriptRoot
if (-not $scriptDir) { $scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path }
if (-not $RepoRoot)   { $RepoRoot   = Join-Path $scriptDir '..\..' }
$RepoRoot = (Resolve-Path $RepoRoot).Path
if (-not $GoalsDir)   { $GoalsDir   = Join-Path $RepoRoot 'goals' }
if (-not $ConfigPath) { $ConfigPath = Join-Path $scriptDir 'goal-watch.json' }
if (-not $UsageLog)   { $UsageLog   = Join-Path $RepoRoot 'runtime\agent-usage.log' }
if (-not $LogPath)    { $LogPath    = Join-Path $RepoRoot 'runtime\goal-watch.log' }
if (-not $RunnerPath) { $RunnerPath = Join-Path $scriptDir 'goal-runner.ps1' }

. (Join-Path $scriptDir 'lib\goals-lib.ps1')
$ledgerLib = Join-Path (Split-Path -Parent $scriptDir) 'lib\usage-ledger.ps1'
$LedgerOn = Test-Path $ledgerLib
if ($LedgerOn) { . $ledgerLib }

$Inv = [System.Globalization.CultureInfo]::InvariantCulture

function Read-SharedLines([string]$path) {
  # The ledger is appended by many processes; open it FileShare.ReadWrite so a
  # writer holding it never makes this read throw.
  if (-not (Test-Path -LiteralPath $path)) { return @() }
  $fs = [System.IO.File]::Open($path, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Read, [System.IO.FileShare]::ReadWrite)
  try {
    $sr = New-Object System.IO.StreamReader($fs, [System.Text.Encoding]::UTF8)
    $all = $sr.ReadToEnd()
  } finally { $fs.Dispose() }
  return @($all -split "`r?`n" | Where-Object { $_ })
}

function Get-LineTs([string]$line) {
  if ($line.Length -lt 19) { return $null }
  $d = [datetime]::MinValue
  if ([datetime]::TryParseExact($line.Substring(0,19), 'yyyy-MM-ddTHH:mm:ss', $Inv, [System.Globalization.DateTimeStyles]::None, [ref]$d)) { return $d }
  return $null
}

function Get-LedgerView([string]$path, [datetime]$now) {
  # One pass over today's + yesterday's ledger lines (cooldown can span midnight).
  $today = $now.ToString('yyyy-MM-dd'); $yday = $now.AddDays(-1).ToString('yyyy-MM-dd')
  $v = @{ loopSpendToday = 0.0; lastLoop = @{}; todayStatuses = @{}; lastFire = @{}; firesToday = @{}; skipsToday = @{} }
  foreach ($l in (Read-SharedLines $path)) {
    $p = $l.Substring(0, [Math]::Min(10, $l.Length))
    if ($p -ne $today -and $p -ne $yday) { continue }
    $ts = Get-LineTs $l; if (-not $ts) { continue }
    $isToday = ($p -eq $today)
    $slug = if ($l -match '\sloop=(\S+)') { $Matches[1] } else { $null }
    if ($l -match '\slane=loop(\s|$)') {
      $cost = if ($l -match 'cost_usd=([0-9.]+)') { [double]::Parse($Matches[1], $Inv) } else { 0.0 }
      if ($isToday) { $v.loopSpendToday += $cost }
      if ($slug) {
        if (-not $v.lastLoop.ContainsKey($slug) -or $ts -gt $v.lastLoop[$slug]) { $v.lastLoop[$slug] = $ts }
        if ($isToday) {
          if (-not $v.todayStatuses.ContainsKey($slug)) { $v.todayStatuses[$slug] = New-Object System.Collections.Generic.List[string] }
          $st = if ($l -match '\sstatus=(\S+)') { $Matches[1] } else { '' }
          $v.todayStatuses[$slug].Add($st)
        }
      }
    } elseif ($l -match '\slane=goalwatch(\s|$)' -and $slug) {
      if ($l -match '\sreason=fired(\s|$)') {
        if (-not $v.lastFire.ContainsKey($slug) -or $ts -gt $v.lastFire[$slug]) { $v.lastFire[$slug] = $ts }
        if ($isToday -and $l -match '\soutcome=drove(\s|$)') { $v.firesToday[$slug] = 1 + [int]$v.firesToday[$slug] }
      } elseif ($isToday -and $l -match '\sstatus=skipped\s+reason=(\S+)') {
        $v.skipsToday["$slug|$($Matches[1])"] = $true
      }
    }
  }
  return $v
}

function Write-Tick([string]$mode, [string]$slug, [string]$owner, [string]$state, [string]$action, [string]$detail) {
  $d = ($detail -replace '\s+', ' ')
  if ($d.Length -gt 160) { $d = $d.Substring(0, 160) }
  $line = "{0} tick={1} goal={2} owner={3} state={4} action={5} detail=`"{6}`"" -f (Get-Date -Format 'yyyy-MM-ddTHH:mm:ss'), $mode, $slug, $owner, $state, $action, ($d -replace '"', "'")
  Write-Output ("  {0,-26} {1,-6} {2,-12} {3}" -f $slug, $state, $action, $d)
  try {
    $dir = Split-Path -Parent $LogPath
    if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
    [System.IO.File]::AppendAllText($LogPath, $line + "`r`n", (New-Object System.Text.UTF8Encoding($false)))
  } catch { Write-Output "  WARN: tick log write failed: $($_.Exception.Message)" }
}

function Write-WatchLedger([string]$owner, [string]$status, [string]$reason, [hashtable]$extra, [double]$cost = 0.0) {
  if (-not $LedgerOn) { Write-Output "  WARN: usage-ledger.ps1 missing - not ledgered"; return }
  [void](Write-AgentUsage -Agent $owner -Lane 'goalwatch' -Status $status -Reason $reason -CostUsd $cost -Extra $extra -RepoRoot $RepoRoot)
}

# ---------------------------------------------------------------------------------
# -Report: the kill-condition readout (Class C). Kill condition, from the proposal:
# if 7-day goal-loop spend rises >50% over baseline and gate-green time does not
# move, revert to the nightly pass only.
# ---------------------------------------------------------------------------------
if ($Report) {
  $cfgR = Get-Content $ConfigPath -Raw | ConvertFrom-Json
  $base = [double]$cfgR.baselineDailyLoopUsd
  $since = (Get-Date).Date.AddDays(-($ReportDays - 1))
  $spend = @{}
  foreach ($l in (Read-SharedLines $UsageLog)) {
    if ($l -notmatch '\slane=loop(\s|$)') { continue }
    $ts = Get-LineTs $l; if (-not $ts -or $ts -lt $since) { continue }
    $k = $ts.ToString('yyyy-MM-dd')
    $c = if ($l -match 'cost_usd=([0-9.]+)') { [double]::Parse($Matches[1], $Inv) } else { 0.0 }
    $spend[$k] = [double]$spend[$k] + $c
  }
  $total = 0.0; foreach ($x in $spend.Values) { $total += $x }
  $avg = $total / $ReportDays
  Write-Output ("goal-watch report | last {0}d | goal-loop spend `${1:N2} = `${2:N2}/day vs baseline `${3:N2}/day ({4})" -f `
    $ReportDays, $total, $avg, $base, $(if ($base -gt 0) { "{0:+0;-0}%" -f (100.0 * ($avg - $base) / $base) } else { 'no baseline' }))
  $green = @{}; $ticks = @{}
  foreach ($l in (Read-SharedLines $LogPath)) {
    $ts = Get-LineTs $l; if (-not $ts -or $ts -lt $since) { continue }
    if ($l -notmatch '\stick=LIVE\s') { continue }
    if ($l -match '\sgoal=(\S+)\s.*\sstate=(\S+)\s') {
      $g = $Matches[1]; $s = $Matches[2]
      if ($s -eq 'paused') { continue }
      $ticks[$g] = 1 + [int]$ticks[$g]
      if ($s -eq 'green') { $green[$g] = 1 + [int]$green[$g] }
    }
  }
  if ($ticks.Count -eq 0) { Write-Output "  no LIVE ticks logged yet - gate-green time unmeasured (watcher not installed, or no ticks in window)" }
  foreach ($g in ($ticks.Keys | Sort-Object)) {
    Write-Output ("  {0,-26} green {1,3}/{2,-3} ticks = {3:N0}%" -f $g, [int]$green[$g], $ticks[$g], (100.0 * [int]$green[$g] / $ticks[$g]))
  }
  Write-Output "  Kill: spend > +50% over baseline AND green-time flat vs the first LIVE week -> uninstall the task, keep the 02:00 pass."
  exit 0
}

# ---------------------------------------------------------------------------------
# Config + ratification gate
# ---------------------------------------------------------------------------------
$cfg = Get-Content $ConfigPath -Raw | ConvertFrom-Json
$cooldownH = [double]$cfg.cooldownHours
$maxFires  = [int]$cfg.maxFiresPerGoalPerDay
$perDrive  = [double]$cfg.maxUsdPerDrive
$minDrive  = [double]$cfg.minDriveUsd
$streakN   = [int]$cfg.errorStreak
$cap       = if ($null -ne $cfg.dailyGoalLoopCapUsd) { [double]$cfg.dailyGoalLoopCapUsd } else { $null }
$ratified  = ($cfg.ratified_by_kenneth -eq $true)
$capForPlan = if ($null -ne $cap) { $cap } elseif ($null -ne $cfg.proposedDailyGoalLoopCapUsd) { [double]$cfg.proposedDailyGoalLoopCapUsd } else { 0.0 }

if ($Live -and (-not $ratified -or $null -eq $cap)) {
  Write-Output ("goal-watch REFUSED: -Live needs ratified_by_kenneth=true and dailyGoalLoopCapUsd set in {0} (ratified={1}, cap={2}). Dry-run works without either." -f $ConfigPath, $ratified, $(if ($null -eq $cap) { 'null' } else { $cap }))
  exit 3
}

# One watcher at a time. The scheduled task uses IgnoreNew, but a manual run can
# still overlap a scheduled one.
$mtx = New-Object System.Threading.Mutex($false, 'Global\JARVIS-GoalWatch')
$have = $false
try { $have = $mtx.WaitOne(0) } catch [System.Threading.AbandonedMutexException] { $have = $true }
if (-not $have) { Write-Output "goal-watch: another watcher is running - exiting."; $mtx.Dispose(); exit 3 }

try {
  $mode = if ($Live) { 'LIVE' } else { 'DRY' }
  $now = Get-Date
  $view = Get-LedgerView $UsageLog $now
  Write-Output ("goal-watch {0} | {1} | goal-loop spend today `${2:N2} / cap `${3:N2}{4} | cooldown {5}h | max {6} drives/goal/day" -f `
    $mode, $now.ToString('yyyy-MM-dd HH:mm'), $view.loopSpendToday, $capForPlan, $(if ($null -eq $cap) { ' (PROPOSED, not ratified)' } else { '' }), $cooldownH, $maxFires)

  $files = @(Get-ChildItem -Path $GoalsDir -Filter '*.md' -File | Where-Object { $_.Name -ne 'README.md' })
  if ($Only) { $files = @($files | Where-Object { $_.BaseName -eq $Only }) }

  # Evaluate every gate first (Class C), then drive the short ones oldest-touched
  # first, so a goal that has waited longest is not starved by a long drive ahead of it.
  $short = New-Object System.Collections.Generic.List[object]
  foreach ($f in $files) {
    $text = Get-Content $f.FullName -Raw
    $slug = $f.BaseName; $owner = Get-Field $text 'owner'; $status = Get-Field $text 'status'
    if ($status -ne 'active') { Write-Tick $mode $slug $owner 'paused' 'none' "status=$status"; continue }
    if (-not $owner)          { Write-Tick $mode $slug '-' 'short' 'skip' 'no owner field'; continue }
    $cad = Test-Cadence $text $now
    if (-not $cad.due)        { Write-Tick $mode $slug $owner 'notdue' 'none' "cadence=$($cad.cadence) today=$($cad.today)"; continue }
    $gate = Test-Gate $text $f.FullName $RepoRoot
    if ($gate.hold)  { Write-Tick $mode $slug $owner 'hold'  'none' $gate.detail; continue }
    if ($gate.green) { Write-Tick $mode $slug $owner 'green' 'none' $gate.detail; continue }
    $touch = [datetime]::MinValue
    if ($view.lastLoop.ContainsKey($slug)) { $touch = $view.lastLoop[$slug] }
    if ($view.lastFire.ContainsKey($slug) -and $view.lastFire[$slug] -gt $touch) { $touch = $view.lastFire[$slug] }
    $short.Add([pscustomobject]@{ slug = $slug; owner = $owner; gate = $gate; touch = $touch })
  }

  foreach ($g in ($short | Sort-Object touch)) {
    $slug = $g.slug; $owner = $g.owner
    $view = Get-LedgerView $UsageLog (Get-Date)       # re-read: the last drive spent money
    $fires = [int]$view.firesToday[$slug]
    if ($fires -ge $maxFires) { Write-Tick $mode $slug $owner 'short' 'maxfires' "$fires/$maxFires drives today"; continue }

    if ($g.touch -gt [datetime]::MinValue) {
      $age = ((Get-Date) - $g.touch).TotalHours
      if ($age -lt $cooldownH) { Write-Tick $mode $slug $owner 'short' 'cooldown' ("last touch {0:N1}h ago < {1}h" -f $age, $cooldownH); continue }
    }

    $sts = if ($view.todayStatuses.ContainsKey($slug)) { @($view.todayStatuses[$slug]) } else { @() }
    if ($streakN -gt 0 -and $sts.Count -ge $streakN) {
      $tail = @($sts[($sts.Count - $streakN)..($sts.Count - 1)])
      if (@($tail | Where-Object { $_ -ne 'error' }).Count -eq 0) {
        Write-Tick $mode $slug $owner 'short' 'errstreak' "last $streakN iterations today all status=error - not burning more today"
        if ($Live -and -not $view.skipsToday.ContainsKey("$slug|error_streak")) {
          Write-WatchLedger $owner 'skipped' 'error_streak' @{ loop = $slug; n = $streakN }
        }
        continue
      }
    }

    $remaining = $capForPlan - $view.loopSpendToday
    if ($remaining -lt $minDrive) {
      Write-Tick $mode $slug $owner 'short' 'cap' ("goal-loop spend today `${0:N2} leaves `${1:N2} < min `${2:N2}" -f $view.loopSpendToday, $remaining, $minDrive)
      if ($Live -and -not $view.skipsToday.ContainsKey("$slug|goal_cap")) {
        Write-WatchLedger $owner 'skipped' 'goal_cap' @{ loop = $slug; spent = ('{0:N2}' -f $view.loopSpendToday); cap = $capForPlan }
      }
      continue
    }
    $driveUsd = [Math]::Round([Math]::Min($perDrive, $remaining), 2)

    if (-not $Live) {
      Write-Tick $mode $slug $owner 'short' 'WOULD-FIRE' ("cap this drive `${0:N2} | {1}" -f $driveUsd, $g.gate.detail)
      continue
    }

    $before = $view.loopSpendToday
    $started = Get-Date
    $prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
    try {
      $out = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $RunnerPath -Live -Only $slug `
               -MaxUsdPerGoal $driveUsd -RepoRoot $RepoRoot -GoalsDir $GoalsDir 2>&1 | Out-String
    } catch { $out = "runner threw: $_" }
    finally { $ErrorActionPreference = $prev }
    $outcome = 'noop'
    if     ($out -match '(?m)^\[LIVE\]')      { $outcome = 'drove' }
    elseif ($out -match '(?m)^\[busy\]')      { $outcome = 'busy' }
    elseif ($out -match '(?m)^\[HALT\]')      { $outcome = 'halt' }
    elseif ($out -match '(?m)^\[BLOCKED\]')   { $outcome = 'blocked' }
    elseif ($out -match '(?m)^\[green\]')     { $outcome = 'green' }
    elseif ($out -match '(?m)^\[hold\]')      { $outcome = 'hold' }
    elseif ($out -match '(?m)^\[skip\]')      { $outcome = 'skip' }
    $after = (Get-LedgerView $UsageLog (Get-Date)).loopSpendToday
    $mins = [int]((Get-Date) - $started).TotalMinutes
    Write-Tick $mode $slug $owner 'short' "fired:$outcome" ("drive cap `${0:N2}, spent `${1:N2}, {2} min" -f $driveUsd, ($after - $before), $mins)
    # cost_usd stays 0 here on purpose: agent-loop already ledgered every iteration
    # under <owner>-loop, and /usage would double-count a second copy.
    Write-WatchLedger $owner 'ok' 'fired' @{ loop = $slug; outcome = $outcome; drive_cap = $driveUsd; spent = ('{0:N2}' -f ($after - $before)); mins = $mins }
  }
  Write-Output "goal-watch done."
} finally {
  if ($have) { try { $mtx.ReleaseMutex() } catch {} }
  $mtx.Dispose()
}
exit 0
