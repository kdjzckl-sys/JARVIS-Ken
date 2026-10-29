# Install (or reinstall) the JARVIS-Keeper scheduled task.
#
# Runs os/forge/keeper/keeper.py tick every 2 minutes and 90 s after logon (the logon
# trigger is what brings the seats back after a reboot). Interactive logon type on
# purpose: a revive opens a Windows Terminal tab, which needs Kenneth's desktop.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\keeper\install.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\keeper\install.ps1 -Uninstall
#
# ASCII-only, same reason as bin/jarvis-watchdog.ps1 (PS 5.1 reads BOM-less files as ANSI).
param([switch]$Uninstall)

$ErrorActionPreference = "Stop"
$Name = "JARVIS-Keeper"
$Repo = (Resolve-Path "$PSScriptRoot\..\..\..").Path

if ($Uninstall) {
    Unregister-ScheduledTask -TaskName $Name -Confirm:$false -ErrorAction SilentlyContinue
    Get-CimInstance Win32_Process -Filter "Name='pythonw.exe'" |
        Where-Object { $_.CommandLine -match 'keeper\.py"?\s+hold' } |
        ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Write-Output "$Name removed and the stay-awake holder stopped. Normal sleep settings apply again."
    return
}

# The real pythonw.exe, not WindowsApps\pyw.exe. That alias is the Python install manager, and on 10-29
# under memory pressure it took 40 s to start pythonw (10:05:33 -> 10:06:13); one run never ticked at all.
# The pinned path moves on a Python upgrade: re-run this installer after one (status warns on a stale tick).
$pyArgs = ""
$pyw = $null
$exe = (& py -3 -c "import sys; print(sys.executable)" 2>$null | Select-Object -First 1)
if ($exe) { $pyw = Join-Path (Split-Path $exe) "pythonw.exe" }
if (-not $pyw -or -not (Test-Path $pyw)) {
    $pyw = (Get-Command pyw -ErrorAction SilentlyContinue).Source
    $pyArgs = "-3 "
}
if (-not $pyw) { throw "No pythonw.exe found: neither py -3 nor pyw resolved one." }
Write-Output "interpreter: $pyw"
$user = "$env:USERDOMAIN\$env:USERNAME"

$action = New-ScheduledTaskAction -Execute $pyw `
    -Argument "$pyArgs`"$Repo\os\forge\keeper\keeper.py`" tick" -WorkingDirectory $Repo
# The explicit 10 s RandomDelay is load-bearing. bin/agents/apply-jitter.ps1 (run by the watchdog every
# 5 min) stamps PT15M onto any JARVIS-* time trigger that has none, and on 10-29 it did that to this one
# within minutes of install: the 2-min tick became 0-15 min. It leaves a trigger that already carries a
# delay exactly as its installer set it, the same way kenny's tape-pinned PT2M survives.
$every  = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval (New-TimeSpan -Minutes 2) `
    -RandomDelay (New-TimeSpan -Seconds 10)
$logon  = New-ScheduledTaskTrigger -AtLogOn -User $user
$logon.Delay = "PT90S"
$set = New-ScheduledTaskSettingsSet -MultipleInstances IgnoreNew -StartWhenAvailable `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 8) -Hidden
$who = New-ScheduledTaskPrincipal -UserId $user -LogonType Interactive -RunLevel Limited

Register-ScheduledTask -TaskName $Name -Action $action -Trigger @($every, $logon) -Settings $set `
    -Principal $who -Force `
    -Description "Keeps interactive Claude seats and tabs alive and holds the box awake while claude runs. os/forge/keeper/keeper.py" | Out-Null
Start-ScheduledTask -TaskName $Name
Start-Sleep -Seconds 20
$info = Get-ScheduledTask -TaskName $Name | Get-ScheduledTaskInfo
Write-Output ("$Name installed. Last run {0}, result {1}, next {2}." -f $info.LastRunTime, $info.LastTaskResult, $info.NextRunTime)
& py -3 "$Repo\os\forge\keeper\keeper.py" status
