# log-post.ps1 - the ground-truth capture for the self-improving content loop.
#
# The eval loop + lessons ledger improve against the JUDGE's taste. This closes the
# loop against REALITY: it records which posts actually went live and what they
# produced (booked calls = the Auctus north-star), so reflect-gt.ps1 can distill
# [GT] lessons that OVERRIDE judge-taste ones.
#
# Attribution is keyword-based: each post coins a CTA keyword ("Reply 'seam'"), so
# an inbound reply/call referencing that word attributes cleanly to that post. No
# analytics API, no scraping - Kenneth posts manually, so outcomes are logged here
# (via this helper, never by hand -> avoids the JSON BOM bug that wiped deals.json).
#
# Store: areas/content/auctus/performance.jsonl  (one JSON object per posted piece)
# Written BOM-LESS UTF-8; read defensively strips a BOM if one ever appears.
# PS 5.1 / ASCII-only.
#
#   # register a post you just published (snapshots the current draft):
#   log-post.ps1 register
#   # log its outcome a few days later:
#   log-post.ps1 outcome -Id 2026-07-06-seam -Calls 2 -Replies 5
#   # see what's posted but still un-measured:
#   log-post.ps1 pending
[CmdletBinding()]
param(
  [Parameter(Position=0)][ValidateSet('register','outcome','pending','list')] [string]$Action = 'register',
  [string]$Draft      = "areas\content\auctus\drafts\post.md",
  [string]$Store      = "areas\content\auctus\performance.jsonl",
  [string]$ArchiveDir = "areas\content\auctus\archive",
  [string]$Id,
  [string]$Platform   = "linkedin",
  [string]$Posted,                 # yyyy-MM-dd; default today on register
  [int]$Calls       = -1,          # -1 = leave unset
  [int]$Replies     = -1,
  [int]$Impressions = -1,
  [int]$StaleDays   = 3
)
$ErrorActionPreference = "Stop"
$utf8 = New-Object System.Text.UTF8Encoding($false)

function Read-Store([string]$path) {
  if (-not (Test-Path -LiteralPath $path)) { return @() }
  $rows = @()
  foreach ($ln in (Get-Content -LiteralPath $path -Encoding UTF8)) {
    $t = $ln -replace "^\xEF\xBB\xBF",""
    if ([string]::IsNullOrWhiteSpace($t)) { continue }
    try { $rows += ($t | ConvertFrom-Json) } catch { }
  }
  return $rows   # caller wraps with @(); a unary-comma here + @() double-wraps the 1-row case
}
function Write-Store([string]$path, $rows) {
  $lines = @($rows | ForEach-Object { $_ | ConvertTo-Json -Compress -Depth 6 })
  [System.IO.File]::WriteAllLines($path, $lines, $utf8)   # BOM-less
}

switch ($Action) {

  'register' {
    if (-not (Test-Path -LiteralPath $Draft)) { throw "no draft at $Draft" }
    $raw = (Get-Content -LiteralPath $Draft -Raw -Encoding UTF8) -replace "^\xEF\xBB\xBF",""
    $hook = ($raw -split "`n" | Where-Object { $_.Trim() } | Select-Object -First 1).Trim()
    # ASCII-clean the stored hook (snapshots keep full UTF-8; this label field stays
    # ASCII so no downstream ANSI read can mangle it).
    $hook = $hook.Replace([char]0x2019,"'").Replace([char]0x2018,"'").Replace([char]0x201C,'"').Replace([char]0x201D,'"')
    $hook = $hook.Replace([char]0x2014,'-').Replace([char]0x2013,'-').Replace([string][char]0x2026,'...')
    $hook = ($hook -replace '[^\x20-\x7E]','')
    if ($hook.Length -gt 140) { $hook = $hook.Substring(0,140) }
    $kwm = [regex]::Match($raw, "(?i)reply\s+[""']([A-Za-z0-9]+)[""']")
    $kw  = if ($kwm.Success) { $kwm.Groups[1].Value.ToLower() } else { "" }
    $date = if ($Posted) { $Posted } else { Get-Date -Format 'yyyy-MM-dd' }
    if (-not $Id) {
      $slug = if ($kw) { $kw } else { ((($hook -replace '[^A-Za-z0-9 ]','') -split '\s+' | Select-Object -First 4) -join '-') }
      $slug = ($slug.ToLower() -replace '[^a-z0-9-]','').Trim('-')
      $Id = "$date-$slug"
    }
    $rows = @(Read-Store $Store)
    if ($rows | Where-Object { $_.id -eq $Id }) { $Id = "$Id-2" }
    if (-not (Test-Path -LiteralPath $ArchiveDir)) { New-Item -ItemType Directory -Path $ArchiveDir -Force | Out-Null }
    $snap = Join-Path $ArchiveDir "$Id.md"
    [System.IO.File]::WriteAllText($snap, $raw, $utf8)
    $row = [ordered]@{
      id=$Id; posted=$date; platform=$Platform; cta_keyword=$kw; hook=$hook
      impressions=$null; replies=$null; calls_booked=$null; status="posted"; snapshot="$ArchiveDir\$Id.md"
    }
    $rows += [pscustomobject]$row
    Write-Store $Store $rows
    Write-Output ("logged: {0}  kw='{1}'  -> {2}" -f $Id, $kw, $snap)
    Write-Output "  log its outcome later:  log-post.ps1 outcome -Id $Id -Calls <n> [-Replies <n>]"
  }

  'outcome' {
    if (-not $Id) { throw "outcome needs -Id (see: log-post.ps1 list)" }
    $rows = @(Read-Store $Store)
    $hit = @($rows | Where-Object { $_.id -eq $Id }) | Select-Object -First 1   # force scalar, never a 1-element array
    if (-not $hit) { throw "no post with id '$Id' (see: log-post.ps1 list)" }
    if ($Calls       -ge 0) { $hit.calls_booked = $Calls }
    if ($Replies     -ge 0) { $hit.replies      = $Replies }
    if ($Impressions -ge 0) { $hit.impressions  = $Impressions }
    if ($hit.calls_booked -ne $null) { $hit.status = "measured" }
    Write-Store $Store $rows
    Write-Output ("outcome: {0}  calls={1} replies={2} impressions={3}  status={4}" -f `
      $hit.id, $hit.calls_booked, $hit.replies, $hit.impressions, $hit.status)
  }

  'pending' {
    $rows = @(Read-Store $Store)
    $cut = (Get-Date).AddDays(-$StaleDays)
    $due = $rows | Where-Object {
      ($_.calls_booked -eq $null) -and $_.posted -and ([datetime]$_.posted -le $cut)
    }
    if (-not $due) { Write-Output "pending: none - every posted piece older than $StaleDays d has an outcome logged."; break }
    Write-Output ("pending outcome ({0} posted >= {1}d ago, no calls logged):" -f @($due).Count, $StaleDays)
    foreach ($r in $due) { Write-Output ("  {0}  kw='{1}'  posted {2}  ::  {3}" -f $r.id, $r.cta_keyword, $r.posted, $r.hook) }
    Write-Output "  log with:  log-post.ps1 outcome -Id <id> -Calls <n>"
  }

  'list' {
    $rows = @(Read-Store $Store)
    if (-not $rows) { Write-Output "no posts logged yet."; break }
    foreach ($r in $rows) { Write-Output ("{0,-24} {1,-9} calls={2,-4} status={3,-9} {4}" -f `
      $r.id, $r.platform, $(if($r.calls_booked -eq $null){'-'}else{$r.calls_booked}), $r.status, $r.cta_keyword) }
  }
}
