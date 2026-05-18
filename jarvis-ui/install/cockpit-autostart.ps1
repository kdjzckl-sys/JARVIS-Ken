# Registers jarvis-ui as a Windows Scheduled Task that runs at user logon.
# Boots the Next.js cockpit on http://localhost:3001 so JARVIS's wake action
# (on_wake.open_url) lands somewhere alive.
#
# Run once from PowerShell (no admin needed for current-user tasks):
#   powershell -ExecutionPolicy Bypass -File .\install\cockpit-autostart.ps1
#
# To remove later: .\install\cockpit-uninstall.ps1

$ErrorActionPreference = "Stop"

$TaskName  = "JarvisCockpit"
$RepoRoot  = (Resolve-Path "$PSScriptRoot\..").Path
$Launcher  = Join-Path $RepoRoot "install\cockpit-launch.ps1"

if (-not (Test-Path $Launcher)) {
    Write-Error "Launcher not found at $Launcher"
}

# Sanity: confirm node_modules is installed so the task doesn't fail at logon.
$NodeModules = Join-Path $RepoRoot "node_modules"
if (-not (Test-Path $NodeModules)) {
    Write-Warning "node_modules missing at $NodeModules. Run 'npm install' in $RepoRoot before the task fires."
}

# PowerShell stays alive holding the npm/node child -- hidden window the
# whole time. PATHEXT picks up npm.cmd; no need to chase the absolute path.
$PowerShell = (Get-Command powershell.exe).Source
$LauncherArgs = '-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "{0}"' -f $Launcher

$Action = New-ScheduledTaskAction `
    -Execute $PowerShell `
    -Argument $LauncherArgs `
    -WorkingDirectory $RepoRoot

# AtLogOn for the current user -- fires alongside JarvisVoice.
$Trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME

$Principal = New-ScheduledTaskPrincipal `
    -UserId $env:USERNAME `
    -LogonType Interactive `
    -RunLevel Limited

# Same long-running policy as the voice task: no battery stop, restart on
# failure, no execution time limit.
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
    -Description "jarvis-ui cockpit (Next.js) -- boots http://localhost:3001 at user logon, hidden window." | Out-Null

Write-Host "Registered scheduled task '$TaskName'." -ForegroundColor Green
Write-Host "  Launcher: $Launcher"
Write-Host ""
Write-Host "Starting it now..." -ForegroundColor Cyan
Start-ScheduledTask -TaskName $TaskName

Start-Sleep -Seconds 2
$state = (Get-ScheduledTask -TaskName $TaskName).State
Write-Host "Task state: $state"
Write-Host ""
Write-Host "Logs: $RepoRoot\runtime\cockpit.log"
Write-Host "URL:  http://localhost:3001"
