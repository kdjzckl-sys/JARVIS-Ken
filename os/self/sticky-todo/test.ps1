# Sticky Todo -- prove keyboard scrolling on a list longer than the window, without touching the live notes.
#
#   powershell -ExecutionPolicy Bypass -File os/self/sticky-todo/test.ps1
#
# Compiles StickyTodo.cs together with test/ScrollTest.cs into a throwaway exe in %TEMP% and runs it.
# The test drives a hidden note with 40 dummy tasks: no window shows, no note file is read or written,
# and no keystroke reaches another window. Exit code = number of failed checks.
# ASCII only on purpose: a BOM-less non-ASCII .ps1 turns into mojibake in Windows PowerShell 5.1.
$ErrorActionPreference = 'Stop'

$csc = Join-Path $env:WINDIR 'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
if (-not (Test-Path $csc)) { throw "C# compiler not found: $csc" }
$out = Join-Path ([IO.Path]::GetTempPath()) 'StickyTodo.ScrollTest.exe'

& $csc /nologo /target:exe /main:StickyTodo.ScrollTest "/out:$out" /reference:System.Windows.Forms.dll /reference:System.Drawing.dll (Join-Path $PSScriptRoot 'StickyTodo.cs') (Join-Path $PSScriptRoot 'test/ScrollTest.cs')
if ($LASTEXITCODE -ne 0) { throw "compile failed (exit $LASTEXITCODE)" }

& $out
$code = $LASTEXITCODE
Remove-Item $out -ErrorAction SilentlyContinue
exit $code
