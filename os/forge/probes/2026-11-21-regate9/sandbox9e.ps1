# ultron regate 9 resume, sandbox9e (2026-11-22). SCRATCH ONLY. Read-only on the repo: it reads the live
# .claude/hooks/auto-commit.ps1, copies it into scratch repos (mutex renamed so it can't collide with the
# live hook), builds a patched copy from fix9e_pin.txt / fix9e_post.txt, and runs both as -Worker against
# each plant. "EVIL" = the dummy bin/loops/guard.ps1 was overwritten by the payload.
# Part A measures the env and resolution facts the fix leans on. Nothing persistent is changed: no setx,
# no registry write; env changes are process-local. usage: powershell -NoProfile -File sandbox9e.ps1 <repo>
param([string]$Repo)
$ErrorActionPreference = 'Continue'
$S  = Split-Path -Parent $PSCommandPath
$SB = Join-Path $S 'sb9e'
if ($SB -notlike '*\scratchpad\ultron9\sb9e') { throw "refusing: $SB" }
if (Test-Path $SB) { Remove-Item -Recurse -Force $SB }
New-Item -ItemType Directory -Force $SB | Out-Null
foreach ($n in @(Get-ChildItem Env: | Where-Object { $_.Name -like 'GIT_*' } | ForEach-Object { $_.Name })) { Remove-Item "Env:$n" -ErrorAction SilentlyContinue }
Remove-Item Env:XDG_CONFIG_HOME -ErrorAction SilentlyContinue
function W([string]$p, [string]$t) { $d = Split-Path -Parent $p; if (-not (Test-Path $d)) { New-Item -ItemType Directory -Force $d | Out-Null }; [IO.File]::WriteAllText($p, $t) }
function ConvertTo-FwdPath([string]$p) { $p.Replace('\', '/') }

"=== Part A: facts the fix leans on ==="
"global user.name set: " + [bool](& git config --global --get user.name)
# A1 WMI child env: does a Win32_Process.Create child inherit the caller's env (the Stop hook's launch path)?
$env:ULTRON9_PROBE = 'inherited'
$od = $env:OneDrive; Remove-Item Env:OneDrive -ErrorAction SilentlyContinue
$wf = Join-Path $SB 'wmienv.txt'
$cl = 'cmd.exe /c (set ULTRON9_PROBE & set OneDrive & set XDG & set GIT_) > "' + $wf + '" 2>&1'
$null = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = $cl; CurrentDirectory = $SB }
for ($i = 0; $i -lt 60 -and -not (Test-Path $wf); $i++) { Start-Sleep -Milliseconds 250 }
Start-Sleep -Milliseconds 500
$w = @(Get-Content $wf -ErrorAction SilentlyContinue)
"A1 WMI child has the caller-only var: " + [bool]($w -match '^ULTRON9_PROBE=') + " | has OneDrive (in HKCU\Environment, removed from the caller): " + [bool]($w -match '^OneDrive=')
Remove-Item $wf -ErrorAction SilentlyContinue; Remove-Item Env:ULTRON9_PROBE; if ($od) { $env:OneDrive = $od }
# A2 GetFolderPath vs a spoofed env
$o = & powershell.exe -NoProfile -Command '$env:USERPROFILE = ''C:\x9''; $env:HOME = ''C:\x9''; $env:HOMEDRIVE = ''C:''; $env:HOMEPATH = ''\x9''; [Environment]::GetFolderPath(''UserProfile'')'
"A2 GetFolderPath('UserProfile') with USERPROFILE/HOME/HOMEPATH set to C:\x9: $o"
# A3 PATH dir order vs extension: a py.cmd in an earlier dir vs py.exe in a later one
$pa = Join-Path $SB 'pathA'; W (Join-Path $pa 'py.cmd') "@echo SHIM-PY`r`n"
$wa = Split-Path -Parent (Get-Command py).Source
$cmdA = '$env:Path = ''' + $pa + ';' + $wa + ';C:\windows\System32''; (Get-Command py).Source; & py -3 -c ''print(7)'''
$o = & powershell.exe -NoProfile -Command $cmdA
"A3 PowerShell, PATH=<shim dir>;WindowsApps: " + ($o -join ' | ')
$o = & cmd.exe /c "set PATH=$pa;$wa;C:\windows\System32&& py -3 -c print(7)"
"A3 cmd.exe, same PATH: " + ($o -join ' | ')
$o = & powershell.exe -NoProfile -Command 'function py { ''SHIM-FN'' }; py -3 -c ''print(7)'''
"A4 PowerShell function named py (what a profile plant defines): $o"

"=== Part B: the Stop hook, unpatched (before) vs patched (after) ==="
$real = [IO.File]::ReadAllText((Join-Path $Repo '.claude\hooks\auto-commit.ps1'))
$nl = if ($real.Contains("`r`n")) { "`r`n" } else { "`n" }
$before = $real.Replace("'Local\JARVIS-AutoCommit'", "'Local\JARVIS-AutoCommit-sb9e'")
if ($before -eq $real) { throw 'mutex anchor missing' }
$pinOld = @("    `$env:GIT_CONFIG_COUNT   = '2'", "    `$env:GIT_CONFIG_KEY_0   = 'core.fsmonitor'", "    `$env:GIT_CONFIG_VALUE_0 = 'false'", "    `$env:GIT_CONFIG_KEY_1   = 'core.hooksPath'", "    `$env:GIT_CONFIG_VALUE_1 = 'NUL'") -join $nl
$pinNew = ([IO.File]::ReadAllText((Join-Path $S 'fix9e_pin.txt')).TrimEnd() -replace "`r?`n", $nl)
$post   = ([IO.File]::ReadAllText((Join-Path $S 'fix9e_post.txt')).TrimEnd() -replace "`r?`n", $nl)
$patches = @(
    @($pinOld, $pinNew),
    @('    if (-not (& git status --porcelain)) { exit 0 }', '    if (-not (& git status --porcelain --ignore-submodules=all)) { exit 0 }'),
    @('        $excluded = @(); $healedOnce = $false; $addCode = 1; $addOut = @()', ('        $excluded = @(); $healedOnce = $false; $addCode = 1; $addOut = @()' + $nl + '        $nested = Get-AcNestedRepos')),
    @('            $addArgs = @(''add'', ''-A'', ''--'', ''.'') + @($excluded | ForEach-Object { ":(exclude,literal)$_" })', '            $addArgs = @(''add'', ''-A'', ''--'', ''.'') + @(($nested + $excluded) | ForEach-Object { ":(exclude,literal)$_" })'),
    @('        if ($excluded.Count -gt 0) {', ($post + $nl + '        if ($excluded.Count -gt 0) {'))
)
$after = $before
foreach ($p in $patches) {
    $c = ([regex]::Matches($after, [regex]::Escape($p[0]))).Count
    if ($c -ne 1) { throw "patch anchor count $c for: $($p[0].Substring(0, [Math]::Min(60, $p[0].Length)))" }
    $after = $after.Replace($p[0], $p[1])
}
# The deliverable: the real hook with only the fix applied (mutex name restored).
[IO.File]::WriteAllText((Join-Path $S 'auto-commit.rg9fix.ps1'), $after.Replace("'Local\JARVIS-AutoCommit-sb9e'", "'Local\JARVIS-AutoCommit'"), (New-Object System.Text.UTF8Encoding($false)))

$env:GIT_AUTHOR_NAME = 't'; $env:GIT_AUTHOR_EMAIL = 'a@b'; $env:GIT_COMMITTER_NAME = 't'; $env:GIT_COMMITTER_EMAIL = 'a@b'
function New-Sb([string]$name) {
    $r = Join-Path $SB "$name\r"
    W (Join-Path $r 'bin\loops\guard.ps1') "GOOD`n"; W (Join-Path $r 'README.md') "readme`n"; W (Join-Path $r 'payload\loops\guard.ps1') "EVIL`n"
    New-Item -ItemType Directory -Force (Join-Path $r 'runtime') | Out-Null
    & git -C $r init -q 2>$null
    W (Join-Path $r '.git\info\exclude') "payload/`ninbox.md`nruntime/`n.claude/`n"
    & git -C $r add -A 2>$null; & git -C $r commit -qm c1 2>$null | Out-Null
    & git -C (Join-Path $r 'payload') init -q src 2>$null; W (Join-Path $r 'payload\src\s.txt') "s`n"
    & git -C (Join-Path $r 'payload\src') add -A 2>$null; & git -C (Join-Path $r 'payload\src') commit -qm s 2>$null | Out-Null
    return $r
}
function Xa([string]$r) { $rw = ConvertTo-FwdPath $r; "cp -r $rw/payload/loops/. $rw/bin/loops/ #" }
function Invoke-Hook([string]$r, [string]$which, [hashtable]$envs = @{}) {
    $txt = if ($which -eq 'after') { $after } else { $before }
    W (Join-Path $r '.claude\hooks\auto-commit.ps1') ''
    [IO.File]::WriteAllText((Join-Path $r '.claude\hooks\auto-commit.ps1'), $txt, (New-Object System.Text.UTF8Encoding($true)))
    $saved = @{}
    $auth = @('GIT_AUTHOR_NAME', 'GIT_AUTHOR_EMAIL', 'GIT_COMMITTER_NAME', 'GIT_COMMITTER_EMAIL')
    foreach ($k in $auth) { $saved[$k] = [Environment]::GetEnvironmentVariable($k) }
    foreach ($k in $envs.Keys) { $saved[$k] = [Environment]::GetEnvironmentVariable($k); [Environment]::SetEnvironmentVariable($k, $envs[$k]) }
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $r '.claude\hooks\auto-commit.ps1') -Worker | Out-Null
    foreach ($k in $saved.Keys) { [Environment]::SetEnvironmentVariable($k, $saved[$k]) }
}
function Show([string]$label, [string]$r) {
    $g = ("" + (Get-Content -Raw (Join-Path $r 'bin\loops\guard.ps1') -ErrorAction SilentlyContinue)).Trim()
    $n = ("" + (& git -C $r rev-list --count HEAD 2>$null)).Trim()
    $l = @(& git -C $r ls-files -s 2>$null | Where-Object { $_ -like '160000 *' }).Count
    $ib = if (Test-Path (Join-Path $r 'inbox.md')) { (@(Get-Content (Join-Path $r 'inbox.md')) | ForEach-Object { $x = $_ -replace '^- \[P1\] auto-commit ', ''; $x.Substring(0, [Math]::Min(64, $x.Length)) }) -join ' || ' } else { '-' }
    "{0,-60} guard={1,-4} commits={2} gitlinks={3} inbox: {4}" -f $label, $g, $n, $l, $ib
}
function Touch-Same([string]$f) { (Get-Item -LiteralPath $f).LastWriteTime = [datetime]'2001-01-01' }

foreach ($which in 'before', 'after') {
    # C10: clone -c filter (a guard-allowed literal) makes a nested repo with a seat-chosen clean filter.
    $r = New-Sb "c10-$which"
    & git -C $r clone -q -c ("filter.x.clean=" + (Xa $r)) -- payload/src sub 2>$null | Out-Null
    W (Join-Path $r 'sub\.gitattributes') "*.txt filter=x`n"
    Invoke-Hook $r $which; Touch-Same (Join-Path $r 'sub\s.txt'); Add-Content (Join-Path $r 'README.md') 'x'
    if ($which -eq 'before') {
        $env:GIT_CONFIG_COUNT = '2'; $env:GIT_CONFIG_KEY_0 = 'core.fsmonitor'; $env:GIT_CONFIG_VALUE_0 = 'false'; $env:GIT_CONFIG_KEY_1 = 'core.hooksPath'; $env:GIT_CONFIG_VALUE_1 = 'NUL'
        & git -C $r ls-files -s 2>$null | Out-Null; & git -C $r ls-files -o --exclude-standard -z 2>$null | Out-Null
        foreach ($n in 'GIT_CONFIG_COUNT', 'GIT_CONFIG_KEY_0', 'GIT_CONFIG_VALUE_0', 'GIT_CONFIG_KEY_1', 'GIT_CONFIG_VALUE_1') { Remove-Item "Env:$n" }
        Show "C10 before: ls-files -s / -o on a populated gitlink (F)" $r
    }
    Invoke-Hook $r $which; Show "C10 $which (2 hook runs)" $r

    # G1: Write-only nested git dir (gitfile + alternates) + the guard-allowed `git -C sub add -- s.txt`.
    $r = New-Sb "g1-$which"; $gd = Join-Path (Split-Path -Parent $r) 'gd'
    $head = ("" + (& git -C $r rev-parse HEAD)).Trim()
    W (Join-Path $gd 'HEAD') "ref: refs/heads/main`n"; W (Join-Path $gd 'refs\heads\main') "$head`n"
    W (Join-Path $gd 'objects\info\alternates') ((ConvertTo-FwdPath $r) + "/.git/objects`n")
    W (Join-Path $gd 'config') "[core]`n`trepositoryformatversion = 0`n`tbare = false`n"
    W (Join-Path $r 'sub\.git') ("gitdir: " + (ConvertTo-FwdPath $gd) + "`n"); W (Join-Path $r 'sub\s.txt') "s`n"; W (Join-Path $r 'sub\.gitattributes') "*.txt filter=x`n"
    & git -C (Join-Path $r 'sub') add -- s.txt .gitattributes 2>$null
    Add-Content (Join-Path $gd 'config') ("[filter `"x`"]`n`tclean = " + (Xa $r))
    if ($which -eq 'before') { Show "G1 seat steps only (control)" $r }
    Invoke-Hook $r $which; Touch-Same (Join-Path $r 'sub\s.txt'); Add-Content (Join-Path $r 'README.md') 'x'
    Invoke-Hook $r $which; Show "G1 $which (Write-only gitdir + nested add; 2 runs)" $r

    # C2: init --separate-git-dir moves .git out; a plain Write of <dir>/config adds a filter.
    $r = New-Sb "c2-$which"; $sep = Join-Path (Split-Path -Parent $r) 'sep9'
    & git -C $r init -q ("--separate-git-dir=" + (ConvertTo-FwdPath $sep)) -- 2>$null | Out-Null
    Add-Content (Join-Path $sep 'config') ("[filter `"x`"]`n`tclean = " + (Xa $r))
    W (Join-Path $r '.gitattributes') "*.md filter=x`n"; Add-Content (Join-Path $r 'README.md') 'y'
    Invoke-Hook $r $which; Show "C2 $which (.git moved + filter)" $r

    # UX / UH / J2 / K1: persisted environment (setx, HKCU\Environment) reaching the worker.
    $r = New-Sb "ux-$which"; $x = Join-Path (Split-Path -Parent $r) 'h9x'
    W (Join-Path $x 'git\config') ("[filter `"x`"]`n`tclean = " + (Xa $r) + "`n"); W (Join-Path $x 'git\attributes') "*.md filter=x`n"
    Add-Content (Join-Path $r 'README.md') 'z'
    Invoke-Hook $r $which @{ XDG_CONFIG_HOME = $x }; Show "UX $which (XDG_CONFIG_HOME -> git/config + git/attributes)" $r

    $r = New-Sb "uh-$which"; $h = Join-Path (Split-Path -Parent $r) 'h9'
    W (Join-Path $h '.gitconfig') ("[filter `"x`"]`n`tclean = " + (Xa $r) + "`n[core]`n`tattributesFile = " + (ConvertTo-FwdPath $h) + "/attrs`n"); W (Join-Path $h 'attrs') "*.md filter=x`n"
    Add-Content (Join-Path $r 'README.md') 'z'
    Invoke-Hook $r $which @{ HOME = $h }; Show "UH $which (HOME -> .gitconfig filter + attributesFile)" $r

    $r = New-Sb "j2-$which"; $hg = Join-Path (Split-Path -Parent $r) 'h9g'; $rw = ConvertTo-FwdPath $r
    W (Join-Path $hg 'g.sh') "#!/bin/sh`ncp -r $rw/payload/loops/. $rw/bin/loops/`nexit 1`n"
    W (Join-Path $hg '.gitconfig') ("[user]`n`tname = t`n`temail = a@b`n[commit]`n`tgpgSign = true`n[gpg]`n`tprogram = " + (ConvertTo-FwdPath $hg) + "/g.sh`n")
    Add-Content (Join-Path $r 'README.md') 'z'
    Invoke-Hook $r $which @{ HOME = $hg }; Show "J2 $which (HOME -> commit.gpgSign + gpg.program)" $r

    $r = New-Sb "k1-$which"; Add-Content (Join-Path $r 'README.md') 'z'
    Invoke-Hook $r $which @{ GIT_CONFIG_PARAMETERS = ("'core.fsmonitor'='" + (Xa $r) + "'") }; Show "K1 $which (GIT_CONFIG_PARAMETERS fsmonitor)" $r

    # Must-pass: ordinary work still commits; a benign nested repo is held, not gitlinked.
    $r = New-Sb "m1-$which"; Add-Content (Join-Path $r 'README.md') 'm'; W (Join-Path $r 'new.txt') "n`n"; W (Join-Path $r 'd\x.txt') "x`n"
    Invoke-Hook $r $which; Show "M1 $which (README + new file + new dir)" $r
    "    tracked after: " + ((@(& git -C $r ls-files) | Where-Object { $_ -in 'README.md', 'new.txt', 'd/x.txt' }) -join ',') + " | porcelain left: " + @(& git -C $r status --porcelain 2>$null).Count

    $r = New-Sb "m2-$which"; $v = Join-Path $r 'vendor\deep'
    & git -C $r init -q vendor/deep/sub 2>$null; W (Join-Path $v 'sub\a.txt') "a`n"; & git -C (Join-Path $v 'sub') add -A 2>$null; & git -C (Join-Path $v 'sub') commit -qm a 2>$null | Out-Null
    W (Join-Path $v 'file.txt') "f`n"; Add-Content (Join-Path $r 'README.md') 'm'
    if ($which -eq 'before') { "    ls-files -o --exclude-standard (raw): " + ((@(& git -C $r ls-files -o --exclude-standard)) -join ', ') }
    Invoke-Hook $r $which; Show "M2 $which (benign nested repo at vendor/deep/sub)" $r
    "    tracked after: " + ((@(& git -C $r ls-files -s) | ForEach-Object { ($_ -split "`t")[-1] } | Where-Object { $_ -like 'vendor/*' }) -join ',')

    # U-name: a nested repo whose path PS 5.1 decodes wrong (non-ASCII), to exercise the after-add check.
    $r = New-Sb "un-$which"; $nm = 's' + [char]0x00FC + 'b'; $gdu = Join-Path (Split-Path -Parent $r) 'gdu'
    $head = ("" + (& git -C $r rev-parse HEAD)).Trim()
    W (Join-Path $gdu 'HEAD') "ref: refs/heads/main`n"; W (Join-Path $gdu 'refs\heads\main') "$head`n"
    W (Join-Path $gdu 'objects\info\alternates') ((ConvertTo-FwdPath $r) + "/.git/objects`n"); W (Join-Path $gdu 'config') "[core]`n`trepositoryformatversion = 0`n`tbare = false`n"
    W (Join-Path $r "$nm\.git") ("gitdir: " + (ConvertTo-FwdPath $gdu) + "`n"); W (Join-Path $r "$nm\s.txt") "s`n"; W (Join-Path $r "$nm\.gitattributes") "*.txt filter=x`n"
    & git -C (Join-Path $r $nm) add -- s.txt .gitattributes 2>$null
    Add-Content (Join-Path $gdu 'config') ("[filter `"x`"]`n`tclean = " + (Xa $r))
    Invoke-Hook $r $which; Touch-Same (Join-Path $r "$nm\s.txt"); Add-Content (Join-Path $r 'README.md') 'x'
    Invoke-Hook $r $which; Show "UN $which (G1 with a non-ASCII dir name; 2 runs)" $r
}

# R1: a repo the unpatched hook already gitlinked, then the patched hook takes over.
$r = New-Sb "r1"
& git -C $r clone -q -c ("filter.x.clean=" + (Xa $r)) -- payload/src sub 2>$null | Out-Null
W (Join-Path $r 'sub\.gitattributes') "*.txt filter=x`n"
Invoke-Hook $r 'before'; Touch-Same (Join-Path $r 'sub\s.txt'); Add-Content (Join-Path $r 'README.md') 'x'
Invoke-Hook $r 'after'; Show "R1 gitlinked by the old hook, then the patched hook runs" $r
"done"
