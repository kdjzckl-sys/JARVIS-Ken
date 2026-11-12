# Install the OUTCRY common-ground schedule (Kenneth 2026-11-12: "create a workflow that updates by itself").
#   OUTCRY-CommonGround-Weekly  Sunday 21:00  bin/career/common-ground-run.ps1           (Claude/Opus sweep, ~1 run/week)
#   OUTCRY-ST-Tracker-Daily     daily 07:30   bin/career/common-ground-run.ps1 -Tracker  (Class C workbook rebuild)
# Same pattern as bin/sheets/install-cron.ps1: interactive user, limited rights, catches up if the box was off.
# Remove: Unregister-ScheduledTask -TaskName OUTCRY-CommonGround-Weekly -Confirm:$false  (and OUTCRY-ST-Tracker-Daily)
#   -TrackerOnly installs just the daily Class C tracker rebuild (no model, no agent).
param([switch]$TrackerOnly)
$Repo = Resolve-Path (Join-Path $PSScriptRoot "..\..")
$Runner = Join-Path $Repo "bin\career\common-ground-run.ps1"
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable `
    -ExecutionTimeLimit (New-TimeSpan -Hours 3) -MultipleInstances IgnoreNew
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited
$jobs = @(
  @{ Name = "OUTCRY-CommonGround-Weekly"; Args = ""; Trigger = (New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At "21:00") },
  @{ Name = "OUTCRY-ST-Tracker-Daily"; Args = " -Tracker"; Trigger = (New-ScheduledTaskTrigger -Daily -At "07:30") }
)
if ($TrackerOnly) { $jobs = $jobs | Where-Object { $_.Name -eq "OUTCRY-ST-Tracker-Daily" } }
foreach ($j in $jobs) {
  $action = New-ScheduledTaskAction -Execute "powershell.exe" -WorkingDirectory $Repo `
      -Argument ("-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"{0}`"{1}" -f $Runner, $j.Args)
  if (Get-ScheduledTask -TaskName $j.Name -ErrorAction SilentlyContinue) { Unregister-ScheduledTask -TaskName $j.Name -Confirm:$false }
  Register-ScheduledTask -TaskName $j.Name -Action $action -Trigger $j.Trigger -Settings $settings -Principal $principal `
      -Description "OUTCRY (career OS) common-ground refresh. Drafts only; never sends." | Out-Null
  $t = Get-ScheduledTask -TaskName $j.Name
  "{0}: {1}, next run {2}" -f $j.Name, $t.State, ((Get-ScheduledTaskInfo -TaskName $j.Name).NextRunTime)
}
