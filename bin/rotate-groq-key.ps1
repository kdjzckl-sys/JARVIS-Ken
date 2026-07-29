# rotate-groq-key.ps1 -- distribute a freshly-issued Groq key to every location
# the old one lived.
#
# CONTEXT: Groq key fingerprint B6CFD8C7 was scrubbed from git history but never
# rotated at the provider, so it stayed live. It exists in FIVE places:
#   %LOCALAPPDATA%\hermes\.env                  (main / fallback)
#   %LOCALAPPDATA%\hermes\profiles\extro\.env
#   %LOCALAPPDATA%\hermes\profiles\nissan\.env
#   %LOCALAPPDATA%\hermes\profiles\structuro\.env
#   <repo>\jarvis-voice\.env                    (voice orchestrator slot)
#
# ORDER MATTERS: distribute the new key FIRST, verify all five, and only then
# delete the old key in the Groq console. Deleting first breaks extro, nissan,
# and structuro mid-run.
#
# The key is written in place -- the surrounding file (comments, other keys,
# ordering) is preserved. A .bak of each file is taken first.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/rotate-groq-key.ps1 -NewKey "gsk_..."
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/rotate-groq-key.ps1 -Verify

[CmdletBinding(DefaultParameterSetName = "Rotate")]
param(
    [Parameter(ParameterSetName = "Rotate", Mandatory = $true)]
    [string]$NewKey,

    # Read the new key out of jarvis-voice\.env instead of taking it on the
    # command line (which would leave it in PowerShell history). Kenneth pastes
    # it into that one file; this fans it out to the other four.
    [Parameter(ParameterSetName = "FromFile", Mandatory = $true)]
    [switch]$FromVoiceEnv,

    # Report which files hold which key fingerprint, change nothing.
    [Parameter(ParameterSetName = "Verify", Mandatory = $true)]
    [switch]$Verify
)

$ErrorActionPreference = "Stop"

$RepoRoot  = Split-Path -Parent $PSScriptRoot
$HermesDir = Join-Path $env:LOCALAPPDATA "hermes"

$targets = @(
    (Join-Path $HermesDir ".env"),
    (Join-Path $HermesDir "profiles\extro\.env"),
    (Join-Path $HermesDir "profiles\nissan\.env"),
    (Join-Path $HermesDir "profiles\structuro\.env"),
    (Join-Path $RepoRoot  "jarvis-voice\.env")
)

# Short, non-reversible fingerprint so status output never leaks a key.
function Get-Fingerprint {
    param([string]$Value)
    if ([string]::IsNullOrWhiteSpace($Value)) { return "EMPTY" }
    $sha = [System.Security.Cryptography.SHA256]::Create()
    $h = $sha.ComputeHash([Text.Encoding]::UTF8.GetBytes($Value))
    return ([BitConverter]::ToString($h)).Replace("-", "").Substring(0, 8)
}

function Get-GroqValue {
    param([string]$File)
    if (-not (Test-Path $File)) { return $null }
    foreach ($line in (Get-Content $File -Encoding UTF8)) {
        if ($line -match '^\s*GROQ_API_KEY\s*=\s*(.*?)\s*$') { return $Matches[1] }
    }
    return $null
}

if ($Verify) {
    Write-Host "GROQ_API_KEY fingerprints:`n"
    foreach ($t in $targets) {
        $v = Get-GroqValue -File $t
        $label = if (Test-Path $t) { Get-Fingerprint $v } else { "FILE MISSING" }
        Write-Host ("  {0,-10} {1}" -f $label, $t)
    }
    Write-Host "`n  B6CFD8C7 = the compromised key. Any row still showing it is unrotated."
    return
}

if ($FromVoiceEnv) {
    $voiceEnv = Join-Path $RepoRoot "jarvis-voice\.env"
    $NewKey = Get-GroqValue -File $voiceEnv
    if (-not $NewKey) { Write-Error "No GROQ_API_KEY value found in $voiceEnv." }
    if ((Get-Fingerprint $NewKey) -eq "B6CFD8C7") {
        Write-Error "jarvis-voice\.env still holds the COMPROMISED key (B6CFD8C7). Paste the new one on line 5 first."
    }
    Write-Host "Source: jarvis-voice\.env (line 5)`n"
}

if ($NewKey -notmatch '^gsk_[A-Za-z0-9]{20,}$') {
    Write-Error "That does not look like a Groq key (expected gsk_ followed by 20+ alphanumerics). Refusing to write it."
}

$newFp = Get-Fingerprint $NewKey
Write-Host "Distributing Groq key $newFp to $($targets.Count) location(s).`n"

$written = 0
foreach ($t in $targets) {
    if (-not (Test-Path $t)) {
        Write-Host ("  SKIP      {0} (missing)" -f $t)
        continue
    }

    Copy-Item -Path $t -Destination "$t.bak" -Force

    $content = Get-Content $t -Encoding UTF8
    if ($content -match '^\s*GROQ_API_KEY\s*=') {
        $updated = $content | ForEach-Object {
            if ($_ -match '^\s*GROQ_API_KEY\s*=') { "GROQ_API_KEY=$NewKey" } else { $_ }
        }
    } else {
        # Slot absent (e.g. a profile that never had Groq) -- append rather than
        # silently doing nothing.
        $updated = $content + @("GROQ_API_KEY=$NewKey")
    }

    Set-Content -Path $t -Value $updated -Encoding utf8
    $written++
    Write-Host ("  ROTATED   {0}" -f $t)
}

Write-Host "`n$written/$($targets.Count) files now hold $newFp."
Write-Host "Backups written alongside each as *.bak -- delete them once you've confirmed."
Write-Host "`nONLY NOW is it safe to delete the old key (B6CFD8C7) in the Groq console."
Write-Host "Re-run with -Verify to confirm before you do."
