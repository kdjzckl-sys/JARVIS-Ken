# preflight.ps1 -- can this box host the sender principal? Read-only, non-elevated, PS 5.1.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\sender-principal\preflight.ps1
#
# Collects: domain join and Entra/Intune state, this token's groups, local users and groups,
# password policy, LAPS, MDM local-account and user-rights policy, credential-storage policy,
# Task Scheduler and Secondary Logon, application control, Chrome policy, the send root, the
# interpreter source, RAM and disk. Prints GO / UNKNOWN / BLOCKED per check with the reason,
# then an overall verdict and the list of checks that need an elevated shell.
#
# Writes nothing, changes nothing, starts nothing but read-only system tools
# (dsregcmd, whoami, net, sc, reg reads through PowerShell providers).
# Exit code: 0 GO, 2 UNKNOWN, 3 BLOCKED.

[CmdletBinding()]
param(
    [string]$SendRoot = 'C:\ProgramData\jarvis-sender',
    [string]$SenderUser = 'jarvis-sender',
    [string]$PythonSource = 'C:\Users\lionelke\AppData\Roaming\uv\python\cpython-3.11.15-windows-x86_64-none',
    [string]$WebsocketsSource = 'C:\Users\lionelke\browser-use-agent\.venv\Lib\site-packages\websockets'
)

Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'sender-kit.ps1')

$results = New-Object 'System.Collections.Generic.List[object]'
$needsElevation = New-Object 'System.Collections.Generic.List[string]'

function Add-Result([string]$Status, [string]$Name, [string]$Why) {
    $results.Add([pscustomobject]@{ Status = $Status; Name = $Name; Why = $Why })
}

function Get-RegValue([string]$Path, [string]$Name) {
    try {
        $p = Get-ItemProperty -LiteralPath $Path -Name $Name -ErrorAction Stop
        return $p.$Name
    } catch { return $null }
}

function Get-RegNames([string]$Path) {
    try { return ,@((Get-Item -LiteralPath $Path -ErrorAction Stop).GetValueNames()) } catch { return ,@() }
}

Write-Host "sender-principal preflight, $(Get-Date -Format 'yyyy-MM-dd HH:mm') on $env:COMPUTERNAME as $env:USERDOMAIN\$env:USERNAME"
Write-Host ''

# ---------------------------------------------------------------- 1. this token
$elevated = Test-KitElevated
$groups = @((Invoke-KitNative 'whoami.exe' @('/groups', '/fo', 'csv')).Lines | ConvertFrom-Csv)
$adminRow = @($groups | Where-Object { $_.SID -eq $script:KitSidAdmins })
$label = @($groups | Where-Object { $_.'Group Name' -like 'Mandatory Label\*' } | ForEach-Object { $_.'Group Name' })
$adminState = 'not a member'
if ($adminRow.Count -gt 0) {
    if ($adminRow[0].Attributes -match 'deny only') { $adminState = 'member, deny-only in this token (UAC split token)' } else { $adminState = 'member, ENABLED in this token' }
}
Add-Result 'GO' 'this shell' ("elevated=$elevated; BUILTIN\Administrators: $adminState; label: $($label -join ',')")
if ($adminRow.Count -gt 0) {
    Add-Result 'GO' 'residual: agent account is a local admin' 'lionelke is in BUILTIN\Administrators. An ELEVATED agent process could rewrite every ACL this kit sets. UAC is not a security boundary. Agents do not elevate today (it needs a consent prompt). Stated in README, not fixable by this kit.'
}

# ---------------------------------------------------------------- 2. domain, Entra, Intune
$ds = @((Invoke-KitNative 'dsregcmd.exe' @('/status')).Lines)
function Get-DsValue([string]$Key) {
    $line = $ds | Where-Object { $_ -match ('^\s*' + [regex]::Escape($Key) + '\s*:\s*(.*)$') } | Select-Object -First 1
    if ($line -and $line -match ('^\s*' + [regex]::Escape($Key) + '\s*:\s*(.*)$')) { return $Matches[1].Trim() }
    return ''
}
$domainJoined = Get-DsValue 'DomainJoined'
$aadJoined = Get-DsValue 'AzureAdJoined'
$domainName = Get-DsValue 'DomainName'
$tenant = Get-DsValue 'TenantName'
$mdmUrl = Get-DsValue 'MdmUrl'
$enrolled = @()
try {
    foreach ($k in (Get-ChildItem 'HKLM:\SOFTWARE\Microsoft\Enrollments' -ErrorAction Stop)) {
        $prov = Get-RegValue $k.PSPath 'ProviderID'
        if ($prov) { $enrolled += $prov }
    }
} catch { }
$mdm = ($enrolled | Select-Object -Unique) -join ','
if ($ds.Count -eq 0) {
    Add-Result 'UNKNOWN' 'domain / Entra / Intune' 'dsregcmd /status returned nothing'
} else {
    $managed = ($domainJoined -eq 'YES' -or $aadJoined -eq 'YES' -or $mdm)
    $why = "DomainJoined=$domainJoined ($domainName); AzureAdJoined=$aadJoined (tenant $tenant); MdmUrl=$mdmUrl; enrollments=$mdm"
    if ($managed) {
        Add-Result 'UNKNOWN' 'domain / Entra / Intune' ("$why. A managed box: SHU IT policy decides whether a local account is allowed, and a new local account may alert their EDR. Ask SHU IT, or read the policy checks below.")
    } else {
        Add-Result 'GO' 'domain / Entra / Intune' $why
    }
}

# ---------------------------------------------------------------- 3. local users and groups
$users = @()
try { $users = @(Get-LocalUser -ErrorAction Stop) } catch { }
if ($users.Count -gt 0) {
    $names = ($users | ForEach-Object { $_.Name + $(if ($_.Enabled) { '' } else { '(off)' }) }) -join ', '
    Add-Result 'GO' 'local users' $names
} else {
    Add-Result 'UNKNOWN' 'local users' 'Get-LocalUser returned nothing or failed'
}
$builtin = @('Administrator', 'Guest', 'DefaultAccount', 'WDAGUtilityAccount', $SenderUser)
$others = @($users | Where-Object { $_.Enabled -and ($builtin -notcontains $_.Name) })
if ($others.Count -gt 0) {
    $o = ($others | ForEach-Object { $_.Name + ' (created ' + $(if ($_.PSObject.Properties['PasswordLastSet'] -and $_.PasswordLastSet) { $_.PasswordLastSet.ToString('yyyy-MM-dd') } else { '?' }) + ')' }) -join ', '
    Add-Result 'GO' 'precedent: other local accounts' "$o exist and are enabled on this managed box, so policy has not removed locally created accounts so far. Evidence, not permission: it says nothing about alerting."
}
$existing = @($users | Where-Object { $_.Name -eq $SenderUser })
if ($existing.Count -gt 0) {
    $sid = $existing[0].SID.Value
    $isAdmin = $false
    $adm = @((Invoke-KitNative 'net.exe' @('localgroup', 'Administrators')).Lines)
    if ($adm -match ('^' + [regex]::Escape($SenderUser) + '$')) { $isAdmin = $true }
    if ($isAdmin) { Add-Result 'BLOCKED' "user $SenderUser" "exists ($sid) and is a local ADMINISTRATOR: the sender must be a standard user" }
    else { Add-Result 'GO' "user $SenderUser" "already exists ($sid), not in Administrators; setup-sender will reuse it" }
} else {
    Add-Result 'GO' "user $SenderUser" 'does not exist yet; setup-sender -Step User creates it'
}
$admins = @((Invoke-KitNative 'net.exe' @('localgroup', 'Administrators')).Lines | Where-Object { $_ -and $_ -notmatch '^(Alias name|Comment|Members|-+|The command completed)' })
Add-Result 'GO' 'local Administrators' (($admins | ForEach-Object { $_.Trim() }) -join ', ')
$usersGrp = @((Invoke-KitNative 'net.exe' @('localgroup', 'Users')).Lines | Where-Object { $_ -and $_ -notmatch '^(Alias name|Comment|Members|-+|The command completed)' })
Add-Result 'GO' 'local Users group' (($usersGrp | ForEach-Object { $_.Trim() }) -join ', ')

# ---------------------------------------------------------------- 4. password policy
$na = @((Invoke-KitNative 'net.exe' @('accounts')).Lines)
$maxAge = ($na | Where-Object { $_ -match 'Maximum password age' }) -replace '.*:\s*', ''
$minLen = ($na | Where-Object { $_ -match 'Minimum password length' }) -replace '.*:\s*', ''
$lock = ($na | Where-Object { $_ -match 'Lockout threshold' }) -replace '.*:\s*', ''
$why = "max age=$maxAge; min length=$minLen; lockout threshold=$lock"
if ($maxAge -and $maxAge -notmatch 'Unlimited') {
    Add-Result 'UNKNOWN' 'password policy' "$why. setup-sender sets PasswordNeverExpires on the account; if SHU policy overrides that, the stored task password expires and the task stops (it fails closed, nothing sends)."
} else {
    Add-Result 'GO' 'password policy' $why
}

# ---------------------------------------------------------------- 5. LAPS
$laps = @()
foreach ($p in @('HKLM:\SOFTWARE\Microsoft\Policies\LAPS', 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\LAPS', 'HKLM:\SOFTWARE\Policies\Microsoft Services\AdmPwd')) {
    $n = Get-RegNames $p
    if ($n.Count -gt 0) { $laps += "$p ($($n -join ','))" }
}
if (Test-Path 'C:\Program Files\LAPS\CSE\AdmPwd.dll') { $laps += 'legacy LAPS CSE installed' }
if ($laps.Count -gt 0) {
    Add-Result 'GO' 'LAPS' ("configured: $($laps -join '; '). LAPS rotates one managed admin password; it does not block a standard local user. Check its AdministratorAccountName is not jarvis-sender.")
} else {
    Add-Result 'GO' 'LAPS' 'no LAPS policy visible'
}

# ---------------------------------------------------------------- 6. MDM local-account and user-rights policy
$pm = 'HKLM:\SOFTWARE\Microsoft\PolicyManager\current\device'
$lug = Get-RegNames "$pm\LocalUsersAndGroups"
if ($lug.Count -gt 0) {
    $cfg = Get-RegValue "$pm\LocalUsersAndGroups" 'Configure'
    $replace = ($cfg -and $cfg -match 'action\s*=\s*"?R')
    $txt = "Intune LocalUsersAndGroups is configured"
    if ($cfg) { $txt += ": " + ($cfg -replace '\s+', ' ').Substring(0, [Math]::Min(300, ($cfg -replace '\s+', ' ').Length)) }
    if ($replace) { Add-Result 'UNKNOWN' 'MDM local groups' "$txt. A Replace (R) action rewrites group membership on every sync; if it targets Users, jarvis-sender can be dropped from it." }
    else { Add-Result 'UNKNOWN' 'MDM local groups' "$txt. Read it: an Add/Remove that touches Users or Administrators matters." }
} else {
    Add-Result 'GO' 'MDM local groups' 'no LocalUsersAndGroups CSP visible'
}
$ur = Get-RegNames "$pm\UserRights"
$urHit = @($ur | Where-Object { $_ -match 'Batch|LogOnLocally|AllowLocalLogOn|DenyLocalLogOn' })
if ($urHit.Count -gt 0) {
    $vals = ($urHit | ForEach-Object { $_ + '=' + (Get-RegValue "$pm\UserRights" $_) }) -join '; '
    Add-Result 'BLOCKED' 'MDM user rights' "Intune UserRights sets: $vals. An MDM-managed 'Log on as a batch job' list overwrites the grant setup-sender makes, so the task would stop on the next sync. SHU IT must add jarvis-sender (or allow local accounts) before this kit works."
} elseif ($ur.Count -gt 0) {
    Add-Result 'GO' 'MDM user rights' ("Intune UserRights configured but not for batch/local logon: $($ur -join ',')")
} else {
    Add-Result 'GO' 'MDM user rights' 'no UserRights CSP visible'
}
$acc = Get-RegNames "$pm\Accounts"
$sec = Get-RegNames "$pm\LocalPoliciesSecurityOptions"
# Keys that cannot touch a local standard account: the inactivity lock and the CSP's own metadata.
$benign = '^(InteractiveLogon_MachineInactivityLimit.*|.*_ProviderSet|.*_WinningProvider)$'
$secHit = @($sec | Where-Object { $_ -notmatch $benign })
$accHit = @($acc | Where-Object { $_ -notmatch $benign })
if ($accHit.Count -gt 0 -or $secHit.Count -gt 0) {
    Add-Result 'UNKNOWN' 'MDM account / security options' ("Accounts: $($accHit -join ','); LocalPoliciesSecurityOptions: $($secHit -join ','). Read for anything that limits local accounts.")
} else {
    Add-Result 'GO' 'MDM account / security options' ("only settings that don't touch local accounts: $(($acc + $sec) -join ', ')")
}
if ($domainJoined -eq 'YES') {
    $needsElevation.Add("Domain Group Policy user rights (a GPO can own 'Log on as a batch job' and overwrite the local grant every 90 min): elevated, run  gpresult /scope computer /h `$env:TEMP\gp.html  and search for 'Log on as a batch job'.")
} else {
    $needsElevation.Add("Policy-owned user rights: this box is not AD-domain-joined, so no domain GPO; Intune (UserRights CSP, checked above) and SCCM (co-managed: WMI_Bridge_SCCM_Server) are the managers. Elevated, run  secedit /export /areas USER_RIGHTS /cfg `$env:TEMP\ur.inf  before and a day after setup: if SeBatchLogonRight lost jarvis-sender, a manager rewrote it.")
}

# ---------------------------------------------------------------- 7. stored credentials for tasks
$ddc = Get-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' 'DisableDomainCreds'
if ($ddc -eq 1) {
    Add-Result 'BLOCKED' 'stored task password' "DisableDomainCreds=1 ('Network access: Do not allow storage of passwords and credentials'). A 'run whether logged on or not' task can't store jarvis-sender's password. The S4U alternative (no stored password) has no DPAPI keys, so Chrome can't decrypt its own cookies and the Gmail session dies."
} else {
    Add-Result 'GO' 'stored task password' "DisableDomainCreds=$(if ($null -eq $ddc) { 'unset' } else { $ddc }): Task Scheduler can store the password"
}

# ---------------------------------------------------------------- 8. services
foreach ($svc in @(@('Schedule', 'Task Scheduler', 'BLOCKED'), @('seclogon', 'Secondary Logon (runas, for the one-time Chrome sign-in)', 'UNKNOWN'))) {
    try {
        $s = Get-Service -Name $svc[0] -ErrorAction Stop
        $start = (Get-CimInstance Win32_Service -Filter "Name='$($svc[0])'" -ErrorAction Stop).StartMode
        if ($start -eq 'Disabled') { Add-Result $svc[2] $svc[1] "service $($svc[0]) is Disabled (status $($s.Status))" }
        else { Add-Result 'GO' $svc[1] "service $($svc[0]) $($s.Status), start mode $start" }
    } catch {
        Add-Result 'UNKNOWN' $svc[1] "could not read service $($svc[0]): $($_.Exception.Message)"
    }
}

# ---------------------------------------------------------------- 9. logon rights (need elevation)
$batch = Get-KitRightHolders 'SeBatchLogonRight'
if ($null -eq $batch) {
    Add-Result 'UNKNOWN' "'Log on as a batch job'" 'this token may not read user rights (LsaEnumerateAccountsWithUserRight needs an administrator). setup-sender -Step Rights reads and grants it elevated.'
    $needsElevation.Add("User rights: elevated, run  secedit /export /areas USER_RIGHTS /cfg `$env:TEMP\ur.inf  and read SeBatchLogonRight, SeDenyBatchLogonRight, SeInteractiveLogonRight, SeDenyInteractiveLogonRight (*S-1-5-113 is 'Local account').")
} else {
    Add-Result 'GO' "'Log on as a batch job'" ("holders: $($batch -join ',')")
    foreach ($deny in @('SeDenyBatchLogonRight', 'SeDenyInteractiveLogonRight')) {
        $d = Get-KitRightHolders $deny
        if ($d -and ($d -contains 'S-1-5-113' -or $d -contains $script:KitSidUsers)) { Add-Result 'BLOCKED' $deny "denied to $($d -join ','): local accounts can't use it" }
    }
}

# ---------------------------------------------------------------- 10. application control
$wdac = $null
try { $wdac = Get-CimInstance -Namespace 'root\Microsoft\Windows\DeviceGuard' -ClassName Win32_DeviceGuard -ErrorAction Stop } catch { }
if ($wdac) {
    $um = $wdac.UsermodeCodeIntegrityPolicyEnforcementStatus
    if ($um -eq 2) { Add-Result 'UNKNOWN' 'WDAC (App Control)' 'user-mode code integrity ENFORCED: a python.exe copied to C:\ProgramData may not be allowed to run as a standard user. Test it after setup (README step 6) before relying on it.' }
    elseif ($um -eq 1) { Add-Result 'GO' 'WDAC (App Control)' 'user-mode code integrity in AUDIT mode: logged, not blocked' }
    else { Add-Result 'GO' 'WDAC (App Control)' "user-mode code integrity off (status $um)" }
} else {
    Add-Result 'UNKNOWN' 'WDAC (App Control)' 'Win32_DeviceGuard not readable from this token'
}
$sac = Get-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\CI\Policy' 'VerifiedAndReputablePolicyState'
if ($sac -eq 1) { Add-Result 'UNKNOWN' 'Smart App Control' 'ON: unsigned or unknown binaries may be blocked; python.exe from python.org-style builds is usually signed, the uv build may not be' }
else { Add-Result 'GO' 'Smart App Control' "state $(if ($null -eq $sac) { 'unset' } else { $sac }) (1 = on)" }
$alExe = $false
try {
    $al = [xml](Get-AppLockerPolicy -Effective -Xml -ErrorAction Stop)
    foreach ($rc in @($al.SelectNodes('//RuleCollection'))) {
        if ($rc.GetAttribute('Type') -eq 'Exe' -and $rc.GetAttribute('EnforcementMode') -eq 'Enabled') { $alExe = $true }
    }
    $appid = (Get-Service AppIDSvc -ErrorAction SilentlyContinue).Status
    if ($alExe) { Add-Result 'UNKNOWN' 'AppLocker' "Exe rules ENFORCED (AppIDSvc $appid): default rules let standard users run only from Windows and Program Files, so python.exe under C:\ProgramData would be blocked for jarvis-sender. Needs an allow rule from SHU IT." }
    else { Add-Result 'GO' 'AppLocker' "no enforced Exe rule collection (AppIDSvc $appid)" }
} catch {
    Add-Result 'UNKNOWN' 'AppLocker' "could not read the effective policy: $($_.Exception.Message)"
}

# ---------------------------------------------------------------- 11. Chrome
$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
if (Test-Path -LiteralPath $chrome) { Add-Result 'GO' 'Chrome' "$chrome present (machine-wide install: every user can run it)" }
else { Add-Result 'BLOCKED' 'Chrome' "$chrome missing: the transport launches exactly this path" }
$cp = 'HKLM:\SOFTWARE\Policies\Google\Chrome'
$rda = Get-RegValue $cp 'RemoteDebuggingAllowed'
$dta = Get-RegValue $cp 'DeveloperToolsAvailability'
$bsi = Get-RegValue $cp 'BrowserSignin'
$rsp = Get-RegValue $cp 'RestrictSigninToPattern'
$udd = Get-RegValue $cp 'UserDataDir'
$chromeWhy = "RemoteDebuggingAllowed=$rda; DeveloperToolsAvailability=$dta; BrowserSignin=$bsi; RestrictSigninToPattern=$rsp; UserDataDir=$udd"
if ($rda -eq 0 -or $dta -eq 2 -or $udd) {
    Add-Result 'BLOCKED' 'Chrome machine policy' "$chromeWhy. The transport needs --remote-debugging-port and its own --user-data-dir."
} elseif ($bsi -eq 2 -or $rsp) {
    Add-Result 'UNKNOWN' 'Chrome machine policy' "$chromeWhy. Forced browser sign-in or a sign-in pattern can stop a personal Gmail profile."
} else {
    Add-Result 'GO' 'Chrome machine policy' $chromeWhy
}

# ---------------------------------------------------------------- 12. the send root (squatting)
if (Test-Path -LiteralPath $SendRoot) {
    try {
        $owner = Get-KitOwnerSid $SendRoot
        if ($owner -eq $script:KitSidAdmins -or $owner -eq $script:KitSidSystem) { Add-Result 'GO' 'send root' "$SendRoot exists, owned by $owner (setup-sender will verify its ACL)" }
        else { Add-Result 'BLOCKED' 'send root' "$SendRoot exists and is owned by $owner, not Administrators. An owner can always rewrite the ACL. Inspect it, then delete it from an elevated shell before setup." }
    } catch {
        Add-Result 'UNKNOWN' 'send root' "$SendRoot exists but its ACL is not readable from this token (expected after setup: lionelke has no access to state\ and chrome\)"
    }
} else {
    Add-Result 'GO' 'send root' "$SendRoot does not exist yet. Note: C:\ProgramData lets any user create a folder, so setup checks the owner and protects the ACL."
}

# ---------------------------------------------------------------- 13. interpreter source (option a)
if (Test-Path -LiteralPath (Join-Path $PythonSource 'python.exe')) {
    $dll = @(Get-ChildItem -LiteralPath $PythonSource -Filter 'python3*.dll' -File | Where-Object { $_.Name -ne 'python3.dll' })
    $hooks = @(Get-ChildItem -LiteralPath $PythonSource -Recurse -Force -File -ErrorAction SilentlyContinue | Where-Object {
        ($_.Name -like '*.pth' -or $_.Name -eq 'sitecustomize.py' -or $_.Name -eq 'usercustomize.py') -and $_.FullName -notlike '*\Lib\site-packages\*' })
    $links = @(Get-ChildItem -LiteralPath $PythonSource -Recurse -Force -ErrorAction SilentlyContinue | Where-Object { $_.Attributes -band [IO.FileAttributes]::ReparsePoint })
    $why = "$PythonSource ($($dll.Name -join ','))"
    if ($hooks.Count -gt 0 -or $links.Count -gt 0) { Add-Result 'BLOCKED' 'interpreter source' "$why holds startup hooks outside site-packages ($($hooks.FullName -join ', ')) or links ($($links.FullName -join ', ')): inspect before copying" }
    else { Add-Result 'GO' 'interpreter source' "${why}: no .pth/customize outside site-packages, no links. Lionelke can write this tree, so the copy is only as clean as it is today (README residual 5)." }
} else {
    Add-Result 'BLOCKED' 'interpreter source' "no python.exe in $PythonSource"
}
$record = @(Get-ChildItem -LiteralPath (Split-Path $WebsocketsSource) -Filter 'websockets-*.dist-info' -Directory -ErrorAction SilentlyContinue)
if ((Test-Path -LiteralPath (Join-Path $WebsocketsSource '__init__.py')) -and $record.Count -eq 1 -and (Test-Path -LiteralPath (Join-Path $record[0].FullName 'RECORD'))) {
    Add-Result 'GO' 'websockets source' "$WebsocketsSource with $($record[0].Name)\RECORD (setup verifies every file against it)"
} else {
    Add-Result 'BLOCKED' 'websockets source' "need $WebsocketsSource and exactly one websockets-*.dist-info\RECORD beside it"
}

# ---------------------------------------------------------------- 14. RAM and disk
try {
    $os = Get-CimInstance Win32_OperatingSystem -ErrorAction Stop
    $freeMb = [int]($os.FreePhysicalMemory / 1024)
    $totMb = [int]($os.TotalVisibleMemorySize / 1024)
    $st = 'GO'
    if ($freeMb -lt 1024) { $st = 'UNKNOWN' }
    Add-Result $st 'RAM' "$freeMb MB free of $totMb MB now. A send run adds a second logon session plus a headless Chrome, about 400-600 MB while it runs."
} catch { Add-Result 'UNKNOWN' 'RAM' 'Win32_OperatingSystem not readable' }
try {
    $c = Get-PSDrive C -ErrorAction Stop
    Add-Result 'GO' 'disk C:' ("{0:N1} GB free (the interpreter copy needs about 0.1 GB; the lane refuses Chrome under 1 GB)" -f ($c.Free / 1GB))
} catch { Add-Result 'UNKNOWN' 'disk C:' 'not readable' }

# ---------------------------------------------------------------- report
Write-Host ''
foreach ($r in $results) {
    $tag = '[' + $r.Status + ']'
    Write-Host ('{0,-10} {1}: {2}' -f $tag, $r.Name, $r.Why)
}
Write-Host ''
Write-Host 'Needs an elevated shell to check (preflight never elevates):'
foreach ($n in $needsElevation) { Write-Host "  - $n" }
Write-Host "  - Whether creating a local account is allowed and quiet: no local command answers this. Ask SHU IT (managed device, possible EDR alert)."
Write-Host ''
$blocked = @($results | Where-Object { $_.Status -eq 'BLOCKED' })
$unknown = @($results | Where-Object { $_.Status -eq 'UNKNOWN' })
if ($blocked.Count -gt 0) {
    Write-Host "VERDICT: BLOCKED ($($blocked.Count) blocked, $($unknown.Count) unknown)"
    foreach ($b in $blocked) { Write-Host "  blocked: $($b.Name)" }
    Write-Host '  Fallback (README): an admin-owned send root plus a task running as SYSTEM. Weaker (SYSTEM is an admin principal) but still out of reach of a medium-integrity agent shell.'
    exit 3
}
if ($unknown.Count -gt 0) {
    Write-Host "VERDICT: UNKNOWN ($($unknown.Count) checks could not be settled from here)"
    foreach ($u in $unknown) { Write-Host "  unknown: $($u.Name)" }
    exit 2
}
Write-Host 'VERDICT: GO'
exit 0
