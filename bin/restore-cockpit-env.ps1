# restore-cockpit-env.ps1 -- rebuild jarvis-ui/.env.local after the 2026-07-28
# repo-restore wipe.
#
# Only three values actually have to be set; everything else the cockpit reads
# has a working in-code default (JARVIS_HTTP_URL -> 127.0.0.1:8765,
# EVENT_BUS_URL -> localhost:8300, NEXT_PUBLIC_JARVIS_TTS_URL -> 127.0.0.1:8001).
#
#   JARVIS_VAULT_PATH  -- every vault read goes through this
#   JARVIS_HTTP_TOKEN  -- MUST byte-match jarvis-voice/.env or the command box
#                         cannot talk to the orchestrator
#   NVIDIA_API_KEY     -- /markets ask, /interview prep, lambo call scripts
#
# Values are copied file-to-file from jarvis-voice/.env and the surviving hermes
# key store. Nothing is printed but per-slot status.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/restore-cockpit-env.ps1

[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"

$RepoRoot  = Split-Path -Parent $PSScriptRoot
$VoiceEnv  = Join-Path $RepoRoot "jarvis-voice\.env"
$Target    = Join-Path $RepoRoot "jarvis-ui\.env.local"
$HermesDir = Join-Path $env:LOCALAPPDATA "hermes"

function Get-EnvValue {
    param([string]$File, [string]$Key)
    if (-not (Test-Path $File)) { return $null }
    foreach ($line in (Get-Content $File -Encoding UTF8)) {
        if ($line -match "^\s*$([regex]::Escape($Key))\s*=\s*(.+?)\s*$") { return $Matches[1] }
    }
    return $null
}

$status = @()

# The shared secret is minted by restore-voice-env.ps1; the cockpit is the other
# half of the pair, so it must be READ from there, never regenerated here.
$httpToken = Get-EnvValue -File $VoiceEnv -Key "JARVIS_HTTP_TOKEN"
if (-not $httpToken) {
    Write-Error "JARVIS_HTTP_TOKEN missing from $VoiceEnv -- run bin/restore-voice-env.ps1 first."
}
$status += "{0,-22} PAIRED with jarvis-voice/.env" -f "JARVIS_HTTP_TOKEN"

# NVIDIA is the cockpit's inference key. kenny's profile is the canonical copy
# (same value across all 14 agent profiles -- fingerprint 0A082B15).
$nvidia = Get-EnvValue -File (Join-Path $HermesDir "profiles\kenny\.env") -Key "NVIDIA_API_KEY"
if (-not $nvidia) { $nvidia = Get-EnvValue -File (Join-Path $HermesDir "profiles\lambo\.env") -Key "NVIDIA_API_KEY" }
$status += "{0,-22} {1}" -f "NVIDIA_API_KEY", $(if ($nvidia) { "RESTORED" } else { "MISSING (markets/interview/script degrade)" })

$vaultPath = $RepoRoot
$status += "{0,-22} SET ($vaultPath)" -f "JARVIS_VAULT_PATH"

$lines = @(
    "# jarvis-ui cockpit env.",
    "# Restored $(Get-Date -Format 'yyyy-MM-dd HH:mm') by bin/restore-cockpit-env.ps1.",
    "# JARVIS_HTTP_TOKEN must stay byte-identical to jarvis-voice/.env -- if you",
    "# rotate one, rotate both or the command box goes silent.",
    "",
    "JARVIS_VAULT_PATH=$vaultPath",
    "JARVIS_HTTP_TOKEN=$httpToken",
    "NVIDIA_API_KEY=$(if ($nvidia) { $nvidia } else { '' })",
    "",
    "# Optional -- markets enrichment. Cockpit runs keyless off Yahoo/RSS/Nasdaq",
    "# without these; FRED only adds macro series.",
    "FRED_API_KEY=",
    "ALPHAVANTAGE_API_KEY="
)

Set-Content -Path $Target -Value ($lines -join "`n") -Encoding utf8

Write-Host "jarvis-ui/.env.local rebuilt -> $Target`n"
$status | ForEach-Object { Write-Host "  $_" }
Write-Host "`nNext: wipe the torn .next and let dev-guard rebuild (see"
Write-Host "      project_jarvis_ui_dev_guard -- a 500 on /api/status means a torn build)."
