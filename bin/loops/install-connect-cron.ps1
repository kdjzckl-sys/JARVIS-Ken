# Registers the Connect background loop (os/career/connect/daily.py). Class C: no model, no keys, no sends.
#
#   JARVIS-Connect-Queue  daily 09:30  -> daily.py queue   (today's capped moves, before extro's 10:00 pass)
#   JARVIS-Connect-Sheet  daily 12:30 + 17:00 -> daily.py sheet
#                         (joins extro's drafts into areas/network/connect/today.md and a
#                          CONNECT block in journal/daily/<date>.md; 17:00 catches a late extro pass)
#
# extro drafts the queue inside its EXISTING JARVIS-Agent-Extro run (bin/agents/prompts/extro-daily.md,
# part 0). Kenneth asked 2026-09-30 for this to run in the background without him.
#
# WakeToRun + StartWhenAvailable: Modern-Standby laptop; a missed trigger runs on wake.
# Idempotent: re-running re-registers both tasks.
#
# Usage:  powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\install-connect-cron.ps1
# Remove: Unregister-ScheduledTask -TaskName JARVIS-Connect-Queue,JARVIS-Connect-Sheet -Confirm:$false
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Script   = Join-Path $RepoRoot "os\career\connect\daily.py"
$Python   = Join-Path $env:LOCALAPPDATA "Python\bin\python.exe"
$LogDir   = Join-Path $RepoRoot "runtime\logs"
if (-not (Test-Path $Script)) { Write-Error "daily.py not found: $Script" }
if (-not (Test-Path $Python)) { Write-Error "python not found: $Python" }
New-Item -ItemType Directory -Force -Path $LogDir | Out-Null
$Log = Join-Path $LogDir "connect-daily.log"

function New-ConnectAction($mode) {
    $cmd = "& '$Python' '$Script' $mode *>> '$Log'"
    New-ScheduledTaskAction -Execute "powershell.exe" `
        -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -Command `"$cmd`"" `
        -WorkingDirectory $RepoRoot
}

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -WakeToRun `
    -MultipleInstances IgnoreNew `
    -RestartCount 1 `
    -RestartInterval (New-TimeSpan -Minutes 10)
$settings.ExecutionTimeLimit = "PT15M"

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

$tasks = @(
    @{ Name = "JARVIS-Connect-Queue"; Mode = "queue"; At = @("09:30");
       Desc = "Connect: pick today's warmest networking moves for extro to draft. Class C, no sends." },
    @{ Name = "JARVIS-Connect-Sheet"; Mode = "sheet"; At = @("12:30", "17:00");
       Desc = "Connect: merge extro's drafts into today's send sheet + daily-note block. Class C, no sends." }
)

foreach ($t in $tasks) {
    $triggers = @($t.At | ForEach-Object { New-ScheduledTaskTrigger -Daily -At $_ })
    if (Get-ScheduledTask -TaskName $t.Name -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskName $t.Name -Confirm:$false
    }
    Register-ScheduledTask -TaskName $t.Name -Action (New-ConnectAction $t.Mode) -Trigger $triggers `
        -Settings $settings -Principal $principal -Description $t.Desc | Out-Null
    $info = Get-ScheduledTask -TaskName $t.Name | Get-ScheduledTaskInfo
    Write-Host ("Registered {0}  ({1} @ {2})  next: {3}" -f $t.Name, $t.Mode, ($t.At -join ", "), $info.NextRunTime) -ForegroundColor Green
}
