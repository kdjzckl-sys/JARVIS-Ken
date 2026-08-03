# Career-pipeline gate - exits 0 when the opportunity board is actually being
# maintained, else 1. Gate for goals/career-pipeline.md (hunter).
#
# The failure this gate exists to catch: areas/network/internship-monitor.md was
# stood up 2026-07-13 and NEVER RAN AGAIN. Three weeks later two of its Tier-1
# entries turned out to be eligibility-blocked and a fellowship closing in 8 days
# was sitting unwatched. A monitor nobody notices has stopped is worse than no
# monitor, because it is trusted. So this gate counts ARTIFACTS and, uniquely,
# checks FRESHNESS - a board that exists but hasn't been touched in days fails.
#
#   1. TRACKED ROLES  - files under areas/career/roles/ carrying the gate fields.
#   2. LIVE PACKETS   - `packet: drafted` roles that are still `status: open`.
#                       Packets on closed roles are archive, not pipeline.
#   3. FRESHNESS      - areas/career/state.md touched within -MaxStaleDays.
#
# All three must clear. A big board with no packets is a reading list; packets
# with no board means it stopped looking; either one going stale is the original
# bug back again.
#
# Deliberately NOT gated on submissions. Kenneth submits every application by
# hand, and gating an agent loop on a human's click would wedge it shut through
# a normal busy week. Submissions are tracked in state.md and reviewed, not gated.
#
#   -MinRoles N      tracked roles required (default 5)
#   -MinLivePackets N open roles carrying a complete packet (default 1)
#   -MaxStaleDays N  days since state.md was last written (default 3)
#
# ASCII-only (PS 5.1 / ANSI).
[CmdletBinding()]
param(
  [int]$MinRoles = 5,
  [int]$MinLivePackets = 1,
  [int]$MaxStaleDays = 3,
  [string]$RepoRoot
)
$ErrorActionPreference = "Stop"
# Resolve in body - $PSScriptRoot is unreliable in PS 5.1 param defaults.
if (-not $RepoRoot) {
  $sd = $PSScriptRoot; if (-not $sd) { $sd = Split-Path -Parent $MyInvocation.MyCommand.Path }
  $RepoRoot = Join-Path $sd '..\..\..'
}
$RepoRoot = (Resolve-Path $RepoRoot).Path

# -- 1. Tracked roles -------------------------------------------------------
# A file counts only when it carries the frontmatter keys the board is parsed
# on. A stub dropped in the directory must not inflate the count, same reason
# the network gate excludes README.md.
$rolesDir = Join-Path $RepoRoot 'areas\career\roles'
$roles = 0
$livePackets = 0
$openRoles = 0
$nearest = $null
$today = Get-Date

if (Test-Path $rolesDir) {
  foreach ($f in (Get-ChildItem -Path $rolesDir -Filter '*.md' -File -ErrorAction SilentlyContinue)) {
    $raw = Get-Content $f.FullName -Raw -ErrorAction SilentlyContinue
    if (-not $raw) { continue }
    if ($raw -notmatch '(?m)^employer:\s*\S') { continue }
    if ($raw -notmatch '(?m)^role:\s*\S')     { continue }
    if ($raw -notmatch '(?m)^status:\s*(\S+)') { continue }
    $roles++
    $status = $Matches[1].Trim()

    if ($status -ne 'open') { continue }
    $openRoles++

    # A packet only counts while the role is still open to apply to.
    if ($raw -match '(?m)^packet:\s*drafted\b') { $livePackets++ }

    # Track the nearest real close date for the operator line below.
    if ($raw -match '(?m)^closes:\s*(\d{4}-\d{2}-\d{2})') {
      # PS 5.1 will not bind TryParseExact from $null/'None' - the culture and
      # style args must be the real types or overload resolution fails outright.
      $d = [datetime]::MinValue
      $ok = [datetime]::TryParseExact(
        $Matches[1], 'yyyy-MM-dd',
        [Globalization.CultureInfo]::InvariantCulture,
        [Globalization.DateTimeStyles]::None,
        [ref]$d)
      if ($ok) {
        if (-not $nearest -or $d -lt $nearest) { $nearest = $d }
      }
    }
  }
}

# -- 2. Freshness -----------------------------------------------------------
# The original bug was silence, not error. LastWriteTime on the board is the
# cheapest honest signal that a pass actually ran.
$stateFile = Join-Path $RepoRoot 'areas\career\state.md'
$staleDays = 9999
if (Test-Path $stateFile) {
  $staleDays = [int][math]::Floor(((Get-Date) - (Get-Item $stateFile).LastWriteTime).TotalDays)
}

# -- Verdict ----------------------------------------------------------------
$okRoles   = $roles -ge $MinRoles
$okPackets = $livePackets -ge $MinLivePackets
$okFresh   = $staleDays -le $MaxStaleDays

$nearestTxt = 'none'
if ($nearest) {
  $daysLeft = [int][math]::Floor(($nearest - $today).TotalDays)
  $nearestTxt = ("{0} ({1}d)" -f $nearest.ToString('yyyy-MM-dd'), $daysLeft)
}

Write-Host ("roles={0}/{1} livePackets={2}/{3} openRoles={4} staleDays={5}/{6} nearestClose={7}" -f `
  $roles, $MinRoles, $livePackets, $MinLivePackets, $openRoles, $staleDays, $MaxStaleDays, $nearestTxt)

if ($okRoles -and $okPackets -and $okFresh) { exit 0 }
if (-not $okRoles)   { Write-Host "SHORT: tracked roles below floor - the board is not being sourced" }
if (-not $okPackets) { Write-Host "SHORT: no complete packet on an open role - tracking without applying" }
if (-not $okFresh)   { Write-Host "SHORT: board is stale - this is the internship-monitor failure repeating" }
exit 1
