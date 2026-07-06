# cockpit-launch.ps1 - boots the JARVIS UI cockpit (apps/web) on port 3001.
# Self-healing: rebuilds if the production build is missing, frees a stale port,
# and only starts if nothing healthy is already serving. Run by the JarvisCockpit
# scheduled task at logon, and re-poked by JarvisWatchdog if the server dies.
# ASCII-only on purpose (Windows PowerShell 5.1 parses .ps1 as ANSI; non-ASCII
# chars corrupt string parsing).
#
# Spawns Next by invoking node.exe directly against node_modules\next\dist\bin\next
# instead of `npm.cmd run start`. The old npm.cmd spawn depended on npm being on
# PATH in the scheduled-task environment and on a batch-file shim surviving a
# hidden Start-Process; when either failed, $ErrorActionPreference=SilentlyContinue
# ate the error and the task no-op'd with zero trace. This version resolves node
# from a known path, fails loudly to install\cockpit.log, verifies the server
# actually answers before declaring success, and captures the server's own stdout
# /stderr so a crash-on-boot is diagnosable.

$root   = Split-Path -Parent $PSScriptRoot
$web    = Join-Path $root 'apps\web'
$port   = 3001
$log    = Join-Path $PSScriptRoot 'cockpit.log'
$srvOut = Join-Path $PSScriptRoot 'cockpit-server.out.log'
$srvErr = Join-Path $PSScriptRoot 'cockpit-server.err.log'

function Log($m) {
  $ts = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss')
  try { "$ts  $m" | Out-File -FilePath $log -Append -Encoding ascii } catch { }
}

function Test-Serving {
  try { (Invoke-WebRequest "http://localhost:$port/dash" -UseBasicParsing -TimeoutSec 5).StatusCode -eq 200 }
  catch { $false }
}

# Resolve node.exe: PATH first, then the standard Windows install location.
$node = (Get-Command node.exe -ErrorAction SilentlyContinue).Source
if (-not $node) { $node = 'C:\Program Files\nodejs\node.exe' }
# next is hoisted to the jarvis-ui workspace root node_modules.
$next = Join-Path $root 'node_modules\next\dist\bin\next'

Log "launch start (node=$node)"

if (-not (Test-Path $node)) { Log "FATAL node.exe not found at $node"; exit 1 }
if (-not (Test-Path $next)) { Log "FATAL next bin not found at $next"; exit 1 }

if (Test-Serving) { Log "already serving on $port, nothing to do"; exit 0 }

# Free a stale listener (a half-dead server holding the port).
$bound = Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue
if ($bound) {
  Log "port $port bound by PID $($bound.OwningProcess), stopping it"
  Stop-Process -Id $bound.OwningProcess -Force -ErrorAction SilentlyContinue
  Start-Sleep 2
}

# Rebuild only if the production build is absent/incomplete. BUILD_ID is written
# last by `next build`, so its absence means no complete build exists. The port
# was freed above first, so we never build while a server holds .next (that race
# is what corrupts chunks). Build output goes to the log, not Out-Null, so a
# failed build is visible.
if (-not (Test-Path (Join-Path $web '.next\BUILD_ID'))) {
  Log "no complete build (BUILD_ID missing), running next build"
  # next resolves its project (app/ or pages/) from the CWD, so the build MUST
  # run inside apps\web — not the scheduled task's jarvis-ui root working dir,
  # which has neither and fails "Couldn't find any pages or app directory".
  Push-Location $web
  try { & $node $next build 2>&1 | Out-File -FilePath $log -Append -Encoding ascii }
  finally { Pop-Location }
  if (-not (Test-Path (Join-Path $web '.next\BUILD_ID'))) {
    Log "FATAL next build did not produce BUILD_ID, aborting"
    exit 1
  }
  Log "build complete"
}

$env:NODE_ENV = 'production'
$env:PORT = "$port"

$proc = Start-Process -FilePath $node `
  -ArgumentList @("`"$next`"", 'start', '-p', "$port") `
  -WorkingDirectory $web -WindowStyle Hidden -PassThru `
  -RedirectStandardOutput $srvOut -RedirectStandardError $srvErr
Log "spawned server PID $($proc.Id)"

for ($i = 0; $i -lt 15; $i++) {
  Start-Sleep 2
  if (Test-Serving) { Log "cockpit up on $port (PID $($proc.Id)) after ~$([int]($i*2+2))s"; exit 0 }
  if ($proc.HasExited) { Log "FATAL server PID $($proc.Id) exited early (code $($proc.ExitCode)), see $srvErr"; exit 1 }
}
Log "FATAL cockpit did not serve on $port within 30s (PID $($proc.Id)), see $srvErr"
exit 1
