<#
.SYNOPSIS
  Agent-Reach enrichment lane -- deterministic people/entity data pull. Class C (no LLM).

.DESCRIPTION
  Wraps the SHA-pinned Agent-Reach zero-config backends (Jina Reader, gh CLI) to pull
  public data on a person or firm, strip it to signal, and write a dossier that
  extro / pirate / hunter / bmw READ. Those agents never hold this tool -- the
  security boundary in docs/PHASE3B-AGENT-REACH-AUDIT-REQUEST.md section 2 stays intact.

  Cost model (docs/token-optimization.md): fetch and strip are deterministic and cost
  ZERO tokens. Only the stripped dossier is ever shown to a model; the raw page never
  enters an agent context. A 24KB Jina page reduces to a few KB of signal here.

  BANNED lanes, enforced by never being called: no cookie backends, no browser-cookie3,
  no logged-in session, no LinkedIn MCP, no Twitter/IG/Facebook/XHS. Those require
  credentials on disk and are refused by CLAUDE.md section 6 (account-ban rule).

.EXAMPLE
  ./bin/enrich/reach.ps1 -Person "Jane Doe" -Firm "Evercore" -Url "https://evercore.com/team/jane-doe"

.EXAMPLE
  ./bin/enrich/reach.ps1 -Person "Some Dev" -Github "someuser" -Lane leads
#>
[CmdletBinding()]
param(
    [string]$Person,
    [string]$Firm = '',
    [string[]]$Url,
    [string]$Github,
    [ValidateSet('network','alumni','jobs','leads')]
    [string]$Lane = 'network',
    [switch]$RawOnly
)

$ErrorActionPreference = 'Stop'

$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
if (-not (Test-Path (Join-Path $RepoRoot 'CLAUDE.md'))) { $RepoRoot = (Get-Location).Path }

$RawDir = Join-Path $RepoRoot 'runtime/enrich/raw'
$OutDir = Join-Path $RepoRoot 'areas/network/enrichment'
foreach ($d in @($RawDir, $OutDir)) {
    if (-not (Test-Path $d)) { New-Item -ItemType Directory -Force -Path $d | Out-Null }
}

function New-Slug {
    param([string]$Text)
    $s = $Text.ToLowerInvariant() -replace '[^a-z0-9]+', '-'
    return $s.Trim('-')
}

# ---------------------------------------------------------------------------
# Strip: the whole token argument. Jina returns the full page including nav,
# cookie banners and footer link walls. Prose is kept and chrome dropped BEFORE
# anything is stored, so no agent ever pays for 20KB of menu markup.
# ---------------------------------------------------------------------------
function Get-Signal {
    param([string]$Markdown)

    $lines = $Markdown -split "`r?`n"
    $keep = New-Object System.Collections.Generic.List[string]
    $seen = New-Object System.Collections.Generic.HashSet[string]

    foreach ($line in $lines) {
        $t = $line.Trim()
        if ($t.Length -eq 0) { continue }
        if ($t -match '^\*\s*\[[^\]]*\]\([^)]*\)\s*$') { continue }
        if ($t -match '^\[[^\]]*\]\([^)]*\)\s*$') { continue }
        if ($t -match '^!\[[^\]]*\]\([^)]*\)\s*$') { continue }
        if ($t -match '^\[!\[') { continue }
        # bare-text nav bullets: short, no sentence punctuation, not a fact
        if ($t -match '^\*\s+' ) {
            $bare = ($t -replace '^\*\s+', '') -replace '\*\*', ''
            if (($bare -split '\s+').Count -le 4 -and $bare -notmatch '[.:,@]|\d') { continue }
        }
        if ($t -match '^\*\*[A-Za-z ]{1,30}\*\*$') { continue }
        if ($t -match '^(Menu|Close|Back|Skip to Content|Toggle|Search|Share this|Cookie|Accept All|Subscribe)\b') { continue }
        if ($t -match '^(\*|-|=|_){3,}$') { continue }
        if (-not $seen.Add($t)) { continue }
        if ($t -notmatch '[A-Za-z]') { continue }
        $keep.Add($t) | Out-Null
    }
    return ($keep -join "`n")
}

function Read-Public {
    param([string]$Target)
    try {
        $resp = Invoke-WebRequest -Uri "https://r.jina.ai/$Target" -TimeoutSec 45 -UseBasicParsing
        # PS 5.1 guesses the charset and mangles UTF-8; decode the raw bytes ourselves.
        $content = $null
        if ($resp.RawContentStream) {
            $ms = New-Object System.IO.MemoryStream
            $resp.RawContentStream.Position = 0
            $resp.RawContentStream.CopyTo($ms)
            $content = [System.Text.Encoding]::UTF8.GetString($ms.ToArray())
            $ms.Dispose()
        }
        if (-not $content) { $content = $resp.Content }
        # Jina returns HTTP 200 even when the upstream page is a 404/403 error page.
        # Fail closed: an error page must never become a dossier.
        $titleLine = ($content -split "`r?`n" | Where-Object { $_ -match '^Title:' } | Select-Object -First 1)
        if ($titleLine -and $titleLine -match '(?i)\b(error\s*[45]\d\d|404|403|not found|page unavailable|access denied|forbidden|just a moment)\b') {
            Write-Warning "reach: REFUSED $Target -- upstream error page ($($titleLine.Trim()))"
            return $null
        }
        return $content
    } catch {
        Write-Warning "reach: read failed for $Target -- $($_.Exception.Message)"
        return $null
    }
}

function Read-Github {
    param([string]$Login)
    if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
        Write-Warning 'reach: gh CLI not on PATH; skipping github lane'
        return $null
    }
    $env:GH_TELEMETRY = 'false'
    $prevEnc = [Console]::OutputEncoding
    [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
    try {
        $ghProfile = & gh api "users/$Login" --jq '{login,name,company,blog,location,bio,email,public_repos,followers,created_at,html_url}' 2>$null
        if ($LASTEXITCODE -ne 0) { throw "gh api users/$Login returned $LASTEXITCODE" }
        $repos = & gh api "users/$Login/repos?sort=pushed&per_page=8" --jq '[.[]|{name,description,language,stargazers_count,pushed_at}]' 2>$null
        return @{ profile = $ghProfile; repos = $repos }
    } catch {
        Write-Warning "reach: github lane failed for $Login -- $($_.Exception.Message)"
        return $null
    } finally {
        [Console]::OutputEncoding = $prevEnc
    }
}

# ---------------------------------------------------------------------------
if (-not $Person -and -not $Url -and -not $Github) {
    throw 'reach: supply at least -Person with -Url/-Github, or a bare -Url.'
}

$subject = if ($Person) { $Person } elseif ($Github) { $Github } else { ([uri]$Url[0]).Host }
$slug = New-Slug $subject
$stamp = (Get-Date).ToString('yyyy-MM-dd')
$sections = New-Object System.Collections.Generic.List[string]
$sourceList = New-Object System.Collections.Generic.List[string]

foreach ($u in @($Url)) {
    if (-not $u) { continue }
    Write-Host "reach: reading $u"
    $raw = Read-Public -Target $u
    if (-not $raw) { continue }
    $rawName = '{0}__{1}__{2}.md' -f $stamp, $slug, (New-Slug ([uri]$u).Host)
    $rawPath = Join-Path $RawDir $rawName
    [System.IO.File]::WriteAllText($rawPath, $raw, (New-Object System.Text.UTF8Encoding $false))
    $signal = Get-Signal -Markdown $raw
    $ratio = if ($raw.Length -gt 0) { [math]::Round(100 - ($signal.Length / $raw.Length * 100)) } else { 0 }
    Write-Host ('reach: {0} -> {1} chars ({2}% stripped)' -f $raw.Length, $signal.Length, $ratio)
    $sections.Add("### Source: $u`n`n$signal")
    $sourceList.Add("- $u (raw: runtime/enrich/raw/$rawName)")
}

if ($Github) {
    Write-Host "reach: github lane for $Github"
    $ghData = Read-Github -Login $Github
    if ($ghData) {
        $ghBlock = "### Source: github.com/$Github`n`n**Profile**`n`n" + '```json' + "`n$($ghData.profile)`n" + '```' + "`n`n**Recent repos**`n`n" + '```json' + "`n$($ghData.repos)`n" + '```'
        $sections.Add($ghBlock)
        $sourceList.Add("- https://github.com/$Github (gh CLI, structured)")
    }
}

if ($sections.Count -eq 0) { throw 'reach: every lane failed -- nothing written.' }

$body = $sections -join "`n`n"
if ($RawOnly) { Write-Output $body; exit 0 }

$sourcesJoined = $sourceList -join "`n"
$dossierPath = Join-Path $OutDir "$slug.md"

$header = @"
---
type: enrichment
subject: "$subject"
firm: "$Firm"
lane: $Lane
collected: $stamp
source_tool: agent-reach@93ae1d18c37b707dec053c7c4f9d91cd8ef8943d (zero-config lanes only)
confidence: unverified-public
---

# $subject

> Public-source enrichment. NOT verified. Every claim below came off a public page and
> must be confirmed before it is used in outreach. No cookie lane, no logged-in session
> and no LinkedIn scrape was used to produce this.

**Firm/org:** $Firm
**Lane:** $Lane
**Collected:** $stamp

## Sources

$sourcesJoined

## Signal

$body
"@

[System.IO.File]::WriteAllText($dossierPath, $header, (New-Object System.Text.UTF8Encoding $false))
Write-Host "reach: dossier -> $dossierPath"
