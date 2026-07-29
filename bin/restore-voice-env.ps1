# restore-voice-env.ps1 -- repopulate jarvis-voice/.env from the surviving
# hermes per-profile key store.
#
# CONTEXT (2026-07-28): a repo restore wiped every gitignored file, including
# jarvis-voice/.env. The keys themselves survived outside the repo in
# %LOCALAPPDATA%\hermes (main .env + per-agent profiles), so the voice
# orchestrator's key slots can be rebuilt locally without visiting any provider
# console.
#
# Values are copied file-to-file. Nothing is printed but the resolved/missing
# status of each slot.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/restore-voice-env.ps1

[CmdletBinding()]
param(
    # Leave GROQ_API_KEY empty (the key is known-compromised but unrotated).
    [switch]$SkipGroq
)

$ErrorActionPreference = "Stop"

$RepoRoot  = Split-Path -Parent $PSScriptRoot
$HermesDir = Join-Path $env:LOCALAPPDATA "hermes"
$Target    = Join-Path $RepoRoot "jarvis-voice\.env"

if (-not (Test-Path $HermesDir)) { Write-Error "hermes key store not found: $HermesDir" }

# Read a single KEY=value out of an env file. Returns $null when absent/blank.
function Get-EnvValue {
    param([string]$File, [string]$Key)
    if (-not (Test-Path $File)) { return $null }
    foreach ($line in (Get-Content $File -Encoding UTF8)) {
        if ($line -match "^\s*$([regex]::Escape($Key))\s*=\s*(.+?)\s*$") { return $Matches[1] }
    }
    return $null
}

$mainEnv = Join-Path $HermesDir ".env"
$prof    = Join-Path $HermesDir "profiles"

# jarvis-voice slot  <-  source file / key in the hermes store
$slots = [ordered]@{
    "GROQ_API_KEY"            = @{ File = $mainEnv;                              Key = "GROQ_API_KEY" }
    "GOOGLE_API_KEY_MERCEDES" = @{ File = (Join-Path $prof "mercedes\.env");     Key = "GOOGLE_API_KEY" }
    "MISTRAL_API_KEY"         = @{ File = $mainEnv;                              Key = "MISTRAL_API_KEY" }
    "CEREBRAS_API_KEY"        = @{ File = $mainEnv;                              Key = "CEREBRAS_API_KEY" }
    "GOOGLE_API_KEY_FERRARI"  = @{ File = (Join-Path $prof "ferrari\.env");      Key = "GOOGLE_API_KEY" }
    "ELEVENLABS_API_KEY"      = @{ File = $mainEnv;                              Key = "ELEVENLABS_API_KEY" }
}

$resolved = [ordered]@{}
$status   = @()

foreach ($slot in $slots.Keys) {
    if ($SkipGroq -and $slot -eq "GROQ_API_KEY") {
        $resolved[$slot] = ""
        $status += "{0,-26} SKIPPED (compromised, unrotated)" -f $slot
        continue
    }
    $v = Get-EnvValue -File $slots[$slot].File -Key $slots[$slot].Key
    $resolved[$slot] = if ($v) { $v } else { "" }
    $status += "{0,-26} {1}" -f $slot, $(if ($v) { "RESTORED" } else { "MISSING (fill by hand)" })
}

# HTTP channel token: no surviving copy -- the cockpit's matching value was wiped
# too, so both sides get a freshly minted shared secret.
$chars = (48..57) + (65..90) + (97..122) | ForEach-Object { [char]$_ }
$httpToken = -join (1..48 | ForEach-Object { $chars | Get-Random })
$resolved["JARVIS_HTTP_TOKEN"] = $httpToken
$status += "{0,-26} MINTED (new shared secret)" -f "JARVIS_HTTP_TOKEN"

# Email channel: dedicated-mailbox app password, no surviving copy anywhere.
$resolved["JARVIS_EMAIL_PASSWORD"] = ""
$status += "{0,-26} MISSING (email channel stays off)" -f "JARVIS_EMAIL_PASSWORD"

$header = @"
# jarvis-voice -- API key slots.
# Restored $(Get-Date -Format "yyyy-MM-dd HH:mm") by bin/restore-voice-env.ps1 from the
# surviving hermes key store (%LOCALAPPDATA%\hermes). Gitignored -- keep it that way.
"@

$lines = @($header, "")
foreach ($k in $resolved.Keys) { $lines += "$k=$($resolved[$k])" }

Set-Content -Path $Target -Value ($lines -join "`n") -Encoding utf8

Write-Host "jarvis-voice/.env rebuilt -> $Target`n"
$status | ForEach-Object { Write-Host "  $_" }
Write-Host "`nNOTE: JARVIS_HTTP_TOKEN is new. Put the SAME value in jarvis-ui's env"
Write-Host "      before the cockpit command box will talk to the orchestrator."
