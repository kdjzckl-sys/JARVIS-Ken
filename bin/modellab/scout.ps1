<#
.SYNOPSIS
  Daily model scout: which free-lane models are alive, dead, new, and best today.

.DESCRIPTION
  Runs once a day from JARVIS-Modellab-Scout (install-scout-cron.ps1). It
  supersedes the weekly pin-check: same pin sweep, plus the cockpit routes that
  call NVIDIA directly (the 2026-11-06 "NVIDIA API returned 410"), new-model
  discovery, and an open-weight leaderboard.

  1. probe.mjs --sync-pins   refresh fleet.json from the Hermes profiles (no calls)
  2. scout.mjs               list, diff, probe, rank; writes runtime/modellab/scout/<date>.md
  3. ALERT / NEWS lines      appended to inbox.md (scout.mjs dedups ALERT by fingerprint)

  Free endpoints only, one fixed non-sensitive probe prompt. Never repins.

.EXAMPLE
  powershell -NoProfile -ExecutionPolicy Bypass -File bin\modellab\scout.ps1
#>
[CmdletBinding()]
param([switch]$Quiet, [switch]$NoInbox)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$logDir   = Join-Path $RepoRoot 'runtime\modellab'
$log      = Join-Path $logDir 'scout.log'
New-Item -ItemType Directory -Force -Path $logDir | Out-Null

$stamp = (Get-Date).ToString('s')
Push-Location $RepoRoot
try {
    $sync = & node (Join-Path $RepoRoot 'bin\modellab\probe.mjs') --sync-pins 2>&1 | Out-String
    $out  = & node (Join-Path $RepoRoot 'bin\modellab\scout.mjs') 2>&1 | Out-String
    $code = $LASTEXITCODE
} finally {
    Pop-Location
}

Add-Content -Path $log -Value "=== $stamp exit=$code ===" -Encoding utf8
Add-Content -Path $log -Value $sync.Trim() -Encoding utf8
Add-Content -Path $log -Value $out -Encoding utf8
if (-not $Quiet) { Write-Host $out }

if ($code -ne 0 -and $code -ne 3) {
    Write-Warning "scout.mjs crashed (exit $code). See runtime/modellab/scout.log"
    exit $code
}

# Route the alert lines somewhere Kenneth reads. A log nobody opens is not an alert.
$lines = @($out -split "`r?`n" | Where-Object { $_ -match '^(ALERT|NEWS): ' })
if ($lines.Count -and -not $NoInbox) {
    $inbox = Join-Path $RepoRoot 'inbox.md'
    if (Test-Path $inbox) {
        foreach ($l in $lines) {
            $tag  = if ($l -like 'ALERT:*') { '[P0] ' } else { '' }
            $body = $l -replace '^(ALERT|NEWS): ', ''
            Add-Content -Path $inbox -Value "- $tag**Model scout:** $body" -Encoding utf8
        }
    }
}

if ($code -eq 3) {
    $where = if ($NoInbox) { 'See runtime/modellab/scout/ (inbox skipped: -NoInbox).' } else { 'Noted in inbox.md.' }
    Write-Warning "A pinned model is confirmed broken. $where"
    exit 3
}
exit 0
