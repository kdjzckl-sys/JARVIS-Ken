# loop-health.ps1 -- the observability layer for the autonomous fleet.
#
# THE PROBLEM THIS SOLVES:
#   The overnight/daytime loops (Chairman, Goal-Runner, the agent crons) fire on
#   Windows Task Scheduler. When one silently fails -- an OOM kill, a bad exit, a
#   missed wake -- nothing tells Kenneth. He finds out when a brief is missing.
#   This reads every JARVIS task's real exit code + last-run + next-run, decodes it
#   to plain English, and emits BOTH a machine feed (runtime/loop-health.json, for
#   the cockpit panel) and a human block (for the morning brief).
#
# DETERMINISTIC -- no LLM, runs in ~1s, never hallucinates. Read-only: it inspects
# the scheduler, it never changes a task.
#
# PS 5.1 / ASCII-only.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\loop-health.ps1
#   powershell ... -File bin\loops\loop-health.ps1 -Markdown   # print the brief block
[CmdletBinding()]
param(
  [string]$RepoRoot,
  [switch]$Markdown,                # also print the markdown block to stdout
  [string]$Match = "JARVIS|Jarvis"  # task-name filter (regex)
)
$ErrorActionPreference = "Stop"

$scriptDir = $PSScriptRoot
if (-not $scriptDir) { $scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path }
if (-not $RepoRoot)  { $RepoRoot  = (Resolve-Path (Join-Path $scriptDir '..\..')).Path }
$OutJson = Join-Path $RepoRoot "runtime\loop-health.json"
$runtimeDir = Split-Path $OutJson
if (-not (Test-Path $runtimeDir)) { New-Item -ItemType Directory -Path $runtimeDir -Force | Out-Null }

# --- exit-code decoder ------------------------------------------------------
# Task Scheduler LastTaskResult is a signed/unsigned mix; normalize to uint32.
function Decode-Code([long]$code) {
  $u = [uint32]($code -band 0xFFFFFFFF)
  switch ($u) {
    0          { return @{ status='ok';      label='success' } }
    1          { return @{ status='failed';  label='exited with error (1)' } }
    2          { return @{ status='failed';  label='file not found (2)' } }
    267008     { return @{ status='idle';    label='ready, not yet run' } }        # 0x41300
    267009     { return @{ status='running'; label='currently running' } }         # 0x41301
    267010     { return @{ status='idle';    label='disabled' } }                  # 0x41302
    267011     { return @{ status='never';   label='has never run' } }             # 0x41303
    267012     { return @{ status='idle';    label='no more scheduled runs' } }    # 0x41304
    267014     { return @{ status='killed';  label='terminated by user' } }        # 0x41306
    2147750687 { return @{ status='running'; label='an instance is already running' } } # 0x8004131F
    3221225786 { return @{ status='killed';  label='process killed (Ctrl+C / OOM)' } } # 0xC000013A
    1073807364 { return @{ status='killed';  label='process terminated (0x40010004)' } }
    4294901760 { return @{ status='failed';  label='abnormal exit (0xFFFF0000)' } }
    2147942479 { return @{ status='failed';  label='paging file too small (OOM)' } }   # 0x800705AF
    default    {
      $hex = ('0x{0:X}' -f $u)
      if ($u -ge 0x80000000) { return @{ status='failed'; label="error $hex" } }
      return @{ status='failed'; label="nonzero exit ($u / $hex)" }
    }
  }
}

# --- gather -----------------------------------------------------------------
$tasks = Get-ScheduledTask | Where-Object { $_.TaskName -match $Match }
$now = Get-Date
$loops = @()
foreach ($t in $tasks) {
  $info = $t | Get-ScheduledTaskInfo
  $dec  = Decode-Code $info.LastTaskResult
  $last = $info.LastRunTime
  $next = $info.NextRunTime

  # Infer the cadence from (next - last); flag stale if we've overshot it by >60%.
  $stale = $false; $agoHrs = $null; $cadenceHrs = $null
  if ($last -and $last.Year -gt 2000) {
    $agoHrs = [math]::Round(($now - $last).TotalHours, 1)
    if ($next -and $next -gt $last) {
      $cadenceHrs = ($next - $last).TotalHours
      if ($cadenceHrs -gt 0 -and (($now - $last).TotalHours -gt ($cadenceHrs * 1.6))) { $stale = $true }
    }
  } elseif ($dec.status -ne 'running') {
    # never a real run
    if ($dec.status -eq 'ok') { $dec = @{ status='never'; label='has never run' } }
  }

  # A green code but a stale last-run is a soft failure (missed a fire).
  $status = $dec.status
  if ($status -eq 'ok' -and $stale) { $status = 'stale' }

  # "Never run" is only a fault if the task has already MISSED a fire. A task
  # registered recently whose first trigger is still ahead of it has never run
  # for an entirely benign reason, and calling that broken buried the handful of
  # real failures under ~30 false alarms every morning -- the brief said "36
  # loops need attention" when the true number was 6. Split the two cases on
  # NextRunTime: still in the future => pending (healthy, just waiting); in the
  # past or absent => genuinely stuck, keep it in the attention set.
  if ($status -eq 'never') {
    if ($next -and $next -gt $now) {
      $status = 'pending'
      $dec = @{ status='pending'; label=('registered; first run due {0}' -f $next.ToString('MM-dd HH:mm')) }
    } else {
      $dec = @{ status='never'; label='has never run and has no future trigger' }
    }
  }

  $loops += [pscustomobject]@{
    name       = $t.TaskName
    status     = $status
    code       = [int64]$info.LastTaskResult
    label      = $dec.label
    lastRun    = if ($last -and $last.Year -gt 2000) { $last.ToString('s') } else { $null }
    nextRun    = if ($next) { $next.ToString('s') } else { $null }
    ranAgoHrs  = $agoHrs
    cadenceHrs = if ($cadenceHrs) { [math]::Round($cadenceHrs,1) } else { $null }
    stale      = $stale
  }
}

# rank worst-first so the cockpit + brief lead with what needs attention
$rank = @{ failed=0; killed=1; never=2; stale=3; running=4; pending=5; idle=6; ok=7 }
$loops = $loops | Sort-Object @{ Expression = { $rank[$_.status] } }, name

$summary = [ordered]@{
  total   = $loops.Count
  ok      = ($loops | Where-Object status -eq 'ok').Count
  failed  = ($loops | Where-Object status -eq 'failed').Count
  killed  = ($loops | Where-Object status -eq 'killed').Count
  stale   = ($loops | Where-Object status -eq 'stale').Count
  never   = ($loops | Where-Object status -eq 'never').Count
  running = ($loops | Where-Object status -eq 'running').Count
  pending = ($loops | Where-Object status -eq 'pending').Count
  idle    = ($loops | Where-Object status -eq 'idle').Count
}
$attention = ($summary.failed + $summary.killed + $summary.never + $summary.stale)

$out = [ordered]@{
  generated = $now.ToString('s')
  summary   = $summary
  attention = $attention
  loops     = $loops
}

# --- write JSON (BOM-free; PS 5.1 Set-Content utf8 prepends a BOM the cockpit chokes on) ---
[System.IO.File]::WriteAllText($OutJson, ($out | ConvertTo-Json -Depth 6), (New-Object System.Text.UTF8Encoding($false)))

# --- markdown block for the brief ------------------------------------------
function Get-HealthMarkdown {
  $sb = New-Object System.Text.StringBuilder
  if ($attention -eq 0) {
    [void]$sb.AppendLine(("- All {0} loops healthy. Last check {1}." -f $summary.total, $now.ToString('HH:mm')))
  } else {
    [void]$sb.AppendLine(("- **{0} loop(s) need attention** ({1} failed, {2} killed, {3} stale, {4} never-ran):" -f `
      $attention, $summary.failed, $summary.killed, $summary.stale, $summary.never))
    foreach ($l in ($loops | Where-Object { $rank[$_.status] -le 3 })) {
      $when = if ($l.lastRun) { "last {0}" -f (Get-Date $l.lastRun -Format 'MM-dd HH:mm') } else { "never" }
      [void]$sb.AppendLine(("    - {0} -- **{1}** ({2}; {3})" -f $l.name, $l.status.ToUpper(), $l.label, $when))
    }
  }
  # Report waiting-on-first-run separately and without alarm, so the count is
  # still visible (a task that stays pending for weeks is worth noticing) but
  # never competes with real failures for attention.
  if ($summary.pending -gt 0) {
    [void]$sb.AppendLine(("- {0} loop(s) registered and waiting on their first scheduled fire (not a fault)." -f $summary.pending))
  }
  [void]$sb.AppendLine(("- Health checked {0}." -f $now.ToString('yyyy-MM-dd HH:mm')))
  return $sb.ToString().TrimEnd()
}
$md = Get-HealthMarkdown

Write-Host ("loop-health: {0} tasks | {1} need attention -> {2}" -f $summary.total, $attention, $OutJson)
if ($Markdown) { Write-Output $md }
