# Nightly Alt. Ego reel re-render. Memory-aware, resumable, time-boxed.
#
# WHY THIS EXISTS
#
# The send-first outro is burned INTO the video, so every mp4 produced before the
# 2026-09-05 spec pass is stale and all 41 reels need a re-render. Two interactive
# attempts were killed by the harness for low memory, on the first reel both times:
# the box sits near its commit limit during the day (measured 40.8 of 44.3 GB, 92%),
# and each Remotion render spawns ~9 chrome-headless-shell processes even at
# --concurrency=1.
#
# There is no clean 3.4-hour gap in the scheduled fleet (dense 00:00-00:33, then
# 01:15 / 02:00 / 02:40 / 03:30, then everything from 05:00). So this does not try
# to finish in one night. It renders what it can, stops cleanly at a deadline or
# when memory gets tight, and picks up where it left off the next night. Two nights
# is enough for the current backlog.
#
# FOUR GUARDS, every one of them added after the matching failure happened:
#
#   1. Single instance. Stopping the tracked background task did NOT kill the shell
#      script or its node child; three copies ended up running at once, two on the
#      same reel, which is what exhausted memory. A mutex plus MultipleInstances
#      IgnoreNew on the task makes a second copy impossible.
#   2. Completion is decided by probing the mp4's actual duration against the
#      expected duration from the audit corpus, NEVER by reading the ledger. The
#      racing copies shared one ledger and logged a stale render as DONE. A ledger
#      written by a job that can run twice records attempts, not outcomes.
#   3. Memory gate before every reel. If free commit is under the floor it waits,
#      and if it stays low it stops and says so rather than pushing the box over.
#   4. Disk gate before every reel. A render writes every frame to temp before
#      encoding, so a full disk kills it with ENOSPC AFTER burning 2-5 minutes of
#      CPU -- that is how 14 reels failed in a row on 2026-09-05 with C: at 0.4%
#      free. This one does NOT wait: nothing frees disk on its own.
#
# It also reaps orphaned chrome-headless-shell processes on exit. Those leak when a
# render is killed mid-flight, and 9 of them held 461 MB after the first incident.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\reels\rerender-nightly.ps1
# Install: bin\reels\install-rerender-cron.ps1
param(
    [string]$Ids,
    [int]$DeadlineMinutes = 170,   # stop before the 05:00 cluster if started at 03:40 (task limit is 3h)
    # Measured 2026-09-05: a single render completed cleanly with 0.98 GB free commit
    # (3.7 min, no OOM). The two interactive failures were THREE concurrent renders,
    # not one render on a loaded box, so a high floor would block work that demonstrably
    # succeeds. 0.8 GB is the calibrated floor, not a guess.
    [double]$MinFreeCommitGB = 0.8,
    # Frame temp for one 800-frame reel runs to hundreds of MB before the encode.
    # 3 GB leaves room for that plus the pagefile, which cannot grow on a full
    # disk -- which is very likely why this box read as "low on memory" at all.
    [double]$MinFreeDiskGB = 3.0,
    [int]$WaitMinutes = 20,        # how long to wait for headroom before giving up
    [switch]$Quiet
)
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Dir      = Join-Path $RepoRoot "runtime\reels-rerender"
$Queue    = Join-Path $RepoRoot "areas\reels\queue"
$Corpus   = Join-Path $RepoRoot "areas\learning\reels\corpus.jsonl"
$Ledger   = Join-Path $Dir "ledger.tsv"
$Log      = Join-Path $Dir "nightly.log"
if (-not $Ids) { $Ids = Join-Path $Dir "ids-all.txt" }
$Tolerance = 0.6

if (-not (Test-Path $Ids))    { Write-Error "ids file not found: $Ids" }
if (-not (Test-Path $Corpus)) { Write-Error "audit corpus not found: $Corpus (run bin/reels/audit.py)" }
New-Item -ItemType Directory -Force -Path $Dir | Out-Null

function Say($msg, $color = "Gray") {
    $line = "{0}  {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $msg
    Add-Content -Path $Log -Value $line -Encoding utf8
    if (-not $Quiet) { Write-Host $line -ForegroundColor $color }
}

function Get-FreeCommitGB {
    $os = Get-CimInstance Win32_OperatingSystem
    return [math]::Round($os.FreeVirtualMemory / 1MB, 2)
}

# Free space on the volume the repo lives on. A Remotion render writes every
# frame to a temp directory before encoding -- an 800-frame reel is hundreds of
# MB in flight -- so a full disk fails it mid-render with
# "ENOSPC: no space left on device" AFTER burning 2-5 minutes of CPU.
# Measured 2026-09-05: C: at 0.85 GB free of 238 GB (0.4%) failed 14 reels in a
# row exactly that way. Check before spending the time, not after.
function Get-FreeDiskGB {
    $drive = (Split-Path -Qualifier $RepoRoot).TrimEnd(':')
    $v = Get-Volume -DriveLetter $drive -ErrorAction SilentlyContinue
    if (-not $v) { return 999 }          # unknown: do not block on a bad reading
    return [math]::Round($v.SizeRemaining / 1GB, 2)
}

function Get-ActualDuration($path) {
    if (-not (Test-Path $path)) { return $null }
    $out = & ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 $path 2>$null
    $val = 0.0
    if ([double]::TryParse(($out | Select-Object -First 1), [ref]$val)) { return $val }
    return $null
}

function Remove-HeadlessOrphans {
    $hs = @(Get-Process chrome-headless-shell -ErrorAction SilentlyContinue)
    if ($hs.Count -gt 0) {
        $mb = [int](($hs | Measure-Object WorkingSet64 -Sum).Sum / 1MB)
        Say ("reaping {0} chrome-headless-shell orphans ({1} MB)" -f $hs.Count, $mb) "DarkYellow"
        $hs | Stop-Process -Force -ErrorAction SilentlyContinue
    }
}

# ---- expected durations, straight from the audit corpus (one read, not one per reel)
$expected = @{}
foreach ($line in [System.IO.File]::ReadLines($Corpus)) {
    if (-not $line.Trim()) { continue }
    try { $r = $line | ConvertFrom-Json } catch { continue }
    if ($r.id -and $r.total_seconds) { $expected[[string]$r.id] = [double]$r.total_seconds }
}

# ---- guard 1: single instance
$mutex = New-Object System.Threading.Mutex($false, "Global\JARVIS-Reels-Rerender")
if (-not $mutex.WaitOne(0)) {
    Say "another rerender is already running; exiting" "Yellow"
    exit 3
}

# Deadline: the earlier of (now + DeadlineMinutes) and the end of the quiet window
# we are currently inside. The scheduled fleet is dense 00:00-03:30 and again from
# 05:00, so the two windows where this can render without competing are
# 21:30-23:55 and 03:45-04:55. Overrunning either one puts a memory-heavy render
# on top of a dozen agent dispatches.
$now = Get-Date
$bounds = @(
    $now.Date.AddHours(4).AddMinutes(55),    # end of the early-morning window
    $now.Date.AddHours(23).AddMinutes(55),   # end of the evening window
    $now.Date.AddDays(1).AddHours(4).AddMinutes(55)
) | Where-Object { $_ -gt $now }
$windowEnd = $bounds | Sort-Object | Select-Object -First 1
$deadline = @($now.AddMinutes($DeadlineMinutes), $windowEnd) | Sort-Object | Select-Object -First 1
# Split explicitly on either line ending. Windows PowerShell 5.1 Get-Content returned
# this LF-only ids file as ONE string, so the loop saw a single 1893-char "id",
# reported "1 reels", and skipped everything. Caught by a smoke test, not in prod.
# NOTE: this array must NOT be called $ids. The parameter is [string]$Ids, PowerShell
# variable names are case-INSENSITIVE, and a typed parameter constrains every case
# variant for the whole scope -- so `$ids = @(41 items)` silently coerced the array
# back into ONE space-joined string. The loop then ran once over a 1893-char "id".
$ReelIds = @([System.IO.File]::ReadAllLines($Ids) | ForEach-Object { $_.Trim() } | Where-Object { $_ })
$rendered = 0; $skipped = 0; $failed = 0; $stoppedFor = $null

Say ("start: {0} reels, deadline {1}, commit floor {2} GB, free now {3} GB" -f `
      $ReelIds.Count, $deadline.ToString("HH:mm"), $MinFreeCommitGB, (Get-FreeCommitGB)) "Cyan"

try {
    Push-Location (Join-Path $RepoRoot "jarvis-reels")
    foreach ($id in $ReelIds) {
        if ((Get-Date) -ge $deadline) { $stoppedFor = "deadline"; break }

        $mp4 = Join-Path $Queue "$id\reel.mp4"
        $spec = Join-Path $Queue "$id\spec.json"
        if (-not (Test-Path $spec)) { Say "no spec, skipping $id" "DarkGray"; continue }

        # ---- guard 2: is it ALREADY correct on disk? probe the artifact, not the ledger
        $exp = $expected[[string]$id]
        $act = Get-ActualDuration $mp4
        if ($exp -and $act -and ([math]::Abs($act - $exp) -le $Tolerance)) {
            $skipped++; continue
        }

        # ---- guard 4: disk gate. Unlike memory, this one does not wait -- nothing
        # frees disk on its own, so waiting just burns the window. Stop and say so.
        $freeDisk = Get-FreeDiskGB
        if ($freeDisk -lt $MinFreeDiskGB) {
            Say ("free disk {0} GB is under the {1} GB floor -- a render needs headroom for its frame temp; stopping" -f $freeDisk, $MinFreeDiskGB) "Red"
            $stoppedFor = "disk"
            break
        }

        # ---- guard 3: memory gate
        $waited = 0
        while ((Get-FreeCommitGB) -lt $MinFreeCommitGB) {
            if ($waited -ge $WaitMinutes -or (Get-Date) -ge $deadline) { break }
            if ($waited -eq 0) {
                Say ("free commit {0} GB is under the {1} GB floor; waiting" -f (Get-FreeCommitGB), $MinFreeCommitGB) "Yellow"
                Remove-HeadlessOrphans
            }
            Start-Sleep -Seconds 60; $waited++
        }
        if ((Get-FreeCommitGB) -lt $MinFreeCommitGB) { $stoppedFor = "memory"; break }
        if ((Get-Date) -ge $deadline) { $stoppedFor = "deadline"; break }

        Say ("rendering {0} (expect {1}s)" -f $id, $exp)
        $t0 = Get-Date
        $p = Start-Process -FilePath "node" -ArgumentList @("render.mjs", $spec, $mp4) `
                 -NoNewWindow -PassThru -RedirectStandardOutput (Join-Path $Dir "last-out.txt") `
                 -RedirectStandardError (Join-Path $Dir "last-err.txt")
        $p | Wait-Process -Timeout 1200 -ErrorAction SilentlyContinue
        if (-not $p.HasExited) {
            Say "render exceeded 20 min, killing $id" "Red"
            Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue
            Remove-HeadlessOrphans
            "$id`tTIMEOUT`t0`t0`t$(Get-Date -Format o)" | Add-Content $Ledger -Encoding utf8
            $failed++; continue
        }
        $secs = [int]((Get-Date) - $t0).TotalSeconds

        # verify what was produced, do not trust the exit code either
        $act = Get-ActualDuration $mp4
        if ($exp -and $act -and ([math]::Abs($act - $exp) -le $Tolerance)) {
            "$id`tDONE`t$secs`t$act`t$(Get-Date -Format o)" | Add-Content $Ledger -Encoding utf8
            $rendered++; Say ("ok {0} {1}s" -f $id, $secs) "Green"
        } else {
            "$id`tWRONGLEN`t$secs`t$act`t$(Get-Date -Format o)" | Add-Content $Ledger -Encoding utf8
            $failed++; Say ("WRONG LENGTH {0}: got {1}s want {2}s" -f $id, $act, $exp) "Red"
        }
    }
}
finally {
    Pop-Location -ErrorAction SilentlyContinue
    Remove-HeadlessOrphans
}

# ---- covers for everything that is now current (ffmpeg only, negligible memory)
if ($rendered -gt 0) {
    try {
        & python (Join-Path $RepoRoot "bin\reels\cover.py") --brand altego --force 2>&1 |
            ForEach-Object { Say $_ "DarkGray" }
    } catch { Say ("cover export failed: {0}" -f $_.Exception.Message) "Red" }
}

# ---- refresh the posting plan so it always reflects what is actually shippable.
# The plan lists only reels whose mp4 verifies against the current spec, so it grows
# on its own as this task works through the queue. Regenerating it here means nobody
# has to remember to.
if ($rendered -gt 0) {
    try {
        & python (Join-Path $RepoRoot "bin/reels/post-order.py") 2>&1 |
            ForEach-Object { Say $_ "DarkGray" }
    } catch { Say ("posting plan refresh failed: {0}" -f $_.Exception.Message) "Red" }
}

# ---- how much is left, measured
$remaining = 0
foreach ($id in $ReelIds) {
    $exp = $expected[[string]$id]
    $act = Get-ActualDuration (Join-Path $Queue "$id\reel.mp4")
    if (-not ($exp -and $act -and ([math]::Abs($act - $exp) -le $Tolerance))) { $remaining++ }
}

$summary = "rendered $rendered, already-current $skipped, failed $failed, REMAINING $remaining"
if ($stoppedFor) { $summary += " (stopped early: $stoppedFor)" }
Say $summary "Cyan"

# Note to inbox only when it needs a human: nothing left, or it could not proceed.
$inbox = Join-Path $RepoRoot "inbox.md"
if ($remaining -eq 0) {
    Add-Content $inbox -Encoding utf8 -Value ("`n- [reels] Alt. Ego re-render COMPLETE: all {0} reels current, covers exported. Nothing is blocking a post. ({1})" -f $ReelIds.Count, (Get-Date -Format "yyyy-MM-dd"))
} elseif ($stoppedFor -eq "disk") {
    Add-Content $inbox -Encoding utf8 -Value ("`n- [reels] Alt. Ego re-render STOPPED on DISK: only {0} GB free, floor is {1} GB. {2} reels still stale. A render fails with ENOSPC after burning 2-5 min of CPU, so it will not retry until space is freed. ({3})" -f (Get-FreeDiskGB), $MinFreeDiskGB, $remaining, (Get-Date -Format "yyyy-MM-dd"))
} elseif ($stoppedFor -eq "memory" -and $rendered -eq 0) {
    Add-Content $inbox -Encoding utf8 -Value ("`n- [reels] Alt. Ego re-render made NO progress: free commit stayed under {0} GB for {1} min. {2} reels still stale. Close Chrome/Electron apps overnight or lower the floor. ({3})" -f $MinFreeCommitGB, $WaitMinutes, $remaining, (Get-Date -Format "yyyy-MM-dd"))
}

$mutex.ReleaseMutex() | Out-Null
exit 0
