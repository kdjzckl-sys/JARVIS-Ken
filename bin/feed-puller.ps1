# JARVIS feed-puller - the self-feeding source for the clipper pipeline.
#
# Polls the RSS/Atom feeds in bin/feeds.json, dedupes against runtime/feed-seen.json,
# and writes each NEW article as an Obsidian-Web-Clipper-shaped markdown clipping into
# JARVIS/wiki/raw/web/. The existing clipping-watcher then triages each one through the
# clipper agent (SKIP / DEFER / INGEST) - so the quality gate already exists; this only
# adds discovery. Bounded by maxPerRun so it can never flood the triage pipeline.
#
# Run:  powershell -NoProfile -ExecutionPolicy Bypass -File bin/feed-puller.ps1 [-DryRun]
# Scheduled as JARVIS-FeedPuller (daily). Logs to runtime/feed-puller.log.

[CmdletBinding()]
param([switch]$DryRun)

$ErrorActionPreference = "Stop"
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$RepoRoot   = (Resolve-Path "$PSScriptRoot\..").Path
$WatchDir   = Join-Path $RepoRoot "JARVIS\wiki\raw\web"
$ConfigFile = Join-Path $PSScriptRoot "feeds.json"
$SeenFile   = Join-Path $RepoRoot "runtime\feed-seen.json"
$Log        = Join-Path $RepoRoot "runtime\feed-puller.log"
$InboxFile  = Join-Path $RepoRoot "inbox.md"

function Write-FeedLog {
    param([string]$m)
    $line = "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') $m"
    try { Add-Content -Path $Log -Value $line -Encoding utf8 } catch {}
    Write-Host $line
}

if (-not (Test-Path $WatchDir))   { throw "Watch dir missing: $WatchDir" }
if (-not (Test-Path $ConfigFile)) { throw "Config missing: $ConfigFile" }

$cfg        = Get-Content $ConfigFile -Raw | ConvertFrom-Json
$maxPerRun  = if ($cfg.maxPerRun)  { [int]$cfg.maxPerRun }  else { 5 }
$maxAgeDays = if ($cfg.maxAgeDays) { [int]$cfg.maxAgeDays } else { 7 }
$cutoff     = (Get-Date).AddDays(-$maxAgeDays)

# --- seen ledger ---
$seen = New-Object System.Collections.Generic.HashSet[string]
if (Test-Path $SeenFile) {
    try { (Get-Content $SeenFile -Raw | ConvertFrom-Json) | ForEach-Object { [void]$seen.Add([string]$_) } } catch {}
}

# --- helpers ---
function Get-NodeText {
    param($node)
    if ($null -eq $node) { return "" }
    if ($node -is [string]) { return $node }
    if ($node.'#text')  { return [string]$node.'#text' }
    if ($node.InnerText) { return [string]$node.InnerText }
    return [string]$node
}

function Get-ItemLink {
    # RSS: <link>url</link> (string). Atom: one or more <link href= rel=> elements.
    param($item)
    $l = $item.link
    if ($l -is [string]) { return $l.Trim() }
    if ($l -is [array]) {
        $alt = $l | Where-Object { $_.rel -eq 'alternate' -or -not $_.rel } | Select-Object -First 1
        if ($alt -and $alt.href) { return [string]$alt.href }
        if ($l[0].href) { return [string]$l[0].href }
    }
    if ($l.href) { return [string]$l.href }
    if ($item.guid) { return (Get-NodeText $item.guid).Trim() }
    return ""
}

function ConvertFrom-HtmlText {
    param([string]$html)
    if ([string]::IsNullOrWhiteSpace($html)) { return "" }
    $t = $html
    $t = [regex]::Replace($t, '(?is)<(script|style).*?</\1>', '')
    $t = [regex]::Replace($t, '(?i)</p>|<br\s*/?>', "`n")
    $t = [regex]::Replace($t, '<[^>]+>', '')
    $t = $t -replace '&nbsp;',' ' -replace '&amp;','&' -replace '&lt;','<' -replace '&gt;','>' `
            -replace '&quot;','"' -replace '&#39;',"'" -replace '&rsquo;',"'" -replace '&lsquo;',"'" `
            -replace '&ldquo;','"' -replace '&rdquo;','"' -replace '&mdash;','-' -replace '&ndash;','-' -replace '&hellip;','...'
    $t = [regex]::Replace($t, '[ \t]+', ' ')
    $t = [regex]::Replace($t, '(\r?\n\s*){3,}', "`n`n")
    return $t.Trim()
}

function ConvertTo-Slug {
    param([string]$text, [int]$maxLen = 60)
    if ([string]::IsNullOrWhiteSpace($text)) { return "untitled" }
    $s = $text.ToLowerInvariant()
    $s = [regex]::Replace($s, "['""``]", "")
    $s = [regex]::Replace($s, "[^a-z0-9]+", "-")
    $s = $s.Trim('-')
    if ($s.Length -gt $maxLen) { $s = $s.Substring(0,$maxLen).TrimEnd('-') }
    if ([string]::IsNullOrWhiteSpace($s)) { return "untitled" }
    return $s
}

# --- collect candidates across all feeds ---
$candidates = @()
foreach ($feed in $cfg.feeds) {
    try {
        # Browser-like UA - some feeds (WordPress, etc.) 403 a non-browser agent.
        $ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
        $resp = Invoke-WebRequest -Uri $feed.url -TimeoutSec 25 -UseBasicParsing -Headers @{ "User-Agent" = $ua }
        # Strip any BOM / leading whitespace before the root tag - [xml] rejects it.
        $raw = [string]$resp.Content
        $lt = $raw.IndexOf('<')
        if ($lt -gt 0) { $raw = $raw.Substring($lt) }
        [xml]$xml = $raw
        $items = @()
        if ($xml.rss)      { $items = @($xml.rss.channel.item) }   # RSS 2.0
        elseif ($xml.feed) { $items = @($xml.feed.entry) }          # Atom
        elseif ($xml.RDF)  { $items = @($xml.RDF.item) }            # RSS 1.0 / RDF (arXiv)

        $feedCount = 0
        foreach ($it in $items) {
            $title = (Get-NodeText $it.title).Trim()
            $link  = Get-ItemLink $it
            if (-not $title -or -not $link) { continue }
            if ($seen.Contains($link))      { continue }

            $dateRaw = $null
            foreach ($df in @('pubDate','published','updated','date')) { if ($it.$df) { $dateRaw = (Get-NodeText $it.$df); break } }
            $date = $null
            if ($dateRaw) { try { $date = [datetime]::Parse($dateRaw) } catch { $date = $null } }
            if ($date -and $date -lt $cutoff) { continue }
            $useDate = if ($date) { $date } else { Get-Date }

            $summary = ""
            foreach ($sf in @('description','summary')) { if ($it.$sf) { $summary = (Get-NodeText $it.$sf); break } }
            if (-not $summary -and $it.content) { $summary = (Get-NodeText $it.content) }

            if ($feed.match) {
                $hay = "$title`n$summary"
                if ($hay -notmatch $feed.match) { continue }
            }

            $candidates += [pscustomobject]@{
                lane = $feed.lane; feed = $feed.name; title = $title
                link = $link; date = $useDate; summary = $summary
            }
            $feedCount++
        }
        Write-FeedLog "feed '$($feed.name)': $feedCount new candidate(s)"
    } catch {
        Write-FeedLog "ERROR feed '$($feed.name)': $($_.Exception.Message)"
    }
}

if ($candidates.Count -eq 0) { Write-FeedLog "no new candidates; done"; return }

$picked = $candidates | Sort-Object date -Descending | Select-Object -First $maxPerRun
Write-FeedLog "picked $($picked.Count) of $($candidates.Count) candidate(s) (maxPerRun=$maxPerRun)"

$written = 0
foreach ($item in $picked) {
    try {
        $datePart = $item.date.ToString('yyyy-MM-dd')
        $slug     = ConvertTo-Slug $item.title
        $target   = Join-Path $WatchDir "$datePart-$slug.md"
        $n = 2
        while (Test-Path $target) { $target = Join-Path $WatchDir "$datePart-$slug-$n.md"; $n++; if ($n -gt 50) { break } }

        $bodyText = ConvertFrom-HtmlText $item.summary
        if ([string]::IsNullOrWhiteSpace($bodyText)) { $bodyText = "(no summary in feed - full article at the source URL above)" }
        $titleEsc = $item.title -replace '"','\"'

        $lines = @(
            "---",
            "title: `"$titleEsc`"",
            "source: `"$($item.link)`"",
            "author:",
            "published:",
            "created: $datePart",
            "description:",
            "tags:",
            "  - `"clippings`"",
            "  - `"auto-feed`"",
            "---",
            "",
            "## $($item.title)",
            "",
            "_Auto-clipped from $($item.feed) ($($item.lane)). Source: $($item.link)_",
            "",
            $bodyText
        )
        $content = ($lines -join "`r`n") + "`r`n"

        if ($DryRun) {
            Write-FeedLog "DRYRUN would write: $(Split-Path -Leaf $target)  <- $($item.feed) | $($item.title)"
        } else {
            # atomic write: temp then move, so the watcher never reads a partial file
            $tmp = [System.IO.Path]::GetTempFileName()
            [System.IO.File]::WriteAllText($tmp, $content, (New-Object System.Text.UTF8Encoding($false)))
            Move-Item -LiteralPath $tmp -Destination $target -Force
            Write-FeedLog "clipped: $(Split-Path -Leaf $target)  <- $($item.feed) | $($item.title)"
        }
        [void]$seen.Add($item.link)
        $written++
    } catch {
        Write-FeedLog "ERROR writing '$($item.title)': $($_.Exception.Message)"
    }
}

if (-not $DryRun -and $written -gt 0) {
    $arr = @($seen)
    if ($arr.Count -gt 2000) { $arr = $arr[($arr.Count-2000)..($arr.Count-1)] }
    ($arr | ConvertTo-Json) | Set-Content -Path $SeenFile -Encoding utf8
    Add-Content -Path $InboxFile -Value "- [$(Get-Date -Format 'yyyy-MM-dd HH:mm')] feed-puller dropped $written new clipping(s) into the triage queue" -Encoding utf8
}

Write-FeedLog "done: $written written"
