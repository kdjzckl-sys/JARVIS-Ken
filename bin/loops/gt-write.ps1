# gt-write.ps1 - the single ground-truth row writer. Phase 1 of LEARNING-SPEC.md.
#
# WHY THIS EXISTS:
#   clipping-watcher.ps1 grew its own Write-GtRow. Wiring dyno (and later lambo,
#   hunter) by copy-pasting that function is how the store schema drifts: one lane
#   spells the verdict field "decision", the next spells it "status", and gt-status
#   silently reads null for half the fleet. Same failure class as deals.json holding
#   a status word in channels.email. One writer, one shape, every lane.
#
# CONTRACT (append-only JSONL, BOM-less UTF-8, always newline-terminated):
#   id             stable, unique within the lane. The join key for outcome resolution.
#   decided        yyyy-MM-dd, the day the JUDGMENT was made (never mtime - the
#                  2026-07-28 repo restore reset mtime across every tracked file).
#   agent/surface  who decided, and on what.
#   decision       the verdict, in the lane's own vocabulary.
#   title          ASCII-scrubbed label, <=140 chars.
#   artifact       repo-relative path to the thing judged, if one exists.
#   outcome_value  1 = decision upheld, 0 = overruled, null = not yet known.
#   outcome_note   free text, why it resolved that way.
#   status         pending | measured
#   resolver       auto | kenneth. THE NAG READS THIS. A lane whose outcomes resolve
#                  from another system artifact must be "auto" or it will bury the
#                  morning brief in rows Kenneth cannot answer by hand - which is how
#                  a nag gets ignored, and an ignored nag is the failure this whole
#                  phase exists to fix.
#
# Dot-source it:  . "$PSScriptRoot\gt-write.ps1"
# PS 5.1 / ASCII-only.

function Get-GtStorePath {
  # One lane, one store, discoverable by gt-status.ps1's areas/ recursive scan.
  param([Parameter(Mandatory=$true)][string]$Root,
        [Parameter(Mandatory=$true)][string]$Lane)
  return (Join-Path $Root ("areas\learning\{0}\performance.jsonl" -f $Lane))
}

function ConvertTo-GtAscii {
  # Smart punctuation out of the store. A non-ASCII byte here is the mojibake class
  # that terminates a string mid-parse when something reads the file back in ANSI.
  param([string]$text, [int]$maxLen = 140)
  if ([string]::IsNullOrWhiteSpace($text)) { return "" }
  $t = $text
  $t = $t.Replace([char]0x2019,"'").Replace([char]0x2018,"'")
  $t = $t.Replace([char]0x201C,'"').Replace([char]0x201D,'"')
  $t = $t.Replace([char]0x2014,'-').Replace([char]0x2013,'-')
  $t = $t.Replace([string][char]0x2026,'...').Replace([char]0x00B7,'-')
  $t = ($t -replace '[^\x20-\x7E]','')
  $t = ($t -replace '\s+',' ').Trim()
  if ($maxLen -gt 0 -and $t.Length -gt $maxLen) { $t = $t.Substring(0,$maxLen).TrimEnd() }
  return $t
}

function Read-GtStore {
  # BOM-defensive read, mirroring gt-status.ps1 Read-Store. A single unparseable
  # line is skipped, never fatal - a corrupt row must not cost the lane its history.
  param([Parameter(Mandatory=$true)][string]$Path)
  $rows = @()
  if (-not (Test-Path -LiteralPath $Path)) { return $rows }
  foreach ($ln in (Get-Content -LiteralPath $Path -Encoding UTF8 -ErrorAction SilentlyContinue)) {
    $t = $ln -replace "^\xEF\xBB\xBF",""
    if ([string]::IsNullOrWhiteSpace($t)) { continue }
    try { $rows += ($t | ConvertFrom-Json) } catch { }
  }
  return $rows
}

function Append-GtLine {
  # Append one raw line, BOM-less, newline-terminated.
  #
  # The trailing newline is load-bearing: this helper only inserts a separator
  # BEFORE its own content, so without it the store ends mid-line and the next
  # appender - possibly a different process - glues its row onto the last one and
  # silently destroys both. A JSONL store must always be newline-terminated.
  param([Parameter(Mandatory=$true)][string]$Path,
        [Parameter(Mandatory=$true)][string]$Line)
  $dir = Split-Path $Path -Parent
  if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
  $enc = New-Object System.Text.UTF8Encoding($false)
  $existing = ""
  if (Test-Path -LiteralPath $Path) { $existing = [System.IO.File]::ReadAllText($Path, $enc) }
  if ($existing.Length -gt 0 -and -not $existing.EndsWith("`n")) { $existing += "`r`n" }
  [System.IO.File]::WriteAllText($Path, $existing + $Line + "`r`n", $enc)
}

function Write-GtDecision {
  # Record a JUDGMENT. The outcome stays null until something resolves it.
  #
  # Only record real judgments. An ops failure (API error, timeout, crash) is not a
  # judgment: a row for it sits pending forever, pollutes the nag, and teaches the
  # ledger a lesson about the network rather than about the work. Ops failures
  # belong to loop-health.
  #
  # Returns $true if a row was written, $false if it was a no-op or failed. Never
  # throws - ground-truth capture must never break the pipeline it observes.
  param(
    [Parameter(Mandatory=$true)][string]$Store,
    [Parameter(Mandatory=$true)][string]$Id,
    [Parameter(Mandatory=$true)][string]$Agent,
    [Parameter(Mandatory=$true)][string]$Surface,
    [Parameter(Mandatory=$true)][string]$Decision,
    [string]$Title    = "",
    [string]$Artifact = "",
    [ValidateSet("auto","kenneth")][string]$Resolver = "kenneth",
    [string]$Decided  = "",
    [hashtable]$Extra
  )
  try {
    if ([string]::IsNullOrWhiteSpace($Decided)) { $Decided = (Get-Date -Format 'yyyy-MM-dd') }
    $row = [ordered]@{
      id            = $Id
      decided       = $Decided
      agent         = $Agent
      surface       = $Surface
      decision      = $Decision
      title         = (ConvertTo-GtAscii $Title)
      artifact      = $Artifact
      outcome_value = $null
      outcome_note  = ""
      status        = "pending"
      resolver      = $Resolver
    }
    if ($Extra) { foreach ($k in $Extra.Keys) { $row[$k] = $Extra[$k] } }
    Append-GtLine -Path $Store -Line (([pscustomobject]$row) | ConvertTo-Json -Compress -Depth 4)
    return $true
  } catch {
    return $false
  }
}

function Resolve-GtOutcome {
  # Stamp the outcome onto an existing row, in place.
  #
  # Rewrites the store rather than appending a correction, because gt-status counts
  # rows and a lane with a decision row plus a resolution row would double-count its
  # own volume. The rewrite is whole-file and BOM-less; rows are matched by id.
  #
  # Idempotent: a row that already carries the same outcome_value is left untouched,
  # so this is safe to run on a tight cron. Returns the number of rows changed.
  param(
    [Parameter(Mandatory=$true)][string]$Store,
    [Parameter(Mandatory=$true)][hashtable]$Outcomes,   # id -> @{ value=<0|1>; note='...' }
    [switch]$WhatIf
  )
  $rows = @(Read-GtStore $Store)
  if ($rows.Count -eq 0) { return 0 }
  $changed = 0
  $out = New-Object System.Collections.Generic.List[string]
  foreach ($r in $rows) {
    $id = [string]$r.id
    if ($id -and $Outcomes.ContainsKey($id)) {
      $want = $Outcomes[$id]
      $cur  = $null
      if ($r.PSObject.Properties['outcome_value']) { $cur = $r.outcome_value }
      if ($null -eq $cur -or [int]$cur -ne [int]$want.value) {
        if (-not ($r.PSObject.Properties['outcome_at'])) {
          $r | Add-Member -NotePropertyName outcome_at -NotePropertyValue $null -Force
        }
        $r.outcome_value = [int]$want.value
        $r.outcome_note  = (ConvertTo-GtAscii ([string]$want.note) 200)
        $r.outcome_at    = (Get-Date -Format 'yyyy-MM-dd')
        $r.status        = "measured"
        $changed++
      }
    }
    $out.Add(($r | ConvertTo-Json -Compress -Depth 6)) | Out-Null
  }
  if ($changed -gt 0 -and -not $WhatIf) {
    $enc = New-Object System.Text.UTF8Encoding($false)
    [System.IO.File]::WriteAllText($Store, (($out -join "`r`n") + "`r`n"), $enc)
  }
  return $changed
}

function Test-GtStore {
  # Assert the store's invariants rather than trusting convention (Phase 1
  # acceptance: "assert in the writer, not by convention"). Returns a list of
  # problem strings; empty means clean.
  param([Parameter(Mandatory=$true)][string]$Store)
  $problems = @()
  if (-not (Test-Path -LiteralPath $Store)) { return @("store does not exist: $Store") }
  $bytes = [System.IO.File]::ReadAllBytes($Store)
  if ($bytes.Length -eq 0) { return $problems }   # empty is legal, just never-fired
  if ($bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF) {
    $problems += "store has a UTF-8 BOM (breaks the first row's parse)"
  }
  if ($bytes[$bytes.Length-1] -ne 0x0A) {
    $problems += "store is not newline-terminated (next appender will glue onto the last row)"
  }
  $enc = New-Object System.Text.UTF8Encoding($false)
  $text = [System.IO.File]::ReadAllText($Store, $enc)
  $n = 0
  $seen = @{}
  foreach ($ln in ($text -split "`r?`n")) {
    if ([string]::IsNullOrWhiteSpace($ln)) { continue }
    $n++
    try { $o = $ln | ConvertFrom-Json } catch { $problems += "line ${n}: does not parse as JSON"; continue }
    if (-not $o.id) { $problems += "line ${n}: missing id" ; continue }
    $key = [string]$o.id
    if ($seen.ContainsKey($key)) { $problems += "line ${n}: duplicate id '$key' (outcome resolution would hit both)" }
    $seen[$key] = $true
  }
  return $problems
}
