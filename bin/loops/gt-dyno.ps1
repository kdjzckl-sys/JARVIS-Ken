# gt-dyno.ps1 - ground truth for the dyno routing gate. Phase 1 of LEARNING-SPEC.md.
#
# THE LANE:
#   dyno decides, per lead, whether it clears verification (ICP / email / phone /
#   social / compliance) and which channels it may reach. That verdict lives in
#   areas/auctus/bmw/outbound.json -> per_lead[] (dyno.md's output contract; the file
#   sits under bmw/ because it is the Outbound panel's data source).
#
#   That file is a SNAPSHOT, overwritten every run - "one snapshot per run, not a
#   log". So the verdict history is destroyed on each pass. This script is the
#   log: it mirrors each new or changed verdict into the lane's performance store
#   before the next run overwrites it.
#
# WHY THIS LANE FIRST:
#   It is the only live producer in the fleet with BOTH halves automatable. Content
#   cannot self-register (Kenneth posts to LinkedIn by hand, nothing can observe the
#   moment). hermes-mail's triage store is dead - one file, 2026-06-10. dyno runs on
#   a tight cron, is deterministic and zero-token, and 859/859 of its lead_ids join
#   cleanly to lambo's deals.json, which is where the outcome shows up.
#
# THE OUTCOME RULE - and what it deliberately refuses to score:
#   A gate's ground truth is whether the verdict was RIGHT, which is not the same as
#   whether the deal closed. Two temptations, both rejected:
#
#     "verified lead reached contacted -> gate was right"   CIRCULAR. Outreach only
#         happens to leads the gate cleared, so advancing to contacted is caused by
#         the verdict, not evidence about it.
#     "verified lead went silent -> gate was wrong"          MISATTRIBUTED. Silence is
#         a copy, offer, or timing failure. Charging it to the verification gate
#         teaches dyno to be stricter about something it did not get wrong.
#
#   Only four states carry real signal:
#     verified + reached replied+          -> 1  upheld (real prospect engaged)
#     verified + later disqualified        -> 0  false positive (cleared a bad lead)
#     blocked  + reached replied+          -> 0  false negative (blocked a live one)
#     blocked  + later disqualified        -> 1  upheld (correctly blocked)
#   Everything else stays pending. A pending row is honest; a scored guess becomes a
#   [GT] lesson that OVERRIDES judge-taste lessons, so a wrong one is worse than none.
#
# RESOLVER = auto. These rows must never reach the morning nag: Kenneth cannot hand-
# answer 859 lead verdicts, and a nag he cannot action is a nag he learns to ignore.
#
# Deterministic. No LLM. Safe to run on a tight cron - idempotent by lead_id.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gt-dyno.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gt-dyno.ps1 -WhatIf
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gt-dyno.ps1 -Quiet
#
# PS 5.1 / ASCII-only.
[CmdletBinding()]
param(
  [string]$Root,
  [switch]$WhatIf,
  [switch]$Quiet
)
$ErrorActionPreference = "Stop"

if (-not $Root) { $Root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot) }
. (Join-Path $PSScriptRoot "gt-write.ps1")

$Lane      = "dyno"
$Store     = Get-GtStorePath -Root $Root -Lane $Lane
$Outbound  = Join-Path $Root "areas\auctus\bmw\outbound.json"
$Deals     = Join-Path $Root "areas\auctus\lambo\deals.json"

function Say([string]$m) { if (-not $Quiet) { Write-Output $m } }

# --- read the two sources ------------------------------------------------------
# BOM-defensive: a BOM on deals.json already caused a silent wipe once
# (memory/project_deals_bom_verified_wipe.md). Read text, strip, then parse.
function Read-JsonFile([string]$path) {
  if (-not (Test-Path -LiteralPath $path)) { return $null }
  $enc  = New-Object System.Text.UTF8Encoding($false)
  $text = [System.IO.File]::ReadAllText($path, $enc)
  $text = $text -replace "^\xEF\xBB\xBF",""
  if ([string]::IsNullOrWhiteSpace($text)) { return $null }
  return ($text | ConvertFrom-Json)
}

$ob = Read-JsonFile $Outbound
if ($null -eq $ob -or $null -eq $ob.per_lead) {
  Say "gt-dyno: no routing record at $Outbound - nothing to mirror."
  exit 0
}

# The routing run's own timestamp is the decision date. Never file mtime: the
# 2026-07-28 repo restore reset mtime across every tracked file, and this store is
# supposed to outlive exactly that class of event.
$decided = (Get-Date -Format 'yyyy-MM-dd')
if ($ob.updated) {
  try { $decided = ([datetime]$ob.updated).ToString('yyyy-MM-dd') } catch { }
}

# --- 1. mirror new / changed verdicts -------------------------------------------
# Idempotent by lead_id. dyno's cron rewrites the snapshot continuously; without
# this the store would take 859 duplicate rows every pass.
#
# A CHANGED verdict is not noise to be suppressed - a lead that flips verified ->
# blocked means the gate is unstable, which is itself ground truth. It gets a new
# row keyed <lead_id>#<n> so both verdicts survive.
$existing = @(Read-GtStore $Store)
$latestByLead = @{}
foreach ($r in $existing) {
  $base = ([string]$r.id) -replace '#\d+$',''
  $latestByLead[$base] = $r        # rows are append-ordered, so last write wins
}

$written = 0; $skipped = 0; $flips = 0; $failed = 0
foreach ($p in $ob.per_lead) {
  $leadId = [string]$p.lead_id
  if ([string]::IsNullOrWhiteSpace($leadId)) { continue }

  $verdict = if ($p.verified) { "verified" } else { "blocked" }
  $reason  = if ($p.blocked_reason) { [string]$p.blocked_reason } else { "" }
  $chans   = if ($p.channels) { (@($p.channels) -join "+") } else { "" }

  $prev = $null
  if ($latestByLead.ContainsKey($leadId)) { $prev = $latestByLead[$leadId] }

  if ($null -ne $prev -and [string]$prev.decision -eq $verdict) { $skipped++; continue }

  $rowId = $leadId
  if ($null -ne $prev) {
    # verdict flipped - new row, versioned id, previous row's outcome untouched
    $n = 2
    while ($existing | Where-Object { [string]$_.id -eq ("{0}#{1}" -f $leadId,$n) }) { $n++ }
    $rowId = "{0}#{1}" -f $leadId, $n
    $flips++
  }

  if ($WhatIf) { $written++; continue }

  $ok = Write-GtDecision -Store $Store -Id $rowId -Agent "dyno" -Surface "auctus-routing" `
          -Decision $verdict -Title $leadId -Artifact "areas/auctus/bmw/outbound.json" `
          -Resolver "auto" -Decided $decided `
          -Extra @{ blocked_reason = $reason; channels = $chans; checks = $p.checks }
  if ($ok) { $written++ } else { $failed++ }
}

Say ("gt-dyno: {0} lead(s) in routing record -> {1} new row(s){2}, {3} unchanged{4}" -f `
  $ob.per_lead.Count, $written, $(if ($flips) { " ($flips verdict flip(s))" } else { "" }), $skipped,
  $(if ($failed) { ", $failed FAILED" } else { "" }))

# --- 2. resolve outcomes from lambo -------------------------------------------
# deals.json is the downstream truth: it records what actually happened to each
# lead after dyno cleared or blocked it. The join key is deals[].id == lead_id.
$dj = Read-JsonFile $Deals
if ($null -eq $dj -or $null -eq $dj.deals) {
  Say "gt-dyno: no deals.json - outcomes stay pending."
  exit 0
}

# Stage rank. Anything at replied or beyond is a real engagement signal; sourced and
# contacted are not (see the header - contacted is caused by the verdict).
$rank = @{ "sourced"=0; "contacted"=1; "replied"=2; "proposal"=3; "negotiation"=4; "won"=5; "closed"=5; "lost"=1 }

$verdictById = @{}
foreach ($r in (Read-GtStore $Store)) {
  $base = ([string]$r.id) -replace '#\d+$',''
  $verdictById[$base] = @{ id = [string]$r.id; decision = [string]$r.decision }
}

$outcomes = @{}
foreach ($d in $dj.deals) {
  $id = [string]$d.id
  if (-not $verdictById.ContainsKey($id)) { continue }
  $v      = $verdictById[$id]
  $stage  = ([string]$d.stage).ToLowerInvariant()
  $sr     = if ($rank.ContainsKey($stage)) { $rank[$stage] } else { 0 }
  $disq   = ($d.qual -and $d.qual.disqualified -eq $true)
  $engaged = ($sr -ge 2)

  if ($v.decision -eq "verified") {
    if ($engaged)  { $outcomes[$v.id] = @{ value=1; note="verified lead reached stage '$stage'" } }
    elseif ($disq) { $outcomes[$v.id] = @{ value=0; note="cleared a lead later disqualified: " + [string]$d.qual.reason } }
  } else {
    if ($engaged)  { $outcomes[$v.id] = @{ value=0; note="blocked lead reached stage '$stage' anyway" } }
    elseif ($disq) { $outcomes[$v.id] = @{ value=1; note="correctly blocked; later disqualified: " + [string]$d.qual.reason } }
  }
}

if ($outcomes.Count -eq 0) {
  Say "gt-dyno: 0 outcome(s) resolvable - every row stays pending (this is the honest read, not a failure)."
  exit 0
}

$changed = Resolve-GtOutcome -Store $Store -Outcomes $outcomes -WhatIf:$WhatIf
Say ("gt-dyno: {0} resolvable, {1} row(s) newly measured." -f $outcomes.Count, $changed)

# --- 3. assert the store's invariants ------------------------------------------
if (-not $WhatIf) {
  $problems = @(Test-GtStore $Store)
  if ($problems.Count -gt 0) {
    Write-Output "gt-dyno: STORE INVARIANT FAILURE"
    foreach ($p in $problems) { Write-Output "  - $p" }
    exit 1
  }
}
exit 0
