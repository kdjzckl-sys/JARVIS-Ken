# setup-sender.ps1 -- create the sender principal and its send root (the M fix).
#
# KENNETH RUNS THIS, ELEVATED, AFTER ULTRON'S GATE. Dry-run by default: it prints the plan, the
# exact commands and the current state, and changes nothing. -Apply acts. Idempotent: a step
# that is already done is verified and skipped. Never stores a password (it is typed at the
# console, twice, and handed straight to New-LocalUser).
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File setup-sender.ps1              # plan
#   powershell -NoProfile -ExecutionPolicy Bypass -File setup-sender.ps1 -Apply       # do it
#   ... -Step User|Rights|Root|Python|Kit|RepoGrants                                  # one step
#   ... -Rollback                                                                     # print the undo
#
# Steps, in order:
#   User        local STANDARD user jarvis-sender; in Users (by SID), never in Administrators.
#   Rights      'Log on as a batch job' (SeBatchLogonRight) for it, so a stored-password task runs.
#   Root        C:\ProgramData\jarvis-sender\{code,pin,python,bin,state,chrome,receipts} + ACLs:
#                 SYSTEM, Administrators Full everywhere; owner Administrators;
#                 jarvis-sender Read & Execute on code, pin, python, bin (it can't rewrite what it
#                 runs or the pin it checks), Modify on state, chrome, receipts;
#                 lionelke Read & Execute on code, pin, python, bin, receipts; NO access to state, chrome.
#   Python      the sender's own interpreter in python\ (option a: a copy of the uv CPython
#               3.11.15 tree + websockets 15.0.1, every websockets file checked against its
#               RECORD, site switched off by python311._pth, every file hashed into
#               pin\python-pin.json). The copied interpreter is NEVER run by this script.
#   Kit         this kit, copied into bin\ (admin-owned), so every later elevated run uses a
#               copy no agent can edit. Prints each file's sha256.
#   RepoGrants  jarvis-sender access to exactly the repo DATA the send lane touches (mapped from
#               the code, README "Repo grants"): Read on the outbox; Read + Write (no Delete) on
#               contact files and on outcomes.jsonl; Read on the scorer's small-firm list; Read
#               Attributes on the folders above them.
#
# PowerShell 5.1, ASCII only.

[CmdletBinding()]
param(
    [switch]$Apply,
    [ValidateSet('All', 'User', 'Rights', 'Root', 'Python', 'Kit', 'RepoGrants')]
    [string]$Step = 'All',
    [switch]$Rollback,
    [string]$SendRoot = 'C:\ProgramData\jarvis-sender',
    [string]$SenderUser = 'jarvis-sender',
    [string]$AgentUser = "$env:USERDOMAIN\$env:USERNAME",
    [string]$RepoRoot = '',
    [string]$PythonSource = 'C:\Users\lionelke\AppData\Roaming\uv\python\cpython-3.11.15-windows-x86_64-none',
    [string]$WebsocketsSource = 'C:\Users\lionelke\browser-use-agent\.venv\Lib\site-packages\websockets'
)

Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'sender-kit.ps1')

# ---------------------------------------------------------------- inputs

$SendRoot = Get-KitFullPath $SendRoot
$isDefaultRoot = Test-KitSameDir $SendRoot $script:KitDefaultRoot
try {
    Assert-KitSafePath $SendRoot 'SendRoot'
    if ($SenderUser -notmatch '^[A-Za-z0-9][A-Za-z0-9._-]{0,19}$') { throw "SenderUser '$SenderUser' is not a plain local account name" }
} catch { Stop-Kit $_.Exception.Message }

function Resolve-RepoRoot {
    if ($RepoRoot) { return Get-KitFullPath $RepoRoot }
    $kitJson = Join-Path $SendRoot 'bin\kit.json'
    if ((Test-KitUnder $PSScriptRoot (Join-Path $SendRoot 'bin')) -and (Test-Path -LiteralPath $kitJson)) {
        return Get-KitFullPath ((Get-Content -LiteralPath $kitJson -Raw | ConvertFrom-Json).repo_root)
    }
    return Get-KitFullPath (Join-Path $PSScriptRoot '..\..\..')
}
$RepoRoot = Resolve-RepoRoot
if (-not (Test-Path -LiteralPath (Join-Path $RepoRoot ($script:KitStRel + '\run.py')))) { Stop-Kit "RepoRoot $RepoRoot has no $($script:KitStRel)\run.py" }
try { Assert-KitSafePath $RepoRoot 'RepoRoot' } catch { Stop-Kit $_.Exception.Message }

$steps = @('User', 'Rights', 'Root', 'Python', 'Kit', 'RepoGrants')
if ($Step -ne 'All') { $steps = @($Step) }
$elevated = Test-KitElevated

Write-Host "setup-sender  mode: $(if ($Apply) { 'APPLY' } else { 'DRY RUN (nothing changes; -Apply acts)' })"
Write-Host "  send root : $SendRoot$(if (-not $isDefaultRoot) { '   (NOT the default root: the patched code recognises only ' + $script:KitDefaultRoot + ')' })"
Write-Host "  sender    : $SenderUser (local, standard)"
Write-Host "  agent     : $AgentUser (read-only on code/pin/python/bin/receipts, no access to state/chrome)"
Write-Host "  repo      : $RepoRoot"
Write-Host "  elevated  : $elevated"
Write-Host "  steps     : $($steps -join ', ')"
Write-Host ''

if ($Apply) {
    $needAdmin = @($steps | Where-Object { $_ -ne 'Python' })
    if ($needAdmin.Count -gt 0 -and -not $elevated) { Stop-Kit "-Apply of $($needAdmin -join ', ') needs an elevated shell" }
    if ($needAdmin.Count -gt 0 -and -not $isDefaultRoot) { Stop-Kit "-Apply of $($needAdmin -join ', ') is only for the real send root $($script:KitDefaultRoot); a test root takes -Step Python only" }
    if ($isDefaultRoot -and -not $elevated) { Stop-Kit "-Apply on $SendRoot needs an elevated shell" }
}

$agentSid = $null
try { $agentSid = Get-KitSid $AgentUser } catch { Stop-Kit "cannot resolve the agent account $AgentUser to a SID: $($_.Exception.Message)" }

function Get-SenderSid {
    $sid = Get-KitLocalUserSid $SenderUser
    if (-not $sid -and $Apply -and ($steps -notcontains 'User')) { Stop-Kit "$SenderUser does not exist: run -Step User first" }
    return $sid
}

function Get-GroupMembers([string]$Group) {
    $r = Invoke-KitNative 'net.exe' @('localgroup', $Group)
    return @($r.Lines | Where-Object { $_ -and $_ -notmatch '^(Alias name|Comment|Members|-+|The command completed)' } | ForEach-Object { $_.Trim() })
}

# ---------------------------------------------------------------- rollback (print only)

function Show-Rollback {
    $sid = Get-KitLocalUserSid $SenderUser
    $s = if ($sid) { $sid } else { '<jarvis-sender SID>' }
    Write-Host 'ROLLBACK (print only; run each line elevated, in this order):'
    Write-Host "  1. the task:      $script:KitSys\schtasks.exe /End /TN `"$($script:KitTaskName)`"   then   /Delete /TN `"$($script:KitTaskName)`" /F"
    Write-Host '  2. repo grants:'
    foreach ($g in (Get-RepoGrants $s)) { Write-Host "       icacls `"$($g.Path)`" /remove:g *$s" }
    Write-Host "  3. batch right:   powershell -NoProfile -Command `". '$SendRoot\bin\sender-kit.ps1'; Revoke-KitLogonRight '$env:COMPUTERNAME\$SenderUser' 'SeBatchLogonRight'`""
    Write-Host "  4. the ledger:    copy $SendRoot\state\ledger.jsonl somewhere you keep (it is the record of every auto-send; Class A, never into the repo)"
    Write-Host "  5. the user:      Remove-LocalUser -Name $SenderUser ; then remove C:\Users\$SenderUser via  Get-CimInstance Win32_UserProfile | Where-Object LocalPath -like '*\$SenderUser' | Remove-CimInstance"
    Write-Host "  6. the send root: Remove-Item -LiteralPath '$SendRoot' -Recurse -Force"
    Write-Host '  The patched lane needs no change: without the send root it runs in repo mode, exactly as before.'
}

# ---------------------------------------------------------------- the repo data grants

function Get-RepoGrants([string]$Sid) {
    # Mapped from the code, not guessed (README "Repo grants" cites each line):
    #   outbox   run.queue_path / other_live / other_owner_index; policy.SUPPLY          read
    #   contacts policy.contact, outreach score.contact_fm; mark_sent.write (write_text,  read + write files
    #            in place, no rename, no delete)
    #   outcomes policy.outcome_rows; mark_sent.register_outcome (open "a")              read + write file
    #   research outreach score._small_firm_ids (firms-ranked.json; unreadable = silently [])  read
    $g = New-Object 'System.Collections.Generic.List[object]'
    foreach ($anc in @('', 'areas', 'areas\network', 'areas\network\learning', 'os', 'os\career', 'os\career\small-firm-2027')) {
        $p = if ($anc) { Join-Path $RepoRoot $anc } else { $RepoRoot }
        $g.Add([pscustomobject]@{ Path = $p; Grants = @(, @('/grant:r', "*$Sid`:(RA)")); Why = 'read attributes only, so resolve()/is_dir() work below it' })
    }
    $g.Add([pscustomobject]@{ Path = (Join-Path $RepoRoot 'areas\network\outbox'); Grants = @(, @('/grant:r', "*$Sid`:(OI)(CI)(RX)")); Why = 'read the queue, supply.json and every pack (owner index)' })
    $g.Add([pscustomobject]@{ Path = (Join-Path $RepoRoot 'areas\network\contacts'); Grants = @(@('/grant:r', "*$Sid`:(RX)"), @('/grant', "*$Sid`:(OI)(IO)(R,W)")); Why = 'list the folder; read + write contact files in place (no create, no delete)' })
    $g.Add([pscustomobject]@{ Path = (Join-Path $RepoRoot 'areas\network\learning\outcomes.jsonl'); Grants = @(, @('/grant:r', "*$Sid`:(R,W)")); Why = 'read + append the outcomes ledger' })
    $g.Add([pscustomobject]@{ Path = (Join-Path $RepoRoot 'os\career\small-firm-2027\research'); Grants = @(, @('/grant:r', "*$Sid`:(OI)(CI)(RX)")); Why = "read firms-ranked.json (the outreach scorer's small-firm universe)" })
    return ,$g
}

if ($Rollback) { Show-Rollback; exit 0 }

# ---------------------------------------------------------------- User

function Invoke-StepUser {
    Write-Host '== User'
    $u = $null
    try { $u = Get-LocalUser -Name $SenderUser -ErrorAction Stop } catch { $u = $null }
    if ($u) {
        Write-Host "  [have] $SenderUser exists ($($u.SID.Value)), enabled=$($u.Enabled), PasswordExpires=$($u.PasswordExpires)"
    } else {
        Write-Host "  [plan] New-LocalUser -Name $SenderUser -FullName 'JARVIS sender' -PasswordNeverExpires -UserMayNotChangePassword -AccountNeverExpires  (password typed twice at the console, never stored)"
        if ($Apply) {
            Write-Host "  Password for $SenderUser. Use a long random one and keep it in your password manager: you type it once more when you register the task."
            $p1 = Read-Host -AsSecureString '  password'
            $p2 = Read-Host -AsSecureString '  again'
            $b1 = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($p1)
            $b2 = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($p2)
            try {
                $same = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($b1) -ceq [Runtime.InteropServices.Marshal]::PtrToStringBSTR($b2)
                $len = $p1.Length
            } finally {
                [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($b1)
                [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($b2)
            }
            if (-not $same) { Stop-Kit 'the two passwords differ; nothing was created' }
            if ($len -lt 16) { Stop-Kit 'use at least 16 characters; nothing was created' }
            New-LocalUser -Name $SenderUser -Password $p1 -FullName 'JARVIS sender' -Description 'S&T auto-send principal (os/forge/sender-principal)' -PasswordNeverExpires -UserMayNotChangePassword -AccountNeverExpires | Out-Null
            $p1.Dispose(); $p2.Dispose()
            Write-Host "  [done] created $SenderUser"
        }
    }
    $sid = Get-KitLocalUserSid $SenderUser
    $usersName = (New-Object Security.Principal.SecurityIdentifier($script:KitSidUsers)).Translate([Security.Principal.NTAccount]).Value.Split('\')[-1]
    $adminsName = (New-Object Security.Principal.SecurityIdentifier($script:KitSidAdmins)).Translate([Security.Principal.NTAccount]).Value.Split('\')[-1]
    if ($sid -or -not $Apply) {
        $inUsers = @(Get-GroupMembers $usersName) -contains $SenderUser
        if (-not $inUsers) {
            Write-Host "  [plan] Add-LocalGroupMember -SID $($script:KitSidUsers) -Member $SenderUser"
            if ($Apply) { Add-LocalGroupMember -SID $script:KitSidUsers -Member $SenderUser; Write-Host "  [done] added to $usersName" }
        } else { Write-Host "  [have] member of $usersName" }
        if (@(Get-GroupMembers $adminsName) -contains $SenderUser) { Stop-Kit "$SenderUser is in $adminsName. The sender must be a STANDARD user: remove it from that group first" }
        if ($sid) { Write-Host "  [ok]   not in $adminsName; SID $sid" }
    }
}

# ---------------------------------------------------------------- Rights

function Invoke-StepRights {
    Write-Host '== Rights'
    $sid = Get-SenderSid
    $label = if ($sid) { $sid } else { "<$SenderUser, after -Step User>" }
    $holders = Get-KitRightHolders 'SeBatchLogonRight'
    if ($null -eq $holders) {
        Write-Host "  [plan] grant SeBatchLogonRight to $label (current holders unreadable without elevation)"
    } elseif ($sid -and ($holders -contains $sid)) {
        Write-Host "  [have] $SenderUser holds SeBatchLogonRight"
    } else {
        Write-Host "  [plan] grant SeBatchLogonRight to $label (LsaAddAccountRights). Current holders: $($holders -join ',')"
        if ($Apply) { Grant-KitLogonRight $sid 'SeBatchLogonRight'; Write-Host '  [done] granted' }
    }
    foreach ($deny in @('SeDenyBatchLogonRight', 'SeDenyInteractiveLogonRight')) {
        $d = Get-KitRightHolders $deny
        if ($null -eq $d) { Write-Host "  [?]    $deny unreadable without elevation"; continue }
        $hit = @($d | Where-Object { $_ -eq $sid -or $_ -eq 'S-1-5-113' -or $_ -eq $script:KitSidUsers })
        if ($hit.Count -gt 0) {
            $msg = "$deny is held by $($hit -join ','): "
            if ($deny -eq 'SeDenyBatchLogonRight') { Stop-Kit ($msg + 'the task can never log on. SHU policy must change first.') }
            Write-Host "  [warn] $msg the one-time runas Chrome sign-in will fail; sign in through Switch User instead, or ask SHU IT"
        } else { Write-Host "  [ok]   $deny does not cover $SenderUser, Users or Local account" }
    }
    Write-Host '  note: Intune or SCCM can rewrite user rights on sync. Re-run this step (dry) a day after -Apply: [have] means it held.'
}

# ---------------------------------------------------------------- Root

function New-DirSecurity($Aces) {
    $ds = New-Object Security.AccessControl.DirectorySecurity
    $ds.SetAccessRuleProtection($true, $false)
    foreach ($a in $Aces) {
        $id = New-Object Security.Principal.SecurityIdentifier($a[0])
        $rule = New-Object Security.AccessControl.FileSystemAccessRule($id, $a[1], 'ContainerInherit, ObjectInherit', 'None', 'Allow')
        $ds.AddAccessRule($rule)
    }
    return $ds
}

function Invoke-StepRoot {
    Write-Host '== Root'
    $sid = Get-SenderSid
    $s = if ($sid) { $sid } else { 'SENDER-SID' }
    $full = [Security.AccessControl.FileSystemRights]::FullControl
    $rx = [Security.AccessControl.FileSystemRights]::ReadAndExecute
    $mod = [Security.AccessControl.FileSystemRights]::Modify
    $rootAces = @(@($script:KitSidSystem, $full), @($script:KitSidAdmins, $full), @($s, $rx), @($agentSid, $rx))
    $privAces = @(@($script:KitSidSystem, $full), @($script:KitSidAdmins, $full), @($s, $mod))
    $rcptAces = @(@($script:KitSidSystem, $full), @($script:KitSidAdmins, $full), @($s, $mod), @($agentSid, $rx))
    $inherit = @('code', 'pin', 'python', 'bin')
    $private = @{ 'state' = $privAces; 'chrome' = $privAces; 'receipts' = $rcptAces }

    if (Test-Path -LiteralPath $SendRoot) {
        $owner = Get-KitOwnerSid $SendRoot
        if ($owner -ne $script:KitSidAdmins -and $owner -ne $script:KitSidSystem) {
            Stop-Kit "$SendRoot already exists and is owned by $owner. Its owner can always rewrite its ACL, so it may have been planted. Inspect it, delete it elevated, re-run."
        }
        foreach ($d in $inherit) {
            $p = Join-Path $SendRoot $d
            if (-not (Test-Path -LiteralPath $p)) { continue }
            foreach ($it in @(Get-Item -LiteralPath $p -Force) + @(Get-ChildItem -LiteralPath $p -Recurse -Force)) {
                if ($it.Attributes -band [IO.FileAttributes]::ReparsePoint) { Stop-Kit "a link inside the send root: $($it.FullName)" }
                $o = Get-KitOwnerSid $it.FullName
                if ($o -ne $script:KitSidAdmins -and $o -ne $script:KitSidSystem) { Stop-Kit "$($it.FullName) is owned by $o, not Administrators: inspect and remove it" }
            }
        }
        Write-Host "  [have] $SendRoot (owner $owner)"
    } else {
        Write-Host "  [plan] create $SendRoot with its final protected ACL in one call (Directory.CreateDirectory with a DirectorySecurity), so there is no moment when C:\ProgramData's 'Users may create' ACE applies"
        if ($Apply) { [void][IO.Directory]::CreateDirectory($SendRoot, (New-DirSecurity $rootAces)); Write-Host "  [done] created $SendRoot" }
    }
    foreach ($d in $inherit) {
        $p = Join-Path $SendRoot $d
        if (-not (Test-Path -LiteralPath $p)) {
            Write-Host "  [plan] create $p (inherits the root ACL)"
            if ($Apply) { [void][IO.Directory]::CreateDirectory($p); Write-Host "  [done] created $p" }
        }
    }
    foreach ($d in $private.Keys) {
        $p = Join-Path $SendRoot $d
        if (-not (Test-Path -LiteralPath $p)) {
            Write-Host "  [plan] create $p with its own protected ACL"
            if ($Apply) { [void][IO.Directory]::CreateDirectory($p, (New-DirSecurity $private[$d])); Write-Host "  [done] created $p" }
        }
    }

    # Normalise (idempotent, no /reset on a protected folder, so no open window).
    Invoke-KitIcacls @($SendRoot, '/setowner', "*$($script:KitSidAdmins)") -Apply:$Apply
    Invoke-KitIcacls @($SendRoot, '/inheritance:r', '/grant:r', "*$($script:KitSidSystem):(OI)(CI)F", "*$($script:KitSidAdmins):(OI)(CI)F", "*$s`:(OI)(CI)RX", "*$agentSid`:(OI)(CI)RX") -Apply:$Apply
    foreach ($d in $inherit) {
        $p = Join-Path $SendRoot $d
        Invoke-KitIcacls @($p, '/setowner', "*$($script:KitSidAdmins)", '/T', '/C', '/Q') -Apply:$Apply
        Invoke-KitIcacls @($p, '/inheritance:e') -Apply:$Apply
        Invoke-KitIcacls @("$p\*", '/reset', '/T', '/C', '/Q') -Apply:$Apply
    }
    foreach ($d in $private.Keys) {
        $p = Join-Path $SendRoot $d
        $g = @($p, '/inheritance:r', '/grant:r', "*$($script:KitSidSystem):(OI)(CI)F", "*$($script:KitSidAdmins):(OI)(CI)F", "*$s`:(OI)(CI)M")
        if ($d -eq 'receipts') { $g += "*$agentSid`:(OI)(CI)RX" }
        Invoke-KitIcacls @($p, '/setowner', "*$($script:KitSidAdmins)") -Apply:$Apply
        Invoke-KitIcacls $g -Apply:$Apply
    }

    # Verify against the expected ACEs; remove any unexpected explicit ACE.
    $expect = @{}
    $expect[$SendRoot] = @{ P = $true; A = @((New-KitAce $script:KitSidSystem @('F') 'OI CI'), (New-KitAce $script:KitSidAdmins @('F') 'OI CI'), (New-KitAce $s @('RX') 'OI CI'), (New-KitAce $agentSid @('RX') 'OI CI')) }
    foreach ($d in $inherit) { $expect[(Join-Path $SendRoot $d)] = @{ P = $false; A = @() } }
    foreach ($d in @('state', 'chrome')) { $expect[(Join-Path $SendRoot $d)] = @{ P = $true; A = @((New-KitAce $script:KitSidSystem @('F') 'OI CI'), (New-KitAce $script:KitSidAdmins @('F') 'OI CI'), (New-KitAce $s @('M') 'OI CI')) } }
    $expect[(Join-Path $SendRoot 'receipts')] = @{ P = $true; A = @((New-KitAce $script:KitSidSystem @('F') 'OI CI'), (New-KitAce $script:KitSidAdmins @('F') 'OI CI'), (New-KitAce $s @('M') 'OI CI'), (New-KitAce $agentSid @('RX') 'OI CI')) }
    if (-not $sid) { Write-Host "  [skip] ACL verification waits for $SenderUser to exist"; return }
    $failed = 0
    foreach ($p in $expect.Keys) {
        if (-not (Test-Path -LiteralPath $p)) { Write-Host "  [plan] verify $p after it exists"; continue }
        $drift = Test-KitAcl $p $expect[$p].A $expect[$p].P $script:KitSidAdmins
        if ($drift.Count -eq 0) { Write-Host "  [ok]   ACL $p" ; continue }
        foreach ($line in $drift) {
            Write-Host "  [drift] $line"
            if ($Apply -and $line -match 'unexpected explicit ACE: (S-[0-9-]+) ') { Invoke-KitIcacls @($p, '/remove:g', "*$($Matches[1])") -Apply:$Apply }
        }
        if ($Apply) {
            $again = Test-KitAcl $p $expect[$p].A $expect[$p].P $script:KitSidAdmins
            if ($again.Count -gt 0) { $failed++; foreach ($line in $again) { Write-KitError "still drifting: $line" } }
            else { Write-Host "  [ok]   ACL $p (after fix)" }
        }
    }
    if ($failed -gt 0) { Stop-Kit "$failed folder(s) under $SendRoot do not match the expected ACL" }
}

# ---------------------------------------------------------------- Python

function Get-RecordMap([string]$PackageDir) {
    $dist = @(Get-ChildItem -LiteralPath (Split-Path $PackageDir) -Filter ((Split-Path $PackageDir -Leaf) + '-*.dist-info') -Directory)
    if ($dist.Count -ne 1) { throw "want exactly one $(Split-Path $PackageDir -Leaf)-*.dist-info beside $PackageDir, found $($dist.Count)" }
    $map = New-KitOrdinalMap
    foreach ($line in [IO.File]::ReadAllLines((Join-Path $dist[0].FullName 'RECORD'))) {
        $parts = $line.Split(',')
        if ($parts.Count -lt 2 -or -not $parts[1].StartsWith('sha256=')) { continue }
        $map[$parts[0]] = $parts[1].Substring(7)
    }
    return [pscustomobject]@{ Map = $map; Dist = $dist[0].Name }
}

function ConvertTo-RecordHash([string]$Path) {
    $sha = [Security.Cryptography.SHA256]::Create()
    try { $h = $sha.ComputeHash([IO.File]::ReadAllBytes($Path)) } finally { $sha.Dispose() }
    return [Convert]::ToBase64String($h).TrimEnd('=').Replace('+', '-').Replace('/', '_')
}

function Invoke-StepPython {
    Write-Host '== Python  (option a: copy the local uv CPython tree; no download)'
    $py = Join-Path $SendRoot 'python'
    $pinPath = Join-Path $SendRoot 'pin\python-pin.json'
    $src = Get-KitFullPath $PythonSource
    if (Test-KitReparse $src) { Stop-Kit "$src is a link; pass the real directory (cpython-3.11.15-...)" }
    if ($src -notmatch 'cpython-(\d+)\.(\d+)\.(\d+)-') { Stop-Kit "cannot read the version from $src (want cpython-X.Y.Z-...)" }
    $ver = "$($Matches[1]).$($Matches[2]).$($Matches[3])"
    $tag = "$($Matches[1])$($Matches[2])"
    foreach ($need in @('python.exe', "python$tag.dll", 'Lib\os.py', 'DLLs')) {
        if (-not (Test-Path -LiteralPath (Join-Path $src $need))) { Stop-Kit "$src has no $need" }
    }
    if (Test-Path -LiteralPath $py) {
        $bad = Test-KitPythonTree $py $pinPath
        if ($bad.Count -eq 0) { Write-Host "  [have] $py verifies against $pinPath"; return }
        foreach ($b in $bad) { Write-KitError $b }
        Stop-Kit "$py exists but does not verify. Remove it (elevated) and re-run -Step Python"
    }

    $skipTop = @('scripts', 'include', 'libs', 'tcl', 'lib\site-packages', 'lib\test', 'lib\idlelib', 'lib\tkinter', 'lib\turtledemo', 'lib\ensurepip')
    $copy = New-Object 'System.Collections.Generic.List[object]'
    $bytes = [long]0
    foreach ($it in (Get-ChildItem -LiteralPath $src -Recurse -Force)) {
        if ($it.Attributes -band [IO.FileAttributes]::ReparsePoint) { Stop-Kit "a link in the interpreter source: $($it.FullName)" }
        if ($it.PSIsContainer) { continue }
        $rel = $it.FullName.Substring($src.Length + 1)
        $low = $rel.ToLowerInvariant()
        if ($low -match '(^|\\)__pycache__(\\|$)') { continue }
        $skip = $false
        foreach ($t in $skipTop) { if ($low -eq $t -or $low.StartsWith($t + '\')) { $skip = $true; break } }
        if ($skip) { continue }
        if ($it.Name -like '*.pth' -or $it.Name -like '*._pth' -or $it.Name -eq 'sitecustomize.py' -or $it.Name -eq 'usercustomize.py') {
            Stop-Kit "startup hook in the interpreter source, outside site-packages: $($it.FullName). Inspect it."
        }
        $copy.Add([pscustomobject]@{ Src = $it.FullName; Rel = $rel })
        $bytes += $it.Length
    }

    $ws = Get-KitFullPath $WebsocketsSource
    $rec = Get-RecordMap $ws
    $wsFiles = New-Object 'System.Collections.Generic.List[object]'
    foreach ($it in (Get-ChildItem -LiteralPath $ws -Recurse -Force)) {
        if ($it.Attributes -band [IO.FileAttributes]::ReparsePoint) { Stop-Kit "a link in websockets: $($it.FullName)" }
        if ($it.PSIsContainer) { continue }
        $rel = 'websockets/' + ($it.FullName.Substring($ws.Length + 1) -replace '\\', '/')
        if ($rel -match '/__pycache__/') { continue }
        if (-not $rec.Map.ContainsKey($rel)) { Stop-Kit "websockets file not in $($rec.Dist)\RECORD: $rel" }
        if ((ConvertTo-RecordHash $it.FullName) -ne $rec.Map[$rel]) { Stop-Kit "websockets file does not match $($rec.Dist)\RECORD: $rel" }
        $wsFiles.Add([pscustomobject]@{ Src = $it.FullName; Rel = ('Lib\site-packages\' + ($rel -replace '/', '\')) })
    }
    foreach ($k in $rec.Map.Keys) {
        if ($k.StartsWith('websockets/') -and $k -notmatch '/__pycache__/' -and -not ($wsFiles | Where-Object { $_.Rel -eq ('Lib\site-packages\' + ($k -replace '/', '\')) })) {
            Stop-Kit "websockets RECORD lists $k but it is missing"
        }
    }
    $pthText = "DLLs`r`nLib`r`nLib\site-packages`r`n"
    Write-Host ("  [plan] copy {0} interpreter files ({1:N1} MB) from {2}" -f $copy.Count, ($bytes / 1MB), $src)
    Write-Host "         skipped: every __pycache__, site-packages, Scripts, include, libs, tcl, Lib\test, idlelib, tkinter, turtledemo, ensurepip"
    Write-Host "  [plan] copy websockets ($($wsFiles.Count) files, each matched to $($rec.Dist)\RECORD) into Lib\site-packages"
    Write-Host "  [plan] write python$tag._pth: DLLs / Lib / Lib\site-packages, NO 'import site' (site never runs, so no .pth file can run)"
    Write-Host "  [plan] hash every file into $pinPath (run.py venv-pin schema, prefix $($py.ToLowerInvariant()), pth allowlist empty)"
    Write-Host "  [note] the copy is only as clean as $src is today: lionelke can write it (README residual 5). Diff python\ against the python-build-standalone $ver archive before the regate."
    if (-not $Apply) { return }

    $stage = Join-Path $SendRoot ('python.new-' + (Get-Date -Format 'yyyyMMddHHmmssfff'))
    [void][IO.Directory]::CreateDirectory($stage)
    $all = New-Object 'System.Collections.Generic.List[object]'
    $all.AddRange($copy)
    $all.AddRange($wsFiles)
    try {
        foreach ($c in $all) {
            $dst = Join-Path $stage $c.Rel
            [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($dst))
            [IO.File]::Copy($c.Src, $dst, $false)
        }
        [IO.File]::WriteAllText((Join-Path $stage "python$tag._pth"), $pthText, [Text.Encoding]::ASCII)
        [IO.Directory]::Move($stage, $py)
    } catch {
        if (Test-Path -LiteralPath $stage) { Remove-Item -LiteralPath $stage -Recurse -Force -ErrorAction SilentlyContinue }
        throw
    }
    $json = New-KitPythonPinJson $py $ver
    [void][IO.Directory]::CreateDirectory((Split-Path $pinPath))
    $tmp = $pinPath + '.tmp'
    [IO.File]::WriteAllText($tmp, $json, (New-Object Text.UTF8Encoding($false)))
    if (Test-Path -LiteralPath $pinPath) { Remove-Item -LiteralPath $pinPath -Force }
    [IO.File]::Move($tmp, $pinPath)
    $bad = Test-KitPythonTree $py $pinPath
    if ($bad.Count -gt 0) { foreach ($b in $bad) { Write-KitError $b }; Stop-Kit "the built interpreter does not verify" }
    Write-Host "  [done] $py ($($copy.Count + $wsFiles.Count + 1) files), pin $pinPath sha256 $(Get-KitSha256File $pinPath)"
    Write-Host "  next: copy $pinPath into the repo as $($script:KitStRel)\venv-pin.json for the regate (promote refuses unless they match)"
}

# ---------------------------------------------------------------- Kit

function Invoke-StepKit {
    Write-Host '== Kit'
    $bin = Join-Path $SendRoot 'bin'
    if (Test-KitSameDir $PSScriptRoot $bin) { Write-Host "  [have] running from the installed kit in $bin"; return }
    $files = @($script:KitKitFiles) + @('setup-sender.ps1')
    $shas = [ordered]@{}
    foreach ($f in $files) {
        $srcF = Join-Path $PSScriptRoot $f
        if (-not (Test-Path -LiteralPath $srcF)) { Stop-Kit "kit file missing: $srcF" }
        $shas[$f] = Get-KitSha256File $srcF
        Write-Host "  [plan] copy $f  sha256 $($shas[$f])  ->  $bin\$f"
    }
    Write-Host "  Compare each sha256 above with ultron's gate report before you trust -Apply. These files sit in the repo, which agents can edit."
    if (-not $Apply) { return }
    foreach ($f in $files) { [IO.File]::Copy((Join-Path $PSScriptRoot $f), (Join-Path $bin $f), $true) }
    $kit = [ordered]@{ repo_root = $RepoRoot; sender_user = $SenderUser; agent_user = $AgentUser; installed_at = (Get-Date).ToString('s'); kit_sha256 = $shas }
    [IO.File]::WriteAllText((Join-Path $bin 'kit.json'), ($kit | ConvertTo-Json -Depth 4), (New-Object Text.UTF8Encoding($false)))
    Invoke-KitIcacls @($bin, '/setowner', "*$($script:KitSidAdmins)", '/T', '/C', '/Q') -Apply:$Apply
    Invoke-KitIcacls @("$bin\*", '/reset', '/C', '/Q') -Apply:$Apply
    foreach ($f in $files) {
        if ((Get-KitSha256File (Join-Path $bin $f)) -ne $shas[$f]) { Stop-Kit "copy of $f does not match its source" }
    }
    Write-Host "  [done] kit installed in $bin. From now on run promote and install-sender-task from there."
}

# ---------------------------------------------------------------- RepoGrants

function Invoke-StepRepoGrants {
    Write-Host '== RepoGrants'
    $sid = Get-SenderSid
    $s = if ($sid) { $sid } else { 'SENDER-SID' }
    foreach ($g in (Get-RepoGrants $s)) {
        if (-not (Test-Path -LiteralPath $g.Path)) {
            if ($g.Path -like '*small-firm-2027*') { Write-Host "  [skip] $($g.Path) missing (the scorer then reads nothing, as it would today)"; continue }
            Stop-Kit "repo path missing: $($g.Path)"
        }
        Assert-KitNoReparse $g.Path $RepoRoot
        Write-Host "  # $($g.Why)"
        foreach ($args1 in $g.Grants) { Invoke-KitIcacls (@($g.Path) + $args1) -Apply:$Apply }
    }
    Write-Host "  note: a tool that REPLACES outcomes.jsonl (write to temp, then rename) drops its ACE; the lane's preflight then refuses with 'data access' and this step, re-run, restores it."
}

# ---------------------------------------------------------------- run

try {
    foreach ($st in $steps) {
        switch ($st) {
            'User' { Invoke-StepUser }
            'Rights' { Invoke-StepRights }
            'Root' { Invoke-StepRoot }
            'Python' { Invoke-StepPython }
            'Kit' { Invoke-StepKit }
            'RepoGrants' { Invoke-StepRepoGrants }
        }
        Write-Host ''
    }
} catch {
    Stop-Kit "$($_.Exception.Message)  (at line $($_.InvocationInfo.ScriptLineNumber))"
}
Show-Rollback
if (-not $Apply) { Write-Host ''; Write-Host 'DRY RUN: nothing changed. Re-run elevated with -Apply to act.' }
exit 0
