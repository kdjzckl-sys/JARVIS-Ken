# test-reaper-seat.ps1 -- the reaper's spare rules, run against the REAL functions.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\tests\test-reaper-seat.ps1
#
# Pulls Test-SeatCmd and Test-Interactive out of bin/loops/agent-reaper.ps1 by AST, so the
# script's kill loop never runs and nothing is touched. Class C, no processes, no model.
#
# Regression for 2026-10-29: OS seats opened by route.py from inside Claude get no
# ~/.claude/sessions/<pid>.json, so the 10-28 Test-Interactive fix alone would reap them.
# ASCII-only (Windows PowerShell 5.1).
$ErrorActionPreference = "Stop"
$reaper = Join-Path $PSScriptRoot "..\loops\agent-reaper.ps1"
$ast = [System.Management.Automation.Language.Parser]::ParseFile((Resolve-Path $reaper).Path, [ref]$null, [ref]$null)
foreach ($fn in @("Test-SeatCmd", "Test-Interactive")) {
  $def = $ast.Find({ param($n) $n -is [System.Management.Automation.Language.FunctionDefinitionAst] -and $n.Name -eq $fn }, $true)
  if (-not $def) { Write-Output "FAIL: $fn not found in agent-reaper.ps1"; exit 1 }
  . ([scriptblock]::Create($def.Extent.Text))
}

$fail = 0
$n = 0
function Check([string]$name, $got, $want) {
  $script:n++
  if ($got -ne $want) { $script:fail++; Write-Output ("FAIL {0}: got {1}, want {2}" -f $name, $got, $want) }
}

# --- Test-SeatCmd ----------------------------------------------------------------------------
$seat = 'claude --agent anvil --settings C:\Users\x\JARVIS\os\forge\walls.settings.json --name ANVIL "Routed to you by JARVIS"'
Check "route.py seat (the 10-29 ANVIL line)"  (Test-SeatCmd $seat) $true
Check "fleet seat with remote control"        (Test-SeatCmd 'claude --agent stark --name stark --remote-control stark') $true
Check "quoted exe path seat"                  (Test-SeatCmd '"C:\Users\x\.local\bin\claude.exe" --agent prism --name PRISM') $true
Check "headless -p loop run"                  (Test-SeatCmd 'claude -p --agent stark --model claude-sonnet-5 "do it"') $false
Check "headless --print with --name"          (Test-SeatCmd 'claude --print --agent x --name x') $false
Check "-p after the seat flags"               (Test-SeatCmd 'claude --agent x --name x -p "go"') $false
Check "--agent without --name (loop shape)"   (Test-SeatCmd 'claude --agent bmw --settings s.json') $false
Check "plain tab, no args"                    (Test-SeatCmd '"C:\Users\x\.local\bin\claude.exe"') $false
Check "empty command line"                    (Test-SeatCmd '') $false
Check "null command line"                     (Test-SeatCmd $null) $false
Check "--agent-x is not --agent"              (Test-SeatCmd 'claude --agent-x a --name b') $false

# --- Test-Interactive (fixture sessions dir) --------------------------------------------------
$tmp = Join-Path ([System.IO.Path]::GetTempPath()) ("reaper-test-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $tmp | Out-Null
try {
  $SessionsDir = $tmp
  Set-Content -Path (Join-Path $tmp "101.json") -Value '{"pid":101,"kind":"interactive"}' -Encoding ASCII
  Set-Content -Path (Join-Path $tmp "102.json") -Value '{"pid":102,"kind":"sdk-cli"}' -Encoding ASCII
  Set-Content -Path (Join-Path $tmp "103.json") -Value '{not json' -Encoding ASCII
  Check "interactive session file"   (Test-Interactive 101) $true
  Check "non-interactive kind"       (Test-Interactive 102) $false
  Check "unreadable file -> spare"   (Test-Interactive 103) $true
  Check "no file -> not interactive" (Test-Interactive 104) $false
} finally {
  Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
}

# --- the kill loop actually calls the seat check (a function nobody calls protects nothing) ---
$loop = $ast.Find({ param($x) $x -is [System.Management.Automation.Language.ForEachStatementAst] -and
                    $x.Condition.Extent.Text -match 'Get-Process claude' }, $true)
$calls = @()
if ($loop) { $calls = @($loop.FindAll({ param($x) $x -is [System.Management.Automation.Language.CommandAst] }, $true) |
                       ForEach-Object { $_.GetCommandName() }) }
Check "pass 1 calls Test-Interactive" ($calls -contains "Test-Interactive") $true
Check "pass 1 calls Test-SeatCmd"     ($calls -contains "Test-SeatCmd") $true

if ($fail) { Write-Output ("{0}/{1} FAILED" -f $fail, $n); exit 1 }
Write-Output ("reaper spare rules: {0}/{0} pass" -f $n)
exit 0
