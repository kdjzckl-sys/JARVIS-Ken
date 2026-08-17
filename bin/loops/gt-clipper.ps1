# gt-clipper.ps1 - outcome resolver for the clipper decision lane. LEARNING-SPEC Phase 1.
#
# clipper has been RECORDING since 2026-08-15 and MEASURING nothing: 10 rows, 0
# resolved. A lane that only records is a lane that cannot teach - it sits below
# reflect-gt-decisions' floor forever and quietly reads as "covered" in gt-status.
# This closes the other half.
#
# THE JOIN. A clipping's source-id IS its wiki page's filename, so the artifact trail
# is a direct lookup with no fuzzy matching:
#   decision  -> areas/learning/clipper/performance.jsonl
#   result    -> JARVIS/wiki/pages/sources/<source-id>.md
#
# THE OUTCOME RULE. Only four states carry signal. Everything else stays pending,
# because a scored guess becomes a [GT] lesson that OVERRIDES judge-taste lessons -
# a wrong one is worse than none (same discipline as the dyno rule in LEARNING-SPEC).
#
#   skip|defer|flagged + a source page now exists  -> 0  OVERRULED.
#       clipper declined it and a human ingested it anyway. Unambiguous: nobody
#       hand-runs /ingest by accident.
#
#   ingest + no source page exists                 -> 0  OVERRULED (false-green).
#       The pass claimed INGESTED and nothing landed. This is the exact class that
#       marked four clippings ingested on 2026-08-14 while writing nothing, and it
#       is free to detect here.
#
#   ingest + page exists + cited by a LATER independent page -> 1  UPHELD.
#       See Test-CitedLater. The ingest writes its own entity/index/log links, so
#       "is it linked" is circular. A source page dated AFTER this one, or a
#       synthesis, naming this id is a different pass deciding it mattered.
#
#   defer|flagged + no page + the inbox line is gone -> 1  UPHELD.
#       Kenneth was nagged, reviewed it, and dropped it. A real human review event.
#
# TWO RULES DELIBERATELY REFUSED:
#   "skip + still no page after N days -> right" - SILENCE, not evidence. Kenneth may
#       never have looked at it. Charging clipper a win for a clipping nobody read
#       teaches it that skipping is free. This is the dyno "went silent" trap.
#   "ingest + page exists -> right" - CIRCULAR. clipper created that page; its
#       existence is caused by the verdict, not evidence about it.
#
# CONSEQUENCE, AND IT IS LOAD-BEARING: a `skip` can only ever be DISPROVEN here.
# There is no automatic path from a skip to a win, so the auto-measured population
# skews toward duds. Every auto-resolved row therefore carries
# outcome_source = "wiki-artifact-trail", and reflect-gt-decisions declares that to
# the reflector - otherwise it would learn "clipper skips too much" from a sampling
# artifact. The balancing signal is Kenneth answering the nag via gt-answer.ps1,
# which writes outcome_source = "kenneth".
#
# Read-only except for the in-place outcome stamp. Idempotent - safe on a tight cron.
# PS 5.1 / ASCII-only.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File gt-clipper.ps1 [-WhatIf]
[CmdletBinding()]
param(
  [switch]$WhatIf,
  [switch]$Quiet
)
$ErrorActionPreference = "Stop"

$RepoRoot  = (Resolve-Path "$PSScriptRoot\..\..").Path.TrimEnd('\')
. (Join-Path $PSScriptRoot "gt-write.ps1")

$Store     = Join-Path $RepoRoot "areas\learning\clipper\performance.jsonl"
$SourceDir = Join-Path $RepoRoot "JARVIS\wiki\pages\sources"
$SynthDir  = Join-Path $RepoRoot "JARVIS\wiki\pages\syntheses"
$InboxFile = Join-Path $RepoRoot "inbox.md"

function Say([string]$m) { if (-not $Quiet) { Write-Output $m } }

if (-not (Test-Path -LiteralPath $Store)) { Say "gt-clipper: no store yet - nothing to resolve."; exit 0 }

# --- 1. the wiki side of the join ------------------------------------------------
# One directory listing, not one Test-Path per row: the store grows without bound
# and the page set does not.
$pages = @{}
if (Test-Path -LiteralPath $SourceDir) {
  foreach ($f in (Get-ChildItem -LiteralPath $SourceDir -Filter '*.md' -File)) {
    $pages[[IO.Path]::GetFileNameWithoutExtension($f.Name)] = $f.FullName
  }
}

# Citation corpus = source pages + syntheses ONLY. Entity and concept pages are
# excluded on purpose: the ingest pass edits those itself, so a link from one is
# clipper marking its own homework.
$corpus = @()
foreach ($d in @($SourceDir, $SynthDir)) {
  if (Test-Path -LiteralPath $d) {
    foreach ($f in (Get-ChildItem -LiteralPath $d -Filter '*.md' -File)) {
      $corpus += [pscustomobject]@{
        Id   = [IO.Path]::GetFileNameWithoutExtension($f.Name)
        Path = $f.FullName
        Text = ""
      }
    }
  }
}

function Get-IdDate([string]$id) {
  if ($id -match '^(\d{4}-\d{2}-\d{2})') { return $Matches[1] }
  return ""
}

function Test-CitedLater([string]$id) {
  # Did an INDEPENDENT, LATER pass reach for this source?
  #
  # "Later" is decided by the citing page's own date prefix, not by file mtime: the
  # 2026-07-28 repo restore reset mtime across every tracked file, so mtime would
  # report the whole wiki as simultaneous. A synthesis (undated by convention)
  # always counts - it is written after the sources it pulls, never before.
  $mine = Get-IdDate $id
  foreach ($c in $corpus) {
    if ($c.Id -eq $id) { continue }
    $theirs = Get-IdDate $c.Id
    if ($theirs -and $mine -and ($theirs -le $mine)) { continue }
    if (-not $c.Text) {
      try { $c.Text = [System.IO.File]::ReadAllText($c.Path, (New-Object System.Text.UTF8Encoding($false))) }
      catch { $c.Text = " " ; continue }
    }
    if ($c.Text -and $c.Text.Contains($id)) { return $c.Id }
  }
  return $null
}

$inboxText = ""
if (Test-Path -LiteralPath $InboxFile) {
  try { $inboxText = [System.IO.File]::ReadAllText($InboxFile, (New-Object System.Text.UTF8Encoding($false))) } catch { $inboxText = "" }
}

# --- 2. walk the pending rows ----------------------------------------------------
$rows = @(Read-GtStore $Store)
if ($rows.Count -eq 0) { Say "gt-clipper: store is empty."; exit 0 }

$outcomes = @{}
$stillPending = 0
foreach ($r in $rows) {
  if ($null -ne $r.outcome_value) { continue }          # already measured; never re-judge
  $id  = [string]$r.id
  $dec = ([string]$r.decision).ToLowerInvariant()
  $hasPage = $pages.ContainsKey($id)

  if ($dec -eq 'ingest') {
    if (-not $hasPage) {
      $outcomes[$id] = @{ value = 0; note = "false-green: verdict was INGESTED but no source page exists at pages/sources/$id.md" }
      continue
    }
    $citer = Test-CitedLater $id
    if ($citer) {
      $outcomes[$id] = @{ value = 1; note = "ingested page was cited by a later independent page ($citer)" }
      continue
    }
    $stillPending++
    continue
  }

  # skip / defer / flagged
  if ($hasPage) {
    $outcomes[$id] = @{ value = 0; note = "clipper decided '$dec' but the clipping was ingested anyway - a human overruled it" }
    continue
  }
  if ($dec -eq 'defer' -or $dec -eq 'flagged') {
    # The watcher (or the ingest agent) wrote a [CLIP-DEFER]/[CLIP-REVIEW] line naming
    # this id. Its disappearance is Kenneth clearing inbox without ingesting = agreement.
    # An id that never had a line cannot be scored this way, hence the decision check.
    if ($inboxText -and -not $inboxText.Contains($id)) {
      $outcomes[$id] = @{ value = 1; note = "'$dec' was reviewed and dropped: inbox line cleared with no ingest" }
      continue
    }
  }
  $stillPending++
}

if ($outcomes.Count -eq 0) {
  Say ("gt-clipper: nothing resolvable yet ({0} row(s) still pending on the artifact trail)." -f $stillPending)
  Say "gt-clipper: skips cannot auto-resolve to a win by design - answer them with gt-answer.ps1."
  exit 0
}

# Stamp the proxy label on every row this script resolves, so the reflector is told
# its evidence is an artifact trail rather than Kenneth's judgment.
foreach ($k in @($outcomes.Keys)) { $outcomes[$k].note = "[wiki-artifact-trail] " + $outcomes[$k].note }

if ($WhatIf) {
  Say ("gt-clipper: WHATIF - would resolve {0} row(s):" -f $outcomes.Count)
  foreach ($k in $outcomes.Keys) { Say ("  {0} -> {1}  {2}" -f $k, $outcomes[$k].value, $outcomes[$k].note) }
  exit 0
}

$changed = Resolve-GtOutcome -Store $Store -Outcomes $outcomes

# Re-stamp outcome_source. Resolve-GtOutcome writes the shared fields only; the
# source label is this lane's own claim about evidence quality.
if ($changed -gt 0) {
  $lines = New-Object System.Collections.Generic.List[string]
  foreach ($r in (Read-GtStore $Store)) {
    if ($outcomes.ContainsKey([string]$r.id)) {
      if (-not $r.PSObject.Properties['outcome_source']) {
        $r | Add-Member -NotePropertyName outcome_source -NotePropertyValue "wiki-artifact-trail" -Force
      } else { $r.outcome_source = "wiki-artifact-trail" }
    }
    $lines.Add(($r | ConvertTo-Json -Compress -Depth 6)) | Out-Null
  }
  [System.IO.File]::WriteAllText($Store, (($lines -join "`r`n") + "`r`n"), (New-Object System.Text.UTF8Encoding($false)))
}

$problems = Test-GtStore $Store
if ($problems.Count -gt 0) {
  Write-Error ("gt-clipper: store invariants BROKEN after write:`n  " + ($problems -join "`n  "))
  exit 1
}

Say ("gt-clipper: resolved {0} row(s); {1} still pending." -f $changed, $stillPending)
foreach ($k in $outcomes.Keys) { Say ("  {0} -> {1}" -f $k, $outcomes[$k].value) }
exit 0
