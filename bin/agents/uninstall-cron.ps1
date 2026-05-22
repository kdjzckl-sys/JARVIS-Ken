# Unregisters all agent scheduled tasks.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/agents/uninstall-cron.ps1

$ErrorActionPreference = "Stop"
. "$PSScriptRoot\registry.ps1"

foreach ($entry in $global:JarvisAgentRegistry) {
    if (Get-ScheduledTask -TaskName $entry.TaskName -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskName $entry.TaskName -Confirm:$false
        Write-Host "Removed $($entry.TaskName)" -ForegroundColor Yellow
    } else {
        Write-Host "Not registered: $($entry.TaskName)" -ForegroundColor DarkGray
    }
}

# Autoresearch overnight task.
$arTask = $global:JarvisAutoresearchConfig.TaskName
if (Get-ScheduledTask -TaskName $arTask -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $arTask -Confirm:$false
    Write-Host "Removed $arTask" -ForegroundColor Yellow
} else {
    Write-Host "Not registered: $arTask" -ForegroundColor DarkGray
}
