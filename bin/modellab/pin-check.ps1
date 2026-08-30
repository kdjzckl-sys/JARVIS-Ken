<#
.SYNOPSIS
  Weekly liveness check on every fleet model pin. Free, read-only, ~40s.

.DESCRIPTION
  The cheapest instrument in the stack and the one that pays for itself.

  On 2026-08-26 NVIDIA EOL'd the id eight Hermes seats were pinned to. Nothing
  alerted. It was found on 2026-08-30 - four days later - because a human
  noticed an agent had gone quiet. A dead pin does not raise an error anyone
  sees: the seat returns nothing and the loop moves on.

  This does exactly one thing: re-read the real pins out of the Hermes profiles,
  call each one, and write a line to runtime/modellab/pin-check.log. On a dead
  pin it also drops a note into inbox.md, because a log nobody opens is not an
  alert.

  Read-only with respect to every profile. It changes no assignment - repinning
  goes through rank.mjs -> apply.ps1 -> Kenneth.

.EXAMPLE
  powershell -NoProfile -ExecutionPolicy Bypass -File bin\modellab\pin-check.ps1
#>
[CmdletBinding()]
param([switch]$Quiet)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$logDir   = Join-Path $RepoRoot 'runtime\modellab'
$log      = Join-Path $logDir 'pin-check.log'
New-Item -ItemType Directory -Force -Path $logDir | Out-Null

$stamp = (Get-Date).ToString('s')
Push-Location $RepoRoot
try {
    $out = & node (Join-Path $RepoRoot 'bin\modellab\probe.mjs') --sync-pins --probe --pins-only 2>&1 | Out-String
    $code = $LASTEXITCODE
} finally {
    Pop-Location
}

Add-Content -Path $log -Value "=== $stamp exit=$code ===" -Encoding utf8
Add-Content -Path $log -Value $out -Encoding utf8

if (-not $Quiet) { Write-Host $out }

# exit 3 from probe.mjs means at least one pin is dead. That is a P0 on the
# seats it names - route it somewhere Kenneth actually reads.
if ($code -eq 3) {
    $deadLine = ($out -split "`r?`n" | Where-Object { $_ -match '^DEAD SEATS:' } | Select-Object -First 1)
    $inbox = Join-Path $RepoRoot 'inbox.md'
    if (Test-Path $inbox) {
        $note = "- [$((Get-Date).ToString('yyyy-MM-dd'))] **MODEL PIN DEAD.** $deadLine - these Hermes seats have no working model. Run /models probe then /models bench. Detail: runtime/modellab/pin-check.log"
        Add-Content -Path $inbox -Value $note -Encoding utf8
    }
    Write-Warning "Dead pin detected. Noted in inbox.md."
    exit 3
}

Write-Host "All fleet pins alive." -ForegroundColor Green
exit 0
