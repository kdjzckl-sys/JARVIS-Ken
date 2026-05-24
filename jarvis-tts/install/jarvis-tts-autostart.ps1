# Registers the jarvis-tts server as a Windows Scheduled Task that runs at
# user logon — the always-on local backend for the web orb (STT + brain + TTS).
#
# Runs on the SHARED jarvis-voice venv (which has piper + fastapi + uvicorn).
#
# Run once:
#   powershell -ExecutionPolicy Bypass -File .\install\jarvis-tts-autostart.ps1
#
# To remove later: .\install\jarvis-tts-uninstall.ps1

$ErrorActionPreference = "Stop"

$TaskName = "JarvisTTS"
$TtsDir   = (Resolve-Path "$PSScriptRoot\..").Path
# The TTS server runs on the jarvis-voice venv (sibling dir).
$PythonW  = (Resolve-Path "$TtsDir\..\jarvis-voice\.venv\Scripts\pythonw.exe").Path

if (-not (Test-Path $PythonW)) {
    Write-Error "pythonw.exe not found at $PythonW. The jarvis-voice venv must exist (this service shares it)."
}

# pythonw.exe = no console window. We launch via run_server.py (not `-m uvicorn`)
# because pythonw has no stdout/stderr and uvicorn's console logging would crash
# on that — run_server.py guards the streams and disables uvicorn stdout logging.
# Binds localhost:8001; logs to jarvis-tts\runtime\tts.log.
$Action = New-ScheduledTaskAction `
    -Execute $PythonW `
    -Argument "run_server.py" `
    -WorkingDirectory $TtsDir

$Trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME

# User session: needs the user profile (~/.jarvis-voice/piper-models) and the vault.
$Principal = New-ScheduledTaskPrincipal `
    -UserId $env:USERNAME `
    -LogonType Interactive `
    -RunLevel Limited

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
    -Description "jarvis-tts local orb backend (STT + brain + Piper TTS). Launches at user logon." | Out-Null

Write-Host "Registered scheduled task '$TaskName'." -ForegroundColor Green
Write-Host "  Command: $PythonW run_server.py"
Write-Host "  WorkDir: $TtsDir"
Write-Host ""
Write-Host "Starting it now so you don't have to reboot..." -ForegroundColor Cyan
Start-ScheduledTask -TaskName $TaskName

Start-Sleep -Seconds 2
$state = (Get-ScheduledTask -TaskName $TaskName).State
Write-Host "Task state: $state"
Write-Host ""
Write-Host "Health: curl http://127.0.0.1:8001/health"
Write-Host "Logs:   $TtsDir\runtime\tts.log"
