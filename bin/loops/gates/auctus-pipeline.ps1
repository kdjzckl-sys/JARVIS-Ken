# Auctus pipeline gate — exits 0 when >= Target workable verified leads sit in the
# pipeline, else 1. This is the "done for the night" check for goals/auctus-pipeline.md.
#
# "Workable verified" (defensible, deliberately strict — volume is NOT the
# constraint; dialable quality is):
#   - stage is sourced or contacted (not already advanced/closed)
#   - has a phone on channels
#   - phone is deduped (distinct by digits) so the same brokerage main line counted
#     once doesn't inflate the number
#   - NOT stale: not sitting untouched far past its next_touch
#
# Prints a one-line readout the loop + HUD can parse. ASCII-only (PS 5.1 / ANSI).
[CmdletBinding()]
param(
  [int]$Target = 100,
  [string]$DealsPath,
  [int]$StaleDays = 21,
  # When set, count ONLY leads dyno has verified as true direct-dial
  # (channels.phone_verified == true). This is the real "quality" gate; without
  # it the gate measures raw dialable volume (already ~300, so it sits green).
  [switch]$VerifiedOnly,
  # When set, a lead counts only if it carries ALL THREE of Kenneth's required
  # fields (2026-07-29): business name + a named owner + a dialable phone.
  # Deterministic, no LLM. `subtitle` holds the decision maker as "Name - Title",
  # so a non-empty subtitle means a named human.
  #
  # NOTE (Kenneth, 2026-07-29): this gate measures the AUCTUS pipeline only.
  # Apollo belongs to the Rev Engine (separate repo, saas-lead-gen-enterprise)
  # and does NOT feed deals.json. Do not re-couple them — they are different
  # businesses with different sourcing lanes.
  [switch]$RequireOwner
)
$ErrorActionPreference = "Stop"
# Resolve in body — $PSScriptRoot is unreliable in PS 5.1 param defaults,
# especially when invoked via `cmd /c powershell -File <relative>`.
if (-not $DealsPath) {
  $sd = $PSScriptRoot; if (-not $sd) { $sd = Split-Path -Parent $MyInvocation.MyCommand.Path }
  $DealsPath = Join-Path $sd '..\..\..\areas\auctus\lambo\deals.json'
}

if (-not (Test-Path $DealsPath)) { Write-Output "auctus-pipeline: deals.json missing at $DealsPath"; exit 1 }
$data  = Get-Content $DealsPath -Raw | ConvertFrom-Json
$deals = $data.deals
$now   = Get-Date

$seenPhones = New-Object System.Collections.Generic.HashSet[string]
$workable = 0
foreach ($d in $deals) {
  if ($d.stage -notin @('sourced','contacted')) { continue }
  $phone = $null
  if ($d.channels -and $d.channels.phone) { $phone = [string]$d.channels.phone }
  if ([string]::IsNullOrWhiteSpace($phone)) { continue }
  $digits = ($phone -replace '\D','')
  if ($digits.Length -lt 10) { continue }                 # not a real number
  if ($VerifiedOnly -and -not ($d.channels.PSObject.Properties.Name -contains 'phone_verified' -and $d.channels.phone_verified)) { continue }
  if ($RequireOwner) {
    # Business name AND a named owner. Both must be real, not placeholders.
    if ([string]::IsNullOrWhiteSpace([string]$d.title)) { continue }
    $dm = ([string]$d.subtitle).Trim()
    # A bare " - Title" (no name before the separator) is not a named owner.
    if ([string]::IsNullOrWhiteSpace($dm)) { continue }
    if ($dm -match '^\s*[-.·]') { continue }
    $dm = ($dm -split '\s[-·]\s')[0].Trim()
    if ($dm.Length -lt 3) { continue }
  }
  if (-not $seenPhones.Add($digits)) { continue }         # dedupe by number
  # staleness: if next_touch is set and far in the past, it's not "fresh workable"
  if ($d.next_touch) {
    $nt = $null
    if ([datetime]::TryParse([string]$d.next_touch, [ref]$nt)) {
      if (($now - $nt).TotalDays -gt $StaleDays) { continue }
    }
  }
  $workable++
}

$verdict = if ($workable -ge $Target) { "OK" } else { "SHORT" }
$label = if ($RequireOwner) { "name+owner+phone" } elseif ($VerifiedOnly) { "verified-dialable" } else { "workable" }
Write-Output ("auctus-pipeline: {0} {1} / target {2} [{3}]" -f $workable, $label, $Target, $verdict)
if ($workable -ge $Target) { exit 0 } else { exit 1 }
