# gt-bmw.ps1 - ground truth for bmw's SOURCING judgment. Phase 1 of LEARNING-SPEC.md.
#
# THE LANE:
#   bmw's job is to source leads that are actually worth working: right ICP, real
#   decision-maker, reachable. Every lead it ships lands in lambo's deals.json with
#   source "bmw:<batch>". That is the decision.
#
#   The outcome is dyno's verification verdict on that same lead. bmw sources, dyno
#   verifies independently, and the verdict is a real downstream judgment about
#   whether bmw did its job - the same shape as clipper's ingest verdict being
#   upheld or overruled by Kenneth.
#
#   verified              -> 1  bmw sourced a workable lead
#   blocked (icp)         -> 0  sourced outside the ICP
#   blocked (unreachable) -> 0  sourced without a usable contact path
#
#   Both blocked reasons are legitimately bmw's: its own five-field gate requires a
#   named decision-maker AND a direct phone, so an unreachable lead is a sourcing
#   miss, not somebody else's problem.
#
# THE CAVEAT, STATED IN THE DATA:
#   outbound.json declares `_engine.mode = "heuristic-local"` - "no live
#   deliverability/identity/consent verification (needs enrichment)". So this outcome
#   is a PROXY: a deterministic downstream check, not the market. It is strictly
#   better than judge-taste (an independent system disagreed with bmw on 601 leads)
#   and strictly worse than a booked call.
#
#   Every row therefore carries outcome_source = "dyno-heuristic-gate". A later phase
#   that gets real deliverability data can requalify these rows instead of mistaking
#   them for market truth. Recording the proxy WITHOUT labelling it is how a learning
#   layer quietly starts optimizing for its own internal gate.
#
# RESOLVER = auto. Both halves come from machine records; Kenneth is never asked.
#
# Deterministic. No LLM. Idempotent by lead_id.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gt-bmw.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gt-bmw.ps1 -WhatIf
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

$Lane     = "bmw"
$Store    = Get-GtStorePath -Root $Root -Lane $Lane
$Outbound = Join-Path $Root "areas\auctus\bmw\outbound.json"
$Deals    = Join-Path $Root "areas\auctus\lambo\deals.json"

function Say([string]$m) { if (-not $Quiet) { Write-Output $m } }

function Read-JsonFile([string]$path) {
  if (-not (Test-Path -LiteralPath $path)) { return $null }
  $enc  = New-Object System.Text.UTF8Encoding($false)
  $text = [System.IO.File]::ReadAllText($path, $enc)
  $text = $text -replace "^\xEF\xBB\xBF",""
  if ([string]::IsNullOrWhiteSpace($text)) { return $null }
  return ($text | ConvertFrom-Json)
}

$dj = Read-JsonFile $Deals
if ($null -eq $dj -or $null -eq $dj.deals) { Say "gt-bmw: no deals.json - nothing to record."; exit 0 }

# --- 1. record each bmw-sourced lead as a sourcing decision ---------------------
# decided = the deal's own `created` date. Real history off a machine record, not an
# inferred value: the row asserts when bmw actually shipped the lead. Never mtime.
$existing = @(Read-GtStore $Store)
$have = @{}
foreach ($r in $existing) { $have[[string]$r.id] = $true }

$written = 0; $skipped = 0; $failed = 0; $nonBmw = 0
foreach ($d in $dj.deals) {
  $id = [string]$d.id
  if ([string]::IsNullOrWhiteSpace($id)) { continue }
  if (-not ([string]$d.source).StartsWith("bmw")) { $nonBmw++; continue }
  if ($have.ContainsKey($id)) { $skipped++; continue }

  $decided = [string]$d.created
  if ([string]::IsNullOrWhiteSpace($decided)) { $decided = (Get-Date -Format 'yyyy-MM-dd') }

  $fit  = if ($d.qual) { $d.qual.fit }  else { $null }
  $band = if ($d.qual) { [string]$d.qual.band } else { "" }

  if ($WhatIf) { $written++; continue }

  $ok = Write-GtDecision -Store $Store -Id $id -Agent "bmw" -Surface "auctus-sourcing" `
          -Decision "sourced" -Title ([string]$d.title) -Artifact "areas/auctus/lambo/deals.json" `
          -Resolver "auto" -Decided $decided `
          -Extra @{ batch = [string]$d.source; fit = $fit; band = $band }
  if ($ok) { $written++ } else { $failed++ }
}
Say ("gt-bmw: {0} new sourcing row(s), {1} already recorded{2}{3}" -f `
  $written, $skipped, $(if ($nonBmw) { ", $nonBmw not bmw-sourced" } else { "" }),
  $(if ($failed) { ", $failed FAILED" } else { "" }))

# --- 2. resolve from dyno's verdict --------------------------------------------
$ob = Read-JsonFile $Outbound
if ($null -eq $ob -or $null -eq $ob.per_lead) {
  Say "gt-bmw: no routing record yet - sourcing rows stay pending."
  exit 0
}

$outcomes = @{}
foreach ($p in $ob.per_lead) {
  $lid = [string]$p.lead_id
  if ([string]::IsNullOrWhiteSpace($lid)) { continue }
  if (-not $have.ContainsKey($lid) -and $written -eq 0) { continue }
  if ($p.verified) {
    $outcomes[$lid] = @{ value=1; note="cleared dyno verification (heuristic gate)" }
  } else {
    $why = if ($p.blocked_reason) { [string]$p.blocked_reason } else { "unspecified" }
    $failed_checks = @()
    if ($p.checks) {
      foreach ($k in @('icp','email','phone','social','compliance')) {
        if ([string]$p.checks.$k -eq 'fail') { $failed_checks += $k }
      }
    }
    $detail = if ($failed_checks.Count) { " (failed: " + ($failed_checks -join ",") + ")" } else { "" }
    $outcomes[$lid] = @{ value=0; note="blocked by dyno: $why$detail" }
  }
}

if ($outcomes.Count -eq 0) { Say "gt-bmw: 0 outcome(s) resolvable."; exit 0 }

$changed = Resolve-GtOutcome -Store $Store -Outcomes $outcomes -WhatIf:$WhatIf
Say ("gt-bmw: {0} resolvable, {1} row(s) newly measured." -f $outcomes.Count, $changed)

# --- 3. stamp the proxy label ---------------------------------------------------
# Written as its own pass so the label lands on every measured row regardless of
# which run resolved it. A row whose outcome came from a heuristic must SAY so.
if (-not $WhatIf) {
  $rows = @(Read-GtStore $Store)
  $out  = New-Object System.Collections.Generic.List[string]
  $stamped = 0
  foreach ($r in $rows) {
    if ($r.status -eq "measured" -and -not ($r.PSObject.Properties['outcome_source'])) {
      $r | Add-Member -NotePropertyName outcome_source -NotePropertyValue "dyno-heuristic-gate" -Force
      $stamped++
    }
    $out.Add(($r | ConvertTo-Json -Compress -Depth 6)) | Out-Null
  }
  if ($stamped -gt 0) {
    $enc = New-Object System.Text.UTF8Encoding($false)
    [System.IO.File]::WriteAllText($Store, (($out -join "`r`n") + "`r`n"), $enc)
    Say ("gt-bmw: labelled {0} row(s) outcome_source=dyno-heuristic-gate (proxy, not market truth)." -f $stamped)
  }

  $problems = @(Test-GtStore $Store)
  if ($problems.Count -gt 0) {
    Write-Output "gt-bmw: STORE INVARIANT FAILURE"
    foreach ($p in $problems) { Write-Output "  - $p" }
    exit 1
  }
}
exit 0
