# mcp-launch.ps1 - boots the JARVIS MCP server on port 3333.
# Self-healing: rebuilds if dist is missing or stale, frees a stale port, and
# only starts if nothing healthy is already serving. Run by the JARVIS-MCP
# scheduled task at logon, and re-poked by JarvisWatchdog if the server dies.
# ASCII-only on purpose (Windows PowerShell 5.1 parses .ps1 as ANSI; non-ASCII
# chars corrupt string parsing).
#
# Runs the compiled dist/index.js via node directly rather than `npm run dev`
# (tsx), so the boot path has no dependency on npm being on PATH in the
# scheduled-task environment and no TypeScript compile at every logon. The
# staleness that trades for is handled explicitly: dist is rebuilt whenever
# index.ts is newer, so the task can never silently serve last week's code.
#
# The health probe sends the bearer token, because EVERY route is behind the
# auth gate - an unauthenticated /health returns 401, which would read as
# "down" and cause an endless relaunch loop.

$root   = Split-Path -Parent $PSScriptRoot
$port   = 3333
$log    = Join-Path $PSScriptRoot 'mcp.log'
$srvOut = Join-Path $PSScriptRoot 'mcp-server.out.log'
$srvErr = Join-Path $PSScriptRoot 'mcp-server.err.log'
$envFile = Join-Path $root '.env'

function Log($m) {
  $ts = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss')
  try { "$ts  $m" | Out-File -FilePath $log -Append -Encoding ascii } catch { }
}

# Token is required to probe health - read it straight from .env.
function Get-Token {
  if (-not (Test-Path $envFile)) { return $null }
  $line = Get-Content $envFile | Where-Object { $_ -match '^JARVIS_MCP_TOKEN=' } | Select-Object -First 1
  if (-not $line) { return $null }
  return ($line -split '=', 2)[1].Trim()
}

function Test-Serving($token) {
  if (-not $token) { return $false }
  try {
    $r = Invoke-WebRequest "http://127.0.0.1:$port/health" -Headers @{Authorization = "Bearer $token"} `
           -UseBasicParsing -TimeoutSec 5
    return ($r.StatusCode -eq 200)
  } catch { return $false }
}

# Resolve node.exe: PATH first, then the standard Windows install location.
$node = (Get-Command node.exe -ErrorAction SilentlyContinue).Source
if (-not $node) { $node = 'C:\Program Files\nodejs\node.exe' }

$src  = Join-Path $root 'index.ts'
$dist = Join-Path $root 'dist\index.js'
$tsc  = Join-Path $root 'node_modules\typescript\bin\tsc'

Log "launch start (node=$node)"

if (-not (Test-Path $node)) { Log "FATAL node.exe not found at $node"; exit 1 }
if (-not (Test-Path $envFile)) { Log "FATAL .env not found at $envFile"; exit 1 }

$token = Get-Token
if (-not $token) { Log "FATAL JARVIS_MCP_TOKEN missing from .env"; exit 1 }

if (Test-Serving $token) { Log "already serving on $port, nothing to do"; exit 0 }

# Free a stale listener (a half-dead server holding the port).
$bound = Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue
if ($bound) {
  Log "port $port bound by PID $($bound.OwningProcess), stopping it"
  Stop-Process -Id $bound.OwningProcess -Force -ErrorAction SilentlyContinue
  Start-Sleep 2
}

# Rebuild when dist is absent or older than the source.
$needBuild = $false
if (-not (Test-Path $dist)) {
  $needBuild = $true
  Log "no dist/index.js, building"
} elseif ((Get-Item $src).LastWriteTimeUtc -gt (Get-Item $dist).LastWriteTimeUtc) {
  $needBuild = $true
  Log "index.ts newer than dist/index.js, rebuilding"
}

if ($needBuild) {
  if (-not (Test-Path $tsc)) { Log "FATAL tsc not found at $tsc (run npm install)"; exit 1 }
  Push-Location $root
  try { & $node $tsc 2>&1 | Out-File -FilePath $log -Append -Encoding ascii }
  finally { Pop-Location }
  if (-not (Test-Path $dist)) { Log "FATAL build did not produce dist/index.js, aborting"; exit 1 }
  Log "build complete"
}

# Absolute paths, not relative-to-CWD: JarvisWatchdog identifies this daemon by
# matching 'jarvis-mcp\dist\index.js' against the process command line. Spawned
# with a bare 'dist\index.js' the command line carries no project name, the
# match fails, and the watchdog restarts a perfectly healthy server every tick.
$proc = Start-Process -FilePath $node `
  -ArgumentList @("--env-file=`"$envFile`"", "`"$dist`"") `
  -WorkingDirectory $root -WindowStyle Hidden -PassThru `
  -RedirectStandardOutput $srvOut -RedirectStandardError $srvErr
Log "spawned server PID $($proc.Id)"

for ($i = 0; $i -lt 15; $i++) {
  Start-Sleep 2
  if (Test-Serving $token) { Log "mcp up on $port (PID $($proc.Id)) after ~$([int]($i*2+2))s"; exit 0 }
  if ($proc.HasExited) { Log "FATAL server PID $($proc.Id) exited early (code $($proc.ExitCode)), see $srvErr"; exit 1 }
}
Log "FATAL mcp did not serve on $port within 30s (PID $($proc.Id)), see $srvErr"
exit 1
