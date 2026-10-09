# Sticky Todo -- build + install the desktop sticky-note todo widget (self OS / BALLAST).
#
#   powershell -ExecutionPolicy Bypass -File os/self/sticky-todo/install.ps1                build, install, start at login, launch
#   powershell -ExecutionPolicy Bypass -File os/self/sticky-todo/install.ps1 -NoAutostart   same, without starting at login
#   powershell -ExecutionPolicy Bypass -File os/self/sticky-todo/install.ps1 -Uninstall     stop it, remove exe + autostart + shortcut; notes are kept
#
# Compiles StickyTodo.cs with the .NET Framework csc.exe that ships inside Windows: no SDK, no npm, nothing to install.
# The exe and the notes live in %LOCALAPPDATA%/JARVIS/sticky-todo, outside the repo, so the auto-commit Stop hook
# never commits a checkbox and a repo restore can't wipe the lists.
# ASCII only on purpose: a BOM-less non-ASCII .ps1 turns into mojibake in Windows PowerShell 5.1.
param([switch]$NoAutostart, [switch]$Uninstall)
$ErrorActionPreference = 'Stop'

$src     = Join-Path $PSScriptRoot 'StickyTodo.cs'
$root    = Join-Path (Join-Path $env:LOCALAPPDATA 'JARVIS') 'sticky-todo'
$exe     = Join-Path $root 'StickyTodo.exe'
$notes   = Join-Path $root 'notes'
$csc     = Join-Path $env:WINDIR 'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
$runKey  = 'HKCU:/Software/Microsoft/Windows/CurrentVersion/Run'
$runName = 'JARVIS-StickyTodo'
$lnk     = Join-Path ([Environment]::GetFolderPath('Programs')) 'Sticky Todo.lnk'

function Stop-StickyTodo {
    # Ask the running copy to save and quit; kill it only if it hasn't exited after 4s.
    if (Test-Path $exe) { Start-Process -FilePath $exe -ArgumentList '--quit' -Wait }
    $deadline = (Get-Date).AddSeconds(4)
    while ((Get-Process -Name StickyTodo -ErrorAction SilentlyContinue) -and ((Get-Date) -lt $deadline)) { Start-Sleep -Milliseconds 200 }
    Get-Process -Name StickyTodo -ErrorAction SilentlyContinue | Stop-Process -Force
}

function Remove-Autostart {
    if (Get-ItemProperty -Path $runKey -Name $runName -ErrorAction SilentlyContinue) { Remove-ItemProperty -Path $runKey -Name $runName }
}

if ($Uninstall) {
    Stop-StickyTodo
    Remove-Autostart
    if (Test-Path $lnk) { Remove-Item $lnk }
    if (Test-Path $exe) { Remove-Item $exe }
    Write-Host "Sticky Todo removed. Notes kept in $notes"
    return
}

if (-not (Test-Path $csc)) { throw "C# compiler not found: $csc" }
New-Item -ItemType Directory -Force -Path $root | Out-Null

# Build to a side file first, so a failed compile never takes down the copy that's running.
$build = Join-Path $root 'StickyTodo.build.exe'
& $csc /nologo /target:winexe /optimize+ "/out:$build" /reference:System.Windows.Forms.dll /reference:System.Drawing.dll $src
if ($LASTEXITCODE -ne 0) { throw "compile failed (exit $LASTEXITCODE)" }

Stop-StickyTodo
Move-Item -Force -Path $build -Destination $exe

if ($NoAutostart) { Remove-Autostart }
else { Set-ItemProperty -Path $runKey -Name $runName -Value ('"' + $exe + '"') }

$shell = New-Object -ComObject WScript.Shell
$sc = $shell.CreateShortcut($lnk)
$sc.TargetPath = $exe
$sc.WorkingDirectory = $root
$sc.Description = 'Sticky-note todo lists'
$sc.Save()

Start-Process -FilePath $exe
$kb = [math]::Round((Get-Item $exe).Length / 1KB, 1)
Write-Host ("Sticky Todo installed: {0} ({1} KB)" -f $exe, $kb)
Write-Host ("Notes: {0}   Start with Windows: {1}   Start menu: Sticky Todo" -f $notes, (-not $NoAutostart))
