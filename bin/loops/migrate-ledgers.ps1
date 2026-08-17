# migrate-ledgers.ps1 - one-time migration of every lessons ledger to the Phase 2
# id + counter format. LEARNING-SPEC Phase 2, acceptance item 1.
#
# THE ONLY REQUIREMENT THAT MATTERS: no lesson is lost. So it does not transform in
# place and hope - it parses, rewrites, re-parses, and compares the normalized lesson
# text set before and after. Any difference aborts that file with its content
# untouched. These ledgers are read by the agents as HARD CONSTRAINTS; silently
# dropping one changes what the fleet does with no diff anybody would notice.
#
# Counters start at helpful=0 harmful=0 - honest, because nothing has been counted
# yet. `seen` starts at the created date, so nothing is instantly stale, and the
# stale rule only reaches unproven lessons anyway.
#
# Dry-run by default. -Apply writes.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File migrate-ledgers.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File migrate-ledgers.ps1 -Apply
[CmdletBinding()]
param(
  [switch]$Apply,
  [string]$LessonDir = "",
  [int]$Cap = 12
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "lib\ledger-lib.ps1")

if (-not $LessonDir) { $LessonDir = Join-Path $PSScriptRoot "lessons" }
if (-not (Test-Path -LiteralPath $LessonDir)) { Write-Error "no lessons dir: $LessonDir"; exit 1 }

function Get-ProseLessons {
  # HALF THESE LEDGERS ARE NOT BULLETS. altego-beta, pagani, propsignal, rev-engine and
  # studio-content-engine are `## heading` + paragraphs (+ fenced code), written by the
  # goal-loop reflection and by hand. They hold real lessons that the curator cannot
  # govern, because a lesson with no id cannot be reinforced, contradicted or retired.
  #
  # Flattening a multi-paragraph section into one line is exactly the mangling that
  # already bit reflect-gt-decisions (a wrapped answer became a dangling fragment plus
  # a 557-char run-on). So this does NOT rewrite the prose. It extracts ONE governable
  # claim per section - the bolded claim sentence these files already use, or the
  # heading - and leaves every original byte in place above the bullet list. The
  # bullet is a governed pointer; the prose remains the full text.
  # AllowEmptyString: a header is mostly blank lines, and Mandatory rejects those
  # element-wise on PS 5.1.
  param([AllowEmptyString()][AllowEmptyCollection()][string[]]$HeaderLines = @())
  $out = @()
  $cur = $null
  foreach ($ln in $HeaderLines) {
    if ($ln -match '^##\s+(.+?)\s*$') {
      $h = $Matches[1].Trim()
      if ($h -eq 'Lessons (newest first)' -or $h -eq 'Retired' -or $h -like 'Source notes*') { $cur = $null; continue }
      $cur = [pscustomobject]@{ Heading = $h; Body = @() }
      $out += $cur
      continue
    }
    if ($cur) { $cur.Body += $ln }
  }
  $lessons = @()
  foreach ($s in $out) {
    $bodyText = ($s.Body -join " ")
    # Prefer the bolded claim - these files bold the actual assertion and leave the
    # heading as a label ("## 2026-07-30" is a date, not a lesson).
    $claim = ""
    $m = [regex]::Match($bodyText, '\*\*(.{40,600}?)\*\*')
    if ($m.Success) { $claim = $m.Groups[1].Value }
    $headingIsDate = ($s.Heading -match '^\d{4}-\d{2}-\d{2}$')
    if (-not $claim) { if ($headingIsDate) { $claim = $bodyText } else { $claim = $s.Heading } }
    $claim = ConvertTo-LedgerAscii ($claim -replace '`{3}[\s\S]*?`{3}',' ' -replace '`','')
    if ($claim.Length -gt 380) { $claim = $claim.Substring(0,380).TrimEnd() + "..." }
    if ($claim.Length -lt 25) { continue }
    if ($claim -notmatch '[.!?]$') { $claim += "." }
    $label = if ($headingIsDate) { $s.Heading } else { $s.Heading }
    $lessons += (New-LedgerLesson -Text ($claim + " (full note: section '" + (ConvertTo-LedgerAscii $label) + "' below)"))
  }
  return $lessons
}

$files = @(Get-ChildItem -LiteralPath $LessonDir -Filter '*.md' -File | Sort-Object Name)
Write-Output ("migrate-ledgers: {0} ledger(s) in {1}" -f $files.Count, $LessonDir)
Write-Output ("mode: {0}" -f $(if ($Apply) { "APPLY" } else { "DRY RUN (pass -Apply to write)" }))
Write-Output ""

$totalBefore = 0; $totalAfter = 0; $failed = 0; $changedFiles = 0
foreach ($f in $files) {
  $led = Read-Ledger $f.FullName
  $alreadyDone = $led.Active.Count -gt 0 -and @($led.Active | Where-Object { $_.Id }).Count -eq $led.Active.Count

  # Lift governable claims out of any prose sections, unless this ledger has already
  # been migrated (re-running must not mint a second copy of every claim).
  $lifted = 0
  if (-not $alreadyDone) {
    foreach ($p in (Get-ProseLessons -HeaderLines $led.Header)) {
      $norm = Get-LedgerNorm $p.Text
      $dup = $false
      foreach ($e in (@($led.Active) + @($led.Retired))) { if ((Get-LedgerNorm $e.Text) -eq $norm) { $dup = $true; break } }
      if (-not $dup) { $led.Active = @($led.Active) + @($p); $lifted++ }
    }
  }

  $before = @($led.Active) + @($led.Retired)
  if ($before.Count -eq 0) {
    Write-Output ("  {0,-32} no lessons yet - header left untouched" -f $f.Name)
    continue
  }
  $beforeNorm = @($before | ForEach-Object { Get-LedgerNorm $_.Text } | Sort-Object)

  # The bullet list must have a home. A prose ledger has no `## Lessons` heading, so
  # without this the first curated bullet would be appended to whatever section
  # happened to be last - silently filing a lesson under an unrelated heading.
  if (@($led.Header | Where-Object { $_.Trim() -eq '## Lessons (newest first)' }).Count -eq 0) {
    $led.Header = @($led.Header) + @("", "## Lessons (newest first)")
  }

  [void](Set-LedgerIds $led)

  # Serialize to a string first and re-parse THAT, so the check covers the exact bytes
  # that would land on disk rather than the in-memory objects.
  $tmp = Join-Path $env:TEMP ("ledger-mig-" + [guid]::NewGuid().ToString("N") + ".md")
  Write-Ledger -Path $tmp -Ledger $led
  $round = Read-Ledger $tmp
  $after = @($round.Active) + @($round.Retired)
  $afterNorm = @($after | ForEach-Object { Get-LedgerNorm $_.Text } | Sort-Object)

  $lost    = @($beforeNorm | Where-Object { $afterNorm -notcontains $_ })
  $gained  = @($afterNorm  | Where-Object { $beforeNorm -notcontains $_ })

  # LINE-LEVEL CONTAINMENT. The lesson-set check compares lessons; it cannot see prose
  # being dropped, and prose is most of what these files contain. Every non-trivial
  # original line must still appear somewhere in the new bytes. This is what caught
  # the propsignal checklist being relocated out of its section.
  # A line that WAS a lesson is expected to change - it gains an id and counters - so
  # it is accounted for by the lesson-set check instead. Everything else must survive
  # byte-for-byte.
  $newText   = [System.IO.File]::ReadAllText($tmp, (New-Object System.Text.UTF8Encoding($false)))
  $droppedLines = @()
  foreach ($ol in (Get-Content -LiteralPath $f.FullName -Encoding UTF8)) {
    $trim = $ol.Trim()
    if ($trim.Length -le 12) { continue }
    if ($newText.Contains($trim)) { continue }
    $asLesson = ConvertFrom-LedgerLine $ol
    if ($asLesson -and ($afterNorm -contains (Get-LedgerNorm $asLesson.Text))) { continue }
    $droppedLines += $trim
  }

  if ($lost.Count -gt 0 -or $gained.Count -gt 0 -or $after.Count -ne $before.Count -or $droppedLines.Count -gt 0) {
    $failed++
    Write-Output ("  {0,-32} ABORT - round-trip changed the lesson set ({1} -> {2}, {3} lost, {4} gained)" -f `
      $f.Name, $before.Count, $after.Count, $lost.Count, $gained.Count)
    foreach ($l in $lost)   { Write-Output ("      LOST:    " + $l.Substring(0,[Math]::Min(90,$l.Length))) }
    foreach ($g in $gained) { Write-Output ("      GAINED:  " + $g.Substring(0,[Math]::Min(90,$g.Length))) }
    foreach ($d in ($droppedLines | Select-Object -First 5)) { Write-Output ("      DROPPED: " + $d.Substring(0,[Math]::Min(90,$d.Length))) }
    Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
    continue
  }

  $totalBefore += $before.Count; $totalAfter += $after.Count
  $over = if ($led.Active.Count -gt $Cap) { " (over cap $Cap by $($led.Active.Count - $Cap) - retirement runs on the next curate pass, NOT here)" } else { "" }
  $tag  = if ($alreadyDone) { "already migrated" } else { "OK" }
  if ($lifted -gt 0) { $tag = "OK (+$lifted lifted from prose)" }
  Write-Output ("  {0,-32} {1,2} active, {2,2} retired  {3}{4}" -f $f.Name, $led.Active.Count, $led.Retired.Count, $tag, $over)

  if ($Apply) {
    Copy-Item -LiteralPath $f.FullName -Destination ($f.FullName + ".pre-phase2.bak") -Force
    Write-Ledger -Path $f.FullName -Ledger $led
    $changedFiles++
  }
  Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
}

Write-Output ""
Write-Output ("migrate-ledgers: {0} lesson(s) in, {1} out, {2} file(s) aborted." -f $totalBefore, $totalAfter, $failed)
if ($Apply) { Write-Output ("wrote {0} file(s); originals kept as *.pre-phase2.bak" -f $changedFiles) }
if ($failed -gt 0) { exit 1 }
exit 0
