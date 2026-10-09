# Registers JARVIS-Forge-TradingLab: weekdays 16:45 local (ET), catch-up after a missed start,
# allowed on battery, 15-minute cap, one instance at a time. Class C, $0, no network beyond the
# lab's public data sources. Installed 2026-10-09 on Kenneth's "yes apply everything".
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File install-daily.ps1 [-Remove]
param([switch]$Remove, [string]$Python = "")

$TaskName = "JARVIS-Forge-TradingLab"
if ($Remove) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false -ErrorAction SilentlyContinue
    "removed $TaskName"
    exit 0
}
$Lab = Split-Path -Parent $MyInvocation.MyCommand.Path
$Daily = Join-Path $Lab "daily.ps1"
# Pin the interpreter the lab was tested on (uv CPython 3.11). PowerShell's PATH can resolve
# `python` to another tool's venv (it found the hermes agent venv on 2026-10-09).
$uv311 = Join-Path $env:APPDATA "uv\python\cpython-3.11.15-windows-x86_64-none\python.exe"
if ($Python) { $py = $Python }
elseif (Test-Path $uv311) { $py = $uv311 }
else { $py = (Get-Command python -ErrorAction Stop).Source }
$arg = '-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "' + $Daily + '" -Python "' + $py + '"'
$action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument $arg -WorkingDirectory $Lab
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday, Tuesday, Wednesday, Thursday, Friday -At "4:45PM"
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 15) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger -Settings $settings -Force `
    -Description "ANVIL forge: ai-trading-firm forward paper record (run.py today/mark/verify + news collector). Signals only, no orders." | Out-Null
$t = Get-ScheduledTask -TaskName $TaskName
"registered {0} state={1} python={2}" -f $t.TaskName, $t.State, $py
