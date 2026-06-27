# Alt. Ego content-drop gate — exits 0 when >= Min fresh posting-ready concept
# artifacts exist for the current week, else 1. Gate for goals/altego-content.md.
#
# A "concept artifact" = a midas or ferrari concept brief written in the last
# WindowDays. This is a proxy (one brief can carry >1 concept) but it's countable
# and honest: it measures whether this week's content supply actually got produced.
# ASCII-only (PS 5.1 / ANSI).
[CmdletBinding()]
param(
  [int]$Min = 5,
  [int]$WindowDays = 7,
  [string]$RepoRoot
)
$ErrorActionPreference = "Stop"
# Resolve in body — $PSScriptRoot is unreliable in PS 5.1 param defaults.
if (-not $RepoRoot) {
  $sd = $PSScriptRoot; if (-not $sd) { $sd = Split-Path -Parent $MyInvocation.MyCommand.Path }
  $RepoRoot = Join-Path $sd '..\..\..'
}
$RepoRoot = (Resolve-Path $RepoRoot).Path
$cutoff = (Get-Date).AddDays(-$WindowDays)
$dirs = @(
  (Join-Path $RepoRoot 'JARVIS\wiki\raw\agents\midas'),
  (Join-Path $RepoRoot 'JARVIS\wiki\raw\agents\ferrari')
)
$count = 0
foreach ($d in $dirs) {
  if (Test-Path $d) {
    $count += (Get-ChildItem -Path $d -Filter '*.md' -File |
               Where-Object { $_.LastWriteTime -ge $cutoff }).Count
  }
}
$verdict = if ($count -ge $Min) { "OK" } else { "SHORT" }
Write-Output ("content-drop: {0} fresh concepts (<= {1}d) / min {2} [{3}]" -f $count, $WindowDays, $Min, $verdict)
if ($count -ge $Min) { exit 0 } else { exit 1 }
