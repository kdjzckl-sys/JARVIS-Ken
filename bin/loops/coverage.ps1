# coverage.ps1 - which loops actually learn, and which have a written reason not to.
# LEARNING-SPEC Phase 3a, acceptance item 2.
#
# The failure this exists to catch is a four-layer learning stack that LOOKS complete
# and is receiving nothing. gt-status answers "is the signal flowing" per store. This
# answers the question above it: does every production loop have the three parts at
# all - a rubric to score it, a ledger to remember, a store to learn from - and if
# not, has somebody written down WHY.
#
# "No reason on file" is the finding. An exemption is fine; an unexamined gap is not.
# Reasons live in COVERAGE.md, one `### <loop-or-agent>` section each, so the reason
# is git-versioned next to the code and reviewable rather than living in somebody's
# head. -Strict exits 1 on any unexplained gap, so a cron can enforce it.
#
# Pure read. No LLM, no writes.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File coverage.ps1 [-Markdown] [-Strict]
[CmdletBinding()]
param([switch]$Markdown, [switch]$Strict)
$ErrorActionPreference = "Stop"

$RepoRoot   = (Resolve-Path "$PSScriptRoot\..\..").Path.TrimEnd('\')
$ConfigDir  = Join-Path $PSScriptRoot "configs"
$RubricDir  = Join-Path $PSScriptRoot "rubrics"
$LessonDir  = Join-Path $PSScriptRoot "lessons"
$ReasonFile = Join-Path $PSScriptRoot "COVERAGE.md"
$AreasDir   = Join-Path $RepoRoot "areas"

# --- what exists --------------------------------------------------------------
$rubrics = @{}
if (Test-Path $RubricDir) { foreach ($f in (Get-ChildItem $RubricDir -Filter '*.rubric.json' -File)) { $rubrics[$f.Name] = $f.FullName } }

$ledgers = @{}
if (Test-Path $LessonDir) {
  foreach ($f in (Get-ChildItem $LessonDir -Filter '*.md' -File)) {
    # A ledger belongs to whatever agent name prefixes it: aston-content.md -> aston.
    $ledgers[$f.BaseName] = $f.FullName
  }
}

# [MKT] tier (2026-10-08): how many market-evidence lessons each ledger carries. A
# lesson line is `- [les-N] ... seen=YYYY-MM-DD [MKT] ...`; counted from active lines only.
$mktCount = @{}
foreach ($k in @($ledgers.Keys)) {
  $n = 0; $inRetired = $false
  foreach ($ln in (Get-Content -LiteralPath $ledgers[$k] -Encoding UTF8)) {
    if ($ln.Trim() -eq '## Retired') { $inRetired = $true; continue }
    if (-not $inRetired -and $ln -match '^-\s+\[les-\d+\][^\[]*seen=\d{4}-\d{2}-\d{2}\s+\[MKT\]') { $n++ }
  }
  $mktCount[$k] = $n
}

$stores = @{}
foreach ($f in (Get-ChildItem -LiteralPath $AreasDir -Filter 'performance.jsonl' -File -Recurse -ErrorAction SilentlyContinue)) {
  $lane = Split-Path (Split-Path $f.FullName -Parent) -Leaf
  $rows = 0
  try { $rows = @(Get-Content -LiteralPath $f.FullName -Encoding UTF8 | Where-Object { $_.Trim() }).Count } catch {}
  $stores[$lane] = $rows
}

# --- written reasons ----------------------------------------------------------
$reasons = @{}
if (Test-Path $ReasonFile) {
  $key = $null
  foreach ($ln in (Get-Content -LiteralPath $ReasonFile -Encoding UTF8)) {
    if ($ln -match '^###\s+(.+?)\s*$') { $key = $Matches[1].Trim().ToLowerInvariant(); $reasons[$key] = @(); continue }
    if ($key -and $ln.Trim()) { $reasons[$key] += $ln.Trim() }
  }
}

function Get-Reason([string]$name) {
  $k = $name.ToLowerInvariant()
  if ($reasons.ContainsKey($k) -and $reasons[$k].Count -gt 0) { return ($reasons[$k] -join ' ') }
  return $null
}

# --- walk the production loops -------------------------------------------------
$report = @()
foreach ($c in (Get-ChildItem -LiteralPath $ConfigDir -Filter '*.loop.json' -File | Sort-Object Name)) {
  $agent = ""
  try {
    $json = [System.IO.File]::ReadAllText($c.FullName) -replace "^\xEF\xBB\xBF",""
    $agent = [string](($json | ConvertFrom-Json).agent)
  } catch { }
  $loop = $c.BaseName -replace '\.loop$',''

  # RUBRIC REUSE. EVAL-STANDARD.md names these shares and reflect-all.ps1 lane 1c now
  # wires them; without the map, coverage reports "no rubric" for an agent that is being
  # scored every night, and a report that contradicts what the fleet does gets ignored.
  $rubricAlias = @{
    mercedes = "research-quality.rubric.json"; bugatti = "research-quality.rubric.json"
    spotter  = "research-quality.rubric.json"; vision  = "research-quality.rubric.json"
    ford     = "research-quality.rubric.json"
    midas    = "ferrari-content.rubric.json";  pagani  = "ferrari-content.rubric.json"
  }
  $hasRubric = @($rubrics.Keys | Where-Object { $_ -like "$agent-*" -or $_ -like "$loop*" }).Count -gt 0
  if (-not $hasRubric -and $rubricAlias.ContainsKey($agent)) { $hasRubric = $rubrics.ContainsKey($rubricAlias[$agent]) }
  $hasLedger = @($ledgers.Keys | Where-Object { $_ -eq $loop -or $_ -like "$agent-*" -or $_ -eq $agent }).Count -gt 0
  # LANE ALIASES. A store is named for the SURFACE it records, not the agent that
  # writes it - aston's posts land in areas/content/auctus, ferrari's in
  # areas/content/altego. Without this map every content loop reads as "no store" and
  # the report cries gap on four lanes that are wired correctly, which is how a
  # coverage report gets ignored.
  $laneAlias = @{
    aston   = "auctus"
    ferrari = "altego"
    midas   = "altego"
    pagani  = "altego"
    ford    = "research"
    nissan  = "nissan"
  }
  $lane = if ($laneAlias.ContainsKey($agent)) { $laneAlias[$agent] } else { $agent }
  $storeRows = $null
  if ($lane -and $stores.ContainsKey($lane)) { $storeRows = $stores[$lane] }

  # THE READ SIDE. A ledger nobody reads is not coverage, it is a file.
  #
  # This column exists because that failure ran silently for months: on 2026-08-16, 10 of
  # 18 ledger paths named in loop promptTemplates pointed at files that did not exist,
  # and 11 real ledgers - bmw-sourcing.md among them, holding the only two [GT] lessons
  # in the repo - were referenced by nothing. Recording, reflecting and curating all
  # worked; the output went into files no agent ever opened. Nothing reported it, because
  # every other check in this layer measures the WRITE side.
  #
  # Read is satisfied two ways: agent-loop.ps1 inlines a resolved ledger for looped runs,
  # and wire-lessons.ps1 puts a prefix pointer in the agent definition for the dispatch
  # path. Either counts; both is normal.
  $agentFile = Join-Path $RepoRoot (".claude\agents\{0}.md" -f $agent)
  $hasRead = $false
  if ($agent -and (Test-Path -LiteralPath $agentFile)) {
    $hasRead = (Get-Content -LiteralPath $agentFile -Raw) -match '<!--\s*lessons-wired\s*-->'
  }
  if (-not $hasRead -and $hasLedger) {
    # agent-loop.ps1 resolves by agent prefix or goal slug; mirror that here.
    $hasRead = @($ledgers.Keys | Where-Object { $_ -like "$agent*" -or $_ -eq $loop }).Count -gt 0
  }

  $missing = @()
  if (-not $hasRubric)      { $missing += "rubric" }
  if (-not $hasLedger)      { $missing += "ledger" }
  if ($hasLedger -and -not $hasRead) { $missing += "UNREAD-LEDGER" }
  if ($null -eq $storeRows) { $missing += "store" } elseif ($storeRows -eq 0) { $missing += "store(empty)" }

  $reason = Get-Reason $loop
  if (-not $reason -and $agent) { $reason = Get-Reason $agent }

  $mkt = 0
  foreach ($k in @($ledgers.Keys | Where-Object { $_ -like "$agent*" -or $_ -eq $loop })) { $mkt += $mktCount[$k] }

  $report += [pscustomobject]@{
    Loop    = $loop
    Agent   = $agent
    Lane    = $lane
    Rubric  = $hasRubric
    Ledger  = $hasLedger
    Read    = $hasRead
    Mkt     = $mkt
    Rows    = $storeRows
    Missing = $missing
    Reason  = $reason
    Gap     = ($missing.Count -gt 0 -and -not $reason)
  }
}

$gaps = @($report | Where-Object { $_.Gap })
$full = @($report | Where-Object { $_.Missing.Count -eq 0 })

# --- the [MKT] market-evidence lanes (2026-10-08) --------------------------------
# A lab that stops feeding must be VISIBLE, not silently fossilise in the ledgers. The
# lab outputs are read for their date only (no parse, no model); the bridge's own report
# carries the held-for-Kenneth count.
$mktLabs = @(); $mktHeld = $null; $mktTotal = 0
$mktCfgPath = Join-Path $PSScriptRoot "mkt\mkt-bridge.json"
if (Test-Path -LiteralPath $mktCfgPath) {
  try {
    $mktCfg = ([System.IO.File]::ReadAllText($mktCfgPath) -replace "^\xEF\xBB\xBF","") | ConvertFrom-Json
    $staleDays = if ($mktCfg.lab_stale_days) { [int]$mktCfg.lab_stale_days } else { 30 }
    foreach ($s in $mktCfg.sources) {
      $p = Join-Path $RepoRoot ($s.path -replace '/','\')
      $age = $null
      if (Test-Path -LiteralPath $p) { $age = [int]((Get-Date) - (Get-Item -LiteralPath $p).LastWriteTime).TotalDays }
      $mktLabs += [pscustomobject]@{ Lab = $s.lab; Path = $s.path; Age = $age
        State = $(if ($null -eq $age) { "MISSING" } elseif ($age -gt $staleDays) { "STALE (>$staleDays d)" } else { "fresh" }) }
    }
  } catch { }
  $mktTotal = 0; foreach ($k in $mktCount.Keys) { $mktTotal += $mktCount[$k] }
  $rep = Join-Path $PSScriptRoot "mkt\REPORT.md"
  if (Test-Path -LiteralPath $rep) {
    $m = Select-String -LiteralPath $rep -Pattern '^## Held for Kenneth \((\d+)\)' | Select-Object -First 1
    if ($m) { $mktHeld = [int]$m.Matches[0].Groups[1].Value }
  }
}
$mktLedgers = @($mktCount.Keys | Where-Object { $mktCount[$_] -gt 0 } | Sort-Object)
$gtStatus = @()
$gtFile = Join-Path $PSScriptRoot "mkt\gt\STATUS.md"
if (Test-Path -LiteralPath $gtFile) {
  $cur = ""; $gtState = [ordered]@{}
  foreach ($ln in (Get-Content -LiteralPath $gtFile -Encoding UTF8)) {
    if ($ln -match '^## (\w+) ->') { $cur = $Matches[1]; $gtState[$cur] = @(); continue }
    if ($cur -and $ln -match '^- capture: (.+)$') { $gtState[$cur] += ("capture " + ($Matches[1] -split ' - |;')[0].Trim()) }
    if ($cur -and $ln -match '^- blocked: (.+)$') { $gtState[$cur] += "BLOCKED (no persisted ?via= readout)" }
    if ($cur -and $ln -match '^- measured: (\d+)')   { $gtState[$cur] += ("{0} measured" -f $Matches[1]) }
  }
  foreach ($k in $gtState.Keys) { $gtStatus += ("{0}: {1}" -f $k, ($gtState[$k] -join ', ')) }
}

if ($Markdown) {
  Write-Output ("- **Learning coverage:** {0}/{1} production loop(s) have rubric + ledger + non-empty store; {2} unexplained gap(s)." -f `
    $full.Count, $report.Count, $gaps.Count)
  foreach ($g in ($gaps | Select-Object -First 5)) {
    Write-Output ("  - ``{0}`` ({1}) missing: {2} - no reason on file in COVERAGE.md" -f $g.Loop, $g.Agent, ($g.Missing -join ', '))
  }
  if ($mktLabs.Count -gt 0) {
    $bad = @($mktLabs | Where-Object { $_.State -ne 'fresh' } | ForEach-Object { "{0} {1}" -f $_.Lab, $_.State })
    Write-Output ("- **Market evidence [MKT]:** {0} lesson(s) in {1} ledger(s) from {2} lab(s){3}{4}. Report: ``bin/loops/mkt/REPORT.md``." -f `
      $mktTotal, $mktLedgers.Count, $mktLabs.Count, `
      $(if ($null -ne $mktHeld -and $mktHeld -gt 0) { "; **$mktHeld market rule(s) held for Kenneth** (conflict with a standing preference)" } else { "" }), `
      $(if ($bad.Count -gt 0) { "; " + ($bad -join ', ') } else { "" }))
  }
  if ($gtStatus.Count -gt 0) { Write-Output ("- **Own-outcome [GT] adapters:** " + ($gtStatus -join '; ') + ". ``bin/loops/mkt/gt/STATUS.md``") }
  if ($Strict -and $gaps.Count -gt 0) { exit 1 }
  exit 0
}

Write-Output ("coverage: {0} production loop(s); {1} fully covered; {2} unexplained gap(s)" -f $report.Count, $full.Count, $gaps.Count)
Write-Output ""
Write-Output ("{0,-26} {1,-16} {2,-7} {3,-7} {4,-6} {5,-4} {6,-6}  {7}" -f "LOOP","AGENT","RUBRIC","LEDGER","READ","MKT","ROWS","STATUS")
foreach ($r in $report) {
  $rowTxt = if ($null -eq $r.Rows) { "-" } else { [string]$r.Rows }
  $status =
    if ($r.Missing.Count -eq 0) { "covered" }
    elseif ($r.Reason)          { "exempt: " + $r.Reason.Substring(0, [Math]::Min(60, $r.Reason.Length)) }
    else                        { "GAP (" + ($r.Missing -join ',') + ") - no reason on file" }
  Write-Output ("{0,-26} {1,-16} {2,-7} {3,-7} {4,-6} {5,-4} {6,-6}  {7}" -f `
    $r.Loop, $r.Agent, $(if($r.Rubric){"yes"}else{"no"}), $(if($r.Ledger){"yes"}else{"no"}), `
    $(if($r.Read){"yes"}else{"NO"}), $(if($r.Mkt -gt 0){[string]$r.Mkt}else{"-"}), $rowTxt, $status)
}

if ($mktLabs.Count -gt 0) {
  Write-Output ""
  Write-Output ("Market-evidence lanes ([MKT], bin/loops/reflect-mkt.ps1): {0} lesson(s) active{1}" -f $mktTotal, `
    $(if ($null -ne $mktHeld) { "; $mktHeld held for Kenneth (bin/loops/mkt/REPORT.md)" } else { "" }))
  foreach ($l in $mktLabs) { Write-Output ("  {0,-20} {1,-48} {2}" -f $l.Lab, $l.Path, $(if ($null -eq $l.Age) { $l.State } else { "{0}, output {1}d old" -f $l.State, $l.Age })) }
  foreach ($k in $mktLedgers) { Write-Output ("  ledger {0,-28} {1} [MKT]" -f "$k.md", $mktCount[$k]) }
  foreach ($g in $gtStatus) { Write-Output ("  [GT] adapter {0}" -f $g) }
}

# Lanes that learn but are not a loop config - they are still coverage, and leaving
# them out would understate the layer.
$loopLanes = @($report | ForEach-Object { $_.Lane })
$extra = @($stores.Keys | Where-Object { $loopLanes -notcontains $_ } | Sort-Object)
if ($extra.Count -gt 0) {
  Write-Output ""
  Write-Output "Learning lanes outside configs/ (store exists, no loop config):"
  foreach ($e in $extra) { Write-Output ("  {0,-16} {1,6} row(s)" -f $e, $stores[$e]) }
}

if ($gaps.Count -gt 0) {
  Write-Output ""
  Write-Output ("{0} loop(s) have an unexplained gap. Write a `### <loop>` section in bin/loops/COVERAGE.md" -f $gaps.Count)
  Write-Output "explaining why, or wire the missing piece. An exemption is fine; an unexamined gap is not."
  if ($Strict) { exit 1 }
}
exit 0
