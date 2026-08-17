# gt-status.ps1 - fleet-wide ground-truth status. Phase 1 of LEARNING-SPEC.md.
#
# THE PROBLEM THIS SOLVES:
#   Every performance.jsonl in the repo was 0 bytes for 17 days (created 2026-07-28,
#   never written). The [GT] seam has now failed to fire TWICE. Both times it was
#   invisible: nothing in the fleet reports "your ground-truth store is empty", so
#   the lessons ledgers kept filling with judge-taste lessons and everything looked
#   green. A learning loop with no ground contact converges confidently on whatever
#   the rubric measures, whether or not that books calls.
#
#   This is the smoke detector. It reads every store, reports what is actually in
#   them, and says exactly how far each lane is from producing its first [GT] lesson.
#
# WHAT IT DOES (deterministic - NO LLM call, pure read, never writes):
#   1. Discovers every performance.jsonl under areas/ (new stores auto-appear -
#      no registry to update when a lane is wired).
#   2. Per store: rows, measured, pending outcome, oldest pending, days since last row.
#   3. Computes distance to reflect-gt.ps1's floor: it needs MinWinners (calls>0) AND
#      MinDuds (calls=0) measured rows - default 2 each - before it emits ANY lesson.
#   4. Flags NEVER-FIRED stores loudly. That is the failure this script exists for.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gt-status.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gt-status.ps1 -Markdown
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gt-status.ps1 -Strict
#
#   -Markdown  emit a brief-ready block (consumed by bin/agents/daily-brief.ps1)
#   -Strict    exit 1 if any store has never fired (for use as a check, not a gate)
#
# PS 5.1 / ASCII-only. Reads BOM-defensively (mirrors log-post.ps1 Read-Store).
[CmdletBinding()]
param(
  [string]$Root,                  # repo root; defaults to two levels up from bin/loops/
  [int]$StaleDays   = 3,          # a posted row older than this with no outcome is overdue
  [int]$MinWinners  = 2,          # must match reflect-gt.ps1 defaults
  [int]$MinDuds     = 2,
  [switch]$Markdown,
  [switch]$Strict
)
$ErrorActionPreference = "Stop"

if (-not $Root) { $Root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot) }
$AreasDir = Join-Path $Root "areas"

# --- read a JSONL store defensively (a BOM here is the deals.json wipe class) --
function Read-Store([string]$path) {
  $rows = @()
  if (-not (Test-Path -LiteralPath $path)) { return $rows }
  foreach ($ln in (Get-Content -LiteralPath $path -Encoding UTF8 -ErrorAction SilentlyContinue)) {
    $t = $ln -replace "^\xEF\xBB\xBF",""
    if ([string]::IsNullOrWhiteSpace($t)) { continue }
    try { $rows += ($t | ConvertFrom-Json) } catch { }
  }
  return $rows
}

# --- generic row accessors -----------------------------------------------------
# Content lanes (log-post.ps1) write {posted, hook, calls_booked}. Non-content lanes
# (clipper, bmw, dyno, ...) write {decided, title, outcome_value} because forcing a
# lead-verification or an ingest verdict into a field named "calls_booked" is exactly
# the semantic-drift bug that bit deals.json (channels.email holding a status word).
# Both shapes are read here; reflect-gt.ps1 keeps consuming the content shape only.
function Get-Outcome($row) {
  if ($null -ne $row.PSObject.Properties['outcome_value'] -and $null -ne $row.outcome_value) { return $row.outcome_value }
  if ($null -ne $row.PSObject.Properties['calls_booked']  -and $null -ne $row.calls_booked)  { return $row.calls_booked }
  return $null
}
function Get-RowDate($row) {
  if ($row.PSObject.Properties['posted']  -and $row.posted)  { return $row.posted }
  if ($row.PSObject.Properties['decided'] -and $row.decided) { return $row.decided }
  return $null
}
function Get-RowLabel($row) {
  if ($row.PSObject.Properties['hook']  -and $row.hook)  { return $row.hook }
  if ($row.PSObject.Properties['title'] -and $row.title) { return $row.title }
  return ""
}
# Who closes this row out. "auto" means another system artifact resolves it (dyno
# reads lambo's deals.json), so it must NEVER reach the nag: 859 lead verdicts
# Kenneth cannot hand-answer would bury the one line he can, and a nag that cannot
# be actioned is a nag he learns to skip. Absent field = "kenneth" so rows written
# before the field existed keep their old nagging behaviour.
function Get-Resolver($row) {
  if ($row.PSObject.Properties['resolver'] -and $row.resolver) { return [string]$row.resolver }
  return "kenneth"
}

function Parse-Date([string]$s) {
  $d = [datetime]::MinValue
  if ([string]::IsNullOrWhiteSpace($s)) { return $null }
  if ([datetime]::TryParseExact($s,'yyyy-MM-dd',[Globalization.CultureInfo]::InvariantCulture,[Globalization.DateTimeStyles]::None,[ref]$d)) { return $d }
  try { return [datetime]$s } catch { return $null }
}

# --- 1. discover every store ---------------------------------------------------
$stores = @()
if (Test-Path -LiteralPath $AreasDir) {
  $stores = @(Get-ChildItem -LiteralPath $AreasDir -Filter "performance.jsonl" -File -Recurse -ErrorAction SilentlyContinue |
              Sort-Object FullName)
}

if (-not $stores -or $stores.Count -eq 0) {
  if ($Markdown) { Write-Output '- **Ground truth:** no `performance.jsonl` store found under `areas/` - the [GT] seam is not wired.' }
  else { Write-Output "gt-status: no performance.jsonl found under $AreasDir" }
  if ($Strict) { exit 1 }
  exit 0
}

# --- 2. summarise each store ---------------------------------------------------
$now      = Get-Date
$cut      = $now.AddDays(-$StaleDays)
$report   = @()
$deadCnt  = 0
$overdue  = @()

foreach ($s in $stores) {
  $rel  = $s.FullName.Substring($Root.Length).TrimStart('\','/') -replace '\\','/'
  $lane = Split-Path (Split-Path $s.FullName -Parent) -Leaf
  $rows = @(Read-Store $s.FullName)

  $measured = @($rows | Where-Object { $null -ne (Get-Outcome $_) })
  $winners  = @($measured | Where-Object { [int](Get-Outcome $_) -gt 0 })
  $duds     = @($measured | Where-Object { [int](Get-Outcome $_) -eq 0 })
  $pending  = @($rows | Where-Object { $null -eq (Get-Outcome $_) })

  # oldest pending + latest activity, by the row's own posted date (never mtime -
  # the 2026-07-28 repo restore reset mtime across every tracked file).
  $oldestPending = $null
  $duePending    = @()
  $autoPending   = 0
  foreach ($p in $pending) {
    if ((Get-Resolver $p) -eq "auto") { $autoPending++; continue }
    $d = Parse-Date (Get-RowDate $p)
    if ($null -eq $d) { continue }
    if ($d -le $cut) { $duePending += $p }
    if ($null -eq $oldestPending -or $d -lt $oldestPending) { $oldestPending = $d }
  }
  $latest = $null
  foreach ($r in $rows) {
    $d = Parse-Date (Get-RowDate $r)
    if ($null -eq $d) { continue }
    if ($null -eq $latest -or $d -gt $latest) { $latest = $d }
  }

  $needW = [Math]::Max(0, $MinWinners - $winners.Count)
  $needD = [Math]::Max(0, $MinDuds    - $duds.Count)
  $ready = ($needW -eq 0 -and $needD -eq 0)

  if ($rows.Count -eq 0) { $deadCnt++ }
  foreach ($p in $duePending) {
    # Content rows (log-post.ps1 shape) are closed with log-post; a decided-shape row
    # is not, and printing the wrong command is worse than printing none - it trains
    # Kenneth that the nag's instructions do not work.
    $isContent = ($p.PSObject.Properties['posted'] -and $p.posted)
    $overdue += ([pscustomobject]@{
      lane=$lane; id=$p.id; posted=(Get-RowDate $p); kw=$p.cta_keyword
      label=(Get-RowLabel $p); content=$isContent })
  }

  $report += [pscustomobject]@{
    Lane      = $lane
    Path      = $rel
    Rows      = $rows.Count
    Measured  = $measured.Count
    Winners   = $winners.Count
    Duds      = $duds.Count
    Pending   = $pending.Count
    AutoPend  = $autoPending
    Overdue   = $duePending.Count
    NeedW     = $needW
    NeedD     = $needD
    Ready     = $ready
    LastRow   = $latest
    OldestPnd = $oldestPending
  }
}

$totalRows = ($report | Measure-Object -Property Rows -Sum).Sum
if ($null -eq $totalRows) { $totalRows = 0 }
$readyCnt  = @($report | Where-Object { $_.Ready }).Count

# --- 3. emit -------------------------------------------------------------------
if ($Markdown) {
  if ($totalRows -eq 0) {
    Write-Output ('- **Ground truth: NOT FIRING.** All {0} performance stores are empty. Every lesson in every ledger is judge-taste, not outcome-truth - the loops are optimizing against a rubric with zero feedback from reality. Fix: register the next posted piece with `log-post.ps1 register`.' -f $report.Count)
  } else {
    Write-Output ("- **Ground truth:** {0} row(s) across {1} store(s); {2} lane(s) can emit [GT] lessons." -f $totalRows, $report.Count, $readyCnt)
    if ($deadCnt -gt 0) {
      $deadNames = (@($report | Where-Object { $_.Rows -eq 0 } | ForEach-Object { $_.Lane }) -join ', ')
      Write-Output ("  - Never fired: {0}" -f $deadNames)
    }
  }
  if ($overdue.Count -gt 0) {
    Write-Output ("  - Outcome overdue ({0}, posted >= {1}d ago):" -f $overdue.Count, $StaleDays)
    foreach ($o in ($overdue | Select-Object -First 5)) {
      if ($o.content) {
        Write-Output ("    - ``{0}`` ({1}, posted {2}) -> ``log-post.ps1 outcome -Id {0} -Calls <n>``" -f $o.id, $o.lane, $o.posted)
      } else {
        # Name the answer verb. An overdue line with no reply button is the same
        # defect that kept these stores at 0 bytes: recording was possible, never easy.
        Write-Output ("    - ``{0}`` ({1}, decided {2}) {3} -> ``gt-answer.ps1 right|wrong -Id {0}``" -f $o.id, $o.lane, $o.posted, $o.label)
      }
    }
    if ($overdue.Count -gt 5) { Write-Output ("    - ...and {0} more (``gt-answer.ps1 list``)" -f ($overdue.Count - 5)) }
  }
  if ($Strict -and $deadCnt -gt 0) { exit 1 }
  exit 0
}

Write-Output ("gt-status: {0} store(s), {1} total row(s), {2} ready to emit [GT] lessons" -f $report.Count, $totalRows, $readyCnt)
Write-Output ""
Write-Output ("{0,-14} {1,5} {2,5} {3,4} {4,4} {5,5} {6,5} {7,5}  {8}" -f "LANE","ROWS","MEAS","WIN","DUD","PEND","AUTO","OVER","STATUS")
foreach ($r in $report) {
  if ($r.Rows -eq 0) {
    $status = "NEVER FIRED - store is empty"
  } elseif ($r.Ready) {
    $status = "ready"
  } else {
    $need = @()
    if ($r.NeedW -gt 0) { $need += ("+{0} winner(s)" -f $r.NeedW) }
    if ($r.NeedD -gt 0) { $need += ("+{0} dud(s)"    -f $r.NeedD) }
    $status = ("needs {0} to emit [GT]" -f ($need -join ", "))
  }
  Write-Output ("{0,-14} {1,5} {2,5} {3,4} {4,4} {5,5} {6,5} {7,5}  {8}" -f `
    $r.Lane, $r.Rows, $r.Measured, $r.Winners, $r.Duds, $r.Pending, $r.AutoPend, $r.Overdue, $status)
}

if ($totalRows -eq 0) {
  Write-Output ""
  Write-Output "SEAM NOT FIRING. Every store is empty, so reflect-gt.ps1 has never produced a"
  Write-Output "single [GT] lesson. Every lesson in every ledger is judge-taste. The loops are"
  Write-Output "optimizing against a rubric with no feedback from reality."
  Write-Output ""
  Write-Output "First row unblocks everything downstream:"
  Write-Output "  powershell -NoProfile -File bin\loops\log-post.ps1 register"
  Write-Output "  (or backfill real history: log-post.ps1 backfill -Id <id> -Posted <yyyy-MM-dd> -Draft <path> -Calls <n>)"
}

if ($overdue.Count -gt 0) {
  Write-Output ""
  Write-Output ("Outcome overdue ({0} row(s) posted >= {1}d ago with no outcome):" -f $overdue.Count, $StaleDays)
  foreach ($o in $overdue) {
    Write-Output ("  {0,-14} {1,-26} posted {2}  kw='{3}'" -f $o.lane, $o.id, $o.posted, $o.kw)
  }
  Write-Output "  log with:  log-post.ps1 outcome -Id <id> -Calls <n> [-Replies <n>]"
}

if ($Strict -and $deadCnt -gt 0) { exit 1 }
exit 0
