# JARVIS self-heal watchdog.
#
# Runs every 5 minutes (registered as the "JarvisWatchdog" scheduled task via
# schtasks /sc minute /mo 5). For each long-running local daemon, checks whether
# its process is actually alive; if not, clears any stuck task instance and
# relaunches it through its own scheduled task.
#
# This is deliberately non-invasive: it never modifies the JarvisVoice / JarvisTTS
# task definitions, it only pokes them. The daemons' own tasks still own launch
# args, logging, and restart-on-crash; this just covers the gap where a daemon
# dies mid-session and the AtLogOn-only trigger would not revive it until next logon.
#
# Quiet by design: logs ONLY restarts and errors, never per-tick heartbeats, so
# runtime/watchdog.log stays a signal of what actually went wrong.

$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..").Path
$Log      = Join-Path $RepoRoot "runtime\watchdog.log"

function Write-WatchdogLog {
    param([string]$Message)
    $line = "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') $Message"
    try { Add-Content -Path $Log -Value $line -Encoding utf8 } catch { }
}

# Service = a daemon we keep alive. Pattern matches the process command line.
# (ClippingWatcher runs as powershell.exe, the voice/TTS daemons as python/pythonw,
# and the UI cockpit as node.exe running `next start` — so the process query below
# includes all four host exes and disambiguates by Pattern.)
$Services = @(
    @{ Task = "JarvisVoice";          Pattern = 'jarvis_voice\.main'  },
    @{ Task = "JarvisTTS";            Pattern = 'run_server\.py'      },
    @{ Task = "JARVIS-ClippingWatcher"; Pattern = 'clipping-watcher\.ps1' },
    @{ Task = "JarvisCockpit";        Pattern = 'next\\dist\\bin\\next' }
)

foreach ($svc in $Services) {
    try {
        $alive = Get-CimInstance Win32_Process -Filter "Name='python.exe' OR Name='pythonw.exe' OR Name='powershell.exe' OR Name='node.exe'" |
            Where-Object { $_.CommandLine -match $svc.Pattern }

        if (-not $alive) {
            # Process is gone. Clear any stuck task instance (harmless when the
            # task is not running) then relaunch via its own task definition.
            try { Stop-ScheduledTask -TaskName $svc.Task -ErrorAction SilentlyContinue } catch { }
            Start-ScheduledTask -TaskName $svc.Task
            $taskName = $svc.Task
            Write-WatchdogLog "RESTART $taskName - process absent, relaunched via scheduled task"
        }
    } catch {
        $taskName = $svc.Task
        $errText  = $_.Exception.Message
        Write-WatchdogLog "ERROR $taskName - $errText"
    }
}

# ---------------------------------------------------------------------------
# Off-box backup git sync.
#
# Pull anything new on origin down (rebase --autostash so local auto-commits
# never block it), then push the box's own auto-committed work back up so origin
# stays a current off-box backup of the vault. (This is the delivery side of the
# auto-commit Stop hook; it is NOT a phone-capture path — there is none.)
#
# Runs LAST and fully guarded: a git or credential failure must never stop the
# daemon self-heal above. git writes progress to stderr on a normal run, which
# trips the script-wide "Stop" policy, so we drop to Continue here and gate on
# $LASTEXITCODE instead. Logs only on an actual change or error — a quiet
# "already in sync" tick stays silent, per the no-heartbeat rule.
# ---------------------------------------------------------------------------
$prevEAP = $ErrorActionPreference
$ErrorActionPreference = "Continue"
try {
    # Another git writer (the auto-commit Stop hook, or manual work) may be
    # mid-operation. Fetching/rebasing concurrently races FETCH_HEAD and the
    # index -- the failure mode that both produces "Cannot rebase onto multiple
    # branches" and can leave a stale index.lock that blocks later commits. If a
    # git op is in flight, skip this tick; the next one (<=5 min) retries.
    if (Test-Path (Join-Path $RepoRoot ".git\index.lock")) {
        Write-WatchdogLog "SKIP git-sync - index.lock present (another git op in flight)"
        return
    }
    $before  = (& git -C $RepoRoot rev-parse HEAD 2>$null)
    $pullOut = (& git -C $RepoRoot pull --rebase --autostash origin main 2>&1)
    if ($LASTEXITCODE -ne 0) {
        Write-WatchdogLog "ERROR git-pull - $pullOut"
        & git -C $RepoRoot rebase --abort 2>$null   # never leave a half-rebase
    } else {
        $after = (& git -C $RepoRoot rev-parse HEAD 2>$null)
        if ($before -ne $after) {
            Write-WatchdogLog "SYNC pull - new commits brought down from origin"
        }
        $ahead = (& git -C $RepoRoot rev-list --count origin/main..main 2>$null)
        if ($ahead -and ([int]$ahead) -gt 0) {
            $pushOut = (& git -C $RepoRoot push origin main 2>&1)
            if ($LASTEXITCODE -ne 0) {
                Write-WatchdogLog "ERROR git-push - $pushOut"
            } else {
                Write-WatchdogLog "SYNC push - $ahead local commit(s) sent to origin"
            }
        }
    }
} catch {
    Write-WatchdogLog "ERROR git-sync - $($_.Exception.Message)"
} finally {
    $ErrorActionPreference = $prevEAP
}
