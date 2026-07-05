# eod-build-loop.ps1 - drives the two "until end of today" build goals (rev-engine +
# propsignal-freeleads) as one repeating unit. Invoked by the temporary scheduled task
# JARVIS-EOD-Build-Loop (repeats until 23:59 today) and safe to run by hand.
#
# Each invocation runs ONE bounded goal-runner pass per goal (capped iters / USD). The
# scheduled task's repetition is what keeps it grinding across the day; when a goal's gate
# goes green the pass no-ops (near-zero cost). ASCII-only, PS 5.1 safe.
#
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\eod-build-loop.ps1
#        [-MaxItersPerGoal 6] [-MaxUsdPerGoal 5]

[CmdletBinding()]
param(
  [int]$MaxItersPerGoal = 6,
  [double]$MaxUsdPerGoal = 5.0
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

# Single-flight: if a previous pass is still running, skip this trigger.
if (Test-Path $lock) {
  $age = (Get-Date) - (Get-Item $lock).LastWriteTime
  if ($age.TotalHours -lt 3) { Log "SKIP - a pass is already running (lock age $([int]$age.TotalMinutes)m)."; exit 0 }
  Log "stale lock ($([int]$age.TotalHours)h) - clearing."; Remove-Item $lock -Force -ErrorAction SilentlyContinue
}
Set-Content -Path $lock -Value (Get-Date -Format o) -Encoding Ascii

$goals = @('rev-engine','propsignal-freeleads')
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
