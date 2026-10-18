<#
  fleet-pause.ps1 - pause (or resume) the overnight project fleet in one move.

  Kenneth, 2026-10-15: "pause all the projects that keep running overnight like WOW,
  rev engine; the only one I want working is Wall Street OS."

  -Apply   disables every task in $PauseList that is currently enabled, stops the ones
           running, narrows JARVIS-Goal-Runner to `-Only wall-street-os`, and records
           exactly what it changed in bin/fleet-pause.state.json.
  -Resume  re-enables ONLY what -Apply recorded (a task that was already disabled before
           the pause stays disabled) and restores the Goal-Runner's original arguments.
  (none)   dry-run: prints what -Apply would change.

  Disable, never delete: every task keeps its trigger and action, so resume is lossless.
  Infra (watchdog, voice, TTS, MCP, cockpit, reaper, clipping watcher) and daytime
  personal tasks (workout, brief, market tape, reminders) are deliberately NOT here.
  ASCII-only (Windows PowerShell 5.1).
#>
[CmdletBinding()]
param([switch]$Apply, [switch]$Resume)
$ErrorActionPreference = 'Stop'
$here  = Split-Path -Parent $MyInvocation.MyCommand.Path
$state = Join-Path $here 'fleet-pause.state.json'

# VENTURE projects only (Kenneth, 2026-10-15 correction: "pause the venture projects that run
# overnight like WOW, rev engine etc. not the agents research"). The agent fleet - autoresearch,
# dyno/bmw outbound, reels, reflection, chairman, goal-runner - keeps running.
$PauseList = @(
  # Rev Engine + the EOD build loop that drove Rev Engine / PropSignal
  'RevEngine-Nightly','JARVIS-EOD-Build-Loop',
  # WOW
  'WOW-Nightly','WOW-Sales-Nightly','WOW-Cockpit','WOW-Sales-UI',
  # the 2026-10-12 overnight venture dispatch (trading-floor, defense-intel, ...)
  'Overnight-Dispatch-20261012'
)
# Goal-Runner is NOT narrowed any more: Wall Street OS rides it as one more active goal.
$GoalTask = 'JARVIS-Goal-Runner'
$OnlyArg  = $null

if ($Resume) {
  if (-not (Test-Path $state)) { throw "no pause state at $state - nothing to resume" }
  $s = Get-Content $state -Raw | ConvertFrom-Json
  foreach ($n in @($s.disabled)) {
    try { Enable-ScheduledTask -TaskName $n | Out-Null; Write-Output "enabled  $n" } catch { Write-Output "MISSING  $n" }
  }
  if ($s.goalRunnerArgs) {
    $t = Get-ScheduledTask $GoalTask; $a = $t.Actions[0]; $a.Arguments = $s.goalRunnerArgs
    Set-ScheduledTask -TaskName $GoalTask -Action $a | Out-Null
    Write-Output "restored $GoalTask args"
  }
  Rename-Item $state ("fleet-pause.state.resumed-{0}.json" -f (Get-Date -Format 'yyyyMMdd-HHmm'))
  exit 0
}

$changed = @()
foreach ($n in $PauseList) {
  $t = Get-ScheduledTask -TaskName $n -ErrorAction SilentlyContinue
  if (-not $t) { Write-Output "absent   $n"; continue }
  if ($t.State -eq 'Disabled') { Write-Output "already  $n"; continue }
  if ($Apply) {
    if ($t.State -eq 'Running') { Stop-ScheduledTask -TaskName $n }
    Disable-ScheduledTask -TaskName $n | Out-Null
    Write-Output "PAUSED   $n"
  } else { Write-Output "would    $n ($($t.State))" }
  $changed += $n
}

$gt = Get-ScheduledTask $GoalTask; $ga = $gt.Actions[0]; $origArgs = $ga.Arguments
if (-not $OnlyArg) { $origArgs = $null }
elseif ($origArgs -notmatch '-Only\s') {
  if ($Apply) {
    $ga.Arguments = "$origArgs $OnlyArg"
    Set-ScheduledTask -TaskName $GoalTask -Action $ga | Out-Null
    Write-Output "NARROWED $GoalTask -> $OnlyArg"
  } else { Write-Output "would    narrow $GoalTask -> $OnlyArg" }
} else { $origArgs = $null; Write-Output "already  $GoalTask narrowed" }

if ($Apply) {
  if (Test-Path $state) {
    # Merge with an existing pause so a second -Apply never loses the first's record.
    $prev = Get-Content $state -Raw | ConvertFrom-Json
    $changed = @(@($prev.disabled) + $changed | Select-Object -Unique)
    if (-not $origArgs) { $origArgs = $prev.goalRunnerArgs }
  }
  [pscustomobject]@{
    pausedAt = (Get-Date -Format 's'); reason = 'Kenneth 2026-10-15: only Wall Street OS runs overnight'
    disabled = $changed; goalRunnerArgs = $origArgs
  } | ConvertTo-Json | Set-Content -Path $state -Encoding ascii
  Write-Output "state -> $state  (resume: powershell -File bin\fleet-pause.ps1 -Resume)"
}
