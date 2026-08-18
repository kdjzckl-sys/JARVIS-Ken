# cockpit-launch.ps1 - boots the JARVIS UI cockpit (apps/web) on port 3001.
# Self-healing: rebuilds if the production build is missing, frees a stale port,
# and only starts if nothing healthy is already serving. Run by the JarvisCockpit
# scheduled task at logon, and re-poked by JarvisWatchdog if the server dies.
# ASCII-only on purpose (Windows PowerShell 5.1 parses .ps1 as ANSI; non-ASCII
# chars corrupt string parsing).
#
# Run with -CheckOnly to print the build decision (and why) without starting or
# building anything.
#
# BUILD ONLY WHEN THE SOURCE CHANGED. This used to rebuild whenever BUILD_ID was
# absent, which sounded conservative but fired on nearly every boot: `next dev`
# and `next build` both wrote `.next`, so one dev session erased the production
# build and the next launch paid ~6 minutes for a cold rebuild (2026-07-30:
# 10:17:41 launch, 10:23:59 build done, 10:24:09 serving). next.config.ts now
# gives dev its own `.next-dev`, so a prod build survives; the fingerprint gate
# below is the second half - it skips the build when the code that feeds it is
# byte-identical to what produced the build already sitting there.
#
# Spawns Next by invoking node.exe directly against node_modules\next\dist\bin\next
# instead of `npm.cmd run start`. The old npm.cmd spawn depended on npm being on
# PATH in the scheduled-task environment and on a batch-file shim surviving a
# hidden Start-Process; when either failed, $ErrorActionPreference=SilentlyContinue
# ate the error and the task no-op'd with zero trace. This version resolves node
# from a known path, fails loudly to install\cockpit.log, verifies the server
# actually answers before declaring success, and captures the server's own stdout
# /stderr so a crash-on-boot is diagnosable.

param(
  [switch]$CheckOnly,

  # Pick up a source change on a cockpit that is already running. The healthy-
  # server short-circuit below returns BEFORE the fingerprint is ever computed,
  # which is right for the boot/watchdog path this script was written for, but
  # it means editing a route and re-running the launcher silently does nothing,
  # and the only way in was to kill the node process by hand. -Force skips that
  # one early return; everything after it already does the correct thing (frees
  # the port, then rebuilds only if the fingerprint actually moved).
  [switch]$Force
)

$root     = Split-Path -Parent $PSScriptRoot
$web      = Join-Path $root 'apps\web'
$port     = 3001
$log      = Join-Path $PSScriptRoot 'cockpit.log'
$srvOut   = Join-Path $PSScriptRoot 'cockpit-server.out.log'
$srvErr   = Join-Path $PSScriptRoot 'cockpit-server.err.log'
$lockPath = Join-Path $PSScriptRoot 'cockpit-launch.lock'
$buildId  = Join-Path $web '.next\BUILD_ID'
# Lives inside .next on purpose: if the build tree goes, the fingerprint goes
# with it and the next launch rebuilds instead of trusting a stale record.
$fpPath   = Join-Path $web '.next\SOURCE_FINGERPRINT'

# The health probe hits /api/status, not /dash. /dash renders the whole dashboard
# and measured 23s against an already-warm server, so the old 30s window around it
# timed out on a cold boot: the launcher logged FATAL and exited 1 while the server
# it had spawned kept running, and the scheduled task's retry then killed that live
# server to "free" the port. /api/status answers in ~2s and is a true liveness
# signal, so the window below can be generous without masking a real failure.
$probePath    = '/api/status'
$serveWaitSec = 180

$script:lockStream = $null

function Log($m) {
  $ts = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss')
  try { "$ts  $m" | Out-File -FilePath $log -Append -Encoding ascii } catch { }
}

function Test-Serving {
  try { (Invoke-WebRequest "http://localhost:$port$probePath" -UseBasicParsing -TimeoutSec 15).StatusCode -eq 200 }
  catch { $false }
}

# Cross-instance mutex. MultipleInstances=IgnoreNew on the scheduled task only
# suppresses instances Task Scheduler itself starts - it does nothing about a
# manual run or a watchdog poke. On 2026-07-29 that gap let two `next build` runs
# write the same .next concurrently: the second one finished, found BUILD_ID
# deleted out from under it, and aborted with task result 1. The lock closes it.
# Held open with FileShare::Read so a competing instance can read the owner PID.
function Get-Lock {
  for ($i = 0; $i -lt 2; $i++) {
    try {
      $script:lockStream = [System.IO.File]::Open(
        $lockPath,
        [System.IO.FileMode]::CreateNew,
        [System.IO.FileAccess]::Write,
        [System.IO.FileShare]::Read)
      $bytes = [System.Text.Encoding]::ASCII.GetBytes("$PID")
      $script:lockStream.Write($bytes, 0, $bytes.Length)
      $script:lockStream.Flush()
      return $true
    } catch {
      $owner = ''
      try { $owner = (Get-Content $lockPath -Raw -ErrorAction Stop).Trim() } catch { }
      $alive = $false
      if ($owner -match '^\d+$') {
        $op = Get-Process -Id ([int]$owner) -ErrorAction SilentlyContinue
        # Name-check guards against PID reuse handing us a false positive.
        if ($op -and $op.ProcessName -eq 'powershell') { $alive = $true }
      }
      if ($alive) { Log "another launcher instance is running (PID $owner), standing down"; return $false }
      Log "stale lock from PID '$owner', clearing"
      try { Remove-Item $lockPath -Force -ErrorAction Stop }
      catch { Log "could not clear stale lock: $($_.Exception.Message)"; return $false }
    }
  }
  return $false
}

function Remove-Lock {
  if ($script:lockStream) {
    try { $script:lockStream.Close() } catch { }
    $script:lockStream = $null
  }
  try { Remove-Item $lockPath -Force -ErrorAction SilentlyContinue } catch { }
}

# --- source fingerprint ------------------------------------------------------
# What the build actually depends on. Code dirs are CONTENT-hashed, not stat'd:
# a git checkout or a restore rewrites mtimes without changing a byte, and an
# mtime rule would spend 6 minutes rebuilding an identical tree. public/ is the
# exception - 81 MB of wasm/onnx model blobs whose bytes never change without
# their size or timestamp changing too, so it is stat'd rather than read.
$srcCodeDirs = @('app', 'components', 'lib', 'hooks', 'styles')
$srcStatDirs = @('public')
$srcFiles    = @('next.config.ts', 'package.json', 'postcss.config.js',
                 'tailwind.config.ts', 'tsconfig.json', 'tsconfig.studio.json')

function Get-SourceFiles($dir) {
  Get-ChildItem -LiteralPath $dir -Recurse -File -Force -ErrorAction SilentlyContinue |
    Sort-Object FullName
}

function Get-SourceFingerprint {
  $sb = New-Object System.Text.StringBuilder
  # One reusable hasher over raw bytes. Get-FileHash per file measured 4.5s
  # across this tree in PS 5.1 - cmdlet and pipeline overhead, not I/O - and
  # this runs on every boot, so it is worth the four extra lines.
  $md5 = [System.Security.Cryptography.MD5]::Create()
  $hex = {
    param($bytes)
    ([BitConverter]::ToString($md5.ComputeHash($bytes))).Replace('-', '')
  }
  try {
    foreach ($d in $srcCodeDirs) {
      $abs = Join-Path $web $d
      if (-not (Test-Path $abs)) { continue }
      foreach ($f in (Get-SourceFiles $abs)) {
        $h = & $hex ([System.IO.File]::ReadAllBytes($f.FullName))
        [void]$sb.AppendLine("$($f.FullName.Substring($web.Length))|$h")
      }
    }
    foreach ($n in $srcFiles) {
      $abs = Join-Path $web $n
      if (-not (Test-Path $abs)) { continue }
      [void]$sb.AppendLine("$n|$(& $hex ([System.IO.File]::ReadAllBytes($abs)))")
    }
    # Workspace lockfile: a dependency bump changes the bundle even when no app
    # file moves.
    $lock = Join-Path $root 'package-lock.json'
    if (Test-Path $lock) {
      [void]$sb.AppendLine("package-lock.json|$(& $hex ([System.IO.File]::ReadAllBytes($lock)))")
    }
    foreach ($d in $srcStatDirs) {
      $abs = Join-Path $web $d
      if (-not (Test-Path $abs)) { continue }
      foreach ($f in (Get-SourceFiles $abs)) {
        [void]$sb.AppendLine("$($f.FullName.Substring($web.Length))|$($f.Length)|$($f.LastWriteTimeUtc.Ticks)")
      }
    }
    return & $hex ([System.Text.Encoding]::UTF8.GetBytes($sb.ToString()))
  } finally { $md5.Dispose() }
}

# Newest write across the same source set. Used only for the one-time bootstrap
# below, where there is a build but no fingerprint to compare it against.
function Get-NewestSourceWrite {
  $newest = [datetime]::MinValue
  foreach ($d in ($srcCodeDirs + $srcStatDirs)) {
    $abs = Join-Path $web $d
    if (-not (Test-Path $abs)) { continue }
    foreach ($f in (Get-SourceFiles $abs)) {
      if ($f.LastWriteTimeUtc -gt $newest) { $newest = $f.LastWriteTimeUtc }
    }
  }
  foreach ($n in $srcFiles) {
    $abs = Join-Path $web $n
    if (-not (Test-Path $abs)) { continue }
    $t = (Get-Item -LiteralPath $abs).LastWriteTimeUtc
    if ($t -gt $newest) { $newest = $t }
  }
  return $newest
}

# Why a build is needed, or $null when the tree on disk is already current.
# Pure: sets $script:recordFingerprint when the caller should persist the
# fingerprint WITHOUT building, so -CheckOnly can report without mutating.
$script:recordFingerprint = $false

function Get-BuildReason($fingerprint) {
  $script:recordFingerprint = $false
  # BUILD_ID is written last by `next build`, so its absence means no complete
  # build exists.
  if (-not (Test-Path $buildId)) { return 'no complete build (BUILD_ID missing)' }

  $prev = ''
  if (Test-Path $fpPath) {
    try { $prev = (Get-Content $fpPath -Raw -ErrorAction Stop).Trim() } catch { }
  }
  if ($prev) {
    if ($prev -ne $fingerprint) { return 'source changed since this build' }
    return $null
  }

  # Bootstrap: a build made by an older launcher, before fingerprints existed.
  # Fall back to the make rule - rebuild only if a source file is newer than the
  # build - so landing this gate does not cost one gratuitous 6-minute rebuild.
  $stamp = (Get-Item -LiteralPath $buildId).LastWriteTimeUtc
  if ((Get-NewestSourceWrite) -gt $stamp) {
    return 'source is newer than the existing build (no fingerprint on record)'
  }
  $script:recordFingerprint = $true
  return $null
}

function Invoke-Launch {
  # Resolve node.exe: PATH first, then the standard Windows install location.
  $node = (Get-Command node.exe -ErrorAction SilentlyContinue).Source
  if (-not $node) { $node = 'C:\Program Files\nodejs\node.exe' }
  # next is hoisted to the jarvis-ui workspace root node_modules.
  $next = Join-Path $root 'node_modules\next\dist\bin\next'

  Log "launch start (node=$node)"

  if (-not (Test-Path $node)) { Log "FATAL node.exe not found at $node"; return 1 }
  if (-not (Test-Path $next)) { Log "FATAL next bin not found at $next"; return 1 }

  if (-not $Force -and (Test-Serving)) { Log "already serving on $port, nothing to do"; return 0 }
  if ($Force) { Log "-Force: bypassing the healthy-server check to re-evaluate the fingerprint" }

  # Free a stale listener (a half-dead server holding the port).
  $bound = Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue
  if ($bound) {
    Log "port $port bound by PID $($bound.OwningProcess), stopping it"
    Stop-Process -Id $bound.OwningProcess -Force -ErrorAction SilentlyContinue
    Start-Sleep 2
  }

  # Rebuild only when the source that feeds the build changed. The port was freed
  # above first, so we never build while a server holds .next (that race is what
  # corrupts chunks). Build output goes to the log, not Out-Null, so a failed
  # build is visible. The lock above is what keeps a second build out.
  $fpSw = [Diagnostics.Stopwatch]::StartNew()
  $fingerprint = Get-SourceFingerprint
  $reason = Get-BuildReason $fingerprint
  Log "source fingerprint $($fingerprint.Substring(0,12)) in $([int]$fpSw.ElapsedMilliseconds) ms"

  if ($reason) {
    Log "rebuilding: $reason"
    # next resolves its project (app/ or pages/) from the CWD, so the build MUST
    # run inside apps\web - not the scheduled task's jarvis-ui root working dir,
    # which has neither and fails "Couldn't find any pages or app directory".
    $bSw = [Diagnostics.Stopwatch]::StartNew()
    Push-Location $web
    try { & $node $next build 2>&1 | Out-File -FilePath $log -Append -Encoding ascii }
    finally { Pop-Location }
    if (-not (Test-Path $buildId)) {
      Log "FATAL next build did not produce BUILD_ID, aborting"
      return 1
    }
    # Written only after BUILD_ID exists - a failed build must not leave a
    # fingerprint claiming the tree is current. `next build` clears .next, so
    # this has to happen after it, not before.
    try { Set-Content -LiteralPath $fpPath -Value $fingerprint -Encoding ascii -ErrorAction Stop }
    catch { Log "WARN could not record fingerprint: $($_.Exception.Message)" }
    Log "build complete in $([int]$bSw.Elapsed.TotalSeconds)s"
  } else {
    if ($script:recordFingerprint) {
      try { Set-Content -LiteralPath $fpPath -Value $fingerprint -Encoding ascii -ErrorAction Stop }
      catch { Log "WARN could not record fingerprint: $($_.Exception.Message)" }
      Log "adopted existing build (no fingerprint on record, nothing newer than it)"
    }
    Log "build is current, skipping next build"
  }

  $env:NODE_ENV = 'production'
  $env:PORT = "$port"

  $proc = Start-Process -FilePath $node `
    -ArgumentList @("`"$next`"", 'start', '-p', "$port", '-H', '127.0.0.1') `
    -WorkingDirectory $web -WindowStyle Hidden -PassThru `
    -RedirectStandardOutput $srvOut -RedirectStandardError $srvErr
  Log "spawned server PID $($proc.Id)"

  $sw = [Diagnostics.Stopwatch]::StartNew()
  while ($sw.Elapsed.TotalSeconds -lt $serveWaitSec) {
    Start-Sleep 3
    if (Test-Serving) {
      Log "cockpit up on $port (PID $($proc.Id)) after ~$([int]$sw.Elapsed.TotalSeconds)s"
      return 0
    }
    if ($proc.HasExited) {
      Log "FATAL server PID $($proc.Id) exited early (code $($proc.ExitCode)), see $srvErr"
      return 1
    }
  }
  # Nothing healthy after the full window: stop what we spawned rather than leave a
  # half-dead server holding the port for a retry to trip over.
  Log "FATAL cockpit did not serve on $port within $serveWaitSec s (PID $($proc.Id)), stopping it, see $srvErr"
  Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue
  return 1
}

# -CheckOnly reports the decision and touches nothing - no lock, no build, no
# server, no fingerprint write.
if ($CheckOnly) {
  $sw = [Diagnostics.Stopwatch]::StartNew()
  $fingerprint = Get-SourceFingerprint
  $reason = Get-BuildReason $fingerprint
  Write-Host "fingerprint : $fingerprint  ($([int]$sw.ElapsedMilliseconds) ms)"
  Write-Host "recorded    : $(if (Test-Path $fpPath) { (Get-Content $fpPath -Raw).Trim() } else { '<none>' })"
  Write-Host "BUILD_ID    : $(if (Test-Path $buildId) { (Get-Content $buildId -Raw).Trim() } else { '<missing>' })"
  Write-Host "serving now : $(Test-Serving)"
  if ($reason) { Write-Host "decision    : REBUILD - $reason" }
  elseif ($script:recordFingerprint) { Write-Host "decision    : skip build (would adopt the existing build and record it)" }
  else { Write-Host "decision    : skip build - already current" }
  exit 0
}

if (-not (Get-Lock)) { exit 0 }
try { $code = Invoke-Launch } finally { Remove-Lock }
exit $code
