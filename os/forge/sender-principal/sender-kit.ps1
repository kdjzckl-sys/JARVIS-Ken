# sender-kit.ps1 -- shared functions for the sender-principal kit (the M fix).
#
# Dot-sourced by preflight.ps1, setup-sender.ps1, promote.ps1 and install-sender-task.ps1.
# Defines functions and constants only; running it does nothing. PowerShell 5.1, ASCII only.
#
# Two rules every function here keeps:
#   1. Nothing from the repo is EXECUTED. run.py and policy.py are parsed as text, the pinned
#      files are hashed and copied as bytes, the audit file is matched line by line. Kenneth
#      runs promote.ps1 elevated; repo code run elevated would be an agent's code run as admin.
#   2. The digest is computed here, in PowerShell, with the same algorithm as run.py manifest()
#      (sha256 of json.dumps(files, sort_keys=True)), never by calling run.py.

Set-StrictMode -Version 2.0

$script:KitDefaultRoot = 'C:\ProgramData\jarvis-sender'
$script:KitSender      = 'jarvis-sender'
$script:KitPinName     = 'st-autosend-pin.txt'
$script:KitTaskName    = '\JARVIS\st-autosend-sender'
$script:KitSidSystem   = 'S-1-5-18'
$script:KitSidAdmins   = 'S-1-5-32-544'
$script:KitSidUsers    = 'S-1-5-32-545'
$script:KitStRel       = 'os\forge\st-autosend'
$script:KitKitFiles    = @('sender-kit.ps1', 'promote.ps1', 'install-sender-task.ps1', 'preflight.ps1')

# System tools are called by FULL PATH, never through PATH: lionelke can write directories on
# its own PATH (measured: Git's /usr/bin answers `whoami.exe` from a Git Bash parent), and a
# planted icacls.exe or schtasks.exe would run elevated. The folder comes from the shell API,
# not from %SystemRoot%.
$script:KitSys = [Environment]::GetFolderPath([Environment+SpecialFolder]::System)

# Runs a System32 tool. Returns stdout lines and the exit code; stderr is folded in only with
# -WithStderr. Never throws on stderr (PS 5.1 turns native stderr into an error under Stop).
function Invoke-KitNative([string]$Exe, [string[]]$ArgList, [switch]$WithStderr) {
    $path = Join-Path $script:KitSys $Exe
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) { throw "system tool missing: $path" }
    $old = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        if ($WithStderr) { $out = & $path @ArgList 2>&1 } else { $out = & $path @ArgList 2>$null }
        $code = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $old
    }
    $lines = @($out | ForEach-Object {
        if ($_ -is [System.Management.Automation.ErrorRecord]) { $_.Exception.Message } else { [string]$_ } })
    return [pscustomobject]@{ Code = $code; Lines = $lines }
}

function Write-KitError([string]$Message) {
    [Console]::Error.WriteLine("ERROR: $Message")
}

function Stop-Kit([string]$Message, [int]$Code = 1) {
    Write-KitError $Message
    exit $Code
}

function Test-KitElevated {
    $id = [Security.Principal.WindowsIdentity]::GetCurrent()
    $p = New-Object Security.Principal.WindowsPrincipal($id)
    return $p.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

function Get-KitFullPath([string]$Path) {
    return [IO.Path]::GetFullPath($Path).TrimEnd('\')
}

function Test-KitUnder([string]$Child, [string]$Parent) {
    $c = (Get-KitFullPath $Child) + '\'
    $p = (Get-KitFullPath $Parent) + '\'
    return $c.StartsWith($p, [StringComparison]::OrdinalIgnoreCase)
}

function Test-KitSameDir([string]$A, [string]$B) {
    return [string]::Equals((Get-KitFullPath $A), (Get-KitFullPath $B), [StringComparison]::OrdinalIgnoreCase)
}

# A path that reaches cmd.exe, icacls or a task XML must hold none of these characters.
function Assert-KitSafePath([string]$Path, [string]$What) {
    if ([string]::IsNullOrWhiteSpace($Path)) { throw "$What is empty" }
    if ($Path -match '["%&^|<>!`\r\n]') { throw "$What holds a character cmd.exe or icacls would interpret: $Path" }
    foreach ($ch in $Path.ToCharArray()) {
        if ([int]$ch -lt 32 -or [int]$ch -gt 126) { throw "$What holds a non-ASCII or control character: $Path" }
    }
    if ($Path.StartsWith('\\')) { throw "$What is a UNC or device path: $Path" }
}

function Test-KitReparse([string]$Path) {
    $item = Get-Item -LiteralPath $Path -Force -ErrorAction Stop
    return [bool]($item.Attributes -band [IO.FileAttributes]::ReparsePoint)
}

# Refuses when the file, or any directory between it and $Root, is a link or junction.
function Assert-KitNoReparse([string]$Path, [string]$Root) {
    $cur = Get-KitFullPath $Path
    $stop = Get-KitFullPath $Root
    while ($true) {
        if ((Test-Path -LiteralPath $cur) -and (Test-KitReparse $cur)) { throw "a link or junction in the path: $cur" }
        if (Test-KitSameDir $cur $stop) { break }
        $parent = [IO.Path]::GetDirectoryName($cur)
        if ([string]::IsNullOrEmpty($parent) -or $parent -eq $cur) { throw "$Path is not under $Root" }
        $cur = $parent.TrimEnd('\')
    }
}

function Get-KitSha256Bytes([byte[]]$Bytes) {
    $sha = [Security.Cryptography.SHA256]::Create()
    try { $h = $sha.ComputeHash($Bytes) } finally { $sha.Dispose() }
    return ([BitConverter]::ToString($h) -replace '-', '').ToLowerInvariant()
}

function Get-KitSha256File([string]$Path) {
    $sha = [Security.Cryptography.SHA256]::Create()
    $fs = [IO.File]::Open($Path, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::Read)
    try { $h = $sha.ComputeHash($fs) } finally { $fs.Dispose(); $sha.Dispose() }
    return ([BitConverter]::ToString($h) -replace '-', '').ToLowerInvariant()
}

function New-KitOrdinalMap {
    return New-Object 'System.Collections.Generic.Dictionary[string,string]' ([StringComparer]::Ordinal)
}

# Python json.dumps string encoding (ensure_ascii=True), character for character.
function ConvertTo-KitJsonString([string]$Text) {
    $sb = New-Object Text.StringBuilder
    [void]$sb.Append('"')
    foreach ($ch in $Text.ToCharArray()) {
        $c = [int]$ch
        if ($c -eq 34) { [void]$sb.Append('\"') }
        elseif ($c -eq 92) { [void]$sb.Append('\\') }
        elseif ($c -eq 10) { [void]$sb.Append('\n') }
        elseif ($c -eq 13) { [void]$sb.Append('\r') }
        elseif ($c -eq 9) { [void]$sb.Append('\t') }
        elseif ($c -eq 8) { [void]$sb.Append('\b') }
        elseif ($c -eq 12) { [void]$sb.Append('\f') }
        elseif ($c -lt 32 -or $c -gt 126) { [void]$sb.Append(('\u{0:x4}' -f $c)) }
        else { [void]$sb.Append($ch) }
    }
    [void]$sb.Append('"')
    return $sb.ToString()
}

# run.py manifest(): digest = sha256(json.dumps(files, sort_keys=True).encode()).
function Get-KitManifestDigest($Map) {
    $keys = [string[]]@($Map.Keys)
    [Array]::Sort($keys, [StringComparer]::Ordinal)
    $parts = New-Object 'System.Collections.Generic.List[string]'
    foreach ($k in $keys) { $parts.Add((ConvertTo-KitJsonString $k) + ': ' + (ConvertTo-KitJsonString $Map[$k])) }
    $json = '{' + ($parts -join ', ') + '}'
    return Get-KitSha256Bytes ([Text.Encoding]::UTF8.GetBytes($json))
}

# ---------------------------------------------------------------- PINNED, read as text

# Tokens: SYM (identifier, dotted), STR ("..." or '...', no backslash), '/', ',', '[', ']'.
# Whitespace, newlines and # comments are skipped. Anything else throws.
function Get-KitTokens([string]$Text, [int]$Start, [string]$Stop) {
    $toks = New-Object 'System.Collections.Generic.List[object]'
    $i = $Start
    $n = $Text.Length
    while ($i -lt $n) {
        $ch = $Text[$i]
        if ($ch -eq '#') {
            while ($i -lt $n -and $Text[$i] -ne "`n") { $i++ }
            continue
        }
        if ([char]::IsWhiteSpace($ch)) { $i++; continue }
        if ($ch -eq '"' -or $ch -eq "'") {
            $j = $i + 1
            while ($j -lt $n -and $Text[$j] -ne $ch) {
                if ($Text[$j] -eq '\' -or $Text[$j] -eq "`n") { throw "unsupported string literal near offset $i" }
                $j++
            }
            if ($j -ge $n) { throw "unterminated string literal near offset $i" }
            $toks.Add(@('STR', $Text.Substring($i + 1, $j - $i - 1)))
            $i = $j + 1
            continue
        }
        if ($ch -match '[A-Za-z_]') {
            $j = $i
            while ($j -lt $n -and $Text[$j] -match '[A-Za-z0-9_.]') { $j++ }
            $toks.Add(@('SYM', $Text.Substring($i, $j - $i)))
            $i = $j
            continue
        }
        if ('/,[]'.Contains([string]$ch)) {
            $toks.Add(@([string]$ch, [string]$ch))
            $i++
            if ($Stop -and [string]$ch -eq $Stop) { return ,$toks }
            continue
        }
        throw "unexpected character '$ch' at offset $i"
    }
    if ($Stop) { throw "no closing '$Stop'" }
    return ,$toks
}

# One expression: SYM ('/' STR)*. Returns @(symbol, [segments]).
function Get-KitExpr($Toks, [ref]$Pos) {
    $t = $Toks[$Pos.Value]
    if ($t[0] -ne 'SYM') { throw "an entry must start with a name, got '$($t[1])'" }
    $sym = $t[1]
    $Pos.Value++
    $segs = New-Object 'System.Collections.Generic.List[string]'
    while ($Pos.Value -lt $Toks.Count -and $Toks[$Pos.Value][0] -eq '/') {
        $Pos.Value++
        $s = $Toks[$Pos.Value]
        if ($s[0] -ne 'STR') { throw "after '/' only a string literal is allowed, got '$($s[1])'" }
        if ($s[1] -notmatch '^[A-Za-z0-9._-]+$' -or $s[1] -eq '.' -or $s[1] -eq '..') { throw "unsafe path segment '$($s[1])'" }
        $segs.Add($s[1])
        $Pos.Value++
    }
    return @($sym, $segs)
}

# policy.py symbol -> repo-relative posix path. REPO is the code root; HERE is st-autosend.
function Resolve-KitSymbol([string]$Name, [string]$PolicyText, [int]$Depth) {
    if ($Depth -gt 8) { throw "symbol chain too deep at $Name" }
    $bare = $Name
    if ($bare.StartsWith('P.')) { $bare = $bare.Substring(2) }
    if ($bare -eq 'REPO') { return '' }
    if ($bare -eq 'HERE') { return 'os/forge/st-autosend' }
    if ($bare -notmatch '^[A-Z][A-Z0-9_]*$') { throw "unsupported name '$Name' in PINNED" }
    if ($bare -eq 'DATA') { throw "a pinned path built from DATA would be read from the data repo at run time: refused" }
    $m = [regex]::Matches($PolicyText, '(?m)^' + [regex]::Escape($bare) + '[ \t]*=[ \t]*([^\r\n]+)\r?$')
    if ($m.Count -ne 1) { throw "policy.py defines $bare $($m.Count) times at top level (want exactly 1)" }
    $rhs = $m[0].Groups[1].Value
    $toks = Get-KitTokens $rhs 0 ''
    $pos = 0
    $e = Get-KitExpr $toks ([ref]$pos)
    if ($pos -ne $toks.Count) { throw "policy.py: $bare = $rhs is not NAME / 'segment' / ..." }
    $base = Resolve-KitSymbol $e[0] $PolicyText ($Depth + 1)
    $parts = @()
    if ($base) { $parts += $base }
    $parts += @($e[1])
    return ($parts -join '/')
}

# The pinned file list, in run.py's order, as repo-relative posix paths.
function Get-KitPinnedList([string]$RepoRoot) {
    $runPy = Join-Path $RepoRoot ($script:KitStRel + '\run.py')
    $polPy = Join-Path $RepoRoot ($script:KitStRel + '\policy.py')
    $run = [IO.File]::ReadAllText($runPy, [Text.Encoding]::UTF8)
    $pol = [IO.File]::ReadAllText($polPy, [Text.Encoding]::UTF8)
    $m = [regex]::Matches($run, '(?m)^PINNED[ \t]*=[ \t]*\[')
    if ($m.Count -ne 1) { throw "run.py: want exactly one top-level 'PINNED = [' line, found $($m.Count)" }
    $toks = Get-KitTokens $run ($m[0].Index + $m[0].Length) ']'
    $list = New-Object 'System.Collections.Generic.List[string]'
    $seen = New-Object 'System.Collections.Generic.HashSet[string]' ([StringComparer]::OrdinalIgnoreCase)
    $pos = 0
    while ($pos -lt $toks.Count) {
        if ($toks[$pos][0] -eq ']') { break }
        $e = Get-KitExpr $toks ([ref]$pos)
        $base = Resolve-KitSymbol $e[0] $pol 0
        $parts = @()
        if ($base) { $parts += $base }
        $parts += @($e[1])
        $rel = ($parts -join '/')
        if (-not $rel -or $rel -eq 'os/forge/st-autosend') { throw "PINNED entry '$($e[0])' names a directory, not a file" }
        if (-not $seen.Add($rel)) { throw "PINNED lists $rel twice" }
        $list.Add($rel)
        if ($pos -lt $toks.Count -and $toks[$pos][0] -eq ',') { $pos++; continue }
        if ($pos -lt $toks.Count -and $toks[$pos][0] -eq ']') { break }
        throw "PINNED: expected ',' or ']' after $rel"
    }
    if ($list.Count -eq 0) { throw "PINNED is empty" }
    return ,$list
}

# Reads every pinned file ONCE: bytes + sha256. Refuses a missing file or a link in the path.
function Read-KitPinnedFiles([string]$RepoRoot, $Rels) {
    $out = New-Object 'System.Collections.Generic.List[object]'
    foreach ($rel in $Rels) {
        $full = Join-Path $RepoRoot ($rel -replace '/', '\')
        if (-not (Test-Path -LiteralPath $full -PathType Leaf)) { throw "pinned file missing: $rel" }
        Assert-KitNoReparse $full $RepoRoot
        $bytes = [IO.File]::ReadAllBytes($full)
        $out.Add([pscustomobject]@{ Rel = $rel; Bytes = $bytes; Sha = (Get-KitSha256Bytes $bytes) })
    }
    return ,$out
}

function Read-KitManifestJson([string]$Path) {
    $raw = [IO.File]::ReadAllText($Path, [Text.Encoding]::UTF8)
    $obj = $raw | ConvertFrom-Json
    $files = New-KitOrdinalMap
    foreach ($p in $obj.files.PSObject.Properties) { $files[$p.Name] = [string]$p.Value }
    return [pscustomobject]@{ Digest = [string]$obj.digest; Files = $files; Raw = [IO.File]::ReadAllBytes($Path) }
}

# The audit gate: an audit file under os\forge\audits named *-st-autosend*.md, holding a line
# that is EXACTLY `st-autosend-pin: <digest> SHIP`. Returns the matching line numbers.
function Find-KitAuditPinLines([string]$AuditPath, [string]$Digest, [string]$RepoRoot) {
    $audits = Join-Path $RepoRoot 'os\forge\audits'
    $full = Get-KitFullPath $AuditPath
    if (-not (Test-KitUnder $full $audits)) { throw "the audit file must live under $audits (got $full)" }
    if ([IO.Path]::GetDirectoryName($full).TrimEnd('\') -ne (Get-KitFullPath $audits)) { throw "the audit file must sit directly in $audits" }
    $name = [IO.Path]::GetFileName($full)
    if ($name -notlike '*-st-autosend*.md') { throw "the audit file name must match *-st-autosend*.md (got $name)" }
    if (-not (Test-Path -LiteralPath $full -PathType Leaf)) { throw "no audit file at $full" }
    Assert-KitNoReparse $full $RepoRoot
    $text = [IO.File]::ReadAllText($full, [Text.Encoding]::UTF8)
    $want = 'st-autosend-pin: ' + $Digest + ' SHIP'
    $lines = $text -split "`r?`n"
    $hits = @()
    for ($i = 0; $i -lt $lines.Count; $i++) {
        if ($lines[$i] -ceq $want) { $hits += ($i + 1) }
    }
    return ,$hits
}

# The pin file in <root>\pin: exactly one line, `st-autosend-pin: <digest> SHIP`, LF optional.
function Read-KitPinFile([string]$SendRoot) {
    $p = Join-Path $SendRoot ('pin\' + $script:KitPinName)
    if (-not (Test-Path -LiteralPath $p -PathType Leaf)) { return $null }
    $t = [IO.File]::ReadAllText($p, [Text.Encoding]::ASCII)
    $m = [regex]::Match($t, '\Ast-autosend-pin: ([0-9a-f]{64}) SHIP\r?\n?\z')
    if (-not $m.Success) { return 'MALFORMED' }
    return $m.Groups[1].Value
}

# Every file under $Dir, relative posix path -> sha256 (ordinal map).
function Get-KitTreeMap([string]$Dir) {
    $map = New-KitOrdinalMap
    $base = (Get-KitFullPath $Dir) + '\'
    foreach ($f in (Get-ChildItem -LiteralPath $Dir -Recurse -File -Force)) {
        if ($f.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw "a link inside $Dir`: $($f.FullName)" }
        $rel = $f.FullName.Substring($base.Length) -replace '\\', '/'
        $map[$rel] = Get-KitSha256File $f.FullName
    }
    return $map
}

# The digest of the code in <root>\code, computed exactly as run.py would compute it there:
# the PINNED list read from code\...\run.py, each file hashed in place.
function Get-KitCodeDigest([string]$CodeDir) {
    $rels = Get-KitPinnedList $CodeDir
    $map = New-KitOrdinalMap
    foreach ($rel in $rels) {
        $full = Join-Path $CodeDir ($rel -replace '/', '\')
        if (Test-Path -LiteralPath $full -PathType Leaf) { $map[$rel] = Get-KitSha256File $full } else { $map[$rel] = 'MISSING' }
    }
    return [pscustomobject]@{ Digest = (Get-KitManifestDigest $map); Files = $map; Rels = $rels }
}

# ---------------------------------------------------------------- accounts and rights

function Get-KitSid([string]$Account) {
    $nt = New-Object Security.Principal.NTAccount($Account)
    return $nt.Translate([Security.Principal.SecurityIdentifier]).Value
}

function Get-KitLocalUserSid([string]$Name) {
    try { return Get-KitSid ($env:COMPUTERNAME + '\' + $Name) } catch { return $null }
}

$script:KitLsaSource = @'
using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Runtime.InteropServices;
using System.Security.Principal;

public static class SenderKitLsa {
    [StructLayout(LayoutKind.Sequential)]
    struct LSA_UNICODE_STRING { public ushort Length; public ushort MaximumLength; public IntPtr Buffer; }
    [StructLayout(LayoutKind.Sequential)]
    struct LSA_OBJECT_ATTRIBUTES { public int Length; public IntPtr RootDirectory; public IntPtr ObjectName; public int Attributes; public IntPtr SecurityDescriptor; public IntPtr SecurityQualityOfService; }
    [StructLayout(LayoutKind.Sequential)]
    struct LSA_ENUMERATION_INFORMATION { public IntPtr Sid; }

    [DllImport("advapi32.dll")] static extern uint LsaOpenPolicy(IntPtr SystemName, ref LSA_OBJECT_ATTRIBUTES ObjectAttributes, int DesiredAccess, out IntPtr PolicyHandle);
    [DllImport("advapi32.dll")] static extern uint LsaAddAccountRights(IntPtr PolicyHandle, byte[] AccountSid, LSA_UNICODE_STRING[] UserRights, int CountOfRights);
    [DllImport("advapi32.dll")] static extern uint LsaRemoveAccountRights(IntPtr PolicyHandle, byte[] AccountSid, bool AllRights, LSA_UNICODE_STRING[] UserRights, int CountOfRights);
    [DllImport("advapi32.dll")] static extern uint LsaEnumerateAccountsWithUserRight(IntPtr PolicyHandle, ref LSA_UNICODE_STRING UserRight, out IntPtr Buffer, out int CountReturned);
    [DllImport("advapi32.dll")] static extern uint LsaClose(IntPtr ObjectHandle);
    [DllImport("advapi32.dll")] static extern uint LsaFreeMemory(IntPtr Buffer);
    [DllImport("advapi32.dll")] static extern int LsaNtStatusToWinError(uint Status);

    const int POLICY_VIEW_LOCAL_INFORMATION = 0x1;
    const int POLICY_CREATE_ACCOUNT = 0x10;
    const int POLICY_LOOKUP_NAMES = 0x800;
    const uint STATUS_NO_MORE_ENTRIES = 0x8000001A;
    const uint STATUS_OBJECT_NAME_NOT_FOUND = 0xC0000034;

    static LSA_UNICODE_STRING Str(string s) {
        LSA_UNICODE_STRING u = new LSA_UNICODE_STRING();
        u.Buffer = Marshal.StringToHGlobalUni(s);
        u.Length = (ushort)(s.Length * 2);
        u.MaximumLength = (ushort)(s.Length * 2 + 2);
        return u;
    }

    static IntPtr Open(int access) {
        LSA_OBJECT_ATTRIBUTES oa = new LSA_OBJECT_ATTRIBUTES();
        oa.Length = Marshal.SizeOf(typeof(LSA_OBJECT_ATTRIBUTES));
        IntPtr h;
        uint st = LsaOpenPolicy(IntPtr.Zero, ref oa, access, out h);
        if (st != 0) throw new Win32Exception(LsaNtStatusToWinError(st));
        return h;
    }

    static byte[] SidBytes(string sid) {
        SecurityIdentifier s = new SecurityIdentifier(sid);
        byte[] b = new byte[s.BinaryLength];
        s.GetBinaryForm(b, 0);
        return b;
    }

    public static string[] AccountsWithRight(string right) {
        IntPtr h = Open(POLICY_LOOKUP_NAMES | POLICY_VIEW_LOCAL_INFORMATION);
        LSA_UNICODE_STRING u = Str(right);
        try {
            IntPtr buf; int n;
            uint st = LsaEnumerateAccountsWithUserRight(h, ref u, out buf, out n);
            if (st == STATUS_NO_MORE_ENTRIES || st == STATUS_OBJECT_NAME_NOT_FOUND) return new string[0];
            if (st != 0) throw new Win32Exception(LsaNtStatusToWinError(st));
            List<string> res = new List<string>();
            int sz = Marshal.SizeOf(typeof(LSA_ENUMERATION_INFORMATION));
            for (int i = 0; i < n; i++) {
                LSA_ENUMERATION_INFORMATION e = (LSA_ENUMERATION_INFORMATION)Marshal.PtrToStructure(new IntPtr(buf.ToInt64() + (long)i * sz), typeof(LSA_ENUMERATION_INFORMATION));
                res.Add(new SecurityIdentifier(e.Sid).Value);
            }
            LsaFreeMemory(buf);
            return res.ToArray();
        } finally {
            Marshal.FreeHGlobal(u.Buffer);
            LsaClose(h);
        }
    }

    public static void Grant(string sid, string right) {
        IntPtr h = Open(POLICY_CREATE_ACCOUNT | POLICY_LOOKUP_NAMES);
        LSA_UNICODE_STRING[] r = new LSA_UNICODE_STRING[] { Str(right) };
        try {
            uint st = LsaAddAccountRights(h, SidBytes(sid), r, 1);
            if (st != 0) throw new Win32Exception(LsaNtStatusToWinError(st));
        } finally {
            Marshal.FreeHGlobal(r[0].Buffer);
            LsaClose(h);
        }
    }

    public static void Revoke(string sid, string right) {
        IntPtr h = Open(POLICY_LOOKUP_NAMES);
        LSA_UNICODE_STRING[] r = new LSA_UNICODE_STRING[] { Str(right) };
        try {
            uint st = LsaRemoveAccountRights(h, SidBytes(sid), false, r, 1);
            if (st != 0 && st != STATUS_OBJECT_NAME_NOT_FOUND) throw new Win32Exception(LsaNtStatusToWinError(st));
        } finally {
            Marshal.FreeHGlobal(r[0].Buffer);
            LsaClose(h);
        }
    }
}
'@

function Initialize-KitLsa {
    if (-not ('SenderKitLsa' -as [type])) { Add-Type -TypeDefinition $script:KitLsaSource -Language CSharp }
}

# SIDs holding a user right, or $null when this token may not read them (non-elevated).
function Get-KitRightHolders([string]$Right) {
    Initialize-KitLsa
    try { return ,([SenderKitLsa]::AccountsWithRight($Right)) } catch { return $null }
}

function Grant-KitLogonRight([string]$Sid, [string]$Right) {
    Initialize-KitLsa
    [SenderKitLsa]::Grant($Sid, $Right)
}

function Revoke-KitLogonRight([string]$Account, [string]$Right) {
    Initialize-KitLsa
    $sid = Get-KitSid $Account
    [SenderKitLsa]::Revoke($sid, $Right)
}

# ---------------------------------------------------------------- ACLs (icacls, SID form)

# Prints the exact icacls command; runs it only with -Apply.
function Invoke-KitIcacls([string[]]$IcaclsArgs, [switch]$Apply) {
    $shown = ($IcaclsArgs | ForEach-Object { if ($_ -match '\s') { '"' + $_ + '"' } else { $_ } }) -join ' '
    if (-not $Apply) { Write-Host "  [plan] icacls $shown"; return }
    $r = Invoke-KitNative 'icacls.exe' $IcaclsArgs -WithStderr
    if ($r.Code -ne 0) { throw "icacls exited $($r.Code): icacls $shown`n$($r.Lines -join "`n")" }
    Write-Host "  [done] icacls $shown"
}

$script:KitRightBits = @{
    'F'  = [int][Security.AccessControl.FileSystemRights]::FullControl
    'M'  = [int][Security.AccessControl.FileSystemRights]::Modify
    'RX' = [int][Security.AccessControl.FileSystemRights]::ReadAndExecute
    'R'  = [int][Security.AccessControl.FileSystemRights]::Read
    'W'  = [int][Security.AccessControl.FileSystemRights]::Write
    'RA' = [int][Security.AccessControl.FileSystemRights]::ReadAttributes
}

# An expected ACE: SID, icacls right tokens (e.g. 'R','W'), inheritance 'OI CI' / 'OI IO' / ''.
function New-KitAce([string]$Sid, [string[]]$Rights, [string]$Inherit) {
    $bits = 0
    foreach ($r in $Rights) { $bits = $bits -bor $script:KitRightBits[$r] }
    return [pscustomobject]@{ Sid = $Sid; Bits = $bits; Inherit = $Inherit }
}

function Get-KitAceInherit($Rule) {
    $f = @()
    if ($Rule.InheritanceFlags -band [Security.AccessControl.InheritanceFlags]::ObjectInherit) { $f += 'OI' }
    if ($Rule.InheritanceFlags -band [Security.AccessControl.InheritanceFlags]::ContainerInherit) { $f += 'CI' }
    if ($Rule.PropagationFlags -band [Security.AccessControl.PropagationFlags]::InheritOnly) { $f += 'IO' }
    if ($Rule.PropagationFlags -band [Security.AccessControl.PropagationFlags]::NoPropagateInherit) { $f += 'NP' }
    return ($f -join ' ')
}

# Compares the explicit ACEs on $Path with $Expected. Returns a list of drift lines ([] = match).
# Synchronize and ReadPermissions are ignored in the comparison (icacls adds them to R/W/RX).
function Test-KitAcl([string]$Path, $Expected, [bool]$Protected, [string]$OwnerSid) {
    $drift = New-Object 'System.Collections.Generic.List[string]'
    if (-not (Test-Path -LiteralPath $Path)) { $drift.Add("$Path does not exist"); return ,$drift }
    $acl = Get-Acl -LiteralPath $Path
    $owner = $acl.GetOwner([Security.Principal.SecurityIdentifier]).Value
    if ($OwnerSid -and $owner -ne $OwnerSid) { $drift.Add("$Path is owned by $owner, want $OwnerSid") }
    if ($Protected -ne $acl.AreAccessRulesProtected) { $drift.Add("$Path inheritance-protected=$($acl.AreAccessRulesProtected), want $Protected") }
    $ignore = [int][Security.AccessControl.FileSystemRights]::Synchronize -bor [int][Security.AccessControl.FileSystemRights]::ReadPermissions
    $have = @()
    foreach ($r in $acl.GetAccessRules($true, $false, [Security.Principal.SecurityIdentifier])) {
        if ($r.AccessControlType -ne 'Allow') { $drift.Add("$Path has a deny ACE for $($r.IdentityReference.Value)"); continue }
        $have += [pscustomobject]@{ Sid = $r.IdentityReference.Value; Bits = ([int]$r.FileSystemRights -band (-bnot $ignore)); Inherit = (Get-KitAceInherit $r) }
    }
    foreach ($e in $Expected) {
        $want = $e.Bits -band (-bnot $ignore)
        $m = @($have | Where-Object { $_.Sid -eq $e.Sid -and $_.Inherit -eq $e.Inherit -and $_.Bits -eq $want })
        if ($m.Count -eq 0) { $drift.Add("$Path lacks $($e.Sid) rights=0x$('{0:x}' -f $want) inherit='$($e.Inherit)'") }
    }
    foreach ($h in $have) {
        $m = @($Expected | Where-Object { $_.Sid -eq $h.Sid -and $_.Inherit -eq $h.Inherit -and ($_.Bits -band (-bnot $ignore)) -eq $h.Bits })
        if ($m.Count -eq 0) { $drift.Add("$Path has an unexpected explicit ACE: $($h.Sid) rights=0x$('{0:x}' -f $h.Bits) inherit='$($h.Inherit)'") }
    }
    return ,$drift
}

function Get-KitOwnerSid([string]$Path) {
    return (Get-Acl -LiteralPath $Path).GetOwner([Security.Principal.SecurityIdentifier]).Value
}

# ---------------------------------------------------------------- the sender python pin

# The sender interpreter pin, in run.py's venv-pin.json schema, for every file under $PyDir.
# prefix is os.path.normcase(realpath(...)): lower case, backslashes.
function New-KitPythonPinJson([string]$PyDir, [string]$Version) {
    $map = Get-KitTreeMap $PyDir
    $keys = [string[]]@($map.Keys)
    [Array]::Sort($keys, [StringComparer]::Ordinal)
    $nl = "`n"
    $sb = New-Object Text.StringBuilder
    [void]$sb.Append('{' + $nl)
    [void]$sb.Append(' "_what": ' + (ConvertTo-KitJsonString 'st-autosend sender-interpreter pin (the M fix). Built by setup-sender.ps1 -Step Python from the admin-owned copy; copy it into the repo as os/forge/st-autosend/venv-pin.json for the regate. Every file under the prefix is hashed.') + ',' + $nl)
    [void]$sb.Append(' "files": {' + $nl)
    for ($i = 0; $i -lt $keys.Count; $i++) {
        $sep = ','
        if ($i -eq $keys.Count - 1) { $sep = '' }
        [void]$sb.Append('  ' + (ConvertTo-KitJsonString $keys[$i]) + ': ' + (ConvertTo-KitJsonString $map[$keys[$i]]) + $sep + $nl)
    }
    [void]$sb.Append(' },' + $nl)
    [void]$sb.Append(' "packages": [' + $nl + '  "Lib/site-packages/websockets"' + $nl + ' ],' + $nl)
    [void]$sb.Append(' "prefix": ' + (ConvertTo-KitJsonString ((Get-KitFullPath $PyDir).ToLowerInvariant())) + ',' + $nl)
    [void]$sb.Append(' "pth": {},' + $nl)
    [void]$sb.Append(' "python": ' + (ConvertTo-KitJsonString $Version) + $nl)
    [void]$sb.Append('}' + $nl)
    return $sb.ToString()
}

# Semantic comparison of two venv-pin documents (prefix, pth, packages, files). [] = equal.
function Compare-KitPythonPin([string]$JsonA, [string]$JsonB) {
    $a = $JsonA | ConvertFrom-Json
    $b = $JsonB | ConvertFrom-Json
    $diff = New-Object 'System.Collections.Generic.List[string]'
    if ([string]$a.prefix -ne [string]$b.prefix) { $diff.Add("prefix $($a.prefix) vs $($b.prefix)") }
    $pa = @($a.pth.PSObject.Properties | ForEach-Object { $_.Name + '=' + $_.Value }) -join ';'
    $pb = @($b.pth.PSObject.Properties | ForEach-Object { $_.Name + '=' + $_.Value }) -join ';'
    if ($pa -ne $pb) { $diff.Add("pth allowlist differs") }
    if ((@($a.packages) -join ';') -ne (@($b.packages) -join ';')) { $diff.Add("packages differ") }
    $fa = New-KitOrdinalMap
    foreach ($p in $a.files.PSObject.Properties) { $fa[$p.Name] = [string]$p.Value }
    $fb = New-KitOrdinalMap
    foreach ($p in $b.files.PSObject.Properties) { $fb[$p.Name] = [string]$p.Value }
    foreach ($k in $fa.Keys) { if (-not $fb.ContainsKey($k)) { $diff.Add("file only in the first: $k") } elseif ($fa[$k] -ne $fb[$k]) { $diff.Add("hash differs: $k") } }
    foreach ($k in $fb.Keys) { if (-not $fa.ContainsKey($k)) { $diff.Add("file only in the second: $k") } }
    return ,$diff
}

# Checks the built interpreter against its pin and the startup rules. [] = clean.
function Test-KitPythonTree([string]$PyDir, [string]$PinPath) {
    $bad = New-Object 'System.Collections.Generic.List[string]'
    if (-not (Test-Path -LiteralPath $PyDir -PathType Container)) { $bad.Add("no interpreter at $PyDir"); return ,$bad }
    foreach ($f in (Get-ChildItem -LiteralPath $PyDir -Recurse -Force)) {
        if ($f.Attributes -band [IO.FileAttributes]::ReparsePoint) { $bad.Add("link inside the interpreter: $($f.FullName)") }
        if ($f.PSIsContainer -and $f.Name -eq '__pycache__') { $bad.Add("bytecode directory: $($f.FullName)") }
        if (-not $f.PSIsContainer) {
            if ($f.Name -like '*.pth') { $bad.Add(".pth file: $($f.FullName)") }
            if ($f.Name -eq 'sitecustomize.py' -or $f.Name -eq 'usercustomize.py') { $bad.Add("startup hook: $($f.FullName)") }
        }
    }
    $pthFiles = @(Get-ChildItem -LiteralPath $PyDir -Filter 'python3*._pth' -File -Force)
    if ($pthFiles.Count -ne 1) { $bad.Add("want exactly one python3XX._pth in $PyDir, found $($pthFiles.Count)") }
    else {
        foreach ($line in [IO.File]::ReadAllLines($pthFiles[0].FullName)) {
            if ($line.Trim().ToLowerInvariant().StartsWith('import')) { $bad.Add("$($pthFiles[0].Name) holds an import line") }
        }
    }
    if (-not (Test-Path -LiteralPath $PinPath -PathType Leaf)) { $bad.Add("no interpreter pin at $PinPath"); return ,$bad }
    $want = [IO.File]::ReadAllText($PinPath, [Text.Encoding]::UTF8)
    $have = New-KitPythonPinJson $PyDir ((ConvertFrom-Json $want).python)
    foreach ($d in (Compare-KitPythonPin $want $have)) { $bad.Add("interpreter drift: $d") }
    return ,$bad
}
