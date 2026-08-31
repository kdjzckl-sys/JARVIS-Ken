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
$slotPath = Join-Path $PSScriptRoot 'cockpit-slot.txt'

# --- build slots -------------------------------------------------------------
# TWO PROD BUILD TREES, ONE LIVE AT A TIME. THE COCKPIT NEVER GOES DOWN TO BUILD.
#
# The bug this exists for: this script used to free the port FIRST and build
# SECOND, because `next build` writing the same tree a live `next start` is
# reading corrupts chunks. Correct about the race, wrong about the cost - it
# meant every source change took the cockpit offline for the WHOLE build. On
# 2026-08-31 that was 10:28 to past 10:45: Kenneth asked for his dashboard and
# got a dead port, because two files under lib/ had changed the night before.
# A build is not a reason to be down.
#
# Slots break the race without paying for it. The live slot keeps serving while
# the new build goes into the idle one; only when that build has produced a
# BUILD_ID do we stop the server and restart it against the new slot. Downtime
# drops from the length of a build (4-17 min) to the length of a start (~10s).
#
# The pointer is a file, not a convention: whichever slot `cockpit-slot.txt`
# names is the one BUILD_ID, the fingerprint and `next start` all resolve
# against. `next start` gets the slot through JARVIS_DIST_DIR, which
# next.config.ts honours for the prod phase - so the tree that was built and
# the tree that is served can never disagree.
#
# The old slot is deleted after the new server is confirmed healthy, so steady
# state is still ONE 1.3 GB tree; only a rebuild transiently holds two.
$validSlots = @('.next', '.next-b')

function Get-LiveSlot {
  if (Test-Path $slotPath) {
    try {
      $s = (Get-Content $slotPath -Raw -ErrorAction Stop).Trim()
      if ($validSlots -contains $s) { return $s }
    } catch { }
  }
  # No pointer: the pre-slot layout, where the only prod tree was `.next`.
  return '.next'
}

function Get-IdleSlot($live) {
  if ($live -eq '.next') { return '.next-b' }
  return '.next'
}

# BUILD_ID and the fingerprint are per-slot, so every read of them below follows
# the pointer instead of assuming `.next`.
function Set-SlotPaths($s) {
  $script:slot    = $s
  $script:slotDir = Join-Path $web $s
  $script:buildId = Join-Path $web "$s\BUILD_ID"
  # Lives inside the slot on purpose: if the build tree goes, the fingerprint
  # goes with it and the next launch rebuilds instead of trusting a stale record.
  $script:fpPath  = Join-Path $web "$s\SOURCE_FINGERPRINT"
}

Set-SlotPaths (Get-LiveSlot)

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

# Stop whatever currently holds the port (a live server we are replacing, or a
# half-dead one). Returns nothing; the port is free when it returns.
function Clear-Port {
  $bound = Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue
  if ($bound) {
    Log "port $port bound by PID $($bound.OwningProcess), stopping it"
    Stop-Process -Id $bound.OwningProcess -Force -ErrorAction SilentlyContinue
    Start-Sleep 2
  }
}

# Spawn `next start` against one slot and wait for it to actually answer.
# JARVIS_DIST_DIR is what makes the served tree follow the pointer; NODE_ENV and
# PORT are set for the child the same way they always were.
# Returns the PID on success, 0 on failure (and leaves no half-dead listener).
function Start-Slot($s) {
  $env:NODE_ENV = 'production'
  $env:PORT = "$port"
  $env:JARVIS_DIST_DIR = $s

  $proc = Start-Process -FilePath $script:node `
    -ArgumentList @("`"$script:next`"", 'start', '-p', "$port", '-H', '127.0.0.1') `
    -WorkingDirectory $web -WindowStyle Hidden -PassThru `
    -RedirectStandardOutput $srvOut -RedirectStandardError $srvErr
  Log "spawned server PID $($proc.Id) on slot $s"

  $sw = [Diagnostics.Stopwatch]::StartNew()
  while ($sw.Elapsed.TotalSeconds -lt $serveWaitSec) {
    Start-Sleep 3
    if (Test-Serving) {
      Log "cockpit up on $port from $s (PID $($proc.Id)) after ~$([int]$sw.Elapsed.TotalSeconds)s"
      return $proc.Id
    }
    if ($proc.HasExited) {
      Log "FATAL server PID $($proc.Id) exited early (code $($proc.ExitCode)), see $srvErr"
      return 0
    }
  }
  # Nothing healthy after the full window: stop what we spawned rather than leave a
  # half-dead server holding the port for a retry to trip over.
  Log "FATAL cockpit did not serve on $port within $serveWaitSec s (PID $($proc.Id)), stopping it, see $srvErr"
  Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue
  return 0
}

# Build into $target. The live server, if any, keeps serving its own slot
# throughout - that is the whole point of the slot split. Returns $true only if
# the build produced a BUILD_ID.
# next resolves its project (app/ or pages/) from the CWD, so the build MUST run
# inside apps\web - not the scheduled task's jarvis-ui root working dir, which
# has neither and fails "Couldn't find any pages or app directory".
# Build output goes to the log, not Out-Null, so a failed build is visible. The
# cross-instance lock is what keeps a second build out.
function Invoke-Build($target) {
  $bSw = [Diagnostics.Stopwatch]::StartNew()
  $prevDist = $env:JARVIS_DIST_DIR
  $env:JARVIS_DIST_DIR = $target
  $env:NODE_ENV = 'production'
  Push-Location $web
  try { & $script:node $script:next build 2>&1 | Out-File -FilePath $log -Append -Encoding ascii }
  finally {
    Pop-Location
    $env:JARVIS_DIST_DIR = $prevDist
  }
  $ok = Test-Path (Join-Path $web "$target\BUILD_ID")
  if ($ok) { Log "build complete in $([int]$bSw.Elapsed.TotalSeconds)s -> $target" }
  else { Log "FATAL next build did not produce BUILD_ID in $target" }
  return $ok
}

function Invoke-Launch {
  # Resolve node.exe: PATH first, then the standard Windows install location.
  $script:node = (Get-Command node.exe -ErrorAction SilentlyContinue).Source
  if (-not $script:node) { $script:node = 'C:\Program Files\nodejs\node.exe' }
  # next is hoisted to the jarvis-ui workspace root node_modules.
  $script:next = Join-Path $root 'node_modules\next\dist\bin\next'

  Log "launch start (node=$script:node, live slot=$script:slot)"

  if (-not (Test-Path $script:node)) { Log "FATAL node.exe not found at $script:node"; return 1 }
  if (-not (Test-Path $script:next)) { Log "FATAL next bin not found at $script:next"; return 1 }

  $serving = Test-Serving
  if ($serving -and -not $Force) {
    # A healthy server short-circuits the boot path, but it must NOT short-circuit
    # a source change any more: the whole point of slots is that we can rebuild
    # underneath a live cockpit. So we fall through and evaluate the fingerprint.
    Log "already serving on $port, checking whether the build is still current"
  }
  if ($Force) { Log "-Force: re-evaluating the fingerprint against the live server" }

  $fpSw = [Diagnostics.Stopwatch]::StartNew()
  $fingerprint = Get-SourceFingerprint
  $reason = Get-BuildReason $fingerprint
  Log "source fingerprint $($fingerprint.Substring(0,12)) in $([int]$fpSw.ElapsedMilliseconds) ms"

  # --- nothing to build --------------------------------------------------------
  if (-not $reason) {
    if ($script:recordFingerprint) {
      try { Set-Content -LiteralPath $script:fpPath -Value $fingerprint -Encoding ascii -ErrorAction Stop }
      catch { Log "WARN could not record fingerprint: $($_.Exception.Message)" }
      Log "adopted existing build (no fingerprint on record, nothing newer than it)"
    }
    Log "build is current, skipping next build"
    if ($serving) { Log "already serving on $port from $script:slot, nothing to do"; return 0 }
    Clear-Port
    if ((Start-Slot $script:slot) -ne 0) { return 0 }
    return 1
  }

  # --- a rebuild is needed -----------------------------------------------------
  Log "rebuilding: $reason"

  # SERVE FIRST. If a complete build exists in the live slot but nothing is
  # listening, bring the cockpit up on that (slightly stale) build BEFORE
  # spending minutes on the new one. A stale dashboard beats a dead port, and
  # the swap below replaces it as soon as the build lands.
  if (-not $serving -and (Test-Path $script:buildId)) {
    Clear-Port
    if ((Start-Slot $script:slot) -ne 0) {
      $serving = $true
      Log "serving the existing build while the rebuild runs"
    }
  }

  # Where the new build goes. While a server is live we must not write the tree
  # it is reading, so the build goes to the idle slot. With nothing serving there
  # is no reader to corrupt, so we rebuild the live slot in place and leave the
  # pointer where it is - that keeps the no-build cold-boot case from silently
  # doubling disk.
  $target = $script:slot
  if ($serving) { $target = Get-IdleSlot $script:slot }
  Log "building into $target (cockpit stays up: $serving)"

  # Drop the LIVE slot's generated route types before building the other one.
  # tsconfig.json globs in every slot's `types/**`, so with two trees on disk the
  # prod typecheck would also compile the previous build's route types - and a
  # route deleted since then fails the build with the misleading "File
  # '.../types/app/api/<route>/route.ts' not found", naming a route that is
  # perfectly fine. `types/` is a tsc-only artifact; `next start` never reads it,
  # so the live server keeps serving untouched.
  if ($target -ne $script:slot) {
    $liveTypes = Join-Path $web "$($script:slot)\types"
    if (Test-Path $liveTypes) {
      try { Remove-Item -LiteralPath $liveTypes -Recurse -Force -ErrorAction Stop }
      catch { Log "WARN could not clear $($script:slot)\types : $($_.Exception.Message)" }
    }
  }

  if (-not (Invoke-Build $target)) {
    # A failed build must never take a working cockpit down with it.
    if ($serving) { Log "build failed; leaving the cockpit up on $script:slot"; return 1 }
    return 1
  }

  # Written only after BUILD_ID exists - a failed build must not leave a
  # fingerprint claiming the tree is current.
  try { Set-Content -LiteralPath (Join-Path $web "$target\SOURCE_FINGERPRINT") -Value $fingerprint -Encoding ascii -ErrorAction Stop }
  catch { Log "WARN could not record fingerprint: $($_.Exception.Message)" }

  # --- swap --------------------------------------------------------------------
  $old = $script:slot
  Clear-Port
  $pid2 = Start-Slot $target
  if ($pid2 -eq 0) {
    # The new build will not serve. Fall back to the slot that was working.
    if ($target -ne $old) {
      Log "new slot $target failed to serve, falling back to $old"
      Clear-Port
      if ((Start-Slot $old) -ne 0) { return 1 }
    }
    return 1
  }

  # Only now is the new slot the live one. Written after the health probe passed,
  # so a pointer on disk always names a tree that has actually served.
  try { Set-Content -LiteralPath $slotPath -Value $target -Encoding ascii -ErrorAction Stop }
  catch { Log "WARN could not record live slot: $($_.Exception.Message)" }
  Set-SlotPaths $target

  # Reclaim the old tree (1.3 GB) so steady state stays at one build.
  if ($target -ne $old) {
    $oldDir = Join-Path $web $old
    try {
      Remove-Item -LiteralPath $oldDir -Recurse -Force -ErrorAction Stop
      Log "removed superseded slot $old"
    } catch { Log "WARN could not remove superseded slot $old : $($_.Exception.Message)" }
  }
  return 0
}

# -CheckOnly reports the decision and touches nothing - no lock, no build, no
# server, no fingerprint write.
if ($CheckOnly) {
  $sw = [Diagnostics.Stopwatch]::StartNew()
  $fingerprint = Get-SourceFingerprint
  $reason = Get-BuildReason $fingerprint
  Write-Host "live slot   : $script:slot"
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
