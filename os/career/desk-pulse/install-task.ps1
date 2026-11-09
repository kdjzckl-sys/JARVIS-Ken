# Registers ONLY JARVIS-Agent-Kenny-Desks from bin/agents/registry.ps1, built exactly the way
# bin/agents/install-cron.ps1 builds every agent task (WakeToRun, StartWhenAvailable, 15-min
# jitter, explicit -PromptTemplate). Use this instead of a full install-cron run, which
# re-registers every agent task. Kenneth runs it himself: the auto-mode classifier blocks
# scheduled-task creation from inside a Claude session.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\career\desk-pulse\install-task.ps1

$ErrorActionPreference = 'Stop'
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
. (Join-Path $RepoRoot 'bin\agents\registry.ps1')

$entry = $global:JarvisAgentRegistry | Where-Object { $_.TaskName -eq 'JARVIS-Agent-Kenny-Desks' }
if (-not $entry) { throw 'JARVIS-Agent-Kenny-Desks is not in bin/agents/registry.ps1' }

$Runner  = Join-Path $RepoRoot 'bin\agents\_runner.ps1'
$delay   = if ($null -ne $entry.RandomDelayMinutes) { [int]$entry.RandomDelayMinutes } else { 15 }
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek $entry.DaysOfWeek -At $entry.At -RandomDelay (New-TimeSpan -Minutes $delay)
$argLine = "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`" -Agent $($entry.Agent) -PromptTemplate `"$($entry.PromptTemplate)`""
$action  = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument $argLine -WorkingDirectory $RepoRoot

$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -WakeToRun -RestartCount 2 -RestartInterval (New-TimeSpan -Minutes 5)
$settings.ExecutionTimeLimit = 'PT4H'
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

if (Get-ScheduledTask -TaskName $entry.TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $entry.TaskName -Confirm:$false
}
Register-ScheduledTask -TaskName $entry.TaskName -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Description $entry.Description | Out-Null

$info = Get-ScheduledTask -TaskName $entry.TaskName | Get-ScheduledTaskInfo
Write-Host "Registered $($entry.TaskName)  ($($entry.DaysOfWeek -join '/') @ $($entry.At) ET)  next run: $($info.NextRunTime)" -ForegroundColor Green
