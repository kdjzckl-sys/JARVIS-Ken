# install-sender-task.ps1 -- the S&T transport task, running as jarvis-sender (the M fix).
#
# NOT REGISTERED BY ANYONE BUT KENNETH, and only after ultron's regate-7 SHIP plus his promote.
# Dry run by default: prints the task XML and the exact registration command, writes nothing
# (or writes the XML with -OutXml <file>). -Apply registers it, elevated, from the installed kit:
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File C:\ProgramData\jarvis-sender\bin\install-sender-task.ps1 `
#       -Queue C:\Users\lionelke\Downloads\JARVIS\areas\network\outbox\<live queue>.json            # plan
#   ... -Apply            # register it DISABLED; schtasks asks for jarvis-sender's password itself
#   ... -Apply -Enabled   # register it enabled
#
# The task: weekdays, every 10 minutes from 09:00 for 7 hours (the lane paces itself from its
# ledger and enforces 09:00-16:00 ET, 10/day, >= 20 min apart), "run whether logged on or not"
# (LogonType Password, stored by Task Scheduler, never by this script), least privilege, one
# instance at a time, 15-minute cap. The action:
#
#   cmd.exe /d /s /c "set "ST_AUTOSEND_ALLOW=1" && set "JARVIS_DATA_ROOT=<repo>" &&
#       "<root>\python\python.exe" -I -S -B -X pycache_prefix=<root>\python\nopyc
#       "<root>\code\os\forge\st-autosend\run.py" send-next --live --queue "<queue>"
#       >> "<root>\receipts\task.log" 2>&1"
#
#   /d       no cmd AutoRun hook        -I   isolated: no user site, no PYTHON*, no script dir
#   -S       site never imported (python311._pth also turns it off), so no .pth file runs
#   -B       never writes bytecode      -X pycache_prefix=<absent, admin-only dir>: never reads any
#
# PowerShell 5.1, ASCII only.

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$Queue,
    [switch]$Apply,
    [switch]$Enabled,
    [string]$OutXml = '',
    [string]$SendRoot = 'C:\ProgramData\jarvis-sender',
    [string]$SenderUser = 'jarvis-sender',
    [string]$RepoRoot = '',
    [string]$TaskName = '\JARVIS\st-autosend-sender'
)

Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'sender-kit.ps1')

function Get-SenderTaskArguments([string]$Py, [string]$RunPy, [string]$QueuePath, [string]$DataRoot, [string]$NoPyc, [string]$Log, [string]$ArmVar) {
    foreach ($p in @(@($Py, 'python'), @($RunPy, 'run.py'), @($QueuePath, 'queue'), @($DataRoot, 'data root'), @($NoPyc, 'pycache prefix'), @($Log, 'log'))) {
        Assert-KitSafePath $p[0] $p[1]
    }
    if ($ArmVar -notmatch '^[A-Z][A-Z0-9_]*$') { throw "bad variable name $ArmVar" }
    $inner = 'set "' + $ArmVar + '=1" && set "JARVIS_DATA_ROOT=' + $DataRoot + '" && "' + $Py + '" -I -S -B -X "pycache_prefix=' + $NoPyc + '" "' + $RunPy + '" send-next --live --queue "' + $QueuePath + '" >> "' + $Log + '" 2>&1'
    return '/d /s /c "' + $inner + '"'
}

function Get-SenderTaskXml([string]$UserId, [string]$Command, [string]$Arguments, [string]$WorkDir, [bool]$On, [string]$Uri, [string]$Start) {
    $e = { param($s) [Security.SecurityElement]::Escape($s) }
    $en = 'false'
    if ($On) { $en = 'true' }
    return @"
<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.2" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo>
    <Author>$(& $e 'os/forge/sender-principal (Kenneth registers it)')</Author>
    <Description>$(& $e 'S&T Gmail auto-send transport (the M fix): runs the promoted, pinned copy as the standard user jarvis-sender. At most one email per run; the lane paces itself from its ledger.')</Description>
    <URI>$(& $e $Uri)</URI>
  </RegistrationInfo>
  <Triggers>
    <CalendarTrigger>
      <Repetition>
        <Interval>PT10M</Interval>
        <Duration>PT7H</Duration>
        <StopAtDurationEnd>false</StopAtDurationEnd>
      </Repetition>
      <StartBoundary>$Start</StartBoundary>
      <Enabled>true</Enabled>
      <ScheduleByWeek>
        <DaysOfWeek>
          <Monday />
          <Tuesday />
          <Wednesday />
          <Thursday />
          <Friday />
        </DaysOfWeek>
        <WeeksInterval>1</WeeksInterval>
      </ScheduleByWeek>
    </CalendarTrigger>
  </Triggers>
  <Principals>
    <Principal id="Author">
      <UserId>$(& $e $UserId)</UserId>
      <LogonType>Password</LogonType>
      <RunLevel>LeastPrivilege</RunLevel>
    </Principal>
  </Principals>
  <Settings>
    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>
    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
    <AllowHardTerminate>true</AllowHardTerminate>
    <StartWhenAvailable>false</StartWhenAvailable>
    <RunOnlyIfNetworkAvailable>true</RunOnlyIfNetworkAvailable>
    <IdleSettings>
      <StopOnIdleEnd>false</StopOnIdleEnd>
      <RestartOnIdle>false</RestartOnIdle>
    </IdleSettings>
    <AllowStartOnDemand>true</AllowStartOnDemand>
    <Enabled>$en</Enabled>
    <Hidden>false</Hidden>
    <RunOnlyIfIdle>false</RunOnlyIfIdle>
    <WakeToRun>false</WakeToRun>
    <ExecutionTimeLimit>PT15M</ExecutionTimeLimit>
    <Priority>7</Priority>
  </Settings>
  <Actions Context="Author">
    <Exec>
      <Command>$(& $e $Command)</Command>
      <Arguments>$(& $e $Arguments)</Arguments>
      <WorkingDirectory>$(& $e $WorkDir)</WorkingDirectory>
    </Exec>
  </Actions>
</Task>
"@
}

# Only run the body when executed as a script, so tests can dot-source the two functions above.
if ($MyInvocation.InvocationName -eq '.') { return }

try {
    $SendRoot = Get-KitFullPath $SendRoot
    $isDefaultRoot = Test-KitSameDir $SendRoot $script:KitDefaultRoot
    if (-not $RepoRoot) {
        $kitJson = Join-Path $SendRoot 'bin\kit.json'
        if ((Test-KitUnder $PSScriptRoot (Join-Path $SendRoot 'bin')) -and (Test-Path -LiteralPath $kitJson)) {
            $RepoRoot = (Get-Content -LiteralPath $kitJson -Raw | ConvertFrom-Json).repo_root
        } else {
            $RepoRoot = Join-Path $PSScriptRoot '..\..\..'
        }
    }
    $RepoRoot = Get-KitFullPath $RepoRoot
    $outbox = Join-Path $RepoRoot 'areas\network\outbox'
    if (-not [IO.Path]::IsPathRooted($Queue)) { $Queue = Join-Path $RepoRoot $Queue }
    $Queue = Get-KitFullPath $Queue
    if (-not (Test-KitUnder $Queue $outbox)) { throw "the queue must live under $outbox (got $Queue)" }
    if (Test-KitUnder $Queue (Join-Path $outbox 'send-day')) { throw "send-day\*.json is the SHU card queue; run.py refuses it as a live Gmail queue (RG4-P2-2e)" }
    if ($TaskName -notmatch '^\\[A-Za-z0-9_\\-]+$') { throw "TaskName must look like \Folder\name" }

    $py = Join-Path $SendRoot 'python\python.exe'
    $runPy = Join-Path $SendRoot ('code\' + $script:KitStRel + '\run.py')
    $noPyc = Join-Path $SendRoot 'python\nopyc'
    $log = Join-Path $SendRoot 'receipts\task.log'
    $cmd = Join-Path $script:KitSys 'cmd.exe'
    $taskArgs = Get-SenderTaskArguments $py $runPy $Queue $RepoRoot $noPyc $log 'ST_AUTOSEND_ALLOW'
    $userId = "$env:COMPUTERNAME\$SenderUser"
    $start = (Get-Date).Date.AddHours(9).ToString('yyyy-MM-ddTHH:mm:ss')
    $xml = Get-SenderTaskXml $userId $cmd $taskArgs (Join-Path $SendRoot 'code') ([bool]$Enabled) $TaskName $start
    [void]([xml]$xml)

    Write-Host "install-sender-task  mode: $(if ($Apply) { 'APPLY (register)' } else { 'DRY RUN (nothing registered)' })"
    Write-Host "  task  : $TaskName as $userId, $(if ($Enabled) { 'ENABLED' } else { 'registered DISABLED' })"
    Write-Host "  queue : $Queue$(if (-not (Test-Path -LiteralPath $Queue)) { '   (does not exist yet: each run prints no queue and sends nothing)' })"
    $tz = [TimeZoneInfo]::Local.Id
    if ($tz -ne 'Eastern Standard Time') { Write-Host "  WARNING: this box's time zone is $tz; the trigger hours are local time (the lane still enforces 09:00-16:00 ET itself)" }
    Write-Host "  action: $cmd $taskArgs"
    Write-Host ''

    # Gates: what it would run must be what was promoted, and the interpreter must verify.
    $problems = New-Object 'System.Collections.Generic.List[string]'
    $pinned = Read-KitPinFile $SendRoot
    if ($null -eq $pinned) { $problems.Add("no pin file in $SendRoot\pin (promote.ps1 writes it)") }
    elseif ($pinned -eq 'MALFORMED') { $problems.Add("the pin file in $SendRoot\pin is not exactly one 'st-autosend-pin: <digest> SHIP' line") }
    else {
        $cd = Get-KitCodeDigest (Join-Path $SendRoot 'code')
        if ($cd.Digest -ne $pinned) { $problems.Add("$SendRoot\code hashes to $($cd.Digest), the pin names ${pinned}: promote again") }
        else { Write-Host "[ok] $SendRoot\code hashes to the pinned digest $pinned" }
    }
    $pyBad = Test-KitPythonTree (Join-Path $SendRoot 'python') (Join-Path $SendRoot 'pin\python-pin.json')
    foreach ($b in $pyBad) { $problems.Add("interpreter: $b") }
    if ($pyBad.Count -eq 0) { Write-Host "[ok] $SendRoot\python verifies against pin\python-pin.json" }
    if (-not (Get-KitLocalUserSid $SenderUser)) { $problems.Add("$SenderUser does not exist (setup-sender -Step User)") }

    if ($OutXml) {
        [IO.File]::WriteAllText((Get-KitFullPath $OutXml), $xml, [Text.Encoding]::Unicode)
        Write-Host "[ok] wrote the task XML to $OutXml (UTF-16, as schtasks expects)"
    } elseif (-not $Apply) {
        Write-Host $xml
    }
    Write-Host ''
    Write-Host 'Register (elevated, from the installed kit), after regate-7 SHIP and promote:'
    Write-Host "  $script:KitSys\schtasks.exe /Create /TN `"$TaskName`" /XML <that file> /RU `"$userId`" /RP *"
    Write-Host '  (/RP * makes schtasks prompt for the password; nothing stores it but Task Scheduler)'
    Write-Host "Enable later: $script:KitSys\schtasks.exe /Change /TN `"$TaskName`" /ENABLE      Remove: /Delete /TN `"$TaskName`" /F"
    Write-Host ''

    if (-not $Apply) {
        if ($problems.Count -gt 0) { Write-Host 'Not ready to register:'; foreach ($p in $problems) { Write-Host "  - $p" } }
        else { Write-Host 'Ready to register.' }
        exit 0
    }

    if (-not (Test-KitElevated)) { throw '-Apply needs an elevated shell' }
    if (-not $isDefaultRoot) { throw "-Apply registers only against the real send root $($script:KitDefaultRoot)" }
    if (-not (Test-KitSameDir $PSScriptRoot (Join-Path $SendRoot 'bin'))) { throw "-Apply runs only from the installed kit ($SendRoot\bin). This copy is in the repo, where an agent can edit it." }
    if ($problems.Count -gt 0) { throw ("not registering: " + ($problems -join '; ')) }
    $xmlPath = Join-Path $SendRoot 'bin\transport-task.xml'
    [IO.File]::WriteAllText($xmlPath, $xml, [Text.Encoding]::Unicode)
    Write-Host "schtasks will now ask for $userId's password."
    & (Join-Path $script:KitSys 'schtasks.exe') /Create /TN $TaskName /XML $xmlPath /RU $userId /RP '*'
    if ($LASTEXITCODE -ne 0) { throw "schtasks /Create exited $LASTEXITCODE" }
    $back = Invoke-KitNative 'schtasks.exe' @('/Query', '/TN', $TaskName, '/XML')
    $bx = [xml]($back.Lines -join "`n")
    $ex = $bx.Task.Actions.Exec
    if ($ex.Command -ne $cmd -or $ex.Arguments -ne $taskArgs) { throw "the registered action does not read back as written: delete the task and look" }
    Write-Host "[done] registered $TaskName; the action reads back exactly as written. $(if (-not $Enabled) { 'It is DISABLED until you enable it.' })"
    exit 0
} catch {
    Stop-Kit "install-sender-task: $($_.Exception.Message)"
}
