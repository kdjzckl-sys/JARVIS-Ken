# curate.ps1 - applies reflector DELTAS to a lessons ledger. LEARNING-SPEC Phase 2.
#
# The reflector no longer hands back "here is the list now". It hands back itemized
# claims against ids, and this applies them and then runs deterministic retirement.
#
# WHY THIS SPENDS NO TOKENS. LEARNING-SPEC's cost model budgets a Haiku call for the
# curator (mechanical merge). It does not need one. Applying ADD/REINFORCE/CONTRADICT/
# RETIRE to a parsed ledger is string handling with a total order over the outcomes -
# there is no judgment left in it once the reflector has named the target id. Per
# CLAUDE.md Sec.8 the cheapest route in the catalog is the one that needs no LLM, and
# it is checked FIRST. So Phase 2's marginal cost is one Sonnet reflector call, not
# two calls: ~$0.02-0.04, not the $0.05-0.10 estimated.
#
# The judgment that IS real - "is this new lesson actually a restatement of les-00003?"
# - stays with the reflector, which is already reading both the evidence and the
# ledger. Splitting it into a second model would make a cheaper model re-derive
# context the expensive one already had.
#
# DELTA FORMAT (one op per line, pipe-delimited, order-independent):
#   ADD        | <lesson text>
#   REINFORCE  | les-00003 | <why the evidence supports it again>
#   CONTRADICT | les-00003 | <what the evidence says instead>
#   RETIRE     | les-00003 | <why it should stop constraining runs>
#
# -FromGt marks the deltas as coming from ground truth. That is what lets a
# CONTRADICT retire a judge-taste lesson outright, which is the [GT] precedence the
# ledger headers have claimed in prose for months.
#
# FAIL-SAFE, like every other script in this layer: an unparseable op is skipped with
# a message, never fatal, and a run that applies nothing writes nothing.
#
# PS 5.1 / ASCII-only.
#
#   curate.ps1 -Ledger bin\loops\lessons\bmw-sourcing.md -DeltaFile ops.txt -FromGt
#   curate.ps1 -Ledger ... -Delta "REINFORCE | les-00001 | held again on 900 rows"
#   curate.ps1 -Ledger ... -RetireOnly          # just run retirement, no deltas
[CmdletBinding()]
param(
  [Parameter(Mandatory=$true)][string]$Ledger,
  [string]$DeltaFile = "",
  [string[]]$Delta   = @(),
  [switch]$FromGt,
  [switch]$RetireOnly,
  [switch]$WhatIf,
  [int]$Cap         = 12,
  [int]$StaleDays   = 90,
  [int]$MaxAddChars = 750,
  [string]$Fingerprint = ""
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "lib\ledger-lib.ps1")

$today = Get-Date -Format 'yyyy-MM-dd'
$led   = Read-Ledger $Ledger
[void](Set-LedgerIds $led)

$ops = @()
if ($DeltaFile) {
  if (-not (Test-Path -LiteralPath $DeltaFile)) { Write-Error "curate: no delta file at $DeltaFile"; exit 1 }
  $ops += @(Get-Content -LiteralPath $DeltaFile -Encoding UTF8)
}
$ops += @($Delta)

$applied = @(); $skipped = @()
if (-not $RetireOnly) {
  foreach ($raw in $ops) {
    $line = ([string]$raw).Trim()
    if (-not $line -or $line.StartsWith('#')) { continue }
    $parts = $line -split '\|'
    $verb  = $parts[0].Trim().ToUpperInvariant()
    if ($verb -notin @('ADD','REINFORCE','CONTRADICT','RETIRE')) { $skipped += "unknown op: $line"; continue }

    if ($verb -eq 'ADD') {
      if ($parts.Count -lt 2) { $skipped += "ADD with no text"; continue }
      $text = ($parts[1..($parts.Count-1)] -join '|').Trim()
      # Same shape gate the reflector already enforces: a header line, a run-on, or a
      # fragment in a [GT] ledger OVERRIDES a good judge-taste lesson, so no lesson
      # beats a mangled one.
      if ($text.Length -lt 25)      { $skipped += "ADD too short: $text"; continue }
      # Same calibration as reflect.ps1 -MaxLessonChars: measured p90 across the 24 real
      # lessons on file is 559 and max is 654, because a content lesson carries an
      # "Evidence:" clause. A 400 cap here would silently drop good ADDs handed over by
      # a reflector that had already accepted them - two different caps on one pipeline
      # is how a lesson vanishes with no message anywhere.
      if ($text.Length -gt $MaxAddChars) { $skipped += ("ADD too long ({0} chars > {1})" -f $text.Length, $MaxAddChars); continue }
      if ($text -match ':\s*$')     { $skipped += ("ADD is a header, not a lesson: ...'" + $text.Substring(0,[Math]::Min(90,$text.Length)) + "'"); continue }
      # TRAILING CLOSERS COUNT AS SENTENCE END. A lesson that finishes on quoted copy -
      # ...pair it with "we design systems that structure them into a pipeline." - ends in
      # a double quote, and the bare [.!?]$ form rejected it. That is a good lesson thrown
      # away by punctuation, and these lessons quote the artifact constantly because the
      # rubric asks them to cite the tell. Observed live on the first content-lane run.
      if ($text -notmatch '[.!?]["'')\]]*\s*$') {
        $snip = $text.Substring(0, [Math]::Min(90, $text.Length))
        $skipped += "ADD is not a complete statement: ...'$snip'"
        continue
      }
      $r = Invoke-LedgerDelta -Ledger $led -Op ADD -Text $text -FromGt:$FromGt -Today $today
      if ($r.Applied) { $applied += $r.Message } else { $skipped += $r.Message }
      continue
    }

    if ($parts.Count -lt 2) { $skipped += "$verb with no target id"; continue }
    $target = $parts[1].Trim()
    $note   = if ($parts.Count -ge 3) { ($parts[2..($parts.Count-1)] -join '|').Trim() } else { "" }
    $r = Invoke-LedgerDelta -Ledger $led -Op $verb -TargetId $target -Note $note -FromGt:$FromGt -Today $today
    if ($r.Applied) { $applied += $r.Message } else { $skipped += $r.Message }
  }
}

$retired = @(Invoke-LedgerRetirement -Ledger $led -Cap $Cap -StaleDays $StaleDays -Today $today)
if ($Fingerprint) { $led.Fingerprint = $Fingerprint }

if ($applied.Count -eq 0 -and $retired.Count -eq 0 -and -not $Fingerprint) {
  Write-Output ("curate[{0}]: no-op ({1} delta(s) skipped)." -f (Split-Path $Ledger -Leaf), $skipped.Count)
  foreach ($s in $skipped) { Write-Output "  skipped: $s" }
  exit 0
}

if ($WhatIf) {
  Write-Output ("curate[{0}]: WHATIF" -f (Split-Path $Ledger -Leaf))
  foreach ($a in $applied) { Write-Output "  $a" }
  foreach ($r in $retired) { Write-Output ("  RETIRED: {0} - {1}" -f $r.Id, $r.RetiredReason) }
  foreach ($s in $skipped) { Write-Output "  skipped: $s" }
  exit 0
}

Write-Ledger -Path $Ledger -Ledger $led
Write-Output ("curate[{0}]: {1} applied, {2} retired, {3} skipped ({4} active)" -f `
  (Split-Path $Ledger -Leaf), $applied.Count, $retired.Count, $skipped.Count, $led.Active.Count)
foreach ($a in $applied) { Write-Output "  $a" }
foreach ($r in $retired) { Write-Output ("  RETIRED: {0} - {1}" -f $r.Id, $r.RetiredReason) }
foreach ($s in $skipped) { Write-Output "  skipped: $s" }
exit 0
