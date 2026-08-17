# Auctus drafts gate — exits 0 when every VERIFIED workable lead has a first-touch
# draft on record, else 1. This is the "done" check for goals/auctus-drafts.md.
#
# It sits downstream of goals/auctus-pipeline.md (the verified-100 gate): a lead
# only counts here once it's phone_verified, so the drafting loop can never run
# ahead of verification.
#
# "Drafted" signal is durable + rebuild-proof, mirroring phone_verified: a channel
# drafter appends a `drafted` row to areas/auctus/lambo/log.csv when it writes a
# lead's first touch —
#     <date>,<company>,drafted,,<channel>,,<agent>,<path/why>
# We count first-touch channels only (cruise/apex/paddock). spark is a follow-up
# channel, never a first touch, so a spark row does NOT satisfy this gate.
#
# Prints a one-line readout the loop + HUD can parse. ASCII-only (PS 5.1 / ANSI).
[CmdletBinding()]
param(
  # Minimum verified leads that must have a first-touch draft. Default 0 = require
  # FULL coverage (every verified lead drafted) — the goal's real definition of done.
  [int]$Target = 0,
  [string]$DealsPath,
  [string]$LogPath,
  [int]$StaleDays = 21
)
$ErrorActionPreference = "Stop"
if (-not $DealsPath -or -not $LogPath) {
  $sd = $PSScriptRoot; if (-not $sd) { $sd = Split-Path -Parent $MyInvocation.MyCommand.Path }
  if (-not $DealsPath) { $DealsPath = Join-Path $sd '..\..\..\areas\auctus\lambo\deals.json' }
  if (-not $LogPath)   { $LogPath   = Join-Path $sd '..\..\..\areas\auctus\lambo\log.csv' }
}
if (-not (Test-Path $DealsPath)) { Write-Output "auctus-drafts: deals.json missing at $DealsPath"; exit 1 }

$data  = Get-Content $DealsPath -Raw | ConvertFrom-Json   # ConvertFrom-Json tolerates a BOM
$deals = $data.deals
$now   = Get-Date

# Normalized company key — mirrors lib/deals.ts companyKey (lowercase, strip
# punctuation, collapse whitespace) so log rows join to deals by title.
function CompanyKey([string]$name) {
  if (-not $name) { return "" }
  $k = $name.ToLower() -replace '[^a-z0-9\s]', ''
  ($k -replace '\s+', ' ').Trim()
}

# Companies with a first-touch `drafted` event (cruise/apex/paddock; NOT spark).
$drafted = New-Object System.Collections.Generic.HashSet[string]
if (Test-Path $LogPath) {
  $rows = Import-Csv $LogPath
  foreach ($r in $rows) {
    if ($r.event -ne 'drafted') { continue }
    $chan = ("" + $r.to_stage).Trim().ToLower()   # channel is stored in the to_stage column
    if ($chan -eq 'spark') { continue }           # follow-up only, not a first touch
    $null = $drafted.Add((CompanyKey $r.company))
  }
}

# Verified workable leads (mirror auctus-pipeline.ps1 -VerifiedOnly), deduped by number.
$seenPhones   = New-Object System.Collections.Generic.HashSet[string]
$verified     = 0
$verifiedDone = 0
$missing      = New-Object System.Collections.Generic.List[string]
foreach ($d in $deals) {
  if ($d.stage -notin @('sourced','contacted')) { continue }
  if (-not ($d.channels -and $d.channels.phone_verified)) { continue }
  $phone = "" + $d.channels.phone
  if ([string]::IsNullOrWhiteSpace($phone)) { continue }
  $digits = ($phone -replace '\D','')
  if ($digits.Length -lt 10) { continue }
  if (-not $seenPhones.Add($digits)) { continue }           # dedupe by number
  if ($d.next_touch) {
    $nt = $null
    if ([datetime]::TryParse([string]$d.next_touch, [ref]$nt)) {
      if (($now - $nt).TotalDays -gt $StaleDays) { continue }
    }
  }
  # Skip phone-only leads: no email, linkedin, or intro_path → Kenneth cold-calls
  # directly; no agent first-touch channel exists, so drafting is not possible.
  $hasFirstTouch = ($d.channels.PSObject.Properties.Name -contains 'email' -and $d.channels.email) `
    -or ($d.channels.PSObject.Properties.Name -contains 'linkedin' -and $d.channels.linkedin) `
    -or ($d.channels.PSObject.Properties.Name -contains 'intro_path' -and $d.channels.intro_path)
  if (-not $hasFirstTouch) { continue }

  $verified++
  if ($drafted.Contains((CompanyKey $d.title))) { $verifiedDone++ }
  else { $missing.Add($d.title) | Out-Null }
}

# Full coverage by default; an explicit -Target overrides with a minimum count.
$need    = if ($Target -gt 0) { [Math]::Min($Target, $verified) } else { $verified }
$verdict = if ($verifiedDone -ge $need -and $verified -gt 0) { "OK" } else { "SHORT" }
Write-Output ("auctus-drafts: {0}/{1} verified leads drafted (need {2}) [{3}]" -f $verifiedDone, $verified, $need, $verdict)
if ($missing.Count -gt 0) {
  $sample = ($missing | Select-Object -First 8) -join '; '
  Write-Output ("  undrafted: {0}{1}" -f $sample, $(if ($missing.Count -gt 8) { " ...(+$($missing.Count - 8))" } else { "" }))
}
if ($verdict -eq "OK") { exit 0 } else { exit 1 }
