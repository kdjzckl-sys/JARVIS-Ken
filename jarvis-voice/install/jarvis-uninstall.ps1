# Unregisters the jarvis-voice scheduled task and stops the running listener.
#
#   powershell -ExecutionPolicy Bypass -File .\install\jarvis-uninstall.ps1

$ErrorActionPreference = "Stop"

$TaskName = "JarvisVoice"
$RepoRoot = (Resolve-Path "$PSScriptRoot\..").Path
$PidFile  = Join-Path $RepoRoot "runtime\jarvis.pid"

if (Test-Path $PidFile) {
    $pid_str = Get-Content $PidFile -ErrorAction SilentlyContinue
    if ($pid_str -and ($pid_str -match '^\d+$')) {
        try {
            Stop-Process -Id [int]$pid_str -Force -ErrorAction Stop
            Write-Host "Stopped running listener (PID $pid_str)." -ForegroundColor Yellow
        } catch {
            Write-Host "PID $pid_str not running (already gone)." -ForegroundColor DarkGray
        }
    }
    Remove-Item $PidFile -ErrorAction SilentlyContinue
}

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
    Write-Host "Unregistered scheduled task '$TaskName'." -ForegroundColor Green
} else {
    Write-Host "Scheduled task '$TaskName' was not registered." -ForegroundColor DarkGray
}
