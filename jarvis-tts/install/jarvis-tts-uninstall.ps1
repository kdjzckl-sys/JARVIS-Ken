# Removes the JarvisTTS scheduled task.
#   powershell -ExecutionPolicy Bypass -File .\install\jarvis-tts-uninstall.ps1

$ErrorActionPreference = "Stop"
$TaskName = "JarvisTTS"

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Stop-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
    Write-Host "Removed scheduled task '$TaskName'." -ForegroundColor Green
} else {
    Write-Host "No '$TaskName' task found." -ForegroundColor Yellow
}
