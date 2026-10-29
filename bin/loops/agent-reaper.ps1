# agent-reaper.ps1 -- kill orphaned fleet processes before they starve the box.
#
# WHY THIS EXISTS (2026-07-30): nine `claude` processes from the previous day were
# still alive at 19-24h old, holding 6.0 GB. Commit charge hit 41.5/45.2 GB (92%)
# with 529 MB RAM free, and the whole fleet live-locked: `_runner.ps1` kept
# launching agents, each spawned `claude` stalled at ~120 MB / 1s CPU because it
# could not allocate, and nothing ever finished. Scheduled tasks reported
# 3221225773 (0xC000012D, STATUS_COMMITMENT_LIMIT); bash could not even fork.
# Nothing reaps these, so it recurs. This does.
#
# THE RULE: every fleet task carries ExecutionTimeLimit PT4H. A `claude` older
# than that is past its own task's allowed lifetime by definition -- it is not
# working, it is stranded. Age is therefore a SAFE kill signal, and it does not
# require guessing whether a process is "busy" (a stalled process and a working
# one both show low CPU deltas under memory pressure, so CPU is NOT reliable).
#
# SAFETY:
#   - Never kills its own ancestor chain (walks parents from $PID). Running this
#     by hand from a Claude Code session will not kill that session.
#   - Only ever targets `claude`, plus `powershell` shells whose command line
#     matches a known fleet launcher. An interactive shell is never a target.
#   - An INTERACTIVE claude is never a target either: Claude Code writes
#     ~/.claude/sessions/<pid>.json with kind=interactive for every human tab
#     and OS seat, and those carry no PT4H limit. Until 2026-10-28 pass 1
#     checked age only, and under pressure it killed four of Kenneth's live
#     threads (17:29 and 19:22, all 5.3-5.8h old) while the header above
#     promised otherwise. Headless `claude -p` runs have no such file, or a
#     non-interactive kind, and stay reapable.
#   - An OS seat is never a target. A seat that route.py or the keeper opens
#     from inside another Claude session is a child session and gets NO
#     sessions/<pid>.json (10-29: ANVIL pid 10428, 10h old, no file, so the
#     check above would have reaped it). Seats are spared by their command
#     line instead: `--agent` + `--name` and no -p/--print, the same marker
#     fleet.open_sessions and keeper.discover use. Headless loops pass --agent
#     but never --name.
#   - A fleet shell is spared while it still has a living child, so we never
#     orphan a claude that is genuinely mid-run.
#   - -DryRun prints the plan and kills nothing.
#
# Usage:
#   powershell -File bin/loops/agent-reaper.ps1 -DryRun     # show what would die
#   powershell -File bin/loops/agent-reaper.ps1             # reap (5h default)
#   powershell -File bin/loops/agent-reaper.ps1 -MaxAgeHours 3
#
# ASCII-only (Windows PowerShell 5.1).
[CmdletBinding()]
param(
  # Normal ceiling. Slightly above the PT4H task limit so a legitimately
  # long-running agent is not cut off at exactly its deadline.
  [int]$MaxAgeHours = 5,

  # When commit charge is at or above this percent, the box is close to the
  # live-lock condition and we stop being generous.
  [int]$PressurePct = 88,

  # The ceiling that applies once PressurePct is breached. Deliberately NOT
  # lower than the PT4H task limit: under pressure we want to reclaim genuine
  # overruns faster, but an agent under 4h is still inside its allowed lifetime
  # and is probably doing real work. A 2h value was tested and rejected -- it
  # targeted five live agents aged 3.8-4.6h, which is exactly the "fix that
  # causes the outage" case.
  [int]$PressureMaxAgeHours = 4,

  [switch]$DryRun
)

$ErrorActionPreference = "Stop"

$sd = $PSScriptRoot
if (-not $sd) { $sd = Split-Path -Parent $MyInvocation.MyCommand.Path }
$RepoRoot = (Resolve-Path (Join-Path $sd '..\..')).Path
$LogDir   = Join-Path $RepoRoot "runtime\reaper"
if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir -Force | Out-Null }
$Log = Join-Path $LogDir ("reap-{0}.log" -f (Get-Date -Format "yyyy-MM-dd"))

function Write-Log($msg) {
  $line = "[{0}] {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $msg
  Write-Output $line
  Add-Content -Path $Log -Value $line -ErrorAction SilentlyContinue
}

# --- commit pressure ---------------------------------------------------------
function Get-CommitPct {
  try {
    $c = (New-Object System.Diagnostics.PerformanceCounter("Memory","Committed Bytes")).RawValue
    $l = (New-Object System.Diagnostics.PerformanceCounter("Memory","Commit Limit")).RawValue
    if ($l -le 0) { return -1 }
    return [math]::Round(100.0 * $c / $l, 1)
  } catch { return -1 }
}

function Get-AvailableMB {
  try { return (New-Object System.Diagnostics.PerformanceCounter("Memory","Available MBytes")).RawValue }
  catch { return -1 }
}

# --- own ancestor chain (never kill these) -----------------------------------
# Windows recycles PIDs, so a dead ancestor's slot can be reused by a live
# process and the naive parent walk loops forever (observed 2026-08-02: the
# chain logged 2352,1444,1324,1012 eight times until the depth cap). Two guards:
#   1. stop on a PID already seen -- breaks the cycle instead of padding to 32.
#   2. reject a "parent" created AFTER its child -- that slot was recycled and
#      the process sitting in it is an impostor, not our ancestor. Protecting it
#      would spare an unrelated agent; following it walks off into a stranger's
#      tree. Either way the chain ends here.
function Get-AncestorIds([int]$StartPid) {
  $ids  = @()
  $seen = @{}
  $cur  = $StartPid
  $childCreated = $null
  while ($cur -gt 0 -and $ids.Count -lt 32) {
    if ($seen.ContainsKey($cur)) { break }
    $p = Get-CimInstance Win32_Process -Filter "ProcessId=$cur" -ErrorAction SilentlyContinue
    if (-not $p) { break }
    $created = $p.CreationDate
    # Validate BEFORE trusting this pid, so an impostor is never protected.
    if ($null -ne $childCreated -and $null -ne $created -and $created -gt $childCreated) { break }
    $seen[$cur] = $true
    $ids += $cur
    if ($null -ne $created) { $childCreated = $created }
    $cur = [int]$p.ParentProcessId
  }
  return $ids
}

# Known fleet launchers. An interactive powershell will not match any of these.
$FleetMarkers = @(
  '\bin\agents\_runner.ps1',
  '\bin\agents\_autoresearch.ps1',
  '\bin\loops\agent-loop.ps1',
  '\bin\loops\goal-runner.ps1',
  '\bin\agents\reel-nightly.ps1'
)

$commitPct  = Get-CommitPct
$availMB    = Get-AvailableMB
$underPress = ($commitPct -ge $PressurePct)
$ageLimit   = $MaxAgeHours
if ($underPress -and $PressureMaxAgeHours -lt $ageLimit) { $ageLimit = $PressureMaxAgeHours }

Write-Log ("start: commit={0}% available={1}MB pressure={2} ageLimit={3}h dryRun={4}" -f `
  $commitPct, $availMB, $underPress, $ageLimit, [bool]$DryRun)

$protected = Get-AncestorIds -StartPid $PID
Write-Log ("protected chain: {0}" -f ($protected -join ','))

$cutoff = (Get-Date).AddHours(-$ageLimit)

# Snapshot every process's parent once, so we can tell which shells still have
# living children without an O(n^2) CIM query storm.
$cim = @{}
try {
  foreach ($p in (Get-CimInstance Win32_Process -ErrorAction Stop)) { $cim[[int]$p.ProcessId] = $p }
} catch {
  Write-Log "WARN: Win32_Process enumeration failed (box may be out of commit); continuing name/age-only"
}
$liveParents = @{}
foreach ($k in $cim.Keys) {
  $pp = [int]$cim[$k].ParentProcessId
  if ($pp -gt 0) { $liveParents[$pp] = $true }
}

$killed = 0
$freedMB = 0
$spared = 0

# NOTE: this updates the script-scoped counters directly rather than returning a
# value. Write-Log emits on the success stream, so anything this function
# "returned" would come back as an ARRAY (log line + value) and blow up the
# caller's `+=` with op_Addition. Caught by the -MaxAgeHours 0 dry run.
function Try-Kill($proc, [string]$why) {
  $mb = [math]::Round($proc.PagedMemorySize64 / 1MB, 0)
  $age = [math]::Round(((Get-Date) - $proc.StartTime).TotalHours, 1)
  if ($DryRun) {
    Write-Log ("  WOULD KILL {0,-7} {1,-11} age={2,5}h {3,6}MB  {4}" -f $proc.Id, $proc.ProcessName, $age, $mb, $why)
    $script:killed  = $script:killed + 1
    $script:freedMB = $script:freedMB + $mb
    return
  }
  try {
    Stop-Process -Id $proc.Id -Force -ErrorAction Stop
    Write-Log ("  killed {0,-7} {1,-11} age={2,5}h {3,6}MB  {4}" -f $proc.Id, $proc.ProcessName, $age, $mb, $why)
    $script:killed  = $script:killed + 1
    $script:freedMB = $script:freedMB + $mb
  } catch {
    Write-Log ("  FAILED {0}: {1}" -f $proc.Id, $_.Exception.Message)
  }
}

# Interactive sessions by pid, from Claude Code's own registry. A file we cannot
# read is treated as interactive: sparing a stranded agent costs RAM for an
# hour, killing a human thread costs the thread.
$SessionsDir = Join-Path $env:USERPROFILE ".claude\sessions"
function Test-Interactive([int]$ProcId) {
  $f = Join-Path $SessionsDir ("{0}.json" -f $ProcId)
  if (-not (Test-Path $f)) { return $false }
  try { $s = Get-Content $f -Raw -ErrorAction Stop | ConvertFrom-Json } catch { return $true }
  return ($s.kind -eq "interactive")
}

# An OS seat by its command line (see the header). Split and quote-strip the
# same way keeper._argv does, so the two never disagree on what a seat is.
function Test-SeatCmd([string]$Cmd) {
  if (-not $Cmd) { return $false }
  $a = @($Cmd -split '\s+' | ForEach-Object { $_.Trim('"') })
  if (($a -contains '-p') -or ($a -contains '--print')) { return $false }
  return (($a -contains '--agent') -and ($a -contains '--name'))
}

# --- pass 1: stranded claude processes ---------------------------------------
foreach ($p in @(Get-Process claude -ErrorAction SilentlyContinue)) {
  if ($protected -contains $p.Id) { $spared++; continue }
  if (Test-Interactive $p.Id) { $spared++; continue }
  $ci = $cim[[int]$p.Id]
  if ($ci -and (Test-SeatCmd ([string]$ci.CommandLine))) { $spared++; continue }
  $start = $null
  try { $start = $p.StartTime } catch { $spared++; continue }   # access denied / already gone
  if ($start -gt $cutoff) { $spared++; continue }
  Try-Kill $p ("claude older than {0}h" -f $ageLimit)
}

# --- pass 2: orphaned fleet shells (only those with no living child) ---------
foreach ($p in @(Get-Process powershell -ErrorAction SilentlyContinue)) {
  if ($protected -contains $p.Id) { $spared++; continue }
  $start = $null
  try { $start = $p.StartTime } catch { $spared++; continue }
  if ($start -gt $cutoff) { $spared++; continue }

  $ci = $cim[[int]$p.Id]
  if (-not $ci -or -not $ci.CommandLine) { $spared++; continue }
  $cl = $ci.CommandLine
  $isFleet = $false
  foreach ($m in $FleetMarkers) { if ($cl -like ("*" + $m + "*")) { $isFleet = $true; break } }
  if (-not $isFleet) { $spared++; continue }

  # Still supervising something? Leave it alone -- killing it would orphan a
  # child that may be doing real work.
  if ($liveParents.ContainsKey([int]$p.Id)) { $spared++; continue }

  Try-Kill $p ("orphaned fleet shell older than {0}h" -f $ageLimit)
}

Start-Sleep -Seconds 2
$afterPct = Get-CommitPct
$afterMB  = Get-AvailableMB

Write-Log ("done: killed={0} freed~{1}MB spared={2} commit {3}%->{4}% available {5}MB->{6}MB" -f `
  $killed, $freedMB, $spared, $commitPct, $afterPct, $availMB, $afterMB)

# Machine-readable line for loop-health / the cockpit.
$summary = [ordered]@{
  ts           = (Get-Date).ToString("s")
  killed       = $killed
  freedMB      = $freedMB
  spared       = $spared
  ageLimitHrs  = $ageLimit
  underPressure= $underPress
  commitBefore = $commitPct
  commitAfter  = $afterPct
  availBefore  = $availMB
  availAfter   = $afterMB
  dryRun       = [bool]$DryRun
}
$summary | ConvertTo-Json -Compress | Set-Content -Path (Join-Path $RepoRoot "runtime\reaper-last.json") -Encoding ASCII

Write-Output ("agent-reaper: killed {0} freed ~{1}MB commit {2}%->{3}%" -f $killed, $freedMB, $commitPct, $afterPct)
exit 0
