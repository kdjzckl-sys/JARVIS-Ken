# Network-outreach gate — exits 0 when the networking lanes are actually
# producing, else 1. Gate for goals/network-outreach.md (extro + pirate).
#
# The failure this gate exists to catch: extro ran six consecutive weekly passes
# (2026-05-20 .. 2026-07-13) that each reported "CRM still empty" and produced
# nothing on disk. A pass that returns prose but leaves no files behind did not
# happen. So this gate counts ARTIFACTS, never agent self-report:
#
#   1. VERIFIED PEOPLE  — contact files under areas/network/contacts/ plus
#      fully-populated rows in areas/network/alumni/pipeline.md.
#   2. TODAY'S DRAFTS   — the `<!-- draft-count: N -->` markers the daily prompts
#      append to areas/network/{extro,pirate}/state.md, summed across BOTH lanes
#      and counted only for entries dated today.
#
# Both must clear. A big historical pipeline with zero drafts today is a stalled
# loop, and drafts with an empty pipeline means it is drafting to nobody.
#
#   -MinContacts N   verified people required in total (default 20)
#   -MinDraftsToday N drafts required today across both lanes (default 2)
#
# ASCII-only (PS 5.1 / ANSI).
[CmdletBinding()]
param(
  [int]$MinContacts = 20,
  [int]$MinDraftsToday = 2,
  [string]$RepoRoot
)
$ErrorActionPreference = "Stop"
# Resolve in body — $PSScriptRoot is unreliable in PS 5.1 param defaults.
if (-not $RepoRoot) {
  $sd = $PSScriptRoot; if (-not $sd) { $sd = Split-Path -Parent $MyInvocation.MyCommand.Path }
  $RepoRoot = Join-Path $sd '..\..\..'
}
$RepoRoot = (Resolve-Path $RepoRoot).Path
$today    = (Get-Date).ToString('yyyy-MM-dd')

# ── 1. Verified people ────────────────────────────────────────────────────
$contactsDir = Join-Path $RepoRoot 'areas\network\contacts'
$contacts = 0
if (Test-Path $contactsDir) {
  # README.md is the CRM index, not a person. Counting it inflated `people` by
  # one and would have let the floor read green one contact early.
  $contacts = @(Get-ChildItem -Path $contactsDir -Filter '*.md' -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Name -ne 'README.md' }).Count
}

# Alumni pipeline rows. A row counts only when every one of the five gate fields
# is non-empty — the template/placeholder rows and separator rows must not count.
$pipelineFile = Join-Path $RepoRoot 'areas\network\alumni\pipeline.md'
$alumni = 0
if (Test-Path $pipelineFile) {
  foreach ($line in (Get-Content $pipelineFile)) {
    $t = $line.Trim()
    if (-not $t.StartsWith('|')) { continue }
    if ($t -match '^\|[\s\-:|]+\|$') { continue }              # separator row
    if ($t -match '(?i)\|\s*Name\s*\|') { continue }            # header row
    if ($t -match '_\(empty') { continue }                      # placeholder row
    # Cells between the outer pipes; need the first five all non-blank.
    $cells = $t.Trim('|') -split '\|' | ForEach-Object { $_.Trim() }
    if ($cells.Count -lt 5) { continue }
    $filled = $true
    for ($i = 0; $i -lt 5; $i++) { if (-not $cells[$i]) { $filled = $false; break } }
    if ($filled) { $alumni++ }
  }
}
$people = $contacts + $alumni

# ── 2. Today's drafts ─────────────────────────────────────────────────────
# The daily prompts append, on consecutive lines:
#   - <date> <time> | sourced N / drafted M | slug: <slug>
#   <!-- draft-count: M -->
# Sum the markers whose PRECEDING state line carries today's date.
$draftsToday = 0
foreach ($lane in @('extro', 'pirate')) {
  $stateFile = Join-Path $RepoRoot ("areas\network\{0}\state.md" -f $lane)
  if (-not (Test-Path $stateFile)) { continue }
  $lines = @(Get-Content $stateFile)
  for ($i = 0; $i -lt $lines.Count; $i++) {
    $m = [regex]::Match($lines[$i], '<!--\s*draft-count:\s*(\d+)\s*-->')
    if (-not $m.Success) { continue }
    # Find the nearest preceding run-log line and check its date.
    for ($j = $i; $j -ge 0; $j--) {
      $d = [regex]::Match($lines[$j], '^-\s+(\d{4}-\d{2}-\d{2})')
      if ($d.Success) {
        if ($d.Groups[1].Value -eq $today) { $draftsToday += [int]$m.Groups[1].Value }
        break
      }
    }
  }
}

# ── Verdict ───────────────────────────────────────────────────────────────
$okPeople = $people -ge $MinContacts
$okDrafts = $draftsToday -ge $MinDraftsToday
Write-Host ("people={0}/{1} (contacts={2} alumni={3}) draftsToday={4}/{5}" -f `
  $people, $MinContacts, $contacts, $alumni, $draftsToday, $MinDraftsToday)

if ($okPeople -and $okDrafts) { exit 0 }
if (-not $okPeople) { Write-Host "SHORT: verified people below floor - source more, do not pad" }
if (-not $okDrafts) { Write-Host "SHORT: no drafts logged today - the lane is idle" }
exit 1
