param([string]$Repo, [string]$Scratch)
$ErrorActionPreference = 'Stop'
$argv = Join-Path $Scratch ('ledgered-argv-' + [guid]::NewGuid().ToString('N').Substring(0, 6) + '.txt')
$env:FAKE_CLAUDE_ARGV = $argv
. (Join-Path $Repo 'bin\lib\fleet-deny.ps1')
. (Join-Path $Repo 'bin\lib\usage-ledger.ps1')
$r = Invoke-ClaudeLedgered -Prompt 'probe' -Agent 'anvil-probe' -Lane 'probe' -MaxTurns 1 -SkipPermissions -DeferLedger `
        -ClaudeExe (Join-Path $Scratch 'fakeclaude\bin\claude.exe')
"IsError=$($r.IsError) Reason=$($r.LedgerReason) Text=$($r.Text)"
"ARGV_FILE=$argv"
