<#
  goal-runner.ps1 — drives the goals/ layer.

  For each active goal file in goals/*.md:
    1. parse its frontmatter (owner / gate / status)
    2. evaluate the gate (a command that exits 0, OR a checklist with no unchecked boxes)
    3. if green  -> done, nothing to do
       if short  -> DRY-RUN: report what it WOULD run (no spend)
                    LIVE (-Live): loop the owner agent via agent-loop.ps1 until the
                    gate passes or caps hit

  SAFE BY DEFAULT: without -Live it dispatches nothing and spends nothing. Activation
  (cron) is separate — see install-cron. ASCII-only (Windows PowerShell 5.1 / ANSI).

  Usage:
    # dry-run every goal (default):
    powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\goal-runner.ps1
    # live-run one goal:
    powershell ... -File bin\loops\goal-runner.ps1 -Live -Only auctus-pipeline
#>
[CmdletBinding()]
param(
  [switch]$Live,
  [switch]$Reap,                                   # after the drive loop, retire finished (review:once) goals via goal-reap -Apply
  [string]$Only,                                   # run one goal slug (filename without .md)
  [string]$GoalsDir,
  [string]$RepoRoot,
  [int]$MaxItersPerGoal = 8,     # usage cut 2026-07-14: 12->8. Paces spend on SHORT goals (unfinished work resumes next night; no work lost). Override with -MaxItersPerGoal 12.
  [double]$MaxUsdPerGoal = 8.0,
  [string]$Model = "claude-sonnet-4-6",
  # Stuck-loop circuit breaker: refuse to drive a goal whose file already carries
  # this many HALT/BLOCKED markers written by past runs. See the guard below.
  [int]$HaltThreshold = 6,
  [int]$HaltWindowDays = 14,                       # only recent halts count
  [switch]$IgnoreHalt                              # drive anyway, for one run
)
$ErrorActionPreference = "Stop"
# Resolve paths in the body — $PSScriptRoot is not reliably populated in PS 5.1
# param-default expressions.
$scriptDir = $PSScriptRoot
if (-not $scriptDir) { $scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path }
if (-not $RepoRoot)  { $RepoRoot  = Join-Path $scriptDir '..\..' }
$RepoRoot  = (Resolve-Path $RepoRoot).Path
if (-not $GoalsDir)  { $GoalsDir  = Join-Path $RepoRoot 'goals' }
$AgentLoop = Join-Path $scriptDir "agent-loop.ps1"

# Get-Field + Test-Gate live in the shared lib so goal-reap.ps1 evaluates "done"
# byte-identically. Test-Gate reads $RepoRoot from this scope (defined above).
. (Join-Path $scriptDir 'lib\goals-lib.ps1')

$files = Get-ChildItem -Path $GoalsDir -Filter '*.md' -File | Where-Object { $_.Name -ne 'README.md' }
if ($Only) { $files = $files | Where-Object { $_.BaseName -eq $Only } }
if (-not $files) { Write-Output "no goal files matched."; exit 0 }

Write-Output ("goal-runner {0} | {1} goal(s) | repo {2}" -f $(if($Live){'LIVE'}else{'DRY-RUN'}), $files.Count, $RepoRoot)
Write-Output ("-" * 70)

foreach ($f in $files) {
  $text   = Get-Content $f.FullName -Raw
  $slug   = $f.BaseName
  $owner  = Get-Field $text 'owner'
  $status = Get-Field $text 'status'
  $goalLn = ([regex]::Match($text, '(?m)^#\s*Goal:\s*(.+?)\s*$')).Groups[1].Value

  if ($status -ne 'active') {
    Write-Output ("[skip] {0,-18} status={1} ({2})" -f $slug, $status, $goalLn); continue
  }
  if (-not $owner) {
    Write-Output ("[skip] {0,-18} no owner field" -f $slug); continue
  }

  # Cadence gate (usage control): absent or 'nightly'/'daily' => fires every night
  # (backward compatible). 'weekly:Mon,Thu' => fires only on listed weekdays. This
  # is the WARM tier — move steady-but-not-daily goals off nightly without pausing
  # them (COLD = status != active). See docs/jarvis-usage-control.md.
  $cadence = Get-Field $text 'cadence'
  if ($cadence -and $cadence -notmatch '^(nightly|daily)$') {
    $wm = [regex]::Match($cadence, '^\s*weekly:\s*(.+)$')
    if ($wm.Success) {
      $today = (Get-Date).DayOfWeek.ToString().Substring(0,3).ToLower()   # mon,tue,...
      $days  = @($wm.Groups[1].Value -split '[,\s]+' | Where-Object { $_ } |
                 ForEach-Object { $_.Substring(0, [Math]::Min(3, $_.Length)).ToLower() })
      if ($today -notin $days) {
        Write-Output ("[skip] {0,-18} cadence={1} (today={2})" -f $slug, $cadence, $today); continue
      }
    }
  }

  $gate = Test-Gate $text $f.FullName
  if ($gate.green) {
    Write-Output ("[green] {0,-18} owner={1,-9} gate OK -> nothing to do | {2}" -f $slug, $owner, $gate.detail)
    continue
  }

  # --- Stuck-loop guard -----------------------------------------------------
  # A checklist item that only Kenneth can finish (an API key, a paid account, a
  # physical device) can never be checked by the loop. The agent correctly does
  # what the prompt tells it -- notes the blocker and stops -- but the box stays
  # unchecked, so it is still the FIRST unchecked objective tomorrow night, and
  # the night after. Observed on propsignal-enterprise: 24 rounds / 15
  # re-dispatches across 2026-06-30..07-04, every one re-reading the same
  # secrets file, finding the same nothing, logging another HALT, and spending
  # one of the goal's nightly iterations to do it.
  #
  # So: count HALT/BLOCKED markers the agent wrote into the goal file. Past the
  # threshold, refuse to drive and say exactly how to clear it. This is a
  # circuit breaker, not a silent skip -- it prints every time it trips, and the
  # fix is either to give the loop the key or to demote that checkbox to a plain
  # bullet under "Kenneth's hands" (see goals/README.md).
  #
  # Only markers dated within the last $HaltWindowDays count. Halt history is
  # append-only, so counting all of it would permanently condemn a goal that has
  # since been unblocked -- propsignal-enterprise carries 24 markers from
  # 2026-06-30..07-04 and became drivable again the moment the key-blocked box
  # was demoted. A marker with no parseable date is ignored rather than assumed
  # recent: an undated marker is more likely a heading or prose than a live halt.
  # ISO-8601 dates sort lexicographically, so a plain string compare against the
  # cutoff is both correct and free of PS 5.1's TryParseExact overload-resolution
  # trap ([datetime]::TryParseExact with a $null provider does not bind on 5.1).
  $haltCount = 0
  $haltCutoff = (Get-Date).AddDays(-$HaltWindowDays).ToString('yyyy-MM-dd')
  foreach ($hm in [regex]::Matches($text, '(?im)\b(?:HALT\s+(?:CONFIRMED|STILL\s+ACTIVE)|LOOP\s+HALT|BLOCKED)\b[^\r\n]{0,40}')) {
    $dm = [regex]::Match($hm.Value, '\d{4}-\d{2}-\d{2}')
    if ($dm.Success -and ($dm.Value -ge $haltCutoff)) { $haltCount++ }
  }
  if (-not $IgnoreHalt -and $haltCount -ge $HaltThreshold) {
    Write-Output ("[HALT] {0,-19} owner={1,-9} {2} halt/blocked markers in the last {3}d -> NOT driving." -f `
      $slug, $owner, $haltCount, $HaltWindowDays)
    Write-Output ("        The loop has repeatedly reported it cannot proceed. Either supply what it is")
    Write-Output ("        blocked on, or demote that checkbox to a plain bullet so it stops gating.")
    Write-Output ("        Override for one run with: -IgnoreHalt")
    continue
  }

  if (-not $Live) {
    Write-Output ("[WOULD-RUN] {0,-14} owner={1,-9} gate {2} SHORT | {3} | up to {4} iters / `$$MaxUsdPerGoal" -f `
      $slug, $owner, $gate.mode, $gate.detail, $MaxItersPerGoal)
    continue
  }

  # --- LIVE: delegate to the tested agent-loop harness -----------------------
  $gateLine = Get-Field $text 'gate'
  $cm = [regex]::Match($gateLine, '`([^`]+)`')
  $gateArr = if ($cm.Success) { @(@{ name = $slug; cmd = $cm.Groups[1].Value }) } else { @() }
  # require_checklist:true makes "done" = gate green AND no unchecked boxes. Without
  # it, a goal with a cmd gate is done the moment the gate passes (correct for
  # count-style gates); a safety gate like altego-smoke needs the checklist too.
  $reqField = Get-Field $text 'require_checklist'
  $requirePlan = if ($reqField) { $reqField -match '^(true|yes|1)$' } else { ($gateArr.Count -eq 0) }
  $cfg = @{
    agent          = $owner
    projectDir     = $RepoRoot
    goalFile       = "goals/$($f.Name)"
    planFile       = "goals/$($f.Name)"           # checkboxes live in the same file
    gate           = $gateArr
    model          = $Model
    maxIters       = $MaxItersPerGoal
    maxUsd         = $MaxUsdPerGoal
    gitCheckpoint  = $false                        # auto-commit Stop hook handles commits
    requirePlanComplete = $requirePlan             # done = gate green (+ checklist if required)
    promptTemplate = "Act as the {agent} subagent (see .claude/agents/{agent}.md). " +
                     "FIRST, if they exist, read your lessons ledgers bin/loops/lessons/$slug.md and " +
                     "bin/loops/lessons/$owner-content.md and APPLY them - they are hard-won rules from " +
                     "past runs; do not relearn what they already teach. Then read {goalFile} " +
                     "(the goal + its checklist). Latest gate (authoritative): {gate}. Make ONE verified " +
                     "increment toward the FIRST unchecked objective, confirm it yourself, check that box " +
                     "off in {goalFile} only if it is truly done, then stop. Never auto-send anything. " +
                     "If blocked by something only Kenneth can do, note it in the file and stop."
  }
  $cfgPath = Join-Path $PSScriptRoot "configs\$slug.loop.json"
  [System.IO.File]::WriteAllText($cfgPath, ($cfg | ConvertTo-Json -Depth 8), (New-Object System.Text.UTF8Encoding($false)))
  Write-Output ("[LIVE] {0,-18} owner={1} -> agent-loop ({2} iters / `$$MaxUsdPerGoal)" -f $slug, $owner, $MaxItersPerGoal)
  & powershell -NoProfile -ExecutionPolicy Bypass -File $AgentLoop -ConfigPath $cfgPath -ProjectDir $RepoRoot
}

# Auto-retire finished goals in the same pass. Only under -Live -Reap (a dry-run
# runner must never mutate the goals dir). goal-reap re-checks each gate through the
# shared lib and only retires active + review:once + green goals; recurring goals
# are safe. Runs as a child process so its file moves are cleanly isolated.
if ($Reap -and $Live) {
  Write-Output ("-" * 70)
  Write-Output "auto-reap: retiring finished (review:once) goals ..."
  $reapArgs = @('-NoProfile','-ExecutionPolicy','Bypass','-File', (Join-Path $scriptDir 'goal-reap.ps1'),
                '-Apply','-RepoRoot', $RepoRoot, '-GoalsDir', $GoalsDir)
  if ($Only) { $reapArgs += @('-Only', $Only) }
  & powershell.exe @reapArgs
}

Write-Output ("-" * 70)
Write-Output "goal-runner done."
