<#
.SYNOPSIS
  Resolve a workload id to its council-assigned route.

.DESCRIPTION
  Reads routing/policy.json + routing/catalog.json (gate logic lives in
  routing/lib.ps1) and emits the route for a workload. Fail-closed by design:

    exit 0  route is clear
    exit 1  bad input / config error
    exit 2  BLOCKED by the sensitivity gate (Class A on a non-Claude lane)
    exit 3  BLOCKED because the lane is not live

  An unknown workload does NOT error - it inherits the defaults (Class A,
  sonnet-5). Falling back to Claude is always safe; falling back to a cheap
  lane is not.

  Callers must treat any non-zero exit as "do not dispatch".

.EXAMPLE
  ./routing/resolve.ps1 -Workload loop:bmw
  ./routing/resolve.ps1 -Workload loop:ultron -Field model
  ./routing/resolve.ps1 -All
#>
[CmdletBinding()]
param(
  [string]$Workload,
  [ValidateSet('model','effort','lane','class','maxIters','maxUsd','json')]
  [string]$Field = 'json',
  [switch]$All
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

. (Join-Path $PSScriptRoot 'lib.ps1')

try {
  $cfg = Import-RoutingConfig -Dir $PSScriptRoot
} catch {
  [Console]::Error.WriteLine($_.Exception.Message)
  exit 1
}

if ($All) {
  $rows = foreach ($id in $cfg.policy.workloads.PSObject.Properties.Name) {
    Resolve-Workload -Policy $cfg.policy -Catalog $cfg.catalog -Id $id
  }
  $rows | Format-Table workload, class, model, effort, maxIters, maxUsd, status -AutoSize
  if ($rows | Where-Object { $_.blocked }) {
    Write-Host ""
    Write-Host "BLOCKED workloads:" -ForegroundColor Red
    $rows | Where-Object { $_.blocked } | ForEach-Object {
      Write-Host ("  [{0}] {1}: {2}" -f $_.blockCode, $_.workload, $_.blockReason) -ForegroundColor Red
    }
    exit 2
  }
  exit 0
}

if (-not $Workload) {
  [Console]::Error.WriteLine("Specify -Workload <id> or -All.")
  exit 1
}

try {
  $r = Resolve-Workload -Policy $cfg.policy -Catalog $cfg.catalog -Id $Workload
} catch {
  [Console]::Error.WriteLine($_.Exception.Message)
  exit 1
}

if ($r.blocked) {
  [Console]::Error.WriteLine("BLOCKED: " + $r.blockReason)
  exit $r.blockCode
}

if ($r.fellBack) {
  Write-Verbose "Workload '$Workload' not in policy - using defaults (Class $($r.class))."
}

if ($Field -eq 'json') {
  $r | Select-Object workload, class, lane, route, model, effort, optimize, maxIters, maxUsd, status |
    ConvertTo-Json -Depth 5
} else {
  $r.$Field
}
exit 0
