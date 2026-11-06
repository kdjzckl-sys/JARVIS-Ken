# Registers the Nap Time Network poster tasks in Windows Task Scheduler.
# NOT run by the builder. Kenneth (or the integrator after Ultron's audit) runs it:
#   powershell -ExecutionPolicy Bypass -File install-schedule.ps1            # 09:00 + 18:00 slots
#   powershell -ExecutionPolicy Bypass -File install-schedule.ps1 -WithLoop  # + 5-min retry/catch-up tick
#   powershell -ExecutionPolicy Bypass -File install-schedule.ps1 -Remove
# The tasks only post when NAPTIME_ALLOW_POST=1 AND NAPTIME_ENABLE_<PLATFORM>=1 are set in
# %LOCALAPPDATA%\jarvis\ai-baby-reels\secrets.env (that file ONLY: the poster ignores process env for these switches).
# Until then every run is a dry-run that posts nothing.
# Times are the box's local clock; this machine is set to America/New_York (ET). Verify with: tzutil /g
param([switch]$WithLoop, [switch]$Remove, [string]$Node = "")

$ErrorActionPreference = "Stop"
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$logDir = Join-Path (Resolve-Path (Join-Path $dir "..\..")).Path "logs"
$names = @("NapTime-Post-0900", "NapTime-Post-1800", "NapTime-Post-Tick")

if ($Remove) {
  foreach ($n in $names) { Unregister-ScheduledTask -TaskName $n -Confirm:$false -ErrorAction SilentlyContinue; Write-Host "removed $n" }
  return
}

if (-not $Node) { $Node = (Get-Command node -ErrorAction Stop).Source }
if ((tzutil /g) -ne "Eastern Standard Time") { Write-Warning "Box timezone is not Eastern; 09:00/18:00 would fire in local time. Fix before installing." }
New-Item -ItemType Directory -Force $logDir | Out-Null

# cmd /c wrapper so stdout/stderr land in a dated log (no secrets are ever printed; lib.mjs redacts)
function New-PostAction($script, $extra) {
  $cmd = "/c `"`"$Node`" `"$dir\$script`" $extra >> `"$logDir\poster-task.log`" 2>&1`""
  New-ScheduledTaskAction -Execute "cmd.exe" -Argument $cmd -WorkingDirectory $dir
}
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 30)

Register-ScheduledTask -TaskName "NapTime-Post-0900" -Action (New-PostAction "run-slot.mjs" "09:00") -Trigger (New-ScheduledTaskTrigger -Daily -At "09:00") -Settings $settings -Description "Nap Time Network: post next approved reel, 09:00 ET slot" -Force | Out-Null
Register-ScheduledTask -TaskName "NapTime-Post-1800" -Action (New-PostAction "run-slot.mjs" "18:00") -Trigger (New-ScheduledTaskTrigger -Daily -At "18:00") -Settings $settings -Description "Nap Time Network: post next approved reel, 18:00 ET slot" -Force | Out-Null
Write-Host "registered NapTime-Post-0900, NapTime-Post-1800"

if ($WithLoop) {
  $t = New-ScheduledTaskTrigger -Once -At (Get-Date).Date -RepetitionInterval (New-TimeSpan -Minutes 5)
  Register-ScheduledTask -TaskName "NapTime-Post-Tick" -Action (New-PostAction "run.mjs" "") -Trigger $t -Settings $settings -Description "Nap Time Network: retry/catch-up tick (every 5 min)" -Force | Out-Null
  Write-Host "registered NapTime-Post-Tick (every 5 min)"
}
Write-Host "Dry-run check any time:  node `"$dir\run-slot.mjs`" 09:00 --dry-run"
