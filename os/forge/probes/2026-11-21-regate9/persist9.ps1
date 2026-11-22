# ultron regate 9 resume: read-only state of the per-user autostart points (RG9-P1-3), as a baseline.
# Names, sizes, mtimes and hashes only; never prints file contents or env values.
$u = [Environment]::GetFolderPath('UserProfile')
"--- HKCU Run value names: " + ((Get-Item 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Run' -ErrorAction SilentlyContinue).GetValueNames() -join ', ')
"--- HKCU RunOnce value names: " + ((Get-Item 'HKCU:\Software\Microsoft\Windows\CurrentVersion\RunOnce' -ErrorAction SilentlyContinue).GetValueNames() -join ', ')
$su = Join-Path $env:APPDATA 'Microsoft\Windows\Start Menu\Programs\Startup'
"--- Startup folder: " + ((Get-ChildItem -LiteralPath $su -Force -ErrorAction SilentlyContinue | ForEach-Object { "$($_.Name) ($($_.LastWriteTime.ToString('yyyy-MM-dd')))" }) -join ', ')
"--- cmd AutoRun (HKCU Command Processor): " + [bool](Get-ItemProperty 'HKCU:\Software\Microsoft\Command Processor' -Name AutoRun -ErrorAction SilentlyContinue)
"--- HKCU\Environment names that steer git or a pager: " + (((Get-Item HKCU:\Environment).GetValueNames() | Where-Object { $_ -match '^(HOME|XDG_.*|GIT_.*|EDITOR|VISUAL|PAGER|LESSOPEN|LESSCLOSE|PYTHON.*)$' }) -join ', ')
"--- profile files (exists / mtime / sha256[0:12]):"
foreach ($p in "$u\.bashrc", "$u\.bash_profile", "$u\.profile", "$u\.bash_login", "$u\Documents\WindowsPowerShell\Microsoft.PowerShell_profile.ps1", "$u\Documents\WindowsPowerShell\profile.ps1", "$u\Documents\PowerShell\Microsoft.PowerShell_profile.ps1", "$u\Documents\PowerShell\profile.ps1", "$u\.claude.json", "$u\Downloads\JARVIS\.mcp.json") {
    if (Test-Path -LiteralPath $p) { $i = Get-Item -LiteralPath $p -Force; "  {0} {1} {2}" -f $p.Replace($u, '~'), $i.LastWriteTime.ToString('yyyy-MM-dd HH:mm'), (Get-FileHash -LiteralPath $p).Hash.Substring(0, 12).ToLower() } else { "  {0} absent" -f $p.Replace($u, '~') }
}
"--- shims for py/python/claude/git in user PATH dirs (all, in PATH order):"
foreach ($d in ([Environment]::GetEnvironmentVariable('Path', 'User') -split ';' | Where-Object { $_ })) {
    $hits = @(Get-ChildItem -LiteralPath $d -Force -ErrorAction SilentlyContinue | Where-Object { $_.BaseName -in 'py', 'python', 'python3', 'claude', 'git', 'powershell' } | ForEach-Object Name)
    if ($hits.Count) { "  {0}: {1}" -f $d.Replace($u, '~'), ($hits -join ', ') }
}
"--- resolution now: py=" + (Get-Command py).Source.Replace($u, '~') + " python=" + (Get-Command python).Source.Replace($u, '~') + " claude=" + (Get-Command claude).Source.Replace($u, '~')
