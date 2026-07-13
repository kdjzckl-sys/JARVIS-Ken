# Auctus Pipeline V2 gate -- runs the boutique filter, then checks the cold-call
# queue is healthy. Exits 0 (loop "done for now") when the dialable-independent
# queue has >= Target rows, else 1. This is what goal-runner drives.
#
# Fail-closed by construction: the Python engine only ever replaces deals.json
# atomically, so a mid-run crash leaves the OLD store intact -- the loop can retry
# forever without ever corrupting the pipeline. ASCII-only output (PS 5.1).
[CmdletBinding()]
param(
  [int]$Target = 200,           # healthy dialable-independent queue size
  [int]$VerifiedTarget = 100,   # of which true direct-dial
  [switch]$Apply                # pass -Apply to tag + emit; default just measures
)
$ErrorActionPreference = "Stop"
$sd = $PSScriptRoot; if (-not $sd) { $sd = Split-Path -Parent $MyInvocation.MyCommand.Path }
$engine = Join-Path $sd 'boutique-filter.py'
$queue  = Join-Path $sd '..\..\..\areas\auctus\lambo\cold-call-queue.csv'

$py = 'python'
$args = @($engine)
if ($Apply) { $args += '--apply' }
$out = & $py @args 2>&1
$out | ForEach-Object { Write-Output $_ }
if ($LASTEXITCODE -ne 0) { Write-Output "boutique-queue: engine failed"; exit 1 }

if (-not (Test-Path $queue)) { Write-Output "boutique-queue: no queue file yet [SHORT]"; exit 1 }
$rows = @(Import-Csv $queue)
$total = $rows.Count
$verified = @($rows | Where-Object { $_.phone_verified -eq 'True' }).Count

$verdict = if ($total -ge $Target -and $verified -ge $VerifiedTarget) { "OK" } else { "SHORT" }
Write-Output ("boutique-queue: {0} dialable independents / target {1} ({2} verified / {3}) [{4}]" -f `
  $total, $Target, $verified, $VerifiedTarget, $verdict)
if ($verdict -eq "OK") { exit 0 } else { exit 1 }
