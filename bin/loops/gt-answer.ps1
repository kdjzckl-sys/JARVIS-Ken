# gt-answer.ps1 - the one-step answer path for ground-truth rows only Kenneth can judge.
# LEARNING-SPEC Phase 1, item 3 ("outcome nag, not outcome wait").
#
# WHY THIS EXISTS. gt-status already surfaces overdue rows in the morning brief, and
# daily-brief already prints them. There was no way to ANSWER one. A nag with no
# one-step answer is the same design defect that kept performance.jsonl at 0 bytes for
# months: the fix made recording possible rather than easy, so it never happened.
# Two manual steps days apart is not a discipline problem, it is a design defect -
# and so is a prompt with no reply button.
#
# It is lane-generic on purpose. clipper needs it today; lambo, hunter and every
# future kenneth-resolved lane need exactly the same verb, and a per-lane copy is how
# the store schema drifts (the reason gt-write.ps1 exists at all).
#
#   gt-answer.ps1 list                     # every pending row Kenneth owns, all lanes
#   gt-answer.ps1 list -Lane clipper       # one lane
#   gt-answer.ps1 right -Id <id-or-prefix> -Note "..."    # decision was UPHELD   (1)
#   gt-answer.ps1 wrong -Id <id-or-prefix> -Note "..."    # decision was OVERRULED (0)
#
# -Id accepts a unique prefix; an ambiguous one is refused rather than guessed,
# because stamping the wrong row writes a [GT] lesson from evidence about something
# else, and [GT] OVERRIDES judge-taste lessons.
#
# PS 5.1 / ASCII-only.
[CmdletBinding()]
param(
  [Parameter(Position=0)][ValidateSet("list","right","wrong")][string]$Action = "list",
  [string]$Id,
  [string]$Lane,
  [string]$Note = "",
  [int]$Top = 20
)
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path.TrimEnd('\')
. (Join-Path $PSScriptRoot "gt-write.ps1")
$LearnDir = Join-Path $RepoRoot "areas"

function Get-Stores {
  # Same discovery rule as gt-status: recursive scan, so a new lane appears with no
  # registry to update.
  param([string]$LaneFilter)
  $out = @()
  foreach ($f in (Get-ChildItem -LiteralPath $LearnDir -Filter 'performance.jsonl' -File -Recurse -ErrorAction SilentlyContinue)) {
    $lane = Split-Path (Split-Path $f.FullName -Parent) -Leaf
    if ($LaneFilter -and $lane -ne $LaneFilter) { continue }
    $out += [pscustomobject]@{ Lane = $lane; Path = $f.FullName }
  }
  return $out
}

function Get-Resolver($row) {
  # Absent field reads as 'kenneth' - rows written before `resolver` existed keep
  # their original behaviour rather than silently vanishing from the nag.
  if ($row.PSObject.Properties['resolver'] -and $row.resolver) { return [string]$row.resolver }
  return "kenneth"
}

# --- list ------------------------------------------------------------------------
if ($Action -eq "list") {
  $any = $false
  foreach ($s in (Get-Stores $Lane)) {
    $pending = @(Read-GtStore $s.Path | Where-Object {
      $null -eq $_.outcome_value -and (Get-Resolver $_) -eq 'kenneth'
    })
    if ($pending.Count -eq 0) { continue }
    $any = $true
    Write-Output ""
    Write-Output ("{0}  -  {1} row(s) awaiting your verdict" -f $s.Lane.ToUpper(), $pending.Count)
    Write-Output ("-" * 72)
    foreach ($p in ($pending | Sort-Object { [string]$_.decided } | Select-Object -First $Top)) {
      Write-Output ("  [{0}] {1,-8} {2}" -f $p.decided, $p.decision, (ConvertTo-GtAscii ([string]$p.title) 90))
      Write-Output ("           id: {0}" -f $p.id)
    }
    if ($pending.Count -gt $Top) { Write-Output ("  ...and {0} more" -f ($pending.Count - $Top)) }
  }
  if (-not $any) { Write-Output "gt-answer: nothing awaiting your verdict." ; exit 0 }
  Write-Output ""
  Write-Output "Answer with:  gt-answer.ps1 right -Id <id-prefix>   (the call was correct)"
  Write-Output "              gt-answer.ps1 wrong -Id <id-prefix>   (you would have decided otherwise)"
  exit 0
}

# --- right / wrong ---------------------------------------------------------------
if (-not $Id) { Write-Error "gt-answer: -Id is required for '$Action'."; exit 1 }

$hits = @()
foreach ($s in (Get-Stores $Lane)) {
  foreach ($r in (Read-GtStore $s.Path)) {
    $rid = [string]$r.id
    if ($rid -eq $Id -or $rid.StartsWith($Id, [StringComparison]::OrdinalIgnoreCase)) {
      $hits += [pscustomobject]@{ Store = $s.Path; Lane = $s.Lane; Row = $r }
    }
  }
}
if ($hits.Count -eq 0) { Write-Error "gt-answer: no row matches id '$Id'."; exit 1 }
if ($hits.Count -gt 1) {
  # Refuse rather than guess. Stamping the wrong row teaches the ledger a lesson
  # from evidence about a different decision.
  Write-Error ("gt-answer: '{0}' is ambiguous ({1} matches). Be more specific:`n  {2}" -f `
    $Id, $hits.Count, (($hits | ForEach-Object { $_.Row.id }) -join "`n  "))
  exit 1
}

$hit = $hits[0]
$row = $hit.Row
if ($null -ne $row.outcome_value) {
  Write-Output ("gt-answer: '{0}' is already measured ({1}) - leaving it alone." -f $row.id, $row.outcome_value)
  Write-Output "Edit the store by hand if that verdict was wrong; this tool never overwrites a settled row."
  exit 0
}

$val = if ($Action -eq "right") { 1 } else { 0 }
$verb = if ($val -eq 1) { "UPHELD" } else { "OVERRULED" }
$text = if ($Note) { $Note } else { "Kenneth reviewed the '$($row.decision)' call and judged it $verb" }

$changed = Resolve-GtOutcome -Store $hit.Store -Outcomes @{ ([string]$row.id) = @{ value = $val; note = $text } }

# outcome_source = kenneth. This is the only NON-proxy evidence any lane has, and the
# reflector is told so - it is the counterweight to the artifact-trail rows, which
# can only ever disprove a skip.
if ($changed -gt 0) {
  $lines = New-Object System.Collections.Generic.List[string]
  foreach ($r in (Read-GtStore $hit.Store)) {
    if ([string]$r.id -eq [string]$row.id) {
      if (-not $r.PSObject.Properties['outcome_source']) {
        $r | Add-Member -NotePropertyName outcome_source -NotePropertyValue "kenneth" -Force
      } else { $r.outcome_source = "kenneth" }
    }
    $lines.Add(($r | ConvertTo-Json -Compress -Depth 6)) | Out-Null
  }
  [System.IO.File]::WriteAllText($hit.Store, (($lines -join "`r`n") + "`r`n"), (New-Object System.Text.UTF8Encoding($false)))
}

$problems = Test-GtStore $hit.Store
if ($problems.Count -gt 0) {
  Write-Error ("gt-answer: store invariants BROKEN after write:`n  " + ($problems -join "`n  "))
  exit 1
}

Write-Output ("gt-answer[{0}]: {1} -> {2} ({3})" -f $hit.Lane, $row.id, $val, $verb)
exit 0
