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
#   # record a post that went live BEFORE this lane was wired (history):
#   log-post.ps1 backfill -Id 2026-07-05-seam -Posted 2026-07-05 `
#     -Draft areas\content\auctus\archive\2026-07-05-seam.md -Calls 0
#
# NOTE on backfill: reflect-gt.ps1 needs MinWinners call-bookers AND MinDuds
# zero-call posts (2 each) before it will contrast them. Backfill exists to cross
# that floor from real history. It takes explicit values only - there is no
# inferred date and no assumed outcome, because a fabricated row would teach the
# loop a lie that then OVERRIDES judge-taste lessons.
[CmdletBinding()]
param(
  [Parameter(Position=0)][ValidateSet('register','outcome','pending','list','backfill')] [string]$Action = 'register',
  [string]$Draft      = "areas\content\auctus\drafts\post.md",
  [string]$Store      = "areas\content\auctus\performance.jsonl",
  [string]$ArchiveDir = "areas\content\auctus\archive",
  [string]$Id,
  [string]$Platform   = "",        # inferred from the store when blank: auctus -> linkedin,
                                   # altego -> instagram; any other store must say (see below)
  [string]$Posted,                 # yyyy-MM-dd; default today on register
  [int]$Calls       = -1,          # -1 = leave unset
  [int]$Replies     = -1,
  [int]$Impressions = -1,
  [int]$StaleDays   = 3,
  [string]$Via        = "",        # Alt. Ego ?via= tag this post links to (e.g. kenneth-ep6). Optional;
                                   # it is the join key bin/loops/mkt/gt-adapt.py uses for [GT].
  [string]$Keyword    = ""         # explicit CTA keyword (wins over extraction). Use it when the copy
                                   # coins one in a form the extractor does not read.
)
$ErrorActionPreference = "Stop"
$utf8 = New-Object System.Text.UTF8Encoding($false)

# PLATFORM IS EVIDENCE, NOT A LABEL (2026-10-08). The default used to be a hard-coded
# "linkedin", and /posted passes no platform, so every Alt. Ego reel registered through
# it would have landed in areas/content/altego/performance.jsonl as a LinkedIn post -
# corrupting exactly the [GT] rows the market bridge and reflect-gt contrast by channel.
# Now: an explicit -Platform always wins; a blank one is inferred from the store's brand
# folder only where the brand has ONE primary channel; anything else refuses rather
# than guesses. Only register/backfill write a platform, so only they resolve it.
$KnownPlatforms = @('linkedin','instagram','tiktok','youtube','x','reddit','newsletter','email','other')
function Resolve-Platform([string]$given, [string]$store) {
  if ($given) {
    $g = $given.Trim().ToLowerInvariant()
    if ($KnownPlatforms -notcontains $g) { throw ("-Platform '{0}' is not one of: {1}" -f $given, ($KnownPlatforms -join ', ')) }
    return $g
  }
  $s = ($store -replace '/','').ToLowerInvariant()
  if ($s -like '*\content\altego\*') { return 'instagram' }
  if ($s -like '*\content\auctus\*') { return 'linkedin' }
  throw ("no -Platform given and none can be inferred for store '{0}'. Pass -Platform <{1}>." -f $store, ($KnownPlatforms -join '|'))
}
if ($Action -in @('register','backfill')) { $Platform = Resolve-Platform $Platform $Store }
# Same shape PRISM's server accepts (os/altego/attribution/README.md): <source>-ep<N>,
# source 2-16 lowercase letters/digits, N 1-999. A malformed tag would join to nothing
# and silently leave the post unscored forever, so it is refused here instead.
if ($Via) {
  $Via = $Via.Trim().ToLowerInvariant()
  if ($Via -notmatch '^[a-z0-9]{2,16}-ep([1-9][0-9]{0,2})$') { throw ("-Via '{0}' is not <source>-ep<N> (e.g. kenneth-ep6)" -f $Via) }
}

# CTA KEYWORD = THE ATTRIBUTION KEY (widened 2026-10-09). This used to match only
# `reply "word"`. The reel generators coin `(//word)` in the caption (141 of 300
# Auctus queue captions on 2026-10-09; 0 of 300 used `reply "X"`), so every reel
# registered here logged cta_keyword="" and keyword attribution went dark.
# Same two forms, same order, as extractCtaKeyword in
# jarvis-ui/apps/web/lib/performance.ts, so the cockpit and this CLI agree:
#   1. `//word`  - the reel form. The look-behind refuses `://`, so a URL in the
#                  copy (https://example.com) never becomes the keyword "example".
#   2. `reply|comment|dm|text "word"` (straight or curly quotes) - the hand-written
#                  LinkedIn form, kept so existing drafts still resolve.
# An explicit -Keyword always wins. No match returns "" - never a guess.
function Get-CtaKeyword([string]$text, [string]$explicit) {
  if ($explicit) {
    $k = $explicit.Trim().TrimStart('/').ToLowerInvariant()
    if ($k -notmatch '^[a-z0-9][a-z0-9_-]{1,31}$') { throw ("-Keyword '{0}' must be 2-32 chars of a-z 0-9 _ -" -f $explicit) }
    return $k
  }
  $m = [regex]::Match($text, '(?:^|[^:\w/])//([A-Za-z0-9][A-Za-z0-9_-]*)')
  if ($m.Success) { return $m.Groups[1].Value.ToLowerInvariant() }
  $q = "[""'" + [char]0x2018 + [char]0x2019 + [char]0x201C + [char]0x201D + "]"
  $m = [regex]::Match($text, "(?i)\b(?:reply|comment|dm|text)\s+$q([A-Za-z0-9][A-Za-z0-9_-]*)$q")
  if ($m.Success) { return $m.Groups[1].Value.ToLowerInvariant() }
  return ""
}

# ONE KEYWORD, ONE POST (2026-10-19, ANVIL). Reel -> lead attribution joins a lead to the post whose CTA keyword
# it names (os/forge/reels-own/own_posts.py attribute). A keyword on two posts in the same store attributes to
# neither, so a second post may not reuse one: refuse before anything is written. An empty keyword on a reel
# platform still registers, but says plainly that the post can't be traced to a lead.
function Assert-UniqueKeyword([string]$kw, [string]$store, [string]$id) {
  if (-not $kw) { return }
  $dup = @(Read-Store $store | Where-Object { $_.cta_keyword -and ($_.cta_keyword.ToLowerInvariant() -eq $kw) -and ($_.id -ne $id) })
  if ($dup.Count -gt 0) {
    throw ("CTA keyword '{0}' is already on {1} in {2}. A shared keyword attributes to neither post. Coin a new one and pass -Keyword <word>." -f $kw, (($dup | ForEach-Object { $_.id }) -join ', '), $store)
  }
}
function Write-KeywordWarning([string]$kw, [string]$platform, [string]$via) {
  if (-not $kw -and ($platform -in @('instagram','tiktok','youtube')) -and -not $via) {
    Write-Output "  UNATTRIBUTABLE: no CTA keyword on this reel. A lead can't be traced to it; pass -Keyword <word> next time."
  }
}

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
    $kw  = Get-CtaKeyword $raw $Keyword
    Assert-UniqueKeyword $kw $Store ''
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
    if ($Via) { $row['via'] = $Via }
    $rows += [pscustomobject]$row
    Write-Store $Store $rows
    Write-Output ("logged: {0}  platform={1}  kw='{2}'  -> {3}" -f $Id, $Platform, $kw, $snap)
    Write-KeywordWarning $kw $Platform $Via
    Write-Output "  log its outcome later:  log-post.ps1 outcome -Id $Id -Calls <n> [-Replies <n>]"
  }

  'backfill' {
    # Historical capture: a post that went live before this lane was wired. Unlike
    # 'register' (which defaults the date to today and snapshots the live draft),
    # every field here must be supplied - we are asserting history, so nothing is
    # inferred. Idempotent by id: re-running updates the outcome, never duplicates.
    if (-not $Id)     { throw "backfill needs -Id (e.g. 2026-07-05-seam)" }
    if (-not $Posted) { throw "backfill needs -Posted yyyy-MM-dd (the real post date)" }
    $d = [datetime]::MinValue
    if (-not [datetime]::TryParseExact($Posted,'yyyy-MM-dd',[Globalization.CultureInfo]::InvariantCulture,[Globalization.DateTimeStyles]::None,[ref]$d)) {
      throw "backfill -Posted must be yyyy-MM-dd (got '$Posted')"
    }
    if ($d -gt (Get-Date)) { throw "backfill -Posted is in the future ($Posted)" }
    if (-not (Test-Path -LiteralPath $Draft)) { throw "backfill needs -Draft <path to the copy as posted>; none at $Draft" }

    $raw = (Get-Content -LiteralPath $Draft -Raw -Encoding UTF8) -replace "^\xEF\xBB\xBF",""
    if ([string]::IsNullOrWhiteSpace($raw)) { throw "backfill: draft at $Draft is empty" }
    $hook = ($raw -split "`n" | Where-Object { $_.Trim() } | Select-Object -First 1).Trim()
    $hook = $hook.Replace([char]0x2019,"'").Replace([char]0x2018,"'").Replace([char]0x201C,'"').Replace([char]0x201D,'"')
    $hook = $hook.Replace([char]0x2014,'-').Replace([char]0x2013,'-').Replace([string][char]0x2026,'...')
    $hook = ($hook -replace '[^\x20-\x7E]','')
    if ($hook.Length -gt 140) { $hook = $hook.Substring(0,140) }
    $kw  = Get-CtaKeyword $raw $Keyword

    if (-not (Test-Path -LiteralPath $ArchiveDir)) { New-Item -ItemType Directory -Path $ArchiveDir -Force | Out-Null }
    $snap = Join-Path $ArchiveDir "$Id.md"
    # Don't clobber a snapshot that IS the source we were handed.
    if ((Resolve-Path -LiteralPath $Draft).Path -ne (Join-Path (Resolve-Path -LiteralPath $ArchiveDir).Path "$Id.md")) {
      [System.IO.File]::WriteAllText($snap, $raw, $utf8)
    }

    $rows = @(Read-Store $Store)
    $hit  = @($rows | Where-Object { $_.id -eq $Id }) | Select-Object -First 1
    if ($hit) {
      # Already present - update the outcome in place rather than duplicating.
      if ($Calls   -ge 0) { $hit.calls_booked = $Calls }
      if ($Replies -ge 0) { $hit.replies      = $Replies }
      if ($Impressions -ge 0) { $hit.impressions = $Impressions }
      if ($hit.calls_booked -ne $null) { $hit.status = "measured" }
      Write-Store $Store $rows
      Write-Output ("backfill: updated existing {0}  calls={1} status={2}" -f $hit.id, $hit.calls_booked, $hit.status)
      break
    }

    $row = [ordered]@{
      id=$Id; posted=$Posted; platform=$Platform; cta_keyword=$kw; hook=$hook
      impressions=$(if($Impressions -ge 0){$Impressions}else{$null})
      replies=$(if($Replies -ge 0){$Replies}else{$null})
      calls_booked=$(if($Calls -ge 0){$Calls}else{$null})
      status=$(if($Calls -ge 0){"measured"}else{"posted"})
      snapshot="$ArchiveDir\$Id.md"
    }
    if ($Via) { $row['via'] = $Via }
    Assert-UniqueKeyword $kw $Store $Id
    $rows += [pscustomobject]$row
    Write-Store $Store $rows
    Write-Output ("backfill: {0}  posted={1}  kw='{2}'  calls={3}  status={4}" -f `
      $Id, $Posted, $kw, $(if($Calls -ge 0){$Calls}else{'-'}), $row.status)
    if ($Calls -lt 0) {
      Write-Output "  no -Calls given: logged as posted-but-unmeasured. reflect-gt ignores it until an outcome lands."
    }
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
