# ingest-social.ps1 - land a historical social corpus into a content performance store.
#
# WHAT THIS IS FOR. The Auctus content lane had ONE row (2026-08-16-sync) against 29
# Instagram posts and a LinkedIn company page that ran near-daily until 2026-04-06.
# Those posts predate JARVIS entirely - the journal starts 2026-05-29 - so they were
# never measured. This brings them in.
#
# THEY ARE ARTIFACTS, NOT OUTCOMES. Read this before changing anything here:
#
#   - `calls_booked` is left NULL. It is the Auctus north star and the only field
#     reflect-gt.ps1 splits winners from duds on. Nobody knows those numbers yet, and a
#     guessed one becomes a [GT] lesson that OVERRIDES judge-taste lessons - worse than
#     no lesson. Kenneth sets them with `log-post.ps1 outcome` or the -CallsFor map.
#   - Engagement (likes/comments/impressions) rides along in its own fields and is
#     labelled `outcome_source = "social-export"`. At 26 IG followers the spread was
#     1-2 likes a post, which is under reflect-gt's noise floor by design. Recording it
#     is fine; SCORING on it would be learning from a coin flip.
#   - `resolver = "auto"` on every row. 29 backfilled posts dated March-April are all
#     instantly past the 3-day staleness cut, so without this they would flood the
#     morning brief's overdue list and bury the one line Kenneth can act on. That is
#     the same reason dyno's 856 pending verdicts are auto. An unanswerable nag is a
#     nag that gets ignored.
#
# WHY IT SNAPSHOTS EACH CAPTION. reflect-gt.ps1 contrasts the actual TEXT, and
# optimize.ps1's replay metric requires >= 4 DISTINCT .md artifacts. A row with no
# snapshot is invisible to both.
#
# INPUT: a normalized CSV. The platform exports are NOT parsed directly and that is
# deliberate - guessing LinkedIn's or Instagram's export schema would be building on
# air. Produce this shape from whatever source (their export, a CDP scrape, hand-paste)
# and an adapter can be written once a real export is in hand.
#
#   platform,date,url,caption,likes,comments,impressions
#   instagram,2026-04-06,https://...,"Most decisions are about certainty...",2,0,
#   linkedin,2026-04-06,https://...,"There is no shortage of real estate deals...",1,0,35
#
# `date` must be yyyy-MM-dd. `caption` is the full post text. Blank numerics are null.
#
# Idempotent by id. Dry-run by default; -Apply writes.
# PS 5.1 / ASCII-only.
#
#   ingest-social.ps1 -Csv corpus.csv                 # preview
#   ingest-social.ps1 -Csv corpus.csv -Apply
#   ingest-social.ps1 -Csv corpus.csv -Brand altego -Apply
[CmdletBinding()]
param(
  [Parameter(Mandatory=$true)][string]$Csv,
  [ValidateSet("auctus","altego","nissan","research")][string]$Brand = "auctus",
  [switch]$Apply
)
$ErrorActionPreference = "Stop"

$RepoRoot   = (Resolve-Path "$PSScriptRoot\..\..").Path.TrimEnd('\')
$Store      = Join-Path $RepoRoot ("areas\content\{0}\performance.jsonl" -f $Brand)
$ArchiveDir = Join-Path $RepoRoot ("areas\content\{0}\archive" -f $Brand)
. (Join-Path $PSScriptRoot "gt-write.ps1")

if (-not (Test-Path -LiteralPath $Csv)) { Write-Error "ingest-social: no CSV at $Csv"; exit 1 }

function ConvertTo-Slug([string]$text, [int]$words = 6) {
  # Mirrors log-post.ps1's id style so hand-registered and imported rows sort together.
  $t = (ConvertTo-GtAscii $text 400).ToLowerInvariant()
  $t = $t -replace '[^a-z0-9 ]',' ' -replace '\s+',' '
  $parts = @($t.Trim() -split ' ' | Where-Object { $_.Length -gt 2 } | Select-Object -First $words)
  $slug = ($parts -join '-')
  if (-not $slug) { $slug = "post" }
  if ($slug.Length -gt 60) { $slug = $slug.Substring(0,60).TrimEnd('-') }
  return $slug
}

function Get-CtaKeyword([string]$caption) {
  # The attribution model is keyword-based ("Reply 'sync'"). Most of the March-April
  # corpus has no coined keyword, and that is worth surfacing rather than inventing:
  # a post with no keyword cannot be traced to a booked call, so its outcome has to be
  # judged by hand forever.
  $m = [regex]::Match($caption, '(?i)\b(?:reply|comment|dm)\s+["'']([a-z0-9 ]{2,20})["'']')
  if ($m.Success) { return $m.Groups[1].Value.Trim().ToLowerInvariant() }
  return ""
}

$rows = @()
try { $rows = @(Import-Csv -LiteralPath $Csv) } catch { Write-Error "ingest-social: CSV unreadable - $_"; exit 1 }
if ($rows.Count -eq 0) { Write-Output "ingest-social: CSV has no rows."; exit 0 }

$required = @('platform','date','caption')
foreach ($r in $required) {
  if (-not ($rows[0].PSObject.Properties.Name -contains $r)) {
    Write-Error "ingest-social: CSV is missing required column '$r'. Needed: platform,date,caption (url,likes,comments,impressions optional)."
    exit 1
  }
}

$existing = @{}
foreach ($e in (Read-GtStore $Store)) { $existing[[string]$e.id] = $true }

$new = @(); $skipped = 0; $noKeyword = 0
foreach ($r in $rows) {
  $date = ([string]$r.date).Trim()
  if ($date -notmatch '^\d{4}-\d{2}-\d{2}$') { Write-Output ("  skip: bad date '{0}'" -f $date); $skipped++; continue }
  $caption = [string]$r.caption
  if ([string]::IsNullOrWhiteSpace($caption)) { Write-Output ("  skip: empty caption on {0}" -f $date); $skipped++; continue }

  # PLATFORM GOES IN THE ID. The same creative was cross-posted to both platforms on the
  # same day - 4 of the April 5 posts are identical text on Instagram and LinkedIn. On a
  # date+slug id those collide and one silently loses, taking its metrics with it. Which
  # is a shame, because the cross-posted pairs are the most interesting rows in the set:
  # same copy, same day, two audiences, and only LinkedIn reports impressions.
  $plat = ([string]$r.platform).Trim().ToLowerInvariant()
  $tag  = switch ($plat) { "linkedin" { "li" } "instagram" { "ig" } default { if ($plat) { $plat.Substring(0,[Math]::Min(2,$plat.Length)) } else { "xx" } } }
  $id = "{0}-{1}-{2}" -f $date, $tag, (ConvertTo-Slug $caption)
  if ($existing.ContainsKey($id)) { $skipped++; continue }

  $kw = Get-CtaKeyword $caption
  if (-not $kw) { $noKeyword++ }

  function NumOrNull($v) { if ([string]::IsNullOrWhiteSpace([string]$v)) { return $null }; try { return [int]$v } catch { return $null } }

  $snapRel = "areas\content\{0}\archive\{1}.md" -f $Brand, $id
  $new += [pscustomobject]@{
    Id       = $id
    Row      = [ordered]@{
      id             = $id
      posted         = $date
      platform       = ([string]$r.platform).Trim().ToLowerInvariant()
      cta_keyword    = $kw
      hook           = (ConvertTo-GtAscii $caption 200)
      impressions    = (NumOrNull $r.impressions)
      replies        = (NumOrNull $r.comments)
      calls_booked   = $null                     # NEVER guessed - see the header
      status         = "posted"
      snapshot       = $snapRel
      likes          = (NumOrNull $r.likes)
      url            = ([string]$r.url).Trim()
      resolver       = "auto"                    # keeps a 29-row backfill out of the nag
      outcome_source = "social-export"
      corpus         = $true                     # imported history, not a live register
    }
    Caption  = $caption
    SnapAbs  = (Join-Path $RepoRoot $snapRel)
  }
  $existing[$id] = $true
}

Write-Output ("ingest-social[{0}]: {1} new, {2} skipped (duplicate or invalid) of {3} CSV row(s)" -f `
  $Brand, $new.Count, $skipped, $rows.Count)
if ($noKeyword -gt 0) {
  Write-Output ("  {0} post(s) coined NO CTA keyword - attribution is keyword-based, so those cannot be traced to a booked call and must be judged by hand." -f $noKeyword)
}
foreach ($n in ($new | Select-Object -First 8)) {
  Write-Output ("    {0}  [{1}]  likes={2}" -f $n.Id, $n.Row.platform, $(if ($null -eq $n.Row.likes) { "-" } else { $n.Row.likes }))
}
if ($new.Count -gt 8) { Write-Output ("    ...and {0} more" -f ($new.Count - 8)) }

if (-not $Apply) { Write-Output "DRY RUN - nothing written. Re-run with -Apply."; exit 0 }
if ($new.Count -eq 0) { exit 0 }

if (-not (Test-Path -LiteralPath $ArchiveDir)) { New-Item -ItemType Directory -Path $ArchiveDir -Force | Out-Null }
$enc = New-Object System.Text.UTF8Encoding($false)
foreach ($n in $new) {
  # Snapshot the caption VERBATIM - not ASCII-scrubbed. The judge and the replay metric
  # score the real text, and stripping an em-dash out of a post changes what is being
  # judged. Only the store's own short `hook` field is scrubbed, because that one is
  # re-read and re-written on every outcome update.
  [System.IO.File]::WriteAllText($n.SnapAbs, ($n.Caption.TrimEnd() + "`r`n"), $enc)
  Append-GtLine -Path $Store -Line (([pscustomobject]$n.Row) | ConvertTo-Json -Compress -Depth 5)
}

$problems = Test-GtStore $Store
if ($problems.Count -gt 0) {
  Write-Error ("ingest-social: store invariants BROKEN after write:`n  " + ($problems -join "`n  "))
  exit 1
}
Write-Output ("ingest-social: wrote {0} row(s) + {1} snapshot(s); store invariants clean." -f $new.Count, $new.Count)
Write-Output "calls_booked is null on every row. Set it where you actually remember:"
Write-Output "  bin\loops\log-post.ps1 outcome -Id <id> -Calls <n>"
exit 0
