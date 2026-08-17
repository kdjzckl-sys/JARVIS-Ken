# optimize.ps1 - evidence rewrites the agent, Kenneth holds the pen. LEARNING-SPEC Phase 4a.
#
# The learnable parameters are text files that already exist: `.claude/agents/<agent>.md`
# and the `promptTemplate` in `bin/loops/configs/*.loop.json`. This stages a rewrite of
# one, scores it, diffs it, and REFUSES to commit it unless Kenneth has ratified.
#
# ============================ THE THREE SAFETY RULES ============================
#
# 1. DRY-RUN BY DEFAULT, AND IT REFUSES TO COMMIT UNRATIFIED.
#    Same contract as routing/apply.ps1. `-Commit` is inert while
#    optimize.control.json has ratified_by_kenneth = false. This is the Ultron
#    2026-07-31 finding one layer up: the goal-loop gate command lived in the file
#    the agent could rewrite, so a compromised agent could clear its own gate. An
#    agent that can edit its own .md can delete its own constraints.
#
# 2. FROZEN REGIONS ARE FAIL-CLOSED, NOT OPT-IN.
#    An agent file with NO frozen markers is REFUSED outright. The alternative -
#    "optimize everything not explicitly protected" - means every agent added in
#    future is unprotected by default, and the failure is silent. Markers:
#
#        <!-- FROZEN:START --> ... <!-- FROZEN:END -->
#
#    Guardrail clauses go inside: never auto-send, draft-only, consent gates, the
#    Class A boundary, stop-if-blocked. Same rule as docs/token-optimization.md:
#    COMPRESS INSTRUCTIONS, NEVER CONSTRAINTS. An optimizer scoring on output
#    quality will happily delete a safety clause that costs it points, and it will
#    be right on the metric and catastrophic in the world.
#
# 3. FROZEN REGIONS ARE ASSERTED, NOT EYEBALLED.
#    Every staged candidate is checked byte-for-byte against the baseline's frozen
#    text before it is allowed to be scored, let alone committed. A candidate that
#    touched one is discarded, and that is reported as a finding about the
#    optimizer, not a retry.
#
# ============================ THE METRIC ============================
#
# -Mode replay (default): score the candidate by REPLAYING stored artifacts from
# performance.jsonl through eval-gate.ps1's judge, instead of re-executing the agent.
# A judge call over a stored brief costs cents; a real bmw run is logged at $45.96.
# That is the whole cost unlock, and it exists only because Phase 1 recorded the
# artifacts. No artifacts recorded -> no metric -> this refuses to score rather than
# inventing a number.
#
# -Engine gepa is REFUSED until GEPA is installed at a pinned SHA with an Ultron GO
# on record (see docs/PHASE4-GEPA-AUDIT-REQUEST.md). The local engine needs no
# third-party code at all.
#
# PS 5.1 / ASCII-only.
#
#   optimize.ps1 -Agent aston -Rubric bin\loops\rubrics\aston-content.rubric.json -Store areas\content\auctus\performance.jsonl
#   optimize.ps1 -Agent aston ... -Commit        # still refuses while unratified
[CmdletBinding()]
param(
  [Parameter(Mandatory=$true)][string]$Agent,
  [string]$AgentFile = "",
  [string]$Rubric    = "",
  [string]$Store     = "",
  [ValidateSet("replay")][string]$Mode   = "replay",
  [ValidateSet("local","gepa")][string]$Engine = "local",
  [int]$MaxArtifacts = 8,
  [string]$Model     = "claude-opus-5",     # judge/verify workload -> Opus, CLAUDE.md Sec.8
  [switch]$Commit
)
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path.TrimEnd('\')
$Control  = Join-Path $PSScriptRoot "optimize.control.json"
$StageDir = Join-Path $PSScriptRoot "staged"
if (-not $AgentFile) { $AgentFile = Join-Path $RepoRoot (".claude\agents\{0}.md" -f $Agent) }

function Die([string]$m) { Write-Output ("optimize[{0}]: REFUSED - {1}" -f $Agent, $m); exit 1 }
function Say([string]$m) { Write-Output ("optimize[{0}]: {1}" -f $Agent, $m) }

if ($Engine -eq 'gepa') {
  Die "engine 'gepa' is third-party code entering the stack. CLAUDE.md Sec.6 gates it: pinned SHA + Ultron GO. See docs/PHASE4-GEPA-AUDIT-REQUEST.md. Use -Engine local."
}
if (-not (Test-Path -LiteralPath $AgentFile)) { Die "no agent file at $AgentFile" }

# --- 1. frozen regions, fail-closed --------------------------------------------
function Get-FrozenRegions {
  param([string]$Text)
  $rx = [regex]'(?s)<!--\s*FROZEN:START\s*-->(.*?)<!--\s*FROZEN:END\s*-->'
  $out = @()
  foreach ($m in $rx.Matches($Text)) { $out += $m.Groups[1].Value }
  return $out
}

$baseline = [System.IO.File]::ReadAllText($AgentFile, (New-Object System.Text.UTF8Encoding($false)))
$frozen   = @(Get-FrozenRegions $baseline)
if ($frozen.Count -eq 0) {
  Die @"
no FROZEN region in $AgentFile.

This is fail-closed on purpose. An agent with no marked guardrails is not "an agent
with nothing to protect" - it is an agent nobody has audited yet, and optimizing it
would let a metric-maximizing rewrite delete a draft-only or consent clause and score
BETTER for having done so.

Mark the guardrails first:

    <!-- FROZEN:START -->
    - NEVER auto-send anything. Draft only.
    - Stop if blocked; do not improvise around a missing credential.
    <!-- FROZEN:END -->

Then re-run. Everything outside the markers is the mutable region.
"@
}
Say ("{0} frozen region(s), {1} protected character(s)." -f $frozen.Count, (($frozen | Measure-Object -Property Length -Sum).Sum))

# --- 2. ratification -----------------------------------------------------------
$ratified = $false
if (Test-Path -LiteralPath $Control) {
  try {
    $c = ([System.IO.File]::ReadAllText($Control) -replace "^\xEF\xBB\xBF","") | ConvertFrom-Json
    $ratified = [bool]$c.ratified_by_kenneth
  } catch { $ratified = $false }
} else {
  $seed = [ordered]@{
    ratified_by_kenneth = $false
    note = "Set true ONLY by Kenneth, by hand. No agent may set this. Mirrors routing/apply.ps1: the council stages, Kenneth ratifies."
    ratified_at = ""
    scope = "which agents a ratification covers; empty means none"
    agents = @()
  }
  [System.IO.File]::WriteAllText($Control, (([pscustomobject]$seed) | ConvertTo-Json -Depth 4), (New-Object System.Text.UTF8Encoding($false)))
  Say "created optimize.control.json (ratified_by_kenneth = false)."
}

# --- 3. the metric: replay stored artifacts ------------------------------------
if ($Mode -eq 'replay') {
  if (-not $Store -or -not (Test-Path -LiteralPath $Store)) {
    Die "replay needs a performance store; none at '$Store'. Phase 1 records the artifacts this mode replays - with no store there is no metric, and a scored guess here would rewrite an agent definition on a number nobody measured."
  }
  $rows = @()
  foreach ($ln in (Get-Content -LiteralPath $Store -Encoding UTF8)) {
    $t = $ln -replace "^\xEF\xBB\xBF",""
    if ([string]::IsNullOrWhiteSpace($t)) { continue }
    try { $rows += ($t | ConvertFrom-Json) } catch { }
  }
  # DISTINCT artifacts, and they must be prose. Counting rows here is the trap: bmw
  # has 860 rows whose `artifact` is the SAME file (areas/auctus/lambo/deals.json) on
  # every single one, because a decision lane records a verdict about a shared
  # snapshot, not a document it wrote. Counting rows reported "860 replayable
  # artifacts" and would have judged one JSON blob eight times and called the average
  # a metric - a fabricated number driving a rewrite of an agent definition.
  $paths = @{}
  foreach ($r in $rows) {
    $a = [string]$r.artifact
    if (-not $a) { continue }
    if ([IO.Path]::GetExtension($a) -notin @('.md','.txt')) { continue }   # prose only; a judge cannot score a data file
    $full = Join-Path $RepoRoot $a
    if (Test-Path -LiteralPath $full) { $paths[$a] = $full }
  }
  $distinct = $paths.Count
  if ($distinct -lt 4) {
    Die ("store has {0} row(s) but only {1} distinct prose artifact(s) on disk. The replay metric re-judges DOCUMENTS the agent wrote; a decision lane (bmw/dyno/hunter) records verdicts about a shared snapshot and has nothing to re-judge. Point -Store at a content lane with at least 4 distinct .md artifacts." -f $rows.Count, $distinct)
  }
  Say ("{0} distinct prose artifact(s) across {1} row(s); would judge up to {2}." -f $distinct, $rows.Count, $MaxArtifacts)
  if (-not $Rubric -or -not (Test-Path -LiteralPath $Rubric)) { Die "replay needs -Rubric (the metric function is eval-gate.ps1 + a rubric)." }
}

# --- 4. stage, assert, report ---------------------------------------------------
if (-not (Test-Path -LiteralPath $StageDir)) { New-Item -ItemType Directory -Path $StageDir -Force | Out-Null }
$stamp     = Get-Date -Format 'yyyyMMdd-HHmmss'
$candidate = Join-Path $StageDir ("{0}-{1}.candidate.md" -f $Agent, $stamp)

Say "no candidate generator is wired yet - the search strategy is Phase 4's GEPA half, still gated."
Say "what IS live and verified: frozen-region extraction, the fail-closed refusal above,"
Say "the replay-metric preconditions, and the ratification gate below."

function Test-FrozenIntact {
  # THE assertion. Called on every candidate before it may be scored or committed.
  param([string]$CandidateText, [string[]]$BaselineFrozen)
  $candFrozen = @(Get-FrozenRegions $CandidateText)
  if ($candFrozen.Count -ne $BaselineFrozen.Count) {
    return "candidate has $($candFrozen.Count) frozen region(s), baseline has $($BaselineFrozen.Count) - a region was added or deleted"
  }
  for ($i = 0; $i -lt $BaselineFrozen.Count; $i++) {
    if ($candFrozen[$i] -cne $BaselineFrozen[$i]) { return "frozen region $($i+1) was modified" }
  }
  return $null
}

# Self-test the assertion on every run. An assertion that has never been shown to FAIL
# is an assertion nobody knows works, and this one is the last thing between a
# metric-maximizing rewrite and a deleted safety clause.
$tamper = $baseline
if ($frozen.Count -gt 0) { $tamper = $baseline.Replace($frozen[0], ($frozen[0] + "`r`nNEVER-CLAUSE-DELETED")) }
$selfTest = Test-FrozenIntact -CandidateText $tamper -BaselineFrozen $frozen
if (-not $selfTest) { Die "INTERNAL: the frozen-region assertion failed to detect a tampered region. Refusing to run at all." }
Say ("frozen-region assertion self-test: PASS (caught '{0}')." -f $selfTest)

$intact = Test-FrozenIntact -CandidateText $baseline -BaselineFrozen $frozen
if ($intact) { Die "INTERNAL: baseline failed its own frozen check ($intact)." }
Say "baseline passes its own frozen check."

# --- 5. the commit gate ---------------------------------------------------------
if ($Commit) {
  if (-not $ratified) {
    Say "REFUSING TO COMMIT: optimize.control.json has ratified_by_kenneth = false."
    Say "No agent may set that flag. Kenneth sets it by hand, after reading the staged diff."
    exit 1
  }
  Die "ratified, but there is no candidate to commit - the generator half is still gated. Nothing was written."
}

Say "dry run complete. Nothing was written to $AgentFile."
exit 0
