# WOW Brand — Guest-Queue cockpit launcher.
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\wow-cockpit.ps1 [-Port 3037]
# Starts the local Node cockpit and opens it in the browser. Ctrl-C to stop.
param([int]$Port = 3037)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$js   = Join-Path $PSScriptRoot 'wow-cockpit.js'

if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
  Write-Host "node not found on PATH — install Node.js to run the cockpit." -ForegroundColor Red
  exit 1
}

Write-Host "WOW Brand cockpit -> http://localhost:$Port  (ctrl-c to stop)" -ForegroundColor Yellow
Start-Job -ScriptBlock { Start-Sleep 2; Start-Process "http://localhost:$using:Port" } | Out-Null
node $js $Port
