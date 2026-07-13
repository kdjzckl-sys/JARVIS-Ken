# WOW Brand podcast guest-acquisition gate — exits 0 when >= Target leads are fully
# PACKAGED (verified + a drafted invite), else 1. "Done for the night" check for
# goals/wow-podcast-outbound.md.
#
# A lead counts as packaged (deliberately strict — a padded list is worthless to the team):
#   - status == packaged
#   - owner, phone, hook are ALL non-empty
#   - at least ONE outreach channel present: email OR ig_handle (SMBs often publish no
#     email — phone + IG DM is the real reach path; the invite adapts to the channel)
#   - phone deduped (distinct by digits) so the same shop counted twice doesn't inflate
#   - a non-empty outreach/<outreach_slug>.md exists (the drafted invite + call script)
#
# Prints a one-line readout the loop + HUD can parse. ASCII-only (PS 5.1 / ANSI).
[CmdletBinding()]
param(
  [int]$Target = 40,
  [string]$LeadsPath
)
$ErrorActionPreference = "Stop"

# Resolve in body — $PSScriptRoot is unreliable in PS 5.1 param defaults,
# especially when invoked via `cmd /c powershell -File <relative>`.
$sd = $PSScriptRoot; if (-not $sd) { $sd = Split-Path -Parent $MyInvocation.MyCommand.Path }
$areaRoot = Join-Path $sd '..\..\..\areas\internships\wow-brand'
if (-not $LeadsPath) { $LeadsPath = Join-Path $areaRoot 'leads.csv' }
$outreachDir = Join-Path $areaRoot 'outreach'

if (-not (Test-Path $LeadsPath)) {
  Write-Output "wow-podcast: leads.csv missing at $LeadsPath (0/$Target) [FAIL]"
  exit 1
}

$rows = @(Import-Csv $LeadsPath)
$seenPhones = New-Object System.Collections.Generic.HashSet[string]
$packaged = 0
$sourced  = 0

foreach ($r in $rows) {
  if ("$($r.status)".Trim().ToLower() -eq 'sourced') { $sourced++ }
  if ("$($r.status)".Trim().ToLower() -ne 'packaged') { continue }

  $owner = "$($r.owner)".Trim()
  $phone = "$($r.phone)".Trim()
  $email = "$($r.email)".Trim()
  $ig    = "$($r.ig_handle)".Trim()
  $hook  = "$($r.hook)".Trim()
  # owner + phone + hook required; at least one outreach channel (email OR IG)
  if (-not $owner -or -not $phone -or -not $hook) { continue }
  if (-not $email -and -not $ig) { continue }

  # dedupe by phone digits
  $digits = ($phone -replace '[^0-9]', '')
  if ($digits.Length -lt 7) { continue }
  if (-not $seenPhones.Add($digits)) { continue }

  # the drafted invite + call script must exist and be non-empty
  $slug = "$($r.outreach_slug)".Trim()
  if (-not $slug) { continue }
  $f = Join-Path $outreachDir ($slug + '.md')
  if (-not (Test-Path $f)) { continue }
  if ((Get-Item $f).Length -lt 200) { continue }   # not a stub

  $packaged++
}

$status = if ($packaged -ge $Target) { "[OK]" } else { "[FAIL]" }
Write-Output "wow-podcast: $packaged/$Target packaged (sourced-pending: $sourced) $status"
if ($packaged -ge $Target) { exit 0 } else { exit 1 }
