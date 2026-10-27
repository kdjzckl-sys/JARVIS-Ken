<#
Install the unattended Auctus email lane (TORQUE, 2026-10-27).

Registers two Windows scheduled tasks under Kenneth's own logon (Interactive:
they run only while he is logged on, because the sender is his logged-in
Chrome profile):
  TORQUE-Auctus-Autosend   Mon-Thu 09:20  autosend_daily.py --live
                           (triage the inbox, then send up to the daily cap)
  TORQUE-Auctus-Triage     Mon-Sat 17:45  autosend_daily.py --triage-only --live
                           (read replies / bounces / bookings into lambo's log)

It REFUSES to register unless every gate passes:
  1. -Decision points at a file in decisions/ that ratifies the SCHEDULE
     (Kenneth decides; JARVIS files it. Draft: os/auctus/2026-10-27-autosend-schedule-decision-draft.md).
  2. -UltronAudit points at an Ultron audit whose text holds the CURRENT
     sha256 of all four files on the send path, and a SHIP verdict:
     send_cdp.py, auctus_autosend.py, autosend_daily.py, auctus_mail_triage.py.
     Any edit to any of them after the audit = refuse. Re-audit, then re-run.
  3. bin/outbound/KILLSWITCH is absent.

Dry by default: prints the gates and the task definitions. -Install registers.
-Uninstall removes both tasks (no gates needed to stop sending).

  powershell -NoProfile -File bin/outbound/install-autosend-task.ps1 -Decision decisions/<file>.md -UltronAudit os/forge/audits/<file>.md
  powershell -NoProfile -File bin/outbound/install-autosend-task.ps1 -Decision ... -UltronAudit ... -Install
  powershell -NoProfile -File bin/outbound/install-autosend-task.ps1 -Uninstall

Stop the lane at any time without uninstalling: create bin/outbound/KILLSWITCH.
#>
param(
    [string]$Decision = "",
    [string]$UltronAudit = "",
    [switch]$Install,
    [switch]$Uninstall
)
$ErrorActionPreference = "Stop"
$Repo = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$Out = Join-Path $Repo "bin\outbound"
$Py = "C:\Users\lionelke\browser-use-agent\.venv\Scripts\python.exe"
$Names = @("TORQUE-Auctus-Autosend", "TORQUE-Auctus-Triage")

if ($Uninstall) {
    foreach ($n in $Names) {
        if (Get-ScheduledTask -TaskName $n -ErrorAction SilentlyContinue) {
            Unregister-ScheduledTask -TaskName $n -Confirm:$false
            Write-Output "removed $n"
        } else { Write-Output "absent  $n" }
    }
    exit 0
}

$fail = @()

# Gate 1: ratification filed in decisions/
if (-not $Decision) { $fail += "no -Decision given" }
else {
    $dp = Join-Path $Repo $Decision
    $dfull = [System.IO.Path]::GetFullPath($dp)
    $droot = [System.IO.Path]::GetFullPath((Join-Path $Repo "decisions")) + "\"
    if (-not $dfull.StartsWith($droot, [System.StringComparison]::OrdinalIgnoreCase) -or -not (Test-Path $dfull)) {
        $fail += "-Decision must be an existing file under decisions/"
    } else {
        $dt = Get-Content $dfull -Raw
        if ($dt -notmatch "autosend_daily" -or $dt -notmatch "(?i)schedul") {
            $fail += "decision file does not ratify the autosend_daily schedule"
        }
    }
}

# Gate 2: Ultron audit pins the current hashes of the whole send path
$files = @("send_cdp.py", "auctus_autosend.py", "autosend_daily.py", "auctus_mail_triage.py")
if (-not $UltronAudit) { $fail += "no -UltronAudit given" }
else {
    $ap = Join-Path $Repo $UltronAudit
    if (-not (Test-Path $ap)) { $fail += "audit file not found: $UltronAudit" }
    else {
        $at = (Get-Content $ap -Raw).ToLower()
        if ($at -notmatch "ship") { $fail += "audit has no SHIP verdict" }
        foreach ($f in $files) {
            $h = (Get-FileHash -Algorithm SHA256 (Join-Path $Out $f)).Hash.ToLower()
            if (-not $at.Contains($h)) { $fail += "audit does not pin current $f ($($h.Substring(0,8)))" }
        }
    }
}

# Gate 3: no killswitch
if (Test-Path (Join-Path $Out "KILLSWITCH")) { $fail += "bin/outbound/KILLSWITCH is present" }
if (-not (Test-Path $Py)) { $fail += "venv python missing: $Py" }

$log = Join-Path $Repo "runtime\autosend\task.log"
$daily = Join-Path $Out "autosend_daily.py"
$defs = @(
    @{ Name = "TORQUE-Auctus-Autosend"; Args = "--live"; At = "09:20";
       Days = @("Monday", "Tuesday", "Wednesday", "Thursday") },
    @{ Name = "TORQUE-Auctus-Triage"; Args = "--triage-only --live"; At = "17:45";
       Days = @("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday") }
)

Write-Output "GATES"
if ($fail.Count -eq 0) { Write-Output "  all pass" } else { $fail | ForEach-Object { Write-Output "  FAIL $_" } }
Write-Output "TASKS"
foreach ($d in $defs) {
    Write-Output ("  {0}  {1} {2}  -> {3} {4} {5} >> {6}" -f $d.Name, ($d.Days -join ","), $d.At, $Py, $daily, $d.Args, $log)
}

if (-not $Install) { Write-Output "dry run: pass -Install to register."; exit ([int]($fail.Count -gt 0)) }
if ($fail.Count -gt 0) { Write-Output "REFUSED: gates failed, nothing registered."; exit 2 }

New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null
$user = "$env:USERDOMAIN\$env:USERNAME"
foreach ($d in $defs) {
    $cmd = "/c `"`"$Py`" `"$daily`" $($d.Args) >> `"$log`" 2>&1`""
    $action = New-ScheduledTaskAction -Execute "cmd.exe" -Argument $cmd -WorkingDirectory $Repo
    $trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek $d.Days -At $d.At
    $principal = New-ScheduledTaskPrincipal -UserId $user -LogonType Interactive -RunLevel Limited
    $settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -DontStopIfGoingOnBatteries `
        -AllowStartIfOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 6) -MultipleInstances IgnoreNew
    Register-ScheduledTask -TaskName $d.Name -Action $action -Trigger $trigger -Principal $principal `
        -Settings $settings -Description "TORQUE Auctus email lane. Stop: create bin\outbound\KILLSWITCH." -Force | Out-Null
    Write-Output "registered $($d.Name)"
}
exit 0
