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
$Services = @(
    @{ Task = "JarvisVoice"; Pattern = 'jarvis_voice\.main' },
    @{ Task = "JarvisTTS";   Pattern = 'run_server\.py'     }
)

foreach ($svc in $Services) {
    try {
        $alive = Get-CimInstance Win32_Process -Filter "Name='python.exe' OR Name='pythonw.exe'" |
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
