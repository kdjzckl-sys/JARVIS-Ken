<#
.SYNOPSIS
  Apply a staged modellab proposal to the Hermes profiles, and record the change
  so a later dispatch can be joined back to the model that produced it.

.DESCRIPTION
  Dry run by default. -Commit writes.

  Three disciplines, all borrowed from routing/apply.ps1 for the same reasons:

    STAGE THEN RATIFY   No agent commits a route change. This script refuses to
                        run unless the proposal carries `ratified_by_kenneth`,
                        which only a human sets.
    BACK UP FIRST       Every profile is copied to
                        config.yaml.pre-modellab-<date>.bak before it is touched.
                        The profiles already carry .pre-mistral-repin and
                        .anthropic-ready backups from earlier repins; this keeps
                        that trail unbroken.
    LEDGER THE CHANGE   Appends to runtime/modellab/assignments.jsonl. This is
                        the JOIN the learning layer needs and does not otherwise
                        have: runtime/agent-usage.log records agent + status +
                        duration but NOT the model, so without a timestamped
                        assignment record there is no way to ask "did dispatch
                        reliability improve after the repin". docs/learning-
                        layers-audit is the standing warning about exactly this
                        - two learning layers that were correctly built and
                        could not learn, because the join never existed.

  It also refreshes the DOCUMENTARY mirror in jarvis-voice/config.yaml's
  `agents:` block. That block is an allowlist; its provider/model fields change
  nothing at dispatch. They are updated anyway, because a mirror that lies is
  worse than no mirror - on 2026-08-30 it claimed mercedes was on Gemini and
  bugatti on Cerebras while both were on a dead NVIDIA id.

.EXAMPLE
  ./bin/modellab/apply.ps1 -Proposal runtime/modellab/bench/<stamp>/proposal.json
  ./bin/modellab/apply.ps1 -Proposal ... -Commit
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Proposal,
    [switch]$Commit,
    [string[]]$Only,
    [switch]$SkipMirror
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
if (-not [System.IO.Path]::IsPathRooted($Proposal)) { $Proposal = Join-Path $RepoRoot $Proposal }
if (-not (Test-Path $Proposal)) { throw "No proposal at $Proposal - run: node bin/modellab/rank.mjs --stage" }

$prop = Get-Content $Proposal -Raw -Encoding UTF8 | ConvertFrom-Json

if ($Commit) {
    $ratified = $false
    if ($prop.PSObject.Properties.Name -contains 'ratified_by_kenneth') { $ratified = [bool]$prop.ratified_by_kenneth }
    if (-not $ratified) {
        throw @"
This proposal is not ratified. Nothing was written.

Read it, then set "ratified_by_kenneth": true in:
  $Proposal

The board stages; Kenneth ratifies. No agent commits a route change.
"@
    }
    if (-not $prop.judged) {
        Write-Warning "This proposal was ranked WITHOUT a judge run. The write/reel/ui families were unscored and excluded - the seats whose primary family is one of those were chosen on secondary evidence only."
    }
}

$profileRoot = Join-Path $env:LOCALAPPDATA 'hermes\profiles'
$stampDate   = Get-Date -Format 'yyyy-MM-dd'
$ledgerPath  = Join-Path $RepoRoot 'runtime\modellab\assignments.jsonl'

# provider id -> the base_url + key binding a profile needs. `custom` is how the
# profiles express "OpenAI-shaped, at this host"; nvidia and gemini are native
# provider names Hermes already understands.
$providerWire = @{
    mistral  = @{ provider = 'custom'; base_url = 'https://api.mistral.ai/v1';   api_key = '${MISTRAL_API_KEY}' }
    cerebras = @{ provider = 'custom'; base_url = 'https://api.cerebras.ai/v1';  api_key = '${CEREBRAS_API_KEY}' }
    nvidia   = @{ provider = 'nvidia'; base_url = $null;                          api_key = $null }
    gemini   = @{ provider = 'gemini'; base_url = $null;                          api_key = $null }
}

# Which env name a profile must be able to reach for each provider. Presence
# only - nothing here reads or prints a value.
$providerKeys = @{
    mistral  = @('MISTRAL_API_KEY')
    cerebras = @('CEREBRAS_API_KEY')
    nvidia   = @('NVIDIA_API_KEY')
    gemini   = @('GOOGLE_API_KEY', 'GEMINI_API_KEY')
}

# KEY REACHABILITY GATE. The keys are NOT uniform across profiles. Measured
# 2026-08-30: only 4 profiles held a Mistral key and 5 a Google key, while 14
# held an NVIDIA one. So a ranking that moves bmw to Gemini or ultron to Mistral
# points a seat at a provider it cannot authenticate against, and the repin turns
# a dead model into a dead key - same silence, new cause. Refuse the seat
# instead, and name the file that needs the line.
#
# THE PROFILE .ENV IS THE ONLY SOURCE. The first version of this gate also
# accepted the hermes ROOT .env as a fallback, on the documented belief that
# Hermes layers root under profile. It does not, for a profiled run:
# `hermes --profile <name>` sets HERMES_HOME to the PROFILE directory, and
# hermes_cli/env_loader.load_hermes_dotenv() then reads <HERMES_HOME>/.env - i.e.
# the profile's own file - as the user env. %LOCALAPPDATA%\hermes\.env is never
# opened. Proven 2026-08-30 by binding GOOGLE_API_KEY in the root and running the
# fleet: ultron still raised "Provider 'gemini' is set in config.yaml but no API
# key was found", and kenny exited with ZERO OUTPUT and status 0 - the silent
# shape that reads as a working agent producing nothing. The root fallback made
# this gate pass 11 seats it should have refused.
function Test-KeyReachable {
    param([string]$Agent, [string]$Provider)
    $names = $providerKeys[$Provider]
    if (-not $names) { return $false }
    $f = Join-Path $profileRoot "$Agent\.env"
    if (-not (Test-Path $f)) { return $false }
    foreach ($line in (Get-Content $f -ErrorAction SilentlyContinue)) {
        foreach ($n in $names) {
            if ($line -match "^\s*(?:export\s+)?$n\s*=\s*\S") { return $true }
        }
    }
    return $false
}

$applied = @(); $skipped = @(); $failed = @()

foreach ($agent in $prop.seats.PSObject.Properties.Name) {
    $seat = $prop.seats.$agent
    if ($Only -and $Only -notcontains $agent) { continue }

    if (-not $seat.proposed) {
        $failed += [pscustomobject]@{ agent = $agent; why = "no candidate cleared the gates for family '$($seat.family)'" }
        continue
    }
    if (-not $seat.change) {
        $skipped += [pscustomobject]@{ agent = $agent; why = "already on $($seat.current)" }
        continue
    }

    $parts    = $seat.proposed -split ':', 2
    $provider = $parts[0]; $model = $parts[1]
    if (-not $providerWire.ContainsKey($provider)) {
        $failed += [pscustomobject]@{ agent = $agent; why = "no wiring recipe for provider '$provider'" }
        continue
    }
    $wire = $providerWire[$provider]

    $cfg = Join-Path $profileRoot "$agent\config.yaml"
    if (-not (Test-Path $cfg)) {
        $failed += [pscustomobject]@{ agent = $agent; why = "no Hermes profile at $cfg" }
        continue
    }

    if (-not (Test-KeyReachable -Agent $agent -Provider $provider)) {
        $need = ($providerKeys[$provider] -join ' or ')
        $failed += [pscustomobject]@{
            agent = $agent
            why   = "cannot reach a $provider key - add $need to $profileRoot\$agent\.env - the PROFILE file, not the hermes root .env, which a profiled run never reads"
        }
        continue
    }

    # Rebuild the `model:` block. Read as raw text and rewrite only that block -
    # a real YAML round-trip would reformat the whole file and lose the comments,
    # and those comments are the only record of why several of these pins exist.
    $lines = [System.IO.File]::ReadAllLines($cfg)
    $start = -1
    for ($i = 0; $i -lt $lines.Count; $i++) { if ($lines[$i] -match '^model:\s*$') { $start = $i; break } }
    if ($start -lt 0) {
        $failed += [pscustomobject]@{ agent = $agent; why = 'no `model:` block in the profile' }
        continue
    }
    $end = $lines.Count
    for ($i = $start + 1; $i -lt $lines.Count; $i++) {
        if ($lines[$i] -match '^\S' ) { $end = $i; break }
    }

    $block = @("model:", "  default: `"$model`"", "  provider: `"$($wire.provider)`"")
    if ($wire.base_url) { $block += "  base_url: `"$($wire.base_url)`"" }
    if ($wire.api_key)  { $block += "  api_key: `"$($wire.api_key)`"" }
    $block += "  # modellab $stampDate - $($seat.family) $($seat.score) (was $($seat.current)). Evidence: $($prop.bench)"

    $new = @()
    if ($start -gt 0) { $new += $lines[0..($start - 1)] }
    $new += $block
    if ($end -lt $lines.Count) { $new += $lines[$end..($lines.Count - 1)] }

    $rec = [pscustomobject]@{
        agent = $agent; family = $seat.family
        from = $seat.current; to = $seat.proposed
        score = $seat.score; incumbent_score = $seat.incumbent_score
        reason = $seat.reason; file = $cfg
    }

    if ($Commit) {
        $bak = "$cfg.pre-modellab-$stampDate.bak"
        if (-not (Test-Path $bak)) { Copy-Item $cfg $bak }
        [System.IO.File]::WriteAllLines($cfg, $new)

        $entry = [ordered]@{
            ts = (Get-Date).ToString('o'); agent = $agent; family = $seat.family
            from = $seat.current; to = $seat.proposed; score = $seat.score
            bench = $prop.bench; backup = $bak
        } | ConvertTo-Json -Compress
        New-Item -ItemType Directory -Force -Path (Split-Path $ledgerPath) | Out-Null
        Add-Content -Path $ledgerPath -Value $entry -Encoding utf8
    }
    $applied += $rec
}

$verb = if ($Commit) { 'APPLIED' } else { 'WOULD APPLY' }
Write-Host ""
Write-Host "$verb  ($($applied.Count) seats)" -ForegroundColor Cyan
foreach ($a in $applied) { Write-Host ("  {0,-11} {1,-9} {2,-34} -> {3}" -f $a.agent, $a.family, $a.from, $a.to) }
if ($skipped.Count) {
    Write-Host ""
    Write-Host "unchanged ($($skipped.Count))"
    foreach ($s in $skipped) { Write-Host ("  {0,-11} {1}" -f $s.agent, $s.why) }
}
if ($failed.Count) {
    Write-Host ""
    Write-Host "NO SAFE MODEL ($($failed.Count)) - these seats stay broken until a candidate clears the gates:" -ForegroundColor Yellow
    foreach ($f in $failed) { Write-Host ("  {0,-11} {1}" -f $f.agent, $f.why) }
}

# --- documentary mirror in jarvis-voice/config.yaml ---------------------------
if ($Commit -and -not $SkipMirror -and $applied.Count) {
    $mirror = Join-Path $RepoRoot 'jarvis-voice\config.yaml'
    if (Test-Path $mirror) {
        $bak = "$mirror.pre-modellab-$stampDate.bak"
        if (-not (Test-Path $bak)) { Copy-Item $mirror $bak }
        $text = [System.IO.File]::ReadAllLines($mirror)
        $changed = 0
        foreach ($a in $applied) {
            $p = ($a.to -split ':', 2)[0]; $m = ($a.to -split ':', 2)[1]
            # Find "  <agent>:" inside the agents block, then rewrite the
            # provider/model lines that follow it. Documentary only - dispatch
            # reads the profile, not this.
            for ($i = 0; $i -lt $text.Count; $i++) {
                if ($text[$i] -match "^  $($a.agent):\s*$") {
                    for ($j = $i + 1; $j -lt [Math]::Min($i + 12, $text.Count); $j++) {
                        if ($text[$j] -match '^  \S') { break }
                        if ($text[$j] -match '^(\s+)provider:\s') { $text[$j] = "$($Matches[1])provider: $p"; $changed++ }
                        if ($text[$j] -match '^(\s+)model:\s')    { $text[$j] = "$($Matches[1])model: $m" }
                    }
                    break
                }
            }
        }
        [System.IO.File]::WriteAllLines($mirror, $text)
        Write-Host ""
        Write-Host "Mirror refreshed in jarvis-voice/config.yaml ($changed provider lines). Documentary only - the profile is the truth."
    }
}

if (-not $Commit) {
    Write-Host ""
    Write-Host "Dry run. Nothing written. Re-run with -Commit once the proposal carries ratified_by_kenneth: true."
}
