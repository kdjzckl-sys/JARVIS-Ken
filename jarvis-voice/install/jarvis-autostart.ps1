# Registers jarvis-voice as a Windows Scheduled Task that runs at user logon.
# Always-on wake-word listener — auto-starts when Kenneth logs in.
#
# Run once from an elevated PowerShell (or accept the UAC prompt):
#   powershell -ExecutionPolicy Bypass -File .\install\jarvis-autostart.ps1
#
# To remove later: .\install\jarvis-uninstall.ps1

$ErrorActionPreference = "Stop"

$TaskName  = "JarvisVoice"
$RepoRoot  = (Resolve-Path "$PSScriptRoot\..").Path
$PythonW   = Join-Path $RepoRoot ".venv\Scripts\pythonw.exe"
$ConfigArg = Join-Path $RepoRoot "config.yaml"

if (-not (Test-Path $PythonW)) {
    Write-Error "pythonw.exe not found at $PythonW. Activate the venv and install requirements first."
}

# pythonw.exe runs with no console window — perfect for an always-on background listener.
$Action = New-ScheduledTaskAction `
    -Execute $PythonW `
    -Argument "-m jarvis_voice.main --hidden --config `"$ConfigArg`"" `
    -WorkingDirectory $RepoRoot

# AtLogOn for the current user only — listener launches as soon as Kenneth signs in.
$Trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME

# Run in the user session (so it can access the mic and show the system tray icon).
$Principal = New-ScheduledTaskPrincipal `
    -UserId $env:USERNAME `
    -LogonType Interactive `
    -RunLevel Limited

# Don't kill it on battery; restart on failure; no time limit.
$Settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -RestartCount 3 `
    -RestartInterval (New-TimeSpan -Minutes 1) `
    -ExecutionTimeLimit ([TimeSpan]::Zero)

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
    Write-Host "Removed existing $TaskName task." -ForegroundColor Yellow
}

Register-ScheduledTask `
    -TaskName $TaskName `
    -Action $Action `
    -Trigger $Trigger `
    -Principal $Principal `
    -Settings $Settings `
    -Description "jarvis-voice always-on wake-word listener. Launches at user logon." | Out-Null

Write-Host "Registered scheduled task '$TaskName'." -ForegroundColor Green
Write-Host "  Command: $PythonW -m jarvis_voice.main --hidden --config `"$ConfigArg`""
Write-Host ""
Write-Host "Starting it now so you don't have to reboot..." -ForegroundColor Cyan
Start-ScheduledTask -TaskName $TaskName

Start-Sleep -Seconds 2
$state = (Get-ScheduledTask -TaskName $TaskName).State
Write-Host "Task state: $state"
Write-Host ""
Write-Host "Logs: $RepoRoot\runtime\jarvis.log"
Write-Host "PID:  $RepoRoot\runtime\jarvis.pid"
Write-Host ""
Write-Host "Say 'Hey Jarvis' to test."
