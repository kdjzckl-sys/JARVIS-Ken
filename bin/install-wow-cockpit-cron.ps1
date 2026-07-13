# Registers the always-on WOW Brand cockpit as a Windows service task: WOW-Cockpit.
#
# Runs `node bin/wow-cockpit.js` at startup AND logon, keeps it alive (restart on
# failure, no execution-time limit), so http://localhost:3037 is up 24/7. WakeToRun
# per the 2026-06-27 Modern-Standby fix. Idempotent: re-running re-registers.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\install-wow-cockpit-cron.ps1 [-Port 3037]
# Remove: Unregister-ScheduledTask -TaskName WOW-Cockpit -Confirm:$false
param([int]$Port = 3037, [switch]$Boot)
# -Boot also fires the cockpit AtStartup (survives a reboot before login) but REQUIRES
# an elevated (admin) PowerShell. Without -Boot it registers logon-only, which needs no
# admin and covers an always-on, logged-in box.
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..").Path
$Server   = Join-Path $RepoRoot "bin\wow-cockpit.js"
if (-not (Test-Path $Server)) { Write-Error "cockpit server not found: $Server" }

$node = (Get-Command node -ErrorAction SilentlyContinue).Source
if (-not $node) { Write-Error "node not found on PATH - install Node.js first." }

$TaskName = "WOW-Cockpit"

# Fire at logon (no admin needed); optionally also at boot with -Boot (needs admin).
# The service self-restarts if it ever exits.
$trigger = @( New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME )
if ($Boot) { $trigger += New-ScheduledTaskTrigger -AtStartup }

$action = New-ScheduledTaskAction `
    -Execute $node `
    -Argument "`"$Server`" $Port" `
    -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -WakeToRun `
    -MultipleInstances IgnoreNew `
    -RestartCount 999 `
    -RestartInterval (New-TimeSpan -Minutes 1)
$settings.ExecutionTimeLimit = "PT0S"      # no time limit - it's a long-running server
$settings.DisallowStartIfOnBatteries = $false

$principal = New-ScheduledTaskPrincipal `
    -UserId $env:USERNAME `
    -LogonType Interactive `
    -RunLevel Limited

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}
Register-ScheduledTask `
    -TaskName $TaskName `
    -Action $action `
    -Trigger $trigger `
    -Settings $settings `
    -Principal $principal `
    -Description "Always-on WOW Brand guest-queue cockpit (Supabase-backed). Serves http://localhost:$Port. Draft-only/internal." | Out-Null

# Start it now too, so it's up without waiting for the next logon.
Start-ScheduledTask -TaskName $TaskName

$info = Get-ScheduledTask -TaskName $TaskName
Write-Host ("Registered {0}  (AtStartup + AtLogon, WakeToRun={1})  ->  http://localhost:{2}" -f $TaskName, $info.Settings.WakeToRun, $Port) -ForegroundColor Green
