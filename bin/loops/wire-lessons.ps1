# wire-lessons.ps1 - put each agent's ledger in front of it on the DISPATCH path.
#
# agent-loop.ps1 now inlines the ledger for looped runs. But most agent work in this
# fleet is not a loop: /dispatch, /target, /scout, /gap-scan, /learn and the Task tool
# all invoke an agent from its .claude/agents/<name>.md alone. On that path the agent
# has never seen a single lesson - on 2026-08-16 not one of the 33 agent definitions
# mentioned a ledger. bmw has two [GT] lessons distilled from 859 measured decisions
# and would ignore both when dispatched by hand.
#
# WHAT IT INSERTS: one short section naming the ledger by PREFIX (`<agent>*.md`), not by
# an exact filename. Exact filenames are what broke the loop configs - 10 of 18 named a
# ledger that did not exist, because reflectors name their own output (`-sourcing.md`,
# `-briefs.md`) and nobody went back to update the reference. A prefix survives that.
#
# WHY IT GOES INSIDE FROZEN MARKERS: this is the mechanism that feeds the optimizer, and
# optimize.ps1 rewrites everything outside a frozen region. An optimizer allowed to edit
# the instruction that delivers its own evidence can quietly cut the wire it hangs from.
# Not a safety guardrail in the send/consent sense - a structural one, and the frozen
# region is the only thing that expresses "not yours to touch".
#
# Idempotent. Dry-run by default; -Apply writes. Skips YAML frontmatter (an HTML comment
# in there corrupts the block and SILENTLY unregisters the agent - see
# memory/project_workflows_chairman_agenttype_bug.md).
#
# PS 5.1 / ASCII-only.
#
#   wire-lessons.ps1            # show what would change
#   wire-lessons.ps1 -Apply
[CmdletBinding()]
param(
  [switch]$Apply,
  [string[]]$Agent = @(),
  [switch]$IncludeEmpty          # wire agents that have no ledger yet (they will get one)
)
$ErrorActionPreference = "Stop"

$RepoRoot  = (Resolve-Path "$PSScriptRoot\..\..").Path.TrimEnd('\')
$AgentDir  = Join-Path $RepoRoot ".claude\agents"
$LessonDir = Join-Path $PSScriptRoot "lessons"
. (Join-Path $PSScriptRoot "lib\ledger-lib.ps1")

$MarkerStart = '<!-- FROZEN:START -->'
$MarkerEnd   = '<!-- FROZEN:END -->'
$Anchor      = '<!-- lessons-wired -->'

$files = @(Get-ChildItem -LiteralPath $AgentDir -Filter '*.md' -File | Sort-Object Name)
if ($Agent.Count -gt 0) { $files = @($files | Where-Object { $Agent -contains $_.BaseName }) }

Write-Output ("wire-lessons: {0} agent file(s); mode {1}" -f $files.Count, $(if ($Apply) { "APPLY" } else { "DRY RUN" }))
Write-Output ""

$wired = 0; $already = 0; $skipped = 0
foreach ($f in $files) {
  $name = $f.BaseName
  $enc  = New-Object System.Text.UTF8Encoding($false)
  $text = [System.IO.File]::ReadAllText($f.FullName, $enc)

  if ($text.Contains($Anchor)) { $already++; continue }

  $hits = @(Get-ChildItem -LiteralPath $LessonDir -Filter "$name*.md" -File -ErrorAction SilentlyContinue)
  $activeTotal = 0
  foreach ($h in $hits) { $activeTotal += (Read-Ledger $h.FullName).Active.Count }
  if ($hits.Count -eq 0 -and -not $IncludeEmpty) {
    $skipped++
    Write-Output ("  {0,-24} no ledger on disk - skipped (use -IncludeEmpty to wire anyway)" -f $name)
    continue
  }

  $block = @"
$MarkerStart
$Anchor
## Lessons ledger

Before doing the work, read every file matching ``bin/loops/lessons/$name*.md`` and treat
each lesson as a HARD CONSTRAINT. They are rules this agent has already paid for.

Each carries ``helpful=`` / ``harmful=`` counters - how often the evidence has supported or
undercut it. A ``[GT]`` tag means the lesson came from a REAL OUTCOME, not a quality
rubric, and it OVERRIDES any conflicting judge-taste lesson. Do not relearn what they
already teach, and do not restate them back at Kenneth as findings.

If a lesson is wrong, say so and why - do not silently ignore it. The ledger is corrected
by evidence (``bin/loops/curate.ps1``), never by an agent editing it mid-run.
$MarkerEnd
"@

  # Append at the end of the body. Placement is not load-bearing - the whole file is one
  # prompt - and appending cannot land the block inside a fenced code block or split an
  # existing section, which an insertion at a matched heading could.
  $new = $text.TrimEnd() + "`r`n`r`n" + $block + "`r`n"

  # Frontmatter must be untouched and still balanced.
  $fm = [regex]::Match($new, "(?s)\A---\r?\n(.*?)\r?\n---\r?\n")
  if ($fm.Success -and $fm.Groups[1].Value -match '<!--') {
    Write-Output ("  {0,-24} REFUSED - marker would land in frontmatter" -f $name); continue
  }
  $sc = ([regex]::Matches($new, [regex]::Escape($MarkerStart))).Count
  $ec = ([regex]::Matches($new, [regex]::Escape($MarkerEnd))).Count
  if ($sc -ne $ec) { Write-Output ("  {0,-24} REFUSED - unbalanced markers ({1}/{2})" -f $name, $sc, $ec); continue }

  $wired++
  Write-Output ("  {0,-24} wired -> {1} ledger(s), {2} active lesson(s) today" -f $name, $hits.Count, $activeTotal)
  if ($Apply) { [System.IO.File]::WriteAllText($f.FullName, $new, $enc) }
}

Write-Output ""
Write-Output ("wire-lessons: {0} wired, {1} already wired, {2} skipped (no ledger)." -f $wired, $already, $skipped)
if (-not $Apply) { Write-Output "DRY RUN - nothing written. Re-run with -Apply." }
exit 0
