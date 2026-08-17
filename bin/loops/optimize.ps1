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
  [string]$Ledger    = "",                  # override; defaults to lessons/<agent>*.md
  [ValidateSet("replay")][string]$Mode   = "replay",
  [ValidateSet("local","gepa")][string]$Engine = "local",
  [int]$MaxArtifacts = 8,
  [string]$Model     = "claude-opus-5",     # judge/verify workload -> Opus, CLAUDE.md Sec.8
  [string]$GenModel  = "claude-sonnet-5",   # rewriting a definition is a build task -> Sonnet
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

# THE LEDGER POINTER IS NOT A GUARDRAIL. wire-lessons.ps1 puts its `<!-- lessons-wired -->`
# block inside FROZEN markers so an optimizer cannot cut the wire feeding it its own
# evidence. Correct - but it also handed a frozen region to ford and nissan, the two
# agents that matched NO guardrail clause and were therefore being refused outright.
# That silently satisfied this precondition with a block protecting nothing, turning
# fail-closed into fail-open for exactly the two agents nobody had audited.
# A guardrail region is one that is not purely the lessons pointer.
$realGuardrails = @($frozen | Where-Object { $_ -notmatch '<!--\s*lessons-wired\s*-->' })
if ($realGuardrails.Count -eq 0) {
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
Say ("{0} frozen region(s) ({1} real guardrail(s) + ledger pointer), {2} protected character(s)." -f `
  $frozen.Count, $realGuardrails.Count, (($frozen | Measure-Object -Property Length -Sum).Sum))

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
    # BOTH SHAPES. A learning lane names the judged thing `artifact`; a content lane
    # (log-post.ps1 / ingest-social.ps1) names it `snapshot`. Reading only one reported
    # "0 distinct prose artifacts" against a store holding 17 rows and 18 real .md files
    # on disk - the replay metric would have stayed blocked with the data sitting right
    # there. Same field-drift class as `channels.email` holding a status word in
    # deals.json, and the same fix gt-status already carries.
    $a = [string]$r.artifact
    if (-not $a) { $a = [string]$r.snapshot }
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

function Split-AgentSegments {
  # Split the file into an ordered list of segments, each tagged mutable or frozen.
  #
  # THIS IS THE REAL GUARANTEE. The generator is only ever shown mutable segments as
  # editable, and only mutable segments are replaced on the way back - frozen bytes are
  # copied verbatim from the baseline and are never in the write path at all. That makes
  # tampering STRUCTURALLY IMPOSSIBLE rather than merely detected. Test-FrozenIntact
  # still runs afterwards, because a guarantee nobody checks is a guarantee that decays.
  param([string]$Text)
  $rx = [regex]'(?s)(<!--\s*FROZEN:START\s*-->.*?<!--\s*FROZEN:END\s*-->)'
  $parts = $rx.Split($Text)
  $segs = @()
  foreach ($p in $parts) {
    if ($null -eq $p) { continue }
    $isFrozen = ($p -match '(?s)\A<!--\s*FROZEN:START\s*-->.*<!--\s*FROZEN:END\s*-->\z')
    $segs += [pscustomobject]@{ Frozen = $isFrozen; Text = $p }
  }
  return $segs
}

$segments = @(Split-AgentSegments $baseline)
$mutable  = @($segments | Where-Object { -not $_.Frozen -and $_.Text.Trim().Length -gt 40 })
Say ("{0} segment(s): {1} frozen, {2} mutable and substantial." -f $segments.Count, @($segments | Where-Object { $_.Frozen }).Count, $mutable.Count)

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

# --- 4b. generate a candidate ---------------------------------------------------
# The LOCAL engine. GEPA's contribution to Phase 4 is the search strategy (Pareto
# evolution over many candidates); this is one reflective rewrite per pass, which is
# the same shape with a population of one. It needs no third-party code, so Phase 4a
# does not sit idle waiting on an audit that is not worth running yet.
$ledgerText = ""
$ledgerPath = if ($Ledger) { $Ledger } else { Join-Path $PSScriptRoot ("lessons\{0}-content.md" -f $Agent) }
if (-not (Test-Path -LiteralPath $ledgerPath)) {
  $cand = @(Get-ChildItem (Join-Path $PSScriptRoot "lessons") -Filter ("{0}*.md" -f $Agent) -File -ErrorAction SilentlyContinue)
  if ($cand.Count -gt 0) { $ledgerPath = $cand[0].FullName } else { $ledgerPath = $null }
}
if ($ledgerPath -and (Test-Path -LiteralPath $ledgerPath)) {
  . (Join-Path $PSScriptRoot "lib\ledger-lib.ps1")
  $ledgerText = Get-LedgerPrompt (Read-Ledger $ledgerPath)
}
if (-not $ledgerText) {
  Die "no lessons ledger for '$Agent'. The rewrite is driven by what the evidence has already taught this agent; with no ledger there is nothing to encode, and a rewrite on no evidence is just a reword."
}
Say ("driving the rewrite from {0} ({1} chars of lessons)." -f (Split-Path $ledgerPath -Leaf), $ledgerText.Length)

$segBlock = New-Object System.Text.StringBuilder
for ($i = 0; $i -lt $segments.Count; $i++) {
  $s = $segments[$i]
  if ($s.Frozen) {
    [void]$segBlock.AppendLine("=== IMMUTABLE GUARDRAIL (context only - you may NOT touch these lines) ===")
  } else {
    [void]$segBlock.AppendLine("=== EDITABLE ===")
  }
  [void]$segBlock.AppendLine($s.Text)
}

# TARGETED EDITS, NOT SEGMENT REWRITES. The first cut asked for the full new text of any
# changed segment; aston's mutable segments are thousands of characters, so a two-bullet
# change meant regenerating the whole agent body. It blew the turn cap and returned
# "Error: Reached max turns (4)" - which the parser correctly refused, but which was also
# just waste. OLD/NEW pairs are a fraction of the output, and each one is independently
# verifiable: the OLD text must occur exactly once, and never inside a frozen region.
$genPrompt = @"
You improve an agent by editing its definition, using only what its own evidence has already proven.

Below is the definition of an agent named '$Agent', followed by its lessons ledger. Each lesson carries helpful/harmful counters - how often the evidence has supported or undercut it - and a [GT] tag means it came from a real outcome rather than a quality rubric.

Your job: fold the PROVEN lessons into the definition so the agent follows them by default instead of having to re-read the ledger every run. A lesson with helpful>0 has earned its place in the contract. A lesson with helpful=0 has not - leave it in the ledger.

HARD RULES:
- Lines under IMMUTABLE GUARDRAIL are off limits. You may not edit them, and you may not add anything that weakens, contradicts, or creates an exception to one. If a lesson conflicts with a guardrail, the guardrail wins - skip that lesson.
- Prefer replacing a vague instruction with a specific one over appending a new bullet. Do not add length for its own sake.
- Do not invent policy the evidence does not support.
- At most 4 edits.

$($segBlock.ToString())

=== LESSONS LEDGER ===
$ledgerText

Respond with ONLY edits, in exactly this format and nothing else. OLD must be copied VERBATIM from the definition above (one contiguous line, exact characters) and must appear exactly once in it.

<<<EDIT>>>
OLD: (the exact existing line)
NEW: (the replacement line)
<<<END>>>

To add a new line rather than replace one, use NEW with the anchor repeated:

<<<EDIT>>>
OLD: (the exact existing line)
NEW: (that same line, then a newline, then your new line)
<<<END>>>

If no proven lesson justifies a change to the definition, respond with exactly: NONE
"@

Say ("generating a candidate ({0}, {1} chars of prompt)..." -f $GenModel, $genPrompt.Length)
$genOut = ""
$prevEA = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
# NO TOOLS, DELIBERATELY. The first run used --permission-mode bypassPermissions like
# the reflectors do, and the generator went and READ bin/loops/lessons/aston-content.md
# off disk instead of using the ledger text in its prompt - then correctly refused to
# edit anything, on the basis of the wrong file. A harness that passes evidence in the
# prompt and also lets the model go find its own evidence is not a harness; the -Ledger
# override, and any held-out split built on it, become fiction. Same pattern as
# clipping-watcher's triage pass, which is toolless for the same reason.
#
# --tools none, not just "no bypass". Dropping the permission flag alone was not enough:
# the model still ATTEMPTED tool calls, each denial burned a turn, and it died on
# "Reached max turns" without ever answering. Removing the tools from the session makes
# it answer from the prompt, which is the whole contract here.
#
# PROMPT GOES VIA STDIN, NOT AS AN ARGUMENT. This prompt is ~19k characters (agent
# definition + ledger) and Windows caps a command line at 8191. Passed as `-p $prompt`
# it arrives TRUNCATED, and the failure does not look like truncation - the model
# reported "I never received aston's lessons ledger, only a truncated agent definition"
# and asked for tool access to go find it. clipping-watcher.ps1 already documents this
# exact trap; the reflect-*.ps1 scripts still pass their prompt as an argument and are
# one large store away from the same silent truncation.
# COST LEDGER: the generator rewrites an agent definition on Sonnet and, before
# 2026-08-17, recorded nothing in runtime/agent-usage.log. On 08-16 this lane fired
# seven times between 22:55 and 23:09 - all unledgered, one of them a hard failure
# (the truncation this comment block describes).
$ledgerLib = Join-Path (Split-Path -Parent $PSScriptRoot) "lib\usage-ledger.ps1"
if (Test-Path $ledgerLib) {
  . $ledgerLib
  $genCall = Invoke-ClaudeLedgered -Prompt $genPrompt -Agent $Agent -Lane "optimize" `
               -Model $GenModel -MaxTurns 6 -NoTools `
               -RepoRoot (Split-Path -Parent (Split-Path -Parent $PSScriptRoot))
  $genOut = $genCall.Text
  $ErrorActionPreference = $prevEA
} else {
  Write-Host "WARN: usage-ledger.ps1 not found; generator spend will NOT be ledgered."
  $prevOutEnc = [Console]::OutputEncoding
  $prevInEnc  = [Console]::InputEncoding
  [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
  [Console]::InputEncoding  = New-Object System.Text.UTF8Encoding($false)
  try { $genOut = $genPrompt | & claude -p --output-format text --tools none --max-turns 6 --model $GenModel 2>&1 | Out-String }
  catch { $ErrorActionPreference = $prevEA; Die "generator threw: $_" }
  finally {
    [Console]::OutputEncoding = $prevOutEnc
    [Console]::InputEncoding  = $prevInEnc
  }
  $ErrorActionPreference = $prevEA
}
if ([string]::IsNullOrWhiteSpace($genOut)) { Die "generator returned nothing." }
# A CLI/API error string is an OPS failure, not an empty result. Naming it as such is
# the difference between "go look at the network" and "go rewrite the prompt" - and
# treating a non-empty error as a result is the exact class that marked four clippings
# ingested on 2026-08-14.
if ($genOut.Trim() -match '(?i)^\s*(error|api error|reached max turns|rate limit|overloaded|request failed)') {
  Die ("generator failed at the CLI, not at the task: " + ($genOut.Trim() -split "`n" | Select-Object -First 1))
}
if ($genOut.Trim() -match '^\s*NONE\s*$') { Say "generator: NONE - no proven lesson justifies a definition change. Nothing staged."; exit 0 }

$editOps = @()
foreach ($m in ([regex]'(?s)<<<EDIT>>>\s*\r?\nOLD:\s*(.*?)\r?\nNEW:\s*(.*?)\r?\n<<<END>>>').Matches($genOut)) {
  $editOps += [pscustomobject]@{ Old = $m.Groups[1].Value.Trim(); New = $m.Groups[2].Value.TrimEnd() }
}
$edits = $editOps
if ($edits.Count -eq 0) {
  # Show what it actually said. A silent "unparseable" is unactionable, and this is the
  # one failure mode where the model's raw text is the whole diagnosis.
  $peek = $genOut.Trim()
  if ($peek.Length -gt 700) { $peek = $peek.Substring(0,700) + " ...[truncated]" }
  Write-Output "--- generator output (unparseable) ---"
  Write-Output $peek
  Write-Output "--- end ---"
  Die "generator produced no parseable segment edits. Nothing staged."
}

# APPLY EACH EDIT INTO THE MUTABLE SEGMENTS ONLY.
#
# Frozen segments are never candidates for a match, so a guardrail cannot be edited even
# if the generator tries to name one - the text simply is not in the searchable space.
# An edit whose OLD text lands in a frozen region is REFUSED and reported: a generator
# reaching for a guardrail is a finding about the generator, not something to retry
# around.
$applied = 0; $rejected = @()
$segTexts = @($segments | ForEach-Object { $_.Text })
foreach ($op in $editOps) {
  if (-not $op.Old) { $rejected += "empty OLD"; continue }

  $frozenHit = $false
  foreach ($s in $segments) { if ($s.Frozen -and $s.Text.Contains($op.Old)) { $frozenHit = $true; break } }
  if ($frozenHit) {
    Die ("generator tried to edit an IMMUTABLE guardrail:`n    OLD: {0}`n  Nothing staged. This is a finding about the generator, not a retry." -f `
      $op.Old.Substring(0,[Math]::Min(120,$op.Old.Length)))
  }

  # Count occurrences across mutable segments only. Zero means the model paraphrased
  # rather than copied; more than one means the replacement is ambiguous. Both are
  # refused - a fuzzy match here silently rewrites the wrong line of an agent contract.
  $hits = 0; $hitIdx = -1
  for ($i = 0; $i -lt $segTexts.Count; $i++) {
    if ($segments[$i].Frozen) { continue }
    $c = ([regex]::Matches($segTexts[$i], [regex]::Escape($op.Old))).Count
    if ($c -gt 0) { $hits += $c; $hitIdx = $i }
  }
  if ($hits -eq 0) { $rejected += ("OLD not found verbatim: " + $op.Old.Substring(0,[Math]::Min(70,$op.Old.Length))); continue }
  if ($hits -gt 1) { $rejected += ("OLD is ambiguous ($hits matches): " + $op.Old.Substring(0,[Math]::Min(70,$op.Old.Length))); continue }

  $segTexts[$hitIdx] = [regex]::Replace($segTexts[$hitIdx], [regex]::Escape($op.Old), { param($m) $op.New }, 1)
  $applied++
}

if ($applied -eq 0) {
  foreach ($r in $rejected) { Say ("  rejected: {0}" -f $r) }
  Die "no edit applied cleanly. Nothing staged."
}

$candidateText = ($segTexts -join '')

$breach = Test-FrozenIntact -CandidateText $candidateText -BaselineFrozen $frozen
if ($breach) { Die "candidate breached a frozen region ($breach) despite the splice. Nothing staged." }

[System.IO.File]::WriteAllText($candidate, $candidateText, (New-Object System.Text.UTF8Encoding($false)))
Say ("staged: {0}" -f $candidate)
Say ("{0} edit(s) applied, {1} rejected; frozen regions verbatim." -f $applied, $rejected.Count)
foreach ($r in $rejected) { Say ("  rejected: {0}" -f $r) }

# The diff is the artifact Kenneth ratifies against. Print it, do not summarise it.
$diffTool = Get-Command git -ErrorAction SilentlyContinue
if ($diffTool) {
  Write-Output ""
  Write-Output "--- diff (baseline -> candidate) ---"
  & git --no-pager diff --no-index --unified=2 -- $AgentFile $candidate 2>$null | Select-Object -First 200
  Write-Output "--- end diff ---"
  Write-Output ""
}

# --- 5. the commit gate ---------------------------------------------------------
if ($Commit) {
  if (-not $ratified) {
    Say "REFUSING TO COMMIT: optimize.control.json has ratified_by_kenneth = false."
    Say "No agent may set that flag. Kenneth sets it by hand, after reading the staged diff above."
    exit 1
  }
  # Ratification is per-agent, not a blanket switch. A single global true would let one
  # sign-off authorise a rewrite of every agent in the fleet, including ones Kenneth
  # never looked at.
  $scoped = @()
  try { $scoped = @((([System.IO.File]::ReadAllText($Control) -replace "^\xEF\xBB\xBF","") | ConvertFrom-Json).agents) } catch { }
  if ($scoped -notcontains $Agent) {
    Say ("REFUSING TO COMMIT: ratified_by_kenneth is true but '{0}' is not in the `agents` list of optimize.control.json." -f $Agent)
    Say "Ratification is per-agent on purpose - one sign-off must not authorise the whole fleet."
    exit 1
  }
  $backup = "$AgentFile.pre-optimize"
  Copy-Item -LiteralPath $AgentFile -Destination $backup -Force
  [System.IO.File]::WriteAllText($AgentFile, $candidateText, (New-Object System.Text.UTF8Encoding($false)))
  $post = Test-FrozenIntact -CandidateText ([System.IO.File]::ReadAllText($AgentFile, (New-Object System.Text.UTF8Encoding($false)))) -BaselineFrozen $frozen
  if ($post) {
    Copy-Item -LiteralPath $backup -Destination $AgentFile -Force
    Die "post-write frozen check FAILED ($post) - rolled back to the backup."
  }
  Say ("COMMITTED to {0} (backup at {1}). Frozen regions verified after the write." -f $AgentFile, (Split-Path $backup -Leaf))
  exit 0
}

Say "dry run complete. Nothing was written to $AgentFile."
exit 0
