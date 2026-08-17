# board/ledger.ps1 -- deterministic scan of decisions/ for kill conditions that are due.
# Class C: no LLM. A "which decisions need scoring" query has a deterministic right answer.
# ASCII only on purpose -- Edit/Write strip the UTF-8 BOM and non-ASCII text turns to mojibake.

[CmdletBinding()]
param(
    [string] $DecisionsDir,
    [int]    $SoonDays  = 14,   # kill check landing within this window counts as DUE SOON
    [int]    $StaleDays = 30,   # never-retro'd and older than this counts as UNSCORED
    [switch] $Json
)

$ErrorActionPreference = 'Stop'

# $PSScriptRoot is not reliably populated in a param default under -File, so resolve here.
if (-not $DecisionsDir) {
    $root = if ($PSScriptRoot) { $PSScriptRoot } else { Split-Path -Parent $MyInvocation.MyCommand.Path }
    $DecisionsDir = Join-Path $root '..\decisions'
}

if (-not (Test-Path $DecisionsDir)) {
    Write-Error "decisions dir not found: $DecisionsDir"
    exit 1
}

$today = (Get-Date).Date
$rows  = @()

foreach ($file in (Get-ChildItem -Path $DecisionsDir -Filter '*.md' -File | Sort-Object Name)) {

    $text = Get-Content -Path $file.FullName -Raw

    # Date comes from the filename -- the only format all three legacy shapes agree on.
    $decided = $null
    if ($file.BaseName -match '^(\d{4})-(\d{2})-(\d{2})-(.+)$') {
        $decided = Get-Date -Year $Matches[1] -Month $Matches[2] -Day $Matches[3] -Hour 0 -Minute 0 -Second 0
        $decided = $decided.Date
        $slug    = $Matches[4]
    } else {
        $slug = $file.BaseName
    }

    # Title: first markdown H1, minus any "Decision: " prefix.
    $title = $slug
    if ($text -match '(?m)^#\s+(.+?)\s*$') {
        $title = $Matches[1] -replace '^Decision:\s*', ''
    }

    # Status tolerates all three legacy shapes: "Status: x", "**Status:** x", "Status: **x**".
    $status = 'unknown'
    if ($text -match '(?im)^\**Status:?\**\s*:?\s*\**([A-Za-z ]+?)\**\s*$') {
        $status = $Matches[1].Trim().ToLower()
    }

    # Kill condition -- written by /board. Legacy decisions have none.
    $killText = $null
    $killDate = $null
    if ($text -match '(?im)^\**Kill condition:?\**\s*:?\s*(.+?)\s*$') {
        $killText = $Matches[1].Trim()
    }
    if ($text -match '(?im)^\**Kill check:?\**\s*:?\s*(\d{4})-(\d{2})-(\d{2})') {
        $killDate = (Get-Date -Year $Matches[1] -Month $Matches[2] -Day $Matches[3] -Hour 0 -Minute 0 -Second 0).Date
    }

    # Retros are append-only "## Retro YYYY-MM-DD" sections. Take the latest.
    $lastRetro = $null
    $retroCount = 0
    foreach ($m in [regex]::Matches($text, '(?im)^##\s+Retro\s+(\d{4})-(\d{2})-(\d{2})')) {
        $retroCount++
        $d = (Get-Date -Year $m.Groups[1].Value -Month $m.Groups[2].Value -Day $m.Groups[3].Value -Hour 0 -Minute 0 -Second 0).Date
        if ($null -eq $lastRetro -or $d -gt $lastRetro) { $lastRetro = $d }
    }

    $ageDays = if ($decided) { [int]($today - $decided).TotalDays } else { $null }

    # Bucket. First rule that binds wins -- same shape as the routing decision procedure.
    $bucket = 'TRACKED'
    $why    = ''

    if ($status -match 'superseded|rejected|closed') {
        $bucket = 'CLOSED'
        $why    = "status=$status"
    }
    elseif ($killDate) {
        $daysToKill = [int]($killDate - $today).TotalDays
        if ($killDate -le $today -and ($null -eq $lastRetro -or $lastRetro -lt $killDate)) {
            $bucket = 'OVERDUE'
            $why    = "kill check was due $($killDate.ToString('yyyy-MM-dd')) ($([Math]::Abs($daysToKill))d ago), no retro since"
        }
        elseif ($daysToKill -le $SoonDays -and $daysToKill -gt 0) {
            $bucket = 'DUE SOON'
            $why    = "kill check in ${daysToKill}d ($($killDate.ToString('yyyy-MM-dd')))"
        }
        else {
            $why = "kill check $($killDate.ToString('yyyy-MM-dd'))"
        }
    }
    elseif ($null -ne $ageDays -and $ageDays -ge $StaleDays -and $retroCount -eq 0) {
        $bucket = 'UNSCORED'
        $why    = "${ageDays}d old, no kill condition on file, never retro'd"
    }
    elseif ($retroCount -eq 0) {
        $why = "${ageDays}d old, never retro'd"
    }
    else {
        $why = "last retro $($lastRetro.ToString('yyyy-MM-dd'))"
    }

    $rows += [pscustomobject]@{
        slug       = $slug
        title      = $title
        decided    = if ($decided) { $decided.ToString('yyyy-MM-dd') } else { $null }
        ageDays    = $ageDays
        status     = $status
        killText   = $killText
        killCheck  = if ($killDate) { $killDate.ToString('yyyy-MM-dd') } else { $null }
        retros     = $retroCount
        lastRetro  = if ($lastRetro) { $lastRetro.ToString('yyyy-MM-dd') } else { $null }
        bucket     = $bucket
        why        = $why
        path       = "decisions/$($file.Name)"
    }
}

if ($Json) {
    $rows | ConvertTo-Json -Depth 4
    exit 0
}

if ($rows.Count -eq 0) {
    Write-Output 'decisions/ is empty. Nothing to score.'
    exit 0
}

$order = @{ 'OVERDUE' = 0; 'DUE SOON' = 1; 'UNSCORED' = 2; 'TRACKED' = 3; 'CLOSED' = 4 }

Write-Output ''
Write-Output "DECISION LEDGER  ($($rows.Count) on file, as of $($today.ToString('yyyy-MM-dd')))"
Write-Output ('-' * 72)

foreach ($group in ($rows | Group-Object bucket | Sort-Object { $order[$_.Name] })) {
    Write-Output ''
    Write-Output "[$($group.Name)]  $($group.Count)"
    foreach ($r in ($group.Group | Sort-Object decided)) {
        Write-Output ("  {0,-42} {1}" -f $r.slug, $r.why)
        if ($r.killText -and $group.Name -in @('OVERDUE', 'DUE SOON')) {
            Write-Output ("  {0,-42} kill: {1}" -f '', $r.killText)
        }
    }
}

$actionable = @($rows | Where-Object { $_.bucket -in @('OVERDUE', 'DUE SOON', 'UNSCORED') })

Write-Output ''
Write-Output ('-' * 72)
if ($actionable.Count -eq 0) {
    Write-Output 'Nothing due. Every live decision is either tracked or scored.'
} else {
    Write-Output "$($actionable.Count) decision(s) need scoring. Run: /decision-retro <slug>"
    foreach ($r in ($actionable | Sort-Object { $order[$_.bucket] }, decided)) {
        Write-Output "  /decision-retro $($r.slug)"
    }
}
Write-Output ''
