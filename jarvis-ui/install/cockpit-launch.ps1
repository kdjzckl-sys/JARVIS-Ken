# cockpit-launch.ps1 - boots the JARVIS UI cockpit (apps/web) on port 3001.
# Self-healing: rebuilds if the production build is missing, frees a stale port,
# and only starts if nothing healthy is already serving. Run by the JarvisCockpit
# scheduled task at logon. ASCII-only on purpose (Windows PowerShell 5.1 parses
# .ps1 as ANSI; non-ASCII chars corrupt string parsing).
$ErrorActionPreference = 'SilentlyContinue'
$root = Split-Path -Parent $PSScriptRoot
$web  = Join-Path $root 'apps\web'
$port = 3001

function Test-Serving {
  try { (Invoke-WebRequest "http://localhost:$port/dash" -UseBasicParsing -TimeoutSec 5).StatusCode -eq 200 }
  catch { $false }
}

if (Test-Serving) { Write-Output "cockpit already serving on $port"; exit 0 }

$bound = Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue
if ($bound) { Stop-Process -Id $bound.OwningProcess -Force -ErrorAction SilentlyContinue; Start-Sleep 2 }

if (-not (Test-Path (Join-Path $web '.next\BUILD_ID'))) {
  Write-Output "no production build, running next build"
  & npm.cmd run build --workspace=apps/web --prefix $root 2>&1 | Out-Null
}

$env:NODE_ENV = 'production'; $env:PORT = "$port"
Start-Process -FilePath 'npm.cmd' -ArgumentList 'run','start' -WorkingDirectory $web -WindowStyle Hidden

for ($i = 0; $i -lt 10; $i++) {
  Start-Sleep 4
  if (Test-Serving) { Write-Output "cockpit up on $port"; exit 0 }
}
Write-Output "cockpit FAILED to serve on $port"
exit 1
