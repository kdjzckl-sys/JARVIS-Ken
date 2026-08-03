# service-launch.ps1 - boots a long-running JARVIS HTTP service and verifies it serves.
#
# Covers the two services that had no launcher and no scheduled task, and so were
# only ever started by hand (found down on 2026-08-02):
#   events - the JARVIS event bus on :8300 (cockpit orb + agent status push)
#   loops  - the agent-loop dashboard on :8350
#
# The cockpit has its own launcher (jarvis-ui\install\cockpit-launch.ps1) because it
# also owns a Next build; these two have no build step, so they share this one.
# Same hard-won patterns as that script: absolute exe paths (a scheduled task does
# not get your interactive PATH), a cross-instance lock, stale-port reclaim, real
# captured stdout/stderr, and a liveness probe that must answer before we call it up.
#
# ASCII-ONLY ON PURPOSE - see the header of bin\jarvis-watchdog.ps1.

param(
  [Parameter(Mandatory = $true)]
  [ValidateSet('events', 'loops')]
  [string]$Name,

  # Restart even when the port is already answering (pick up a code change).
  [switch]$Force
)

$RepoRoot = (Resolve-Path "$PSScriptRoot\..").Path
$LogDir   = Join-Path $RepoRoot 'runtime\services'
if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir -Force | Out-Null }

$Log      = Join-Path $LogDir "$Name.launch.log"
$SrvOut   = Join-Path $LogDir "$Name.out.log"
$SrvErr   = Join-Path $LogDir "$Name.err.log"
$LockPath = Join-Path $LogDir "$Name.lock"

function Log($m) {
  $ts = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss')
  try { "$ts  $m" | Out-File -FilePath $Log -Append -Encoding ascii } catch { }
}

# Resolve an interpreter to an ABSOLUTE path. Get-Command reads PATH, which under a
# scheduled task is not the PATH you have in a terminal - the cockpit launcher lost
# a whole boot to exactly that with npm.cmd. Fallbacks are the known install sites.
function Resolve-Exe {
  param([string]$Command, [string[]]$Fallbacks)
  $p = (Get-Command $Command -ErrorAction SilentlyContinue).Source
  if ($p -and (Test-Path $p)) { return $p }
  foreach ($f in $Fallbacks) { if (Test-Path $f) { return $f } }
  return $null
}

# The dashboard is FastAPI + uvicorn. Whichever python we resolve MUST have them, and
# the box has several interpreters (hermes venv, jarvis-voice venv, uv-managed). Pick
# the first that can actually import uvicorn rather than assuming PATH is right.
function Resolve-PythonWithUvicorn {
  $candidates = @()
  $onPath = (Get-Command python.exe -ErrorAction SilentlyContinue).Source
  if ($onPath) { $candidates += $onPath }
  $candidates += @(
    "$env:LOCALAPPDATA\hermes\hermes-agent\venv\Scripts\python.exe",
    (Join-Path $RepoRoot 'jarvis-voice\.venv\Scripts\python.exe')
  )
  foreach ($c in $candidates) {
    if (-not $c -or -not (Test-Path $c)) { continue }
    try {
      & $c -c "import uvicorn, fastapi" 2>$null
      if ($LASTEXITCODE -eq 0) { return $c }
    } catch { }
  }
  return $null
}

# --- service table -----------------------------------------------------------
# Script paths are ABSOLUTE even though WorkingDirectory is set, so the process
# command line contains a string the watchdog can match on. A bare "server.ts"
# would leave the watchdog unable to tell this process from any other node.
switch ($Name) {
  'events' {
    $exe   = Resolve-Exe -Command 'node.exe' -Fallbacks @('C:\Program Files\nodejs\node.exe')
    $script = Join-Path $RepoRoot 'jarvis-ui\apps\events\server.ts'
    # tsx resolves up the tree from this cwd to jarvis-ui\node_modules\tsx.
    $argv  = @('--import', 'tsx/esm', "`"$script`"")
    $cwd   = Join-Path $RepoRoot 'jarvis-ui\apps\events'
    $port  = 8300
    $probe = 'http://127.0.0.1:8300/healthz'
    $envVars = @{ PORT = '8300' }
  }
  'loops' {
    $exe   = Resolve-PythonWithUvicorn
    $script = Join-Path $RepoRoot 'bin\loops\dashboard\loop_dashboard.py'
    $argv  = @("`"$script`"")
    $cwd   = Join-Path $RepoRoot 'bin\loops\dashboard'
    $port  = 8350
    # No /healthz on this one; /state is the cheapest real endpoint (returns
    # {"runs":[],"log":[]} when idle) and proves the app, not just the socket.
    $probe = 'http://127.0.0.1:8350/state'
    $envVars = @{ DASH_PORT = '8350' }
  }
}

$serveWaitSec = 90

function Test-Serving {
  try { (Invoke-WebRequest $probe -UseBasicParsing -TimeoutSec 10).StatusCode -eq 200 }
  catch { $false }
}

# Cross-instance lock. Same reasoning as the cockpit launcher: the scheduled task's
# IgnoreNew does nothing about a manual run or a watchdog poke landing concurrently,
# and two launchers racing means one kills the server the other just started.
$script:lockStream = $null
function Get-Lock {
  for ($i = 0; $i -lt 2; $i++) {
    try {
      $script:lockStream = [System.IO.File]::Open(
        $LockPath, [System.IO.FileMode]::CreateNew,
        [System.IO.FileAccess]::Write, [System.IO.FileShare]::Read)
      $bytes = [System.Text.Encoding]::ASCII.GetBytes("$PID")
      $script:lockStream.Write($bytes, 0, $bytes.Length)
      $script:lockStream.Flush()
      return $true
    } catch {
      $owner = ''
      try { $owner = (Get-Content $LockPath -Raw -ErrorAction Stop).Trim() } catch { }
      $alive = $false
      if ($owner -match '^\d+$') {
        $op = Get-Process -Id ([int]$owner) -ErrorAction SilentlyContinue
        if ($op -and $op.ProcessName -eq 'powershell') { $alive = $true }
      }
      if ($alive) { Log "another launcher for '$Name' is running (PID $owner), standing down"; return $false }
      Log "stale lock from PID '$owner', clearing"
      try { Remove-Item $LockPath -Force -ErrorAction Stop }
      catch { Log "could not clear stale lock: $($_.Exception.Message)"; return $false }
    }
  }
  return $false
}
function Remove-Lock {
  if ($script:lockStream) { try { $script:lockStream.Close() } catch { }; $script:lockStream = $null }
  try { Remove-Item $LockPath -Force -ErrorAction SilentlyContinue } catch { }
}

function Invoke-Launch {
  if (-not $exe)              { Log "FATAL no interpreter found for '$Name'"; return 1 }
  if (-not (Test-Path $exe))  { Log "FATAL interpreter missing at $exe"; return 1 }
  if (-not (Test-Path $script)) { Log "FATAL entrypoint missing at $script"; return 1 }

  if (-not $Force -and (Test-Serving)) { Log "already serving on $port, nothing to do"; return 0 }
  if ($Force) { Log "-Force: restarting even though the port may be healthy" }

  # Free a half-dead listener holding the port.
  $bound = Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue
  if ($bound) {
    Log "port $port bound by PID $($bound.OwningProcess), stopping it"
    Stop-Process -Id $bound.OwningProcess -Force -ErrorAction SilentlyContinue
    Start-Sleep 2
  }

  # Reap orphans of the SAME entrypoint that hold no port. Freeing the port above
  # only kills the one process actually listening; an instance that lost the bind
  # race (or wedged after startup) keeps running, serving nothing, forever. Found
  # one on 2026-08-03: a second loop_dashboard.py under a different interpreter,
  # alive and useless. They also confuse the watchdog, which matches on the
  # command line and would otherwise resource-check the wrong process.
  $escaped = [Regex]::Escape($script)
  $orphans = @(Get-CimInstance Win32_Process -Filter "Name='node.exe' OR Name='python.exe' OR Name='pythonw.exe'" |
    Where-Object { $_.CommandLine -match $escaped })
  foreach ($o in $orphans) {
    Log "reaping orphaned $Name instance PID $($o.ProcessId) (same entrypoint, not serving)"
    Stop-Process -Id $o.ProcessId -Force -ErrorAction SilentlyContinue
  }
  if ($orphans.Count -gt 0) { Start-Sleep 2 }

  foreach ($k in $envVars.Keys) { Set-Item -Path "Env:$k" -Value $envVars[$k] }

  Log "launch start ($Name) exe=$exe"
  $proc = Start-Process -FilePath $exe -ArgumentList $argv `
    -WorkingDirectory $cwd -WindowStyle Hidden -PassThru `
    -RedirectStandardOutput $SrvOut -RedirectStandardError $SrvErr
  Log "spawned PID $($proc.Id)"

  $sw = [Diagnostics.Stopwatch]::StartNew()
  while ($sw.Elapsed.TotalSeconds -lt $serveWaitSec) {
    Start-Sleep 3
    if (Test-Serving) { Log "$Name up on $port (PID $($proc.Id)) after ~$([int]$sw.Elapsed.TotalSeconds)s"; return 0 }
    if ($proc.HasExited) { Log "FATAL PID $($proc.Id) exited early (code $($proc.ExitCode)), see $SrvErr"; return 1 }
  }
  Log "FATAL $Name did not serve on $port within $serveWaitSec s (PID $($proc.Id)), stopping it, see $SrvErr"
  Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue
  return 1
}

if (-not (Get-Lock)) { exit 0 }
try { $code = Invoke-Launch } finally { Remove-Lock }
exit $code
