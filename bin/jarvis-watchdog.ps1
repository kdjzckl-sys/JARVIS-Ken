# JARVIS self-heal watchdog.
#
# Runs every 5 minutes (registered as the "JarvisWatchdog" scheduled task via
# schtasks /sc minute /mo 5). For each long-running local daemon, checks whether
# it is actually SERVING (not merely running); if not, clears any stuck task
# instance and relaunches it through its own scheduled task.
#
# This is deliberately non-invasive: it never modifies the JarvisVoice / JarvisTTS
# task definitions, it only pokes them. The daemons' own tasks still own launch
# args, logging, and restart-on-crash; this just covers the gap where a daemon
# dies mid-session and the AtLogOn-only trigger would not revive it until next logon.
#
# ASCII-ONLY ON PURPOSE. Windows PowerShell 5.1 reads .ps1 as ANSI when the BOM is
# absent, and most editors (including Claude's) strip the BOM on write - which turns
# any em-dash or box-drawing char in these comments into mojibake that can terminate
# a string literal and break the parse. Keeping the file to 7-bit ASCII makes the
# whole class of failure unrepresentable instead of relying on the BOM surviving.
#
# Quiet by design: logs ONLY state CHANGES, never per-tick heartbeats, and never the
# same error twice in a row (see Write-Dedup) - so runtime\watchdog.log stays a
# signal of what actually went wrong. Before this rule landed, one stuck rebase
# wrote the same 400-char line every 5 minutes for 30 hours and buried everything.

$ErrorActionPreference = "Stop"

# RG8-P1-1 layer 1 (os/forge/proposals/2026-11-21-rg8-p1-1-git-config-persistence.md, Kenneth chose
# both keys): this script runs git as Kenneth outside every guard (sync, stash, push), so pin the two
# command-running keys off. GIT_CONFIG_COUNT acts like `git -c` and outranks every config file.
$env:GIT_CONFIG_COUNT   = '2'
$env:GIT_CONFIG_KEY_0   = 'core.fsmonitor'
$env:GIT_CONFIG_VALUE_0 = 'false'
$env:GIT_CONFIG_KEY_1   = 'core.hooksPath'
$env:GIT_CONFIG_VALUE_1 = 'NUL'

$RepoRoot  = (Resolve-Path "$PSScriptRoot\..").Path
$Log       = Join-Path $RepoRoot "runtime\watchdog.log"
$StatePath = Join-Path $RepoRoot "runtime\watchdog-state.json"

# ---------------------------------------------------------------------------
# Log rotation. Nothing else trims these, so they grow without bound; watchdog.log
# had reached 152 KB by 2026-08-02. One generation back is enough - this is a
# health log, not an audit trail.
# ---------------------------------------------------------------------------
function Invoke-LogRotate {
    param([string]$Path, [int]$MaxBytes)
    try {
        if (-not (Test-Path $Path)) { return }
        if ((Get-Item -LiteralPath $Path).Length -le $MaxBytes) { return }
        Move-Item -LiteralPath $Path -Destination "$Path.1" -Force -ErrorAction Stop
    } catch {
        # A live server holds cockpit-server.out/err.log open via Start-Process
        # redirection, so the move throws a sharing violation until that process
        # recycles. Skipping is correct: the next recycle frees the handle.
    }
}

Invoke-LogRotate -Path $Log -MaxBytes (512KB)

# ---------------------------------------------------------------------------
# Single-instance guard.
#
# MultipleInstances=IgnoreNew on the scheduled task only suppresses instances Task
# Scheduler itself starts - it does nothing about a manual run landing on top of a
# scheduled tick. Observed on 2026-08-02 at 23:16:03 and 23:16:06: two instances
# read the same state file, both saw the same outstanding error, and both logged
# RESOLVED. Harmless there, but the same race across the service loop means two
# instances can each decide to kill and relaunch the same daemon - the second one
# shooting the server the first just started.
#
# A named system mutex is the right primitive here (no stale-lock file to reap:
# the OS releases it when the process dies, however it dies).
# ---------------------------------------------------------------------------
$script:mutex = New-Object System.Threading.Mutex($false, 'Global\JarvisWatchdog')
$script:heldMutex = $false
try { $script:heldMutex = $script:mutex.WaitOne(0) } catch [System.Threading.AbandonedMutexException] {
    # Previous holder died without releasing. We now own it; that is a valid state.
    $script:heldMutex = $true
}
if (-not $script:heldMutex) { exit 0 }

function Write-WatchdogLog {
    param([string]$Message)
    $line = "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') $Message"
    try { Add-Content -Path $Log -Value $line -Encoding utf8 } catch { }
}

# ---------------------------------------------------------------------------
# Tick-to-tick state: strike counts (so one transient blip never triggers a kill)
# and error-dedupe bookkeeping. Flat keys on purpose - nested objects survive a
# ConvertTo-Json / ConvertFrom-Json round-trip as PSCustomObject, not hashtable,
# and re-hydrating that in PS 5.1 is more code than it is worth.
# ---------------------------------------------------------------------------
function Read-State {
    if (Test-Path $StatePath) {
        try {
            $o = Get-Content $StatePath -Raw -ErrorAction Stop | ConvertFrom-Json
            $h = @{}
            foreach ($p in $o.PSObject.Properties) { $h[$p.Name] = $p.Value }
            return $h
        } catch { }
    }
    return @{}
}

function Write-State {
    param([hashtable]$State)
    try { ($State | ConvertTo-Json -Depth 5) | Set-Content -LiteralPath $StatePath -Encoding ascii -ErrorAction Stop }
    catch { }
}

$State = Read-State

function Get-StateValue {
    param([string]$Key, $Default = $null)
    if ($State.ContainsKey($Key) -and $null -ne $State[$Key]) { return $State[$Key] }
    return $Default
}

# Log a recurring condition ONCE. Repeats are counted silently and summarized only
# when the condition changes or clears, so a persistent fault costs 2 lines total
# instead of 12 per hour.
function Write-Dedup {
    param([string]$Key, [string]$Message)
    $msgKey = "err.msg.$Key"
    $cntKey = "err.count.$Key"
    $prev   = Get-StateValue $msgKey ''
    if ($prev -eq $Message) {
        $State[$cntKey] = [int](Get-StateValue $cntKey 1) + 1
        return
    }
    if ($prev) {
        $n = [int](Get-StateValue $cntKey 1)
        if ($n -gt 1) { Write-WatchdogLog "... previous $Key condition repeated $n ticks" }
    }
    Write-WatchdogLog $Message
    $State[$msgKey] = $Message
    $State[$cntKey] = 1
}

# The condition cleared. Emits a RESOLVED line only if something was actually
# outstanding, so healthy ticks stay silent.
function Clear-Dedup {
    param([string]$Key)
    $msgKey = "err.msg.$Key"
    $cntKey = "err.count.$Key"
    if (Get-StateValue $msgKey '') {
        $n = [int](Get-StateValue $cntKey 1)
        Write-WatchdogLog "RESOLVED $Key - healthy again after $n tick(s)"
        $State[$msgKey] = ''
        $State[$cntKey] = 0
    }
}

# --- Schedule invariants: jitter, and no catch-up on tape-pinned tasks ------
# Not a daemon, but the same kind of self-heal. A powered-off box queues every
# missed trigger and dumps them in one second on boot; on 2026-07-30 that killed
# eleven tasks at 10:12:01-10:12:03 (0xFFFF0000, and 0xC000012D - out of commit
# memory - on dyno), which is what kept extro's loop dark for two days.
#
# RandomDelay fixes the NORMAL start. It does NOT fix the catch-up start: on
# 2026-08-16, 28 tasks fired in four seconds (13:36:52-13:36:55) and all died
# 0xC0000142 WITH their PT15M/PT20M jitter fully intact, because a delay is not
# re-applied to a run released by -StartWhenAvailable. So apply-jitter.ps1 also
# clears -StartWhenAvailable on kenny's six tape-pinned market reads, where a
# replayed run writes a WRONG brief rather than a late one.
#
# Both invariants live in that one script because -StartWhenAvailable is set by
# ten different installers and re-registering REPLACES settings - so any of them
# can silently revert it, exactly how the -WakeToRun fix regressed twice before.
# Re-asserting here means a regression heals within one tick instead of
# surviving until the next stampede. Idempotent: a no-op when nothing drifted.
try {
    $jitter = Join-Path $RepoRoot "bin\agents\apply-jitter.ps1"
    if (Test-Path $jitter) {
        $out = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $jitter 2>&1
        $warns = @($out | Where-Object { "$_" -match 'WARN' })
        if ($warns.Count -gt 0) { Write-Dedup 'jitter' "JITTER $($warns -join '; ')" }
        else { Clear-Dedup 'jitter' }
    }
} catch {
    Write-Dedup 'jitter' "ERROR apply-jitter - $($_.Exception.Message)"
}

# --- Catch-up shepherd: the fleet's own backlog release ---------------------
# apply-jitter above protects only kenny's six tape-pinned reads, because for
# THEM a replayed run is wrong rather than late. Every other task still needs
# its missed run - it just must not arrive in the same second as twenty others.
#
# So the shepherd takes catch-up away from Windows entirely: it clears
# -StartWhenAvailable fleet-wide (nothing queues, so nothing can dump), then
# releases at most ONE missed task per tick, oldest first, and only under the
# commit ceiling. A parallel stampede becomes a serial drain of ~1 task / 5 min.
#
# It also treats a LAUNCH failure (0xC0000142 and friends) as a miss: those
# advance LastRunTime while producing nothing, so on 08-16 twenty-four tasks
# looked "ran" while the day's output - daily note included - never existed.
#
# Runs quiet; only WARN lines surface. Idempotent, never throws, always exit 0.
try {
    $shepherd = Join-Path $RepoRoot "bin\agents\catchup-shepherd.ps1"
    if (Test-Path $shepherd) {
        $out = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $shepherd 2>&1
        $warns = @($out | Where-Object { "$_" -match 'WARN' })
        if ($warns.Count -gt 0) { Write-Dedup 'catchup' "CATCHUP $($warns -join '; ')" }
        else { Clear-Dedup 'catchup' }
    }
} catch {
    Write-Dedup 'catchup' "ERROR catchup-shepherd - $($_.Exception.Message)"
}

# ---------------------------------------------------------------------------
# Services.
#
# Pattern    - matches the process command line (the daemons run under four
#              different host exes, so the query below is broad and Pattern
#              disambiguates).
# Probe      - HTTP liveness URL. THIS IS THE POINT OF THE REWRITE: checking that
#              a process exists only catches a process that died. A Next server
#              with a blocked event loop, a torn .next, or an OOM'd route stays in
#              the process table forever and reads as perfectly healthy, which is
#              exactly the "server is up but the page hangs" failure. A probe that
#              must actually answer 200 catches it. Daemons with no HTTP surface
#              (voice, MCP over stdio, the clipping watcher) keep process-only
#              supervision - there is nothing better to ask them.
# MaxRssMB   - commit ceiling. PrivateMemorySize64, not WorkingSet64: Windows pages
#              a process out across modern-standby sleep, so working set reads near
#              zero on wake and a working-set rule would never fire.
# MaxUpHours - scheduled recycle, quiet hours only (see below).
# ---------------------------------------------------------------------------
$Services = @(
    @{ Task = "JarvisVoice";            Pattern = 'jarvis_voice\.main' },
    @{ Task = "JarvisTTS";              Pattern = 'run_server\.py'
       Probe = 'http://127.0.0.1:8001/health';    ProbeTimeoutSec = 10 },
    @{ Task = "JARVIS-ClippingWatcher"; Pattern = 'clipping-watcher\.ps1' },
    # Added 2026-10-27: a long-running hidden watcher with its own task and no
    # supervision, same shape as the clipping watcher. Process-only, no HTTP surface.
    @{ Task = "JARVIS-Watcher-MidasPagani"; Pattern = 'midas-pagani-watcher\.ps1' },
    # `... next start`, not a bare `... next`. Since 2026-08-31 the cockpit
    # launcher rebuilds into an idle build slot WHILE the live server keeps
    # serving, so a `next build` is now routinely alive next to `next start` -
    # and both matched the old bare pattern. Two ways that misfires, both bad:
    # $alive[0] could be the BUILDER, whose type-check worker sails past the
    # 2048 MB ceiling and triggers a "recycle" of a perfectly healthy cockpit;
    # and a probe-failure restart passes $alive to Stop-Process, killing an
    # in-flight build. Anchoring on the subcommand keeps supervision pointed at
    # the server and leaves the builder alone.
    #
    # `jarvis-ui\` is the other half, and it was wrong before the slots landed:
    # the bare pattern also matched the WOW cockpit (Downloads\wow-sales\ui, port
    # 3038), which is a different product under a different scheduled task. So a
    # JARVIS cockpit that died while wow-sales was healthy read as "process
    # present" (skipping the absent-process relaunch), and the probe-failure
    # branch then handed wow-sales' server to Stop-Process. Supervision must
    # name the exact process it supervises.
    @{ Task = "JarvisCockpit";          Pattern = 'jarvis-ui\\node_modules\\next\\dist\\bin\\next"?\s+start'
    # 45s, not 20s. /api/status is an expensive route (it fans out over status
    # files and the usage ledger) and it is now routinely probed WHILE a rebuild
    # saturates the box: measured 0.44s for `/` against 19.9s for /api/status
    # during the 2026-08-31 build, i.e. right on the old 20s edge, and the
    # watchdog duly logged "probe failed (1/2)" against a server that was
    # perfectly healthy. BuildPattern below is the real guard; this is headroom.
       Probe = 'http://127.0.0.1:3001/api/status'; ProbeTimeoutSec = 45
    # While the cockpit's own builder is running, a slow probe means "busy", not
    # "broken", so it must not accumulate strikes toward a kill. Without this the
    # 5-minute tick can reach the 2-strike limit mid-build and restart a healthy
    # cockpit - which also kills the build it was waiting on.
       BuildPattern = 'jarvis-ui\\node_modules\\next\\dist\\bin\\next"?\s+build'
       MaxRssMB = 2048; MaxUpHours = 24 },
    @{ Task = "JARVIS-MCP";             Pattern = 'jarvis-mcp\\dist\\index\.js' },
    # Added 2026-08-03. Both had a working entrypoint but NO launcher and NO
    # scheduled task, so they only ever ran when started by hand - and both were
    # found down. The events bus being down is not cosmetic: the cockpit orb was
    # still trying to connect (/healthz reported clients:2 the moment it came up).
    @{ Task = "JARVIS-Events";          Pattern = 'apps\\events\\server\.ts'
       Probe = 'http://127.0.0.1:8300/healthz';    ProbeTimeoutSec = 10 },
    # No /healthz on the dashboard; /state is the cheapest endpoint that proves the
    # FastAPI app is answering rather than just the socket being open. Matches two
    # processes in the healthy case - python re-imports the module under Windows
    # spawn, so parent+child share a command line (same shape as voice/TTS). That
    # is normal; a restart correctly kills both and relaunches.
    @{ Task = "JARVIS-LoopDashboard";   Pattern = 'loop_dashboard\.py'
       Probe = 'http://127.0.0.1:8350/state';      ProbeTimeoutSec = 10 }
)

# Two consecutive probe failures before we act. The cockpit answers /api/status in
# ~2s warm but can stall longer under a heavy agent tick, and killing a merely-busy
# server is worse than waiting one more tick (5 min).
$ProbeStrikeLimit = 2

# Recycle window. A restart costs ~12s measured, but only when nobody is looking:
# 02:00-05:00 leaves the 05:00 Chairman run untouched. If the box is asleep through
# the whole window the recycle is simply skipped - which is fine, because waking the
# box restarts the process anyway.
$QuietStartHour = 2
$QuietEndHour   = 5

function Test-Probe {
    param([string]$Url, [int]$TimeoutSec)
    try { return (Invoke-WebRequest $Url -UseBasicParsing -TimeoutSec $TimeoutSec).StatusCode -eq 200 }
    catch { return $false }
}

function Restart-Service {
    param([string]$Task, $Procs, [string]$Reason)

    # A relaunch already in flight must be left alone. Measured 2026-08-03: the
    # watchdog fired RESTART at 11:12:12 and the launcher's first log line landed
    # at 11:14:11 - roughly two minutes of PowerShell 5.1 cold start under a
    # scheduled task on a loaded box. That is longer than it sounds relative to a
    # 5-minute tick: a tick landing inside that window would Stop the launcher
    # mid-flight and restart the clock, and a slow-starting service could be held
    # permanently just short of coming up. Checking the task state first makes the
    # restart idempotent - we wait one more tick instead of stacking another.
    try {
        if ((Get-ScheduledTask -TaskName $Task -ErrorAction Stop).State -eq 'Running') {
            Write-Dedup "relaunch.$Task" "WAIT $Task - relaunch already in flight, not stacking another"
            return
        }
    } catch { }
    Clear-Dedup "relaunch.$Task"

    foreach ($p in @($Procs)) {
        try { Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue } catch { }
    }
    if (@($Procs).Count -gt 0) { Start-Sleep 2 }
    try { Stop-ScheduledTask -TaskName $Task -ErrorAction SilentlyContinue } catch { }
    Start-ScheduledTask -TaskName $Task
    Write-WatchdogLog "RESTART $Task - $Reason"
}

foreach ($svc in $Services) {
    $taskName = $svc.Task
    try {
        $alive = @(Get-CimInstance Win32_Process -Filter "Name='python.exe' OR Name='pythonw.exe' OR Name='powershell.exe' OR Name='node.exe'" |
            Where-Object { $_.CommandLine -match $svc.Pattern })

        if ($alive.Count -eq 0) {
            $State["strikes.$taskName"] = 0
            Restart-Service -Task $taskName -Procs @() -Reason "process absent, relaunched via scheduled task"
            Clear-Dedup "probe.$taskName"
            continue
        }

        # --- HTTP liveness -------------------------------------------------
        if ($svc.ContainsKey('Probe')) {
            if (Test-Probe -Url $svc.Probe -TimeoutSec $svc.ProbeTimeoutSec) {
                $State["strikes.$taskName"] = 0
                Clear-Dedup "probe.$taskName"
            } else {
                # A service that is rebuilding itself is busy, not broken. The
                # cockpit builds into an idle slot while still serving (see
                # cockpit-launch.ps1), which saturates the box and slows the
                # probe; counting that toward a kill would restart a healthy
                # server AND kill the build it is waiting on. Hold the strike
                # count where it is and re-check next tick.
                if ($svc.ContainsKey('BuildPattern')) {
                    $building = @(Get-CimInstance Win32_Process -Filter "Name='node.exe'" |
                        Where-Object { $_.CommandLine -match $svc.BuildPattern })
                    if ($building.Count -gt 0) {
                        Write-Dedup "probe.$taskName" "WARN $taskName - probe slow while a build is in flight (PID $($building[0].ProcessId)), not counting a strike"
                        continue
                    }
                }
                $strikes = [int](Get-StateValue "strikes.$taskName" 0) + 1
                $State["strikes.$taskName"] = $strikes
                if ($strikes -ge $ProbeStrikeLimit) {
                    $State["strikes.$taskName"] = 0
                    $State["err.msg.probe.$taskName"] = ''
                    Restart-Service -Task $taskName -Procs $alive `
                        -Reason "process alive but $($svc.Probe) failed $strikes consecutive probes, killed and relaunched"
                } else {
                    Write-Dedup "probe.$taskName" "WARN $taskName - probe failed ($strikes/$ProbeStrikeLimit), waiting one more tick"
                }
                continue
            }
        }

        # --- Resource ceiling and scheduled recycle -------------------------
        # Both only ever apply to a service that just probed healthy, so a recycle
        # is never confused with a repair.
        $proc = $null
        try { $proc = Get-Process -Id $alive[0].ProcessId -ErrorAction Stop } catch { }
        if ($proc) {
            if ($svc.ContainsKey('MaxRssMB')) {
                $mb = [int]($proc.PrivateMemorySize64 / 1MB)
                if ($mb -gt $svc.MaxRssMB) {
                    Restart-Service -Task $taskName -Procs $alive `
                        -Reason "commit $mb MB over the $($svc.MaxRssMB) MB ceiling, recycled"
                    continue
                }
            }
            if ($svc.ContainsKey('MaxUpHours')) {
                $hour = (Get-Date).Hour
                if ($hour -ge $QuietStartHour -and $hour -lt $QuietEndHour) {
                    $upHours = ((Get-Date) - $proc.StartTime).TotalHours
                    if ($upHours -gt $svc.MaxUpHours) {
                        Restart-Service -Task $taskName -Procs $alive `
                            -Reason "uptime $([int]$upHours)h over the $($svc.MaxUpHours)h ceiling, quiet-hour recycle"
                        continue
                    }
                }
            }
        }
    } catch {
        Write-Dedup "svc.$taskName" "ERROR $taskName - $($_.Exception.Message)"
    }
}

# Cockpit server logs are written by the Next process itself and nothing trims them.
# Rotated here rather than in the launcher because the launcher only runs on a cold
# start, which is precisely the case where the files are already small.
Invoke-LogRotate -Path (Join-Path $RepoRoot "jarvis-ui\install\cockpit.log")            -MaxBytes (1MB)
Invoke-LogRotate -Path (Join-Path $RepoRoot "jarvis-ui\install\cockpit-server.out.log") -MaxBytes (2MB)
Invoke-LogRotate -Path (Join-Path $RepoRoot "jarvis-ui\install\cockpit-server.err.log") -MaxBytes (2MB)

# ---------------------------------------------------------------------------
# Stuck-rebase recovery.
#
# `git rebase --abort` is NOT sufficient, which is what let one stuck rebase block
# every sync from 2026-08-01 20:30 to 2026-08-02 22:5x. The directory left behind
# held exactly one file - `autostash`, dated 2026-07-29 - and no `head-name`, so
# abort could not identify a rebase to abort: it printed "could not read
# .git/rebase-merge/head-name", exited 0, and left the directory in place. Every
# subsequent `git pull --rebase` then refused to start, and the watchdog's own
# recovery path could never clear it. Thirty hours with no off-box backup.
#
# So: abort first (the correct move when the state IS coherent), then if the
# directory survives, rescue any autostash into refs/stash where it is recoverable
# by hand, and remove the directory outright. Never delete an autostash blob - that
# is real uncommitted work, and `git stash store` costs nothing.
# ---------------------------------------------------------------------------
function Clear-StuckRebase {
    $cleared = $false
    foreach ($name in @('rebase-merge', 'rebase-apply')) {
        $dir = Join-Path $RepoRoot ".git\$name"
        if (-not (Test-Path $dir)) { continue }

        $stashFile = Join-Path $dir 'autostash'
        if (Test-Path $stashFile) {
            try {
                $sha = (Get-Content $stashFile -Raw -ErrorAction Stop).Trim()
                if ($sha -match '^[0-9a-f]{7,40}$') {
                    & git -C $RepoRoot stash store -m "rescued autostash from stuck $name" $sha 2>&1 | Out-Null
                    if ($LASTEXITCODE -eq 0) {
                        Write-WatchdogLog "GIT rescued autostash $($sha.Substring(0,8)) from $name into refs/stash"
                    }
                }
            } catch {
                Write-WatchdogLog "WARN could not rescue autostash from $name - $($_.Exception.Message)"
            }
        }
        try {
            Remove-Item -LiteralPath $dir -Recurse -Force -ErrorAction Stop
            Write-WatchdogLog "GIT removed stuck .git\$name (abort could not clear it)"
            $cleared = $true
        } catch {
            Write-WatchdogLog "ERROR could not remove .git\$name - $($_.Exception.Message)"
        }
    }
    return $cleared
}

# ---------------------------------------------------------------------------
# Orphaned-autostash recovery.
#
# Clear-StuckRebase above handles the loud failure: a rebase that halts and leaves
# .git/rebase-merge behind. This handles the QUIET one, which turned out to be far
# more common and went unnoticed for five weeks.
#
# `git pull --rebase --autostash` stashes the working tree BEFORE it rebases. When
# the rebase then fails to start at all - "error: cannot rebase: You have unstaged
# changes", a fetch that touched the current branch head, an LF/CRLF path - there is
# no rebase state for `rebase --abort` to unwind, so abort is a silent no-op and git
# never re-applies what it stashed. The entry stays in refs/stash labelled
# "autostash", the next tick logs "RESOLVED git-sync - healthy again", and the work
# is simply gone from the working tree. Nothing reports it.
#
# Found 2026-09-01: TWELVE orphaned autostashes going back to 2026-07-29, holding
# real work nobody knew was missing - including a fail-closed 404 guard in
# bin/enrich/reach.ps1 that had been absent from the live enrichment lane for two
# weeks (see docs and the watchdog memory).
#
# THE SAFETY RULE. Pop only when the pop CANNOT conflict: the tree is clean and HEAD
# has not moved, so the stash was taken against exactly this commit and nothing has
# been written over it. In every other case leave the entry alone and log it loudly.
# An unattended daemon must never leave conflict markers in a working tree nobody is
# watching - a stash entry that is merely still there costs nothing, a half-merged
# file costs a debugging session.
# ---------------------------------------------------------------------------
function Get-StashTop {
    $sha = (& git -C $RepoRoot rev-parse --quiet --verify refs/stash 2>$null)
    if ($LASTEXITCODE -ne 0) { return '' }
    return ("$sha").Trim()
}

function Restore-OrphanedAutostash {
    param([string]$StashBefore, [string]$HeadBefore)

    $top = Get-StashTop
    if (-not $top -or $top -eq $StashBefore) { return }   # no new entry appeared

    $short   = $top.Substring(0, 8)
    $subject = "" + (& git -C $RepoRoot log -1 --format=%s $top 2>$null)
    # Only ever touch an autostash. A stash a human made by hand is theirs.
    if ($subject -notmatch 'autostash') {
        Write-WatchdogLog "GIT new stash $short is not an autostash - leaving it alone"
        return
    }

    $dirty = (& git -C $RepoRoot status --porcelain --untracked-files=no 2>$null)
    if ($dirty) {
        Write-WatchdogLog "ERROR autostash $short is orphaned in refs/stash - tree is dirty, not popping. Recover by hand: git stash list"
        return
    }
    $head = ("" + (& git -C $RepoRoot rev-parse HEAD 2>$null)).Trim()
    if ($HeadBefore -and $head -ne $HeadBefore) {
        Write-WatchdogLog "ERROR autostash $short is orphaned in refs/stash - HEAD moved, not popping. Recover by hand: git stash list"
        return
    }

    # refs/stash IS stash@{0}, which we just verified is the entry in question.
    & git -C $RepoRoot stash pop 2>&1 | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-WatchdogLog "GIT re-applied orphaned autostash $short - working tree restored"
    } else {
        Write-WatchdogLog "ERROR autostash $short would not re-apply - it is SAFE in refs/stash, recover by hand"
    }
}

# ---------------------------------------------------------------------------
# Push the box's committed work to origin when it is ahead. Shared by the clean
# path (after a pull) and the dirty-tree path (fetch only). A push never touches
# the working tree, so it is safe while uncommitted edits sit there; a rejected
# push (origin moved) is logged and left for the next clean tick's pull.
# ---------------------------------------------------------------------------
function Invoke-SyncPush {
    $ahead = (& git -C $RepoRoot rev-list --count origin/main..main 2>$null)
    if ($ahead -and ([int]$ahead) -gt 0) {
        # Single-flight. A slow push outlives its tick: the tick's powershell is
        # gone but its git children keep packing, and the next tick starts
        # another push. 2026-10-12: four overlapping pushes (oldest 2h) held
        # ~2.8 GB of commit with 3.2 GB free. One push at a time.
        $inflight = @(Get-CimInstance Win32_Process -Filter "Name='git.exe'" -ErrorAction SilentlyContinue |
            Where-Object { $_.CommandLine -match 'push origin main' })
        if ($inflight.Count -gt 0) {
            Write-Dedup 'git-push-inflight' 'SKIP git-push - a previous push is still running (single-flight guard)'
            return
        }
        Clear-Dedup 'git-push-inflight'
        $pushOut = (& git -C $RepoRoot push origin main 2>&1)
        if ($LASTEXITCODE -ne 0) {
            $msg = ($pushOut -join ' ') -replace '\s+', ' '
            if ($msg.Length -gt 300) { $msg = $msg.Substring(0, 300) + '...' }
            Write-Dedup 'git-push' "ERROR git-push - $msg"
        } else {
            Clear-Dedup 'git-push'
            Write-WatchdogLog "SYNC push - $ahead local commit(s) sent to origin"
        }
    } else {
        # Nothing to push is also "not failing". Without this, a past push
        # error stays pending in the state file until the next commit
        # happens to land, and then reports a stale repeat count.
        Clear-Dedup 'git-push'
    }
}

# ---------------------------------------------------------------------------
# Off-box backup git sync.
#
# Pull anything new on origin down (rebase, NEVER --autostash: a tree with
# uncommitted edits defers the pull to a clean tick - see the dirty-tree branch
# below), then push the box's own auto-committed work back up so origin
# stays a current off-box backup of the vault. (This is the delivery side of the
# auto-commit Stop hook; it is NOT a phone-capture path - there is none.)
#
# Runs LAST and fully guarded: a git or credential failure must never stop the
# daemon self-heal above. git writes progress to stderr on a normal run, which
# trips the script-wide "Stop" policy, so we drop to Continue here and gate on
# $LASTEXITCODE instead. Logs only on an actual change or error.
# ---------------------------------------------------------------------------
$prevEAP = $ErrorActionPreference
$ErrorActionPreference = "Continue"
try {
    # Another git writer (the auto-commit Stop hook, or manual work) may be
    # mid-operation. Fetching/rebasing concurrently races FETCH_HEAD and the
    # index -- the failure mode that both produces "Cannot rebase onto multiple
    # branches" and can leave a stale index.lock that blocks later commits. If a
    # git op is in flight, skip this tick; the next one (<=5 min) retries.
    #
    # Stale-lock heal (ANVIL, 2026-10-09). A lock that is NOT a git op in flight
    # (zero bytes, >10 min old, no git.exe running) is debris from an unclean
    # death, and it silently killed the auto-commit Stop hook four times
    # (07-29, 08-30, 09-12, 10-07; up to ~4 days / 756 files). This tick is the
    # one thing that already sees the lock every 5 min, so it clears it here via
    # bin\agents\git-lock-heal.ps1 and logs one line; a live lock is left alone.
    $lockHealer = Join-Path $RepoRoot "bin\agents\git-lock-heal.ps1"
    if ((Test-Path (Join-Path $RepoRoot ".git\index.lock")) -and (Test-Path $lockHealer)) {
        $healOut = ((& powershell.exe -NoProfile -ExecutionPolicy Bypass -File $lockHealer -RepoRoot $RepoRoot 2>&1) | Out-String).Trim()
        if ($healOut -match '^HEALED') { Write-WatchdogLog "GIT $healOut" }
    }
    if (Test-Path (Join-Path $RepoRoot ".git\index.lock")) {
        Write-Dedup 'git-sync' "SKIP git-sync - index.lock present (another git op in flight)"
    } elseif (& git -C $RepoRoot status --porcelain --untracked-files=no 2>$null) {
        # Uncommitted edits in the tree (ANVIL, 2026-10-09). Never pull/rebase over
        # them: `pull --rebase --autostash` stashed the tree every tick, and each
        # time the pull then failed the stash was orphaned - 65 of them between
        # 08-02 and 10-09, one of which swallowed an agent's in-progress edits.
        # Fetch only (it never touches the working tree), keep the off-box backup
        # current by pushing when we are ahead, and leave the pull for the next
        # clean tick (the auto-commit Stop hook lands the tree). Origin is a
        # backup, not a capture path, so a deferred pull costs nothing.
        & git -C $RepoRoot fetch --quiet origin main 2>&1 | Out-Null
        if ($LASTEXITCODE -ne 0) {
            Write-Dedup 'git-sync' "ERROR git-fetch - could not reach origin (tree dirty, pull deferred)"
        } else {
            $behind = (& git -C $RepoRoot rev-list --count main..origin/main 2>$null)
            if ($behind -and ([int]$behind) -gt 0) {
                Write-Dedup 'git-sync' "SKIP git-pull - uncommitted edits in the tree and origin/main is $behind commit(s) ahead; pulling on the next clean tick, never with autostash"
            } else {
                Clear-Dedup 'git-sync'
                Invoke-SyncPush
            }
        }
    } else {
        $before      = (& git -C $RepoRoot rev-parse HEAD 2>$null)
        $stashBefore = Get-StashTop     # so a NEW autostash is distinguishable from an old one
        $pullOut     = (& git -C $RepoRoot pull --rebase --no-autostash origin main 2>&1)
        if ($LASTEXITCODE -ne 0) {
            # Collapse git's multi-line complaint to one line so the log stays readable.
            $msg = ($pullOut -join ' ') -replace '\s+', ' '
            if ($msg.Length -gt 300) { $msg = $msg.Substring(0, 300) + '...' }
            Write-Dedup 'git-sync' "ERROR git-pull - $msg"
            & git -C $RepoRoot rebase --abort 2>$null   # never leave a half-rebase
            # Abort is a no-op against an incoherent rebase dir - clear it outright.
            if (Clear-StuckRebase) {
                $retry = (& git -C $RepoRoot pull --rebase --no-autostash origin main 2>&1)
                if ($LASTEXITCODE -eq 0) {
                    Write-WatchdogLog "GIT sync recovered after clearing the stuck rebase"
                    $State['err.msg.git-sync'] = ''
                    $State['err.count.git-sync'] = 0
                }
            }
            # The pull stashed the tree and the failed rebase never gave it back.
            # Runs last so a stuck-rebase clear and its retry happen first; in the
            # common case (no stuck rebase, pull simply refused) HEAD has not moved
            # and the tree is clean, which is exactly when a pop is guaranteed safe.
            Restore-OrphanedAutostash -StashBefore $stashBefore -HeadBefore ("" + $before).Trim()
        } else {
            Clear-Dedup 'git-sync'
            $after = (& git -C $RepoRoot rev-parse HEAD 2>$null)
            if ($before -ne $after) {
                Write-WatchdogLog "SYNC pull - new commits brought down from origin"
            }
            Invoke-SyncPush
        }

        # Standing visibility. Restore-OrphanedAutostash refuses to pop whenever a
        # pop could conflict, so entries can still accumulate - and the whole reason
        # twelve of them sat unnoticed for five weeks is that NOTHING ever mentioned
        # them. Deduped, so a persistent backlog costs two lines, not one per tick.
        $stashN = @(& git -C $RepoRoot stash list 2>$null).Count
        if ($stashN -gt 0) {
            Write-Dedup 'git-stash' "WARN $stashN stash entry(ies) in refs/stash - possible swallowed work; check 'git stash list'"
        } else {
            Clear-Dedup 'git-stash'
        }
    }
} catch {
    Write-Dedup 'git-sync' "ERROR git-sync - $($_.Exception.Message)"
} finally {
    $ErrorActionPreference = $prevEAP
}

Write-State $State

if ($script:heldMutex) {
    try { $script:mutex.ReleaseMutex() } catch { }
    try { $script:mutex.Dispose() } catch { }
}
