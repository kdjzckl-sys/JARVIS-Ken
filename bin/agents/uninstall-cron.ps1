# Unregisters all agent scheduled tasks.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/agents/uninstall-cron.ps1

$ErrorActionPreference = "Stop"
. "$PSScriptRoot\registry.ps1"

$ti = (Get-Culture).TextInfo

foreach ($entry in $global:JarvisAgentRegistry) {
    # Daytime task.
    if (Get-ScheduledTask -TaskName $entry.TaskName -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskName $entry.TaskName -Confirm:$false
        Write-Host "Removed $($entry.TaskName)" -ForegroundColor Yellow
    } else {
        Write-Host "Not registered: $($entry.TaskName)" -ForegroundColor DarkGray
    }

    # Per-agent autoresearch task.
    if ($entry.Autoresearch) {
        $arTask = "JARVIS-Autoresearch-$($ti.ToTitleCase($entry.Agent))"
        if (Get-ScheduledTask -TaskName $arTask -ErrorAction SilentlyContinue) {
            Unregister-ScheduledTask -TaskName $arTask -Confirm:$false
            Write-Host "Removed $arTask" -ForegroundColor Yellow
        } else {
            Write-Host "Not registered: $arTask" -ForegroundColor DarkGray
        }
    }
}

# Legacy single overnight task.
$legacy = $global:JarvisAutoresearchConfig.LegacyTaskName
if ($legacy -and (Get-ScheduledTask -TaskName $legacy -ErrorAction SilentlyContinue)) {
    Unregister-ScheduledTask -TaskName $legacy -Confirm:$false
    Write-Host "Removed $legacy" -ForegroundColor Yellow
} else {
    Write-Host "Not registered: $legacy" -ForegroundColor DarkGray
}
