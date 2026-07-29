# eod-build-loop.ps1 - the EVENING goal-drive pass. Second bounded crank of the day on
# every active goal, complementing the 02:00 JARVIS-Goal-Runner.
#
# HISTORY (2026-07-28): this started life as a one-day construct driving exactly two
# goals (rev-engine + propsignal-freeleads) on a trigger that expired 2026-07-05 and was
# never renewed - so it last fired 2026-07-05 and silently did nothing for three weeks
# while looking "Ready" in Task Scheduler. propsignal-freeleads has since been retired to
# goals/done/. Generalized here to drive whatever is active, on a recurring daily trigger.
#
# WHY TWO PASSES: goal-runner caps each goal at MaxItersPerGoal per invocation, so one
# pass a night is a slow crank on a long build goal - unfinished work just waits ~24h.
# An evening pass roughly doubles throughput toward "finishes without supervision" while
# staying bounded: caps here are deliberately TIGHTER than the nightly runner's (6 iters /
# $5 vs 8 / $8), and a goal whose gate is already green no-ops at near-zero cost.
#
# Each invocation runs ONE bounded goal-runner pass per goal (capped iters / USD).
# Single-flight lock prevents overlap with a still-running pass. ASCII-only, PS 5.1 safe.
#
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\eod-build-loop.ps1
#        [-MaxItersPerGoal 6] [-MaxUsdPerGoal 5] [-Goals rev-engine,wall-street-os]

[CmdletBinding()]
param(
  [int]$MaxItersPerGoal = 6,
  [double]$MaxUsdPerGoal = 5.0,
  # Explicit goal slugs to drive. Default (empty) = every active goal in goals/,
  # which is what the recurring task uses.
  [string[]]$Goals = @()
)
$ErrorActionPreference = "Stop"
$scriptDir = $PSScriptRoot
if (-not $scriptDir) { $scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path }
$repoRoot = (Resolve-Path (Join-Path $scriptDir '..\..')).Path
$runner   = Join-Path $scriptDir 'goal-runner.ps1'
$log      = Join-Path $scriptDir '.eod-build-loop.log'
$lock     = Join-Path $scriptDir '.eod-build-loop.lock'

function Log($m) {
  $line = ("[{0}] {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $m)
  Write-Host $line
  Add-Content -Path $log -Value $line -Encoding Ascii
}

# Resolve the goal set BEFORE taking the lock - an early exit here must not leave
# a lock file behind (it would suppress every pass for the next 3h).
# Default: every goal file whose frontmatter says active. README and archived
# goals/done/ are excluded - Get-ChildItem is non-recursive, matching how
# goal-runner.ps1 and the HUD read the directory.
$goals = $Goals
if (-not $goals -or $goals.Count -eq 0) {
  $goalsDir = Join-Path $repoRoot 'goals'
  $goals = @(
    Get-ChildItem -Path $goalsDir -Filter '*.md' -File |
      Where-Object { $_.Name -ne 'README.md' } |
      Where-Object { (Get-Content $_.FullName -Raw) -match '(?m)^status:\s*active\s*$' } |
      ForEach-Object { $_.BaseName }
  )
}
if (-not $goals -or $goals.Count -eq 0) { Log "no active goals - nothing to drive."; exit 0 }

# Single-flight: if a previous pass is still running, skip this trigger.
if (Test-Path $lock) {
  $age = (Get-Date) - (Get-Item $lock).LastWriteTime
  if ($age.TotalHours -lt 3) { Log "SKIP - a pass is already running (lock age $([int]$age.TotalMinutes)m)."; exit 0 }
  Log "stale lock ($([int]$age.TotalHours)h) - clearing."; Remove-Item $lock -Force -ErrorAction SilentlyContinue
}
Set-Content -Path $lock -Value (Get-Date -Format o) -Encoding Ascii

try {
  Log ("EOD build pass START | caps: {0} iters / `${1} per goal | goals: {2}" -f $MaxItersPerGoal, $MaxUsdPerGoal, ($goals -join ', '))
  foreach ($g in $goals) {
    Log ("--- driving goal: {0}" -f $g)
    # PS 5.1 trap: under EAP=Stop, a child's benign native stderr line (e.g. "next lint is
    # deprecated", npm notices) becomes a terminating NativeCommandError and would kill the
    # pass. Drop to Continue and redirect ALL streams to the log at the process level (*>>)
    # so native stderr is just logged text, never an ErrorRecord. Judge by exit code only.
    $prev = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try {
      & powershell -NoProfile -ExecutionPolicy Bypass -File $runner `
        -Live -Only $g -RepoRoot $repoRoot `
        -MaxItersPerGoal $MaxItersPerGoal -MaxUsdPerGoal $MaxUsdPerGoal *>> $log
      Log ("--- goal {0} pass returned (exit {1})" -f $g, $LASTEXITCODE)
    } catch {
      Log ("--- goal {0} ERRORED: {1}" -f $g, $_.Exception.Message)
    } finally {
      $ErrorActionPreference = $prev
    }
  }
  Log "EOD build pass END"
}
finally {
  Remove-Item $lock -Force -ErrorAction SilentlyContinue
}
