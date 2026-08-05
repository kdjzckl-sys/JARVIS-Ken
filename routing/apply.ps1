<#
.SYNOPSIS
  Apply the council's routing policy to the live loop configs.

.DESCRIPTION
  Reads routing/policy.json, re-runs the sensitivity + lane gates via
  routing/resolve.ps1, and writes model/maxIters/maxUsd into each workload's
  bin/loops/configs/*.loop.json.

  Safety properties:
    - DRY RUN BY DEFAULT. Nothing is written without -Commit.
    - Refuses to commit while policy.ratified_by_kenneth is false.
    - Every gate is re-evaluated at write time. A workload whose route is
      blocked is skipped, never written, and reported.
    - Backs up each config to routing/backups/<stamp>/ before touching it.
    - Writes UTF-8 WITHOUT BOM via .NET, then re-parses the result. A BOM here
      breaks the Node-side JSON readers (see the deals.json BOM incident) and
      Out-File/Set-Content in PS 5.1 will happily add one.
    - Writes to a temp file in the same directory, then Move -Force. A partial
      write can never be observed by a loop that is polling the config.

.EXAMPLE
  ./routing/apply.ps1                 # dry run - show the diff
  ./routing/apply.ps1 -Commit         # write it
  ./routing/apply.ps1 -Commit -Only loop:ultron
#>
[CmdletBinding()]
param(
  [switch]$Commit,
  [string[]]$Only,
  [switch]$Force
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

. (Join-Path $PSScriptRoot 'lib.ps1')

$root   = Split-Path -Parent $PSScriptRoot
$cfgAll = Import-RoutingConfig -Dir $PSScriptRoot
$policy = $cfgAll.policy

if ($Commit -and -not $policy.ratified_by_kenneth -and -not $Force) {
  [Console]::Error.WriteLine("REFUSED: policy.json has ratified_by_kenneth = false.")
  [Console]::Error.WriteLine("The council stages routes; Kenneth ratifies them. Set the flag, or pass -Force if you are Kenneth and you mean it.")
  exit 4
}

$stamp     = (Get-Date -Format 'yyyy-MM-dd-HHmmss')
$backupDir = Join-Path $PSScriptRoot ("backups/" + $stamp)

$ids = $policy.workloads.PSObject.Properties.Name
if ($Only) { $ids = $ids | Where-Object { $Only -contains $_ } }

$planned = @()
$skipped = @()

foreach ($id in $ids) {
  $w = $policy.workloads.$id

  if (-not ($w.PSObject.Properties.Name -contains 'config')) {
    $skipped += [pscustomobject]@{ workload = $id; reason = 'no config file (advisory entry)' }
    continue
  }
  if ($w.type -ne 'loop') {
    $skipped += [pscustomobject]@{ workload = $id; reason = "type '$($w.type)' is not applied by this script" }
    continue
  }

  # Re-run the gates at write time, in-process. Never trust the table alone.
  $route = Resolve-Workload -Policy $policy -Catalog $cfgAll.catalog -Id $id
  if ($route.blocked) {
    $skipped += [pscustomobject]@{ workload = $id; reason = "BLOCKED ($($route.blockCode)): $($route.blockReason)" }
    continue
  }

  $cfgPath = Join-Path $root $w.config
  if (-not (Test-Path $cfgPath)) {
    $skipped += [pscustomobject]@{ workload = $id; reason = "config not found: $($w.config)" }
    continue
  }

  $cfg = Get-Content $cfgPath -Raw -Encoding UTF8 | ConvertFrom-Json

  $changes = @()
  if ($cfg.model -ne $route.model) { $changes += "model: $($cfg.model) -> $($route.model)" }
  if ($null -ne $route.maxIters -and $cfg.maxIters -ne $route.maxIters) { $changes += "maxIters: $($cfg.maxIters) -> $($route.maxIters)" }
  if ($null -ne $route.maxUsd   -and $cfg.maxUsd   -ne $route.maxUsd)   { $changes += "maxUsd: $($cfg.maxUsd) -> $($route.maxUsd)" }

  if ($changes.Count -eq 0) {
    $skipped += [pscustomobject]@{ workload = $id; reason = 'already matches policy' }
    continue
  }

  $planned += [pscustomobject]@{
    workload = $id
    path     = $cfgPath
    cfg      = $cfg
    route    = $route
    changes  = $changes
  }
}

Write-Host ""
Write-Host "Routing apply - $(if ($Commit) { 'COMMIT' } else { 'DRY RUN' })" -ForegroundColor Cyan
Write-Host ("-" * 60)

foreach ($p in $planned) {
  Write-Host ("{0}  [Class {1}]" -f $p.workload, $p.route.class) -ForegroundColor Yellow
  foreach ($c in $p.changes) { Write-Host ("    " + $c) }
}
if ($planned.Count -eq 0) { Write-Host "Nothing to change." }

if ($skipped.Count -gt 0) {
  Write-Host ""
  Write-Host "Skipped:" -ForegroundColor DarkGray
  foreach ($s in $skipped) { Write-Host ("    {0}: {1}" -f $s.workload, $s.reason) -ForegroundColor DarkGray }
}

if (-not $Commit) {
  Write-Host ""
  Write-Host "Dry run. Re-run with -Commit to write." -ForegroundColor Cyan
  exit 0
}

if ($planned.Count -eq 0) { exit 0 }

New-Item -ItemType Directory -Force -Path $backupDir | Out-Null
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
$written = 0

foreach ($p in $planned) {
  Copy-Item $p.path (Join-Path $backupDir (Split-Path -Leaf $p.path)) -Force

  $p.cfg.model = $p.route.model
  if ($null -ne $p.route.maxIters) { $p.cfg.maxIters = $p.route.maxIters }
  if ($null -ne $p.route.maxUsd)   { $p.cfg.maxUsd   = $p.route.maxUsd }

  $json = $p.cfg | ConvertTo-Json -Depth 20

  $tmp = $p.path + ".tmp." + [guid]::NewGuid().ToString('N').Substring(0,8)
  [System.IO.File]::WriteAllText($tmp, $json, $utf8NoBom)

  # Verify before swapping in. A config that does not round-trip must never
  # replace one that does.
  try {
    $check = Get-Content $tmp -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($check.model -ne $p.route.model) { throw "model did not round-trip" }
  } catch {
    Remove-Item $tmp -Force -ErrorAction SilentlyContinue
    [Console]::Error.WriteLine("FAILED verify for $($p.workload): $_  (original left untouched)")
    continue
  }

  Move-Item $tmp $p.path -Force
  $written++
  Write-Host ("wrote {0}" -f $p.workload) -ForegroundColor Green
}

Write-Host ""
Write-Host ("Wrote {0} of {1}. Backups: {2}" -f $written, $planned.Count, $backupDir) -ForegroundColor Cyan
Write-Host "Loops pick this up on their next run. Nothing was dispatched." -ForegroundColor DarkGray
exit 0
