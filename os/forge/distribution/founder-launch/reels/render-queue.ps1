# Founder launch reel queue runner. QUEUED, NOT RUN BY ANY AGENT.
#
# Why this exists instead of bin/reels/rerender-nightly.ps1: the nightly renderer is
# PRISM-owned and renders Alt. Ego spec.json reels from areas/reels/queue through
# render.mjs. It cannot render a Remotion composition (CdClock, CdEarlyWarning) or
# a --props override. So this runner takes the SAME global mutex
# (Global\JARVIS-Reels-Rerender): it cannot overlap the nightly re-render or any
# other job that honours that mutex, and the nightly cannot start while it runs.
#
# Gates, checked before EVERY render:
#   1. mutex held (exit 3 if another render owns it)
#   2. free disk on C: >= 3.0 GB (the nightly's calibrated floor; the brief's hard floor is 1.5 GB)
#   3. free physical RAM >= 1200 MB, re-checked every 2 min, up to 3 times
# One render at a time. Completion is decided by ffprobe duration against queue.json,
# never by exit code. On a timeout the node process TREE is killed (taskkill /T),
# so no chrome-headless-shell is left behind. Other jobs' processes are never touched.
#
# Run (Kenneth, or a later slot when nothing else renders):
#   powershell -NoProfile -ExecutionPolicy Bypass -File C:/Users/lionelke/Downloads/JARVIS/os/forge/distribution/founder-launch/reels/render-queue.ps1
# Dry run (gates and plan only, renders nothing):
#   ... render-queue.ps1 -DryRun
param([switch]$DryRun, [double]$MinDiskGB = 3.0, [int]$MinRamMB = 1200, [double]$Tolerance = 0.6)
$ErrorActionPreference = "Stop"

$Here  = $PSScriptRoot
$Repo  = (Resolve-Path (Join-Path $Here "..\..\..\..\..")).Path
$Reels = Join-Path $Repo "jarvis-reels"
$Log   = Join-Path $Here "render.log"
$Q     = Get-Content (Join-Path $Here "queue.json") -Raw | ConvertFrom-Json
New-Item -ItemType Directory -Force -Path (Join-Path $Here "out") | Out-Null

function Say($m) {
    $line = "{0}  {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $m
    Add-Content -Path $Log -Value $line -Encoding ascii
    Write-Host $line
}
function FreeDiskGB { [math]::Round((Get-Volume -DriveLetter C).SizeRemaining / 1GB, 2) }
function FreeRamMB  { [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1KB, 0) }
function Duration($p) {
    if (-not (Test-Path $p)) { return $null }
    $o = & ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 $p 2>$null
    $v = 0.0
    if ([double]::TryParse(($o | Select-Object -First 1), [ref]$v)) { return $v }
    return $null
}

$mutex = New-Object System.Threading.Mutex($false, "Global\JARVIS-Reels-Rerender")
if (-not $mutex.WaitOne(0)) { Say "another render holds Global\JARVIS-Reels-Rerender; exiting, nothing rendered"; exit 3 }
try {
    foreach ($it in $Q.items) {
        $out = Join-Path $Here $it.out
        $act = Duration $out
        if ($act -and [math]::Abs($act - [double]$it.seconds) -le $Tolerance) { Say ("skip {0}: already {1}s" -f $it.id, $act); continue }

        $disk = FreeDiskGB
        if ($disk -lt $MinDiskGB) { Say ("STOP: C: has {0} GB free, floor {1} GB" -f $disk, $MinDiskGB); break }
        $tries = 0
        while ((FreeRamMB) -lt $MinRamMB -and $tries -lt 3) { Say ("RAM {0} MB < {1} MB, waiting 2 min" -f (FreeRamMB), $MinRamMB); Start-Sleep -Seconds 120; $tries++ }
        if ((FreeRamMB) -lt $MinRamMB) { Say ("STOP: RAM stayed under {0} MB" -f $MinRamMB); break }

        $cmdArgs = "/c npx --prefix `"$Reels`" remotion render `"$Reels\src\index.ts`" $($it.composition) `"$out`" --concurrency=1 --x264-preset=veryfast"
        if ($it.props) { $cmdArgs += " --props=`"$(Join-Path $Here $it.props)`"" }
        if ($DryRun) { Say ("DRY {0}: cmd.exe {1}" -f $it.id, $cmdArgs); continue }

        Say ("render {0} ({1}, expect {2}s)" -f $it.id, $it.composition, $it.seconds)
        $p = Start-Process -FilePath "cmd.exe" -ArgumentList $cmdArgs -NoNewWindow -PassThru `
             -RedirectStandardOutput (Join-Path $Here "last-out.txt") -RedirectStandardError (Join-Path $Here "last-err.txt")
        $p | Wait-Process -Timeout 1200 -ErrorAction SilentlyContinue
        if (-not $p.HasExited) {
            & taskkill /T /F /PID $p.Id | Out-Null
            Say ("TIMEOUT {0}: killed its process tree" -f $it.id); continue
        }
        $act = Duration $out
        if ($act -and [math]::Abs($act - [double]$it.seconds) -le $Tolerance) { Say ("ok {0} {1}s" -f $it.id, $act) }
        else { Say ("WRONG LENGTH {0}: got {1}s want {2}s (see last-err.txt)" -f $it.id, $act, $it.seconds) }
    }
}
finally { $mutex.ReleaseMutex(); $mutex.Dispose() }
Say "done. After any render: extract start/middle/end frames (ffmpeg -ss N -i file -frames:v 1 f.png) and check for clipped text before posting."
