# reflect-gt-decisions.ps1 - GROUND-TRUTH reflection for DECISION lanes.
#
# Sibling to reflect-gt.ps1, which is content-shaped: it reads `calls_booked`, pulls
# post snapshots, and its prompt literally says "posts that BOOKED CALLS". A decision
# lane has none of that - bmw/dyno/clipper rows carry a verdict and whether the verdict
# held, with no prose artifact to contrast. Feeding those rows to the content reflector
# would silently produce lessons about posts that do not exist.
#
# So this is a separate script rather than a flag on that one. Same discipline, same
# [GT] tag, same ledger format, same fail-safe: any shortfall, CLI error, or
# unparseable output writes NOTHING and exits 0.
#
# WHAT IT CONTRASTS:
#   winners = outcome_value 1 (the call was upheld)
#   duds    = outcome_value 0 (the call was overruled)
#
# WHY IT SENDS AGGREGATES, NOT JUST SAMPLES:
#   A decision lane's signal is distributional - "400 of 601 blocks were ICP misses"
#   is the lesson; five sampled rows would lose it entirely and invite the model to
#   pattern-match on whichever five it happened to see. It gets the full counts plus
#   a bounded sample for texture.
#
# PROXY OUTCOMES ARE DECLARED IN THE PROMPT. A row carrying outcome_source says so, so
# the reflector is told when its evidence is a downstream heuristic rather than the
# market. Hiding that is how a learning layer starts optimizing for its own gate.
#
# Cost: ONE Sonnet call per lane per run. Class A (prospect names in titles) - stays
# on Anthropic per CLAUDE.md Sec.8. Model id is pinned, never a bare alias.
#
# PS 5.1 / ASCII-only.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File reflect-gt-decisions.ps1 `
#     -Store "areas\learning\bmw\performance.jsonl" `
#     -Ledger "bin\loops\lessons\bmw-sourcing.md" `
#     -Lane "bmw" -What "sourcing a lead worth working"
[CmdletBinding()]
param(
  [Parameter(Mandatory=$true)][string]$Store,
  [Parameter(Mandatory=$true)][string]$Ledger,
  [Parameter(Mandatory=$true)][string]$Lane,
  [Parameter(Mandatory=$true)][string]$What,     # what the agent is deciding, in one phrase
  [string]$Model     = "claude-sonnet-5",
  [int]$MinWinners   = 2,
  [int]$MinDuds      = 2,
  [int]$MaxEach      = 12,
  [int]$MaxLessons   = 12,
  [switch]$DryRun                                 # build the prompt, print it, call nothing
)
$ErrorActionPreference = "Stop"
function NoOp([string]$m) { Write-Output ("reflect-gt-decisions[{0}]: no-op - {1}" -f $Lane, $m); exit 0 }
function ToAscii([string]$s) {
  $s = $s.Replace([char]0x2019,"'").Replace([char]0x2018,"'").Replace([char]0x201B,"'")
  $s = $s.Replace([char]0x201C,'"').Replace([char]0x201D,'"')
  $s = $s.Replace([char]0x2014,'-').Replace([char]0x2013,'-')
  $s = $s.Replace([string][char]0x2192,'->').Replace([string][char]0x2026,'...')
  return ($s -replace '[^\x20-\x7E]','')
}

# --- 1. load measured rows ------------------------------------------------------
if (-not (Test-Path -LiteralPath $Store)) { NoOp "no store yet ($Store)" }
$rows = @()
foreach ($ln in (Get-Content -LiteralPath $Store -Encoding UTF8)) {
  $t = $ln -replace "^\xEF\xBB\xBF",""
  if ([string]::IsNullOrWhiteSpace($t)) { continue }
  try { $rows += ($t | ConvertFrom-Json) } catch { }
}
$measured = @($rows | Where-Object { $null -ne $_.outcome_value })
$winners  = @($measured | Where-Object { [int]$_.outcome_value -eq 1 })
$duds     = @($measured | Where-Object { [int]$_.outcome_value -eq 0 })
if ($winners.Count -lt $MinWinners -or $duds.Count -lt $MinDuds) {
  NoOp ("not enough signal yet: {0} upheld, {1} overruled; need >= {2} and >= {3}" -f `
    $winners.Count, $duds.Count, $MinWinners, $MinDuds)
}

# --- 2. aggregate, then sample --------------------------------------------------
# The distribution IS the lesson on a decision lane. Sampling alone would hide it.
function Tally($set, [string]$field) {
  $g = $set | Where-Object { $_.$field } | Group-Object { [string]$_.$field } | Sort-Object Count -Descending
  return (($g | Select-Object -First 8 | ForEach-Object { "  {0} x {1}" -f $_.Count, (ToAscii $_.Name) }) -join "`n")
}
function NoteTally($set) {
  # Collapse the outcome note to its reason clause so 601 near-identical notes
  # become a handful of counted causes.
  $g = $set | Where-Object { $_.outcome_note } | Group-Object {
        $n = [string]$_.outcome_note
        $n = ($n -replace '\(.*$','').Trim()
        $n
      } | Sort-Object Count -Descending
  return (($g | Select-Object -First 8 | ForEach-Object { "  {0} x {1}" -f $_.Count, (ToAscii $_.Name) }) -join "`n")
}
function SampleBlock($set) {
  $s = $set | Get-Random -Count ([Math]::Min($MaxEach, $set.Count)) -ErrorAction SilentlyContinue
  if (-not $s) { $s = $set | Select-Object -First $MaxEach }
  return (($s | ForEach-Object {
    $bits = @("decision=" + (ToAscii ([string]$_.decision)))
    if ($_.PSObject.Properties['fit']  -and $null -ne $_.fit)  { $bits += "fit=" + $_.fit }
    if ($_.PSObject.Properties['band'] -and $_.band)           { $bits += "band=" + (ToAscii ([string]$_.band)) }
    if ($_.PSObject.Properties['blocked_reason'] -and $_.blocked_reason) { $bits += "blocked=" + (ToAscii ([string]$_.blocked_reason)) }
    "- " + (ToAscii ([string]$_.title)) + "  [" + ($bits -join " ") + "]  -> " + (ToAscii ([string]$_.outcome_note))
  }) -join "`n")
}

$proxy = @($measured | Where-Object { $_.PSObject.Properties['outcome_source'] -and $_.outcome_source })
$proxyNote = ""
if ($proxy.Count -gt 0) {
  $src = ($proxy | Group-Object { [string]$_.outcome_source } | ForEach-Object { $_.Name }) -join ", "
  $proxyNote = @"

IMPORTANT - EVIDENCE QUALITY: $($proxy.Count) of these outcomes are PROXY outcomes from '$src', not real-world results. They are an independent downstream check, which is better than an internal quality rubric, but they are NOT market truth. Do not phrase a lesson as if a customer responded. If a pattern only holds because of how that gate works, say so rather than presenting it as a lesson about the real world.
"@
}

# --- 3. existing ledger ---------------------------------------------------------
# EVIDENCE FINGERPRINT. Same evidence -> same lessons, so re-asking is pure waste:
# a nightly cron would spend a Sonnet call every night to re-derive what it already
# knows, and near-duplicate phrasings slip past exact-match dedup and pile up. The
# ledger is capped at $MaxLessons and evicts by AGE, so that churn silently pushes
# out a good lesson to make room for a reworded copy of itself. No-op unless the
# measured population actually moved.
$fingerprint = "w={0} d={1}" -f $winners.Count, $duds.Count
$fpPattern   = '^\s*<!--\s*gt-fingerprint:\s*(.+?)\s*-->\s*$'

# PHASE 2: the ledger is read through ledger-lib, and this script no longer writes it.
# It produces DELTAS; curate.ps1 applies them and runs deterministic retirement. The
# old path rebuilt the bullet list from scratch every pass, which is why a proven
# lesson could be evicted by a fresh unproven one on age alone.
. (Join-Path $PSScriptRoot "lib\ledger-lib.ps1")
$led = Read-Ledger $Ledger
[void](Set-LedgerIds $led)
$priorFp = $led.Fingerprint
if ($priorFp -eq $fingerprint -and $led.Active.Count -gt 0) {
  NoOp ("evidence unchanged since last pass ({0}) - not re-asking" -f $fingerprint)
}
if (-not $led.Exists) {
  $led.Header = @(
    "# Lessons - $Lane (ground truth)",
    "",
    "Written by bin/loops/reflect-gt-decisions.ps1 from areas/learning/$Lane/performance.jsonl.",
    "[GT] lessons come from what actually happened to a decision and OVERRIDE judge-taste lessons.",
    "Governed by curate.ps1: each lesson carries helpful/harmful counters and is retired on",
    "evidence, never on age. Capped at $MaxLessons active.",
    "",
    "## Lessons (newest first)"
  )
  Write-Ledger -Path $Ledger -Ledger $led
}
$ledgerView = Get-LedgerPrompt $led
if (-not $ledgerView) { $ledgerView = "(none yet)" }

# --- 4. contrast ----------------------------------------------------------------
$prompt = @"
You find what actually distinguishes a good judgment call from a bad one. Below is the full record of an agent named '$Lane' deciding: $What.

Each decision was later UPHELD or OVERRULED by an independent downstream check.
$proxyNote
COUNTS
  upheld:    $($winners.Count)
  overruled: $($duds.Count)

WHY DECISIONS WERE OVERRULED (full distribution, all $($duds.Count) rows):
$(NoteTally $duds)

WHY DECISIONS WERE UPHELD (full distribution, all $($winners.Count) rows):
$(NoteTally $winners)

FIT-SCORE / BAND SPREAD ON OVERRULED DECISIONS:
$(Tally $duds 'band')

FIT-SCORE / BAND SPREAD ON UPHELD DECISIONS:
$(Tally $winners 'band')

SAMPLE OF OVERRULED DECISIONS:
$(SampleBlock $duds)

SAMPLE OF UPHELD DECISIONS:
$(SampleBlock $winners)

LESSONS ALREADY ON FILE for '$Lane' (id, then how often the evidence has supported or undercut it):
$ledgerView

Judge the evidence above against those existing lessons FIRST, then add at most 2 new ones. A lesson that keeps holding is worth more than a new phrasing of it, so prefer REINFORCE over ADD whenever the evidence supports something already on file.

Respond with ONLY delta operations, one per line, pipe-delimited, no preamble:
  REINFORCE  | <id> | <what in this evidence supports it again>
  CONTRADICT | <id> | <what this evidence says instead>
  RETIRE     | <id> | <why it should stop constraining runs>
  ADD        | <a concrete, FALSIFIABLE lesson its next run can apply BEFORE making the call, with the number that supports it>

An ADD must be one complete sentence ending in a period, under 400 characters, and must not restate a lesson already on file. Ignore differences that are plausibly noise. If the evidence changes nothing, respond with exactly: NONE
"@

if ($DryRun) {
  Write-Output "--- PROMPT ($($prompt.Length) chars) ---"
  Write-Output $prompt
  Write-Output "--- END (no call made) ---"
  exit 0
}

$out=""
$prev=$ErrorActionPreference; $ErrorActionPreference='Continue'
# PROMPT VIA STDIN (the fallback path below; the lib does it too). Windows caps a
# command line at 8191 chars; this prompt carries the full evidence distribution
# plus the ledger and can exceed that on a large store. Passed as an argument it
# arrives TRUNCATED, and the failure does not look like truncation - the model
# answers confidently from a partial prompt. Found in optimize.ps1 at ~19k chars,
# where the model reported receiving "only a truncated agent definition".
# clipping-watcher.ps1 documents the same trap.
#
# COST LEDGER: -Lane is already the decision lane's identity (bmw/dyno/clipper),
# so it doubles as the ledger attribution. Before 2026-08-17 this call spent real
# money and left no line in runtime/agent-usage.log.
$ledgerLib = Join-Path (Split-Path -Parent $PSScriptRoot) "lib\usage-ledger.ps1"
if (Test-Path $ledgerLib) {
  . $ledgerLib
  $call = Invoke-ClaudeLedgered -Prompt $prompt -Agent $Lane -Lane "reflect-decisions" `
            -Model $Model -MaxTurns 4 -PermissionMode bypassPermissions `
            -RepoRoot (Split-Path -Parent (Split-Path -Parent $PSScriptRoot))
  $out = $call.Text
  $ErrorActionPreference=$prev
} else {
  Write-Host "WARN: usage-ledger.ps1 not found; reflector spend will NOT be ledgered."
  $prevOutEnc = [Console]::OutputEncoding
  $prevInEnc  = [Console]::InputEncoding
  [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
  [Console]::InputEncoding  = New-Object System.Text.UTF8Encoding($false)
  # RG5-P1-1: the fallback carries the guard hook too; no hook = no call (the catch below).
  $fbGuard = @(); try { . (Join-Path $PSScriptRoot 'guard-settings.ps1'); $fbGuard = @(Get-GuardSettingsArgs -Deny ('mcp__claude_ai_Higgsfield,mcp__claude_ai_Higgsfield__*,mcp__vercel__vercel_promote,mcp__vercel__vercel_rollback,mcp__vercel__vercel_redeploy,mcp__vercel__vercel_set_env' -split ',')) } catch { $fbGuard = @() }
  try { if ($fbGuard.Count -ne 2) { throw 'refused: no guard hook (bin/loops/guard-settings.ps1)' }
        $out = $prompt | & claude -p --output-format text --permission-mode bypassPermissions --disallowedTools 'mcp__claude_ai_Higgsfield,mcp__claude_ai_Higgsfield__*,mcp__vercel__vercel_promote,mcp__vercel__vercel_rollback,mcp__vercel__vercel_redeploy,mcp__vercel__vercel_set_env' --max-turns 4 --model $Model @fbGuard 2>&1 | Out-String }
  catch { $ErrorActionPreference=$prev; NoOp "reflector threw: $_" }
  $ErrorActionPreference=$prev
}
if ([string]::IsNullOrWhiteSpace($out)) { NoOp "reflector returned nothing" }

$cands = $out.Trim() -split "`n" | ForEach-Object { $_.Trim() } | Where-Object { $_ }
$deltas=@()
foreach ($c in $cands) {
  $l = ($c -replace '\*\*','' -replace '^\s*-\s*','')
  $l = (ToAscii $l).Trim()
  if ($l -match '^\s*NONE\s*$') { continue }
  # An API error string is not a lesson. This exact class - a non-empty error
  # counted as success - is what marked four clippings "ingested" on 2026-08-14.
  if ($l -match '(?i)^(error|api error|reached max turns|rate limit|overloaded|request failed|cannot|i (cannot|can not))') { continue }
  # Must be a delta op. Prose that is not an op is the model narrating, and narration
  # silently became a lesson under the old newline-split parser.
  if ($l -notmatch '^(ADD|REINFORCE|CONTRADICT|RETIRE)\s*\|') { continue }
  $deltas += $l
}
if (-not $deltas) { NoOp "no honest ground-truth distinction found" }

# --- 5. hand the deltas to the curator -----------------------------------------
# curate.ps1 owns the merge, the [GT] precedence and the retirement order. This
# script's job ends at "here is what the evidence says"; it no longer decides what
# the ledger looks like. -FromGt is what gives a CONTRADICT here the authority to
# retire a judge-taste lesson outright.
#
# The deltas go via a FILE, not -Delta. `powershell -File` cannot bind a [string[]]:
# the comma form arrives as one glued string and the space form leaks the tail as
# positional args. Documented in memory/project_ps1_file_array_param_trap.md, and it
# would silently turn four ops into one unparseable line here.
$curate = Join-Path $PSScriptRoot "curate.ps1"
$deltaFile = Join-Path $env:TEMP ("gtdelta-" + $Lane + "-" + [guid]::NewGuid().ToString("N") + ".txt")
[System.IO.File]::WriteAllText($deltaFile, (($deltas -join "`r`n") + "`r`n"), (New-Object System.Text.UTF8Encoding($false)))
try {
  & powershell -NoProfile -ExecutionPolicy Bypass -File $curate `
      -Ledger $Ledger -DeltaFile $deltaFile -FromGt -Cap $MaxLessons -Fingerprint $fingerprint
} finally { Remove-Item -LiteralPath $deltaFile -Force -ErrorAction SilentlyContinue }
Write-Output ("reflect-gt-decisions[{0}]: {1} delta(s) from {2} upheld / {3} overruled" -f $Lane, $deltas.Count, $winners.Count, $duds.Count)
exit 0
