param([string]$Repo, [string]$Scratch, [switch]$NoGuardHelper)
# Isolated _runner.ps1 run (ANVIL memory 10-09 pattern): temp tree, fake native claude.exe first on
# PATH, LOCALAPPDATA redirected, fake usage log. Nothing touches the live ledger or spends.
$ErrorActionPreference = 'Stop'
$T = Join-Path $Scratch ('runner-e2e-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
New-Item -ItemType Directory -Force $T | Out-Null
foreach ($d in @('bin\agents', 'bin\lib', 'bin\loops')) { New-Item -ItemType Directory -Force (Join-Path $T $d) | Out-Null }
Copy-Item (Join-Path $Repo 'bin\agents\*.ps1') (Join-Path $T 'bin\agents') -Force
Copy-Item (Join-Path $Repo 'bin\agents\*.json') (Join-Path $T 'bin\agents') -Force
Copy-Item (Join-Path $Repo 'bin\agents\prompts') (Join-Path $T 'bin\agents') -Recurse -Force
Copy-Item (Join-Path $Repo 'bin\lib\*') (Join-Path $T 'bin\lib') -Recurse -Force
Copy-Item (Join-Path $Repo 'bin\loops\guard.ps1') (Join-Path $T 'bin\loops') -Force
if (-not $NoGuardHelper) { Copy-Item (Join-Path $Repo 'bin\loops\guard-settings.ps1') (Join-Path $T 'bin\loops') -Force }
'{"floor_mb": 0}' | Set-Content (Join-Path $T 'bin\agents\ram-floor.json') -Encoding ascii
# test-tree copy only: let the run through the commit-pressure gates
$rp = Join-Path $T 'bin\agents\_runner.ps1'
$b = [IO.File]::ReadAllBytes($rp); $txt = [Text.Encoding]::UTF8.GetString($b, 3, $b.Length - 3)
$txt = $txt.Replace('$AdmitCommitPct    = 88', '$AdmitCommitPct    = 101').Replace('$DeferCommitPct    = 95', '$DeferCommitPct    = 101')
[IO.File]::WriteAllText($rp, $txt, (New-Object Text.UTF8Encoding($true)))
foreach ($d in @('runtime\agents', 'JARVIS\wiki\raw\agents\ford', 'areas')) { New-Item -ItemType Directory -Force (Join-Path $T $d) | Out-Null }
'' | Set-Content (Join-Path $T 'runtime\agent-usage.log') -Encoding ascii
'' | Set-Content (Join-Path $T 'inbox.md') -Encoding ascii
$la = Join-Path $T 'localappdata'; New-Item -ItemType Directory -Force $la | Out-Null
$argv = Join-Path $T 'argv.txt'
$env:LOCALAPPDATA = $la
$env:FAKE_CLAUDE_ARGV = $argv
$env:PATH = (Join-Path $Scratch 'fakeclaude\bin') + ';' + $env:PATH
$ErrorActionPreference = 'Continue'
$out = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $rp -Agent ford -PromptTemplate ford-weekly.md -SkipScoring -NoCache 2>&1 | Out-String
"RUNNER EXIT=$LASTEXITCODE"
($out -split "`n" | Select-Object -Last 6) -join "`n"
"ARGV_FILE=$argv"
"USAGE:" ; Get-Content (Join-Path $T 'runtime\agent-usage.log') | Where-Object { $_ } | Select-Object -Last 3
"TREE=$T"
