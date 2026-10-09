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
#   REVISE     | les-00003 | <the same lesson's full new text>   (same tier only)
#
# SOURCE TIER. -FromGt marks the deltas as ground truth ([GT], our own outcomes);
# -FromMkt marks them as gated market-lab evidence ([MKT], reflect-mkt.ps1 only); no
# flag is judge-taste. Precedence [GT] > [MKT] > judge-taste is enforced in
# ledger-lib's Invoke-LedgerDelta: a higher-tier CONTRADICT retires a lower-tier lesson
# outright; a lower tier can never CONTRADICT, RETIRE or REVISE a higher one. So an
# [MKT] CONTRADICT may retire a judge-taste lesson but never a [GT] one, and a [GT]
# CONTRADICT retires an [MKT] one. -MktMax is the [MKT] slot budget per ledger.
#
# FAIL-SAFE, like every other script in this layer: an unparseable op is skipped with
# a message, never fatal, and a run that applies nothing writes nothing.
#
# PS 5.1 / ASCII-only.
#
#   curate.ps1 -Ledger bin\loops\lessons\bmw-sourcing.md -DeltaFile ops.txt -FromGt
#   curate.ps1 -Ledger ... -DeltaFile ops.txt -FromMkt -MktFingerprint <sha>
#   curate.ps1 -Ledger ... -Delta "REINFORCE | les-00001 | held again on 900 rows"
#   curate.ps1 -Ledger ... -RetireOnly          # just run retirement, no deltas
[CmdletBinding()]
param(
  [Parameter(Mandatory=$true)][string]$Ledger,
  [string]$DeltaFile = "",
  [string[]]$Delta   = @(),
  [switch]$FromGt,
  [switch]$FromMkt,
  [switch]$RetireOnly,
  [switch]$WhatIf,
  [int]$Cap         = 12,
  [int]$MktMax      = 4,
  [int]$StaleDays   = 90,
  [int]$MaxAddChars = 750,
  [string]$Fingerprint = "",
  [string]$MktFingerprint = ""
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "lib\ledger-lib.ps1")
if ($FromGt -and $FromMkt) { Write-Error "curate: a delta batch has ONE source tier - pass -FromGt or -FromMkt, not both"; exit 1 }

$today = Get-Date -Format 'yyyy-MM-dd'
$led   = Read-Ledger $Ledger
[void](Set-LedgerIds $led)

function Test-LessonShape([string]$text, [string]$verb) {
  # Returns "" when the text may become a lesson, else the reason it may not. Shared by
  # ADD and REVISE: a revision that turns a good lesson into a fragment is the same harm.
  if ($text.Length -lt 25)      { return "$verb too short: $text" }
  # Same calibration as reflect.ps1 -MaxLessonChars: measured p90 across the 24 real
  # lessons on file is 559 and max is 654, because a content lesson carries an
  # "Evidence:" clause. A 400 cap here would silently drop good ADDs handed over by
  # a reflector that had already accepted them - two different caps on one pipeline
  # is how a lesson vanishes with no message anywhere.
  if ($text.Length -gt $MaxAddChars) { return ("{0} too long ({1} chars > {2})" -f $verb, $text.Length, $MaxAddChars) }
  if ($text -match ':\s*$')     { return ("$verb is a header, not a lesson: ...'" + $text.Substring(0,[Math]::Min(90,$text.Length)) + "'") }
  # CLI / API TEXT IS NOT A LESSON. 2026-09-04 a reflector run hit the monthly spend cap
  # and "You've hit your monthly spend limit ... resets 2:20pm" landed in aston's ledger
  # as les-00012, read as a HARD CONSTRAINT for a month. reflect.ps1's filter only
  # anchored on a leading "error"/"rate limit". This is the single writer, so the
  # backstop lives here too. Phrasings are the CLI's own, deliberately narrow: an
  # engineering ledger may legitimately teach "back off on a rate limit".
  if ($text -match "(?i)(hit your (monthly )?(spend|usage) limit|session limit resets|claude\.ai/settings/usage|credit balance is too low|reached max turns)") {
    return ("$verb looks like CLI/API error text, not a lesson: ...'" + $text.Substring(0,[Math]::Min(90,$text.Length)) + "'")
  }
  # TRAILING CLOSERS COUNT AS SENTENCE END. A lesson that finishes on quoted copy -
  # ...pair it with "we design systems that structure them into a pipeline." - ends in
  # a double quote, and the bare [.!?]$ form rejected it. That is a good lesson thrown
  # away by punctuation, and these lessons quote the artifact constantly because the
  # rubric asks them to cite the tell. Observed live on the first content-lane run.
  if ($text -notmatch '[.!?]["'')\]]*\s*$') {
    return ("$verb is not a complete statement: ...'" + $text.Substring(0, [Math]::Min(90, $text.Length)) + "'")
  }
  return ""
}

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
    if ($verb -notin @('ADD','REINFORCE','CONTRADICT','RETIRE','REVISE')) { $skipped += "unknown op: $line"; continue }

    if ($verb -eq 'ADD') {
      if ($parts.Count -lt 2) { $skipped += "ADD with no text"; continue }
      $text = ($parts[1..($parts.Count-1)] -join '|').Trim()
      # Same shape gate the reflector already enforces: a header line, a run-on, or a
      # fragment in a [GT] ledger OVERRIDES a good judge-taste lesson, so no lesson
      # beats a mangled one.
      $bad = Test-LessonShape $text 'ADD'
      if ($bad) { $skipped += $bad; continue }
      $r = Invoke-LedgerDelta -Ledger $led -Op ADD -Text $text -FromGt:$FromGt -FromMkt:$FromMkt -MktMax $MktMax -Today $today
      if ($r.Applied) { $applied += $r.Message } else { $skipped += $r.Message }
      continue
    }

    if ($parts.Count -lt 2) { $skipped += "$verb with no target id"; continue }
    $target = $parts[1].Trim()
    $note   = if ($parts.Count -ge 3) { ($parts[2..($parts.Count-1)] -join '|').Trim() } else { "" }
    if ($verb -eq 'REVISE') {
      $bad = Test-LessonShape $note 'REVISE'
      if ($bad) { $skipped += $bad; continue }
      $r = Invoke-LedgerDelta -Ledger $led -Op REVISE -TargetId $target -Text $note -FromGt:$FromGt -FromMkt:$FromMkt -MktMax $MktMax -Today $today
    } else {
      $r = Invoke-LedgerDelta -Ledger $led -Op $verb -TargetId $target -Note $note -FromGt:$FromGt -FromMkt:$FromMkt -MktMax $MktMax -Today $today
    }
    if ($r.Applied) { $applied += $r.Message } else { $skipped += $r.Message }
  }
}

$retired = @(Invoke-LedgerRetirement -Ledger $led -Cap $Cap -StaleDays $StaleDays -Today $today)
if ($Fingerprint)    { $led.Fingerprint    = $Fingerprint }
if ($MktFingerprint) { $led.MktFingerprint = $MktFingerprint }
# The [MKT] tier explanation rides in the header of any ledger the bridge writes to.
$noted = $false
if ($FromMkt -and ($applied.Count -gt 0 -or $MktFingerprint)) { $noted = Add-LedgerMktNote -Ledger $led -MktMax $MktMax }

if ($applied.Count -eq 0 -and $retired.Count -eq 0 -and -not $Fingerprint -and -not $MktFingerprint) {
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
$mktNow = @($led.Active | Where-Object { $_.Mkt }).Count
Write-Output ("curate[{0}]: {1} applied, {2} retired, {3} skipped ({4} active, {5} [MKT]){6}" -f `
  (Split-Path $Ledger -Leaf), $applied.Count, $retired.Count, $skipped.Count, $led.Active.Count, $mktNow, `
  $(if ($noted) { "; [MKT] tier note added to header" } else { "" }))
foreach ($a in $applied) { Write-Output "  $a" }
foreach ($r in $retired) { Write-Output ("  RETIRED: {0} - {1}" -f $r.Id, $r.RetiredReason) }
foreach ($s in $skipped) { Write-Output "  skipped: $s" }
exit 0
