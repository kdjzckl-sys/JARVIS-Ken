<#
.SYNOPSIS
  Resolve a workload id to its council-assigned route.

.DESCRIPTION
  Reads routing/policy.json + routing/catalog.json and emits the route for a
  workload. Fail-closed by design:
    - unknown workload      -> defaults (Class A, sonnet-5), never a cheap lane
    - Class A on a non-anthropic lane -> hard error, exit 2
    - route on a lane whose status is not 'live' -> hard error, exit 3
  Callers should treat a non-zero exit as "do not dispatch".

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

$root      = Split-Path -Parent $PSScriptRoot
$policyPath  = Join-Path $PSScriptRoot 'policy.json'
$catalogPath = Join-Path $PSScriptRoot 'catalog.json'

foreach ($p in @($policyPath, $catalogPath)) {
  if (-not (Test-Path $p)) { Write-Error "Missing $p"; exit 1 }
}

$policy  = Get-Content $policyPath  -Raw -Encoding UTF8 | ConvertFrom-Json
$catalog = Get-Content $catalogPath -Raw -Encoding UTF8 | ConvertFrom-Json

function Get-RouteSpec {
  param([string]$RouteName)
  if ($catalog.routes.PSObject.Properties.Name -contains $RouteName) {
    return $catalog.routes.$RouteName
  }
  # staged omniroute routes live in a nested block and are deliberately not
  # reachable until the lane flips live; surface them so the error is specific.
  $staged = $catalog.routes.'_staged_omniroute'
  if ($staged -and ($staged.PSObject.Properties.Name -contains $RouteName)) {
    return $staged.$RouteName
  }
  return $null
}

function Resolve-One {
  param([string]$Id)

  $w = $null
  if ($policy.workloads.PSObject.Properties.Name -contains $Id) {
    $w = $policy.workloads.$Id
  }

  if ($null -eq $w) {
    # Unknown workload: inherit defaults. Class A, Claude. Never guess cheap.
    $w = [pscustomobject]@{
      class    = $policy.defaults.class
      route    = $policy.defaults.route
      effort   = $policy.defaults.effort
      optimize = $policy.defaults.optimize
    }
    Write-Verbose "Workload '$Id' not in policy - falling back to defaults (Class $($w.class))."
  }

  $routeName = $w.route
  $spec = Get-RouteSpec -RouteName $routeName
  if ($null -eq $spec) { Write-Error "Route '$routeName' not in catalog for workload '$Id'."; exit 1 }

  $laneName = $spec.lane
  $lane = $catalog.lanes.$laneName
  if ($null -eq $lane) { Write-Error "Lane '$laneName' not in catalog."; exit 1 }

  # --- Gate 1: the sensitivity gate. Not overridable, not -Force-able. ---
  if ($w.class -eq 'A' -and $laneName -ne 'anthropic' -and $laneName -ne 'local') {
    Write-Error "BLOCKED: workload '$Id' is Class A and cannot route to lane '$laneName'. See routing/COUNCIL.md section 2."
    exit 2
  }
  if ($lane.carries -notcontains $w.class) {
    Write-Error "BLOCKED: lane '$laneName' does not carry Class $($w.class) (workload '$Id')."
    exit 2
  }

  # --- Gate 2: lane must actually be live. ---
  if ($lane.status -ne 'live') {
    $why = if ($lane.PSObject.Properties.Name -contains 'blocked_on') { ($lane.blocked_on -join '; ') } else { 'not live' }
    Write-Error "BLOCKED: lane '$laneName' status is '$($lane.status)' - $why"
    exit 3
  }

  $effort = if ($w.PSObject.Properties.Name -contains 'effort' -and $w.effort) { $w.effort } else { $spec.default_effort }

  $out = [ordered]@{
    workload = $Id
    class    = $w.class
    lane     = $laneName
    route    = $routeName
    model    = $spec.model
    effort   = $effort
    optimize = $(if ($w.PSObject.Properties.Name -contains 'optimize') { $w.optimize } else { $policy.defaults.optimize })
    maxIters = $(if ($w.PSObject.Properties.Name -contains 'maxIters') { $w.maxIters } else { $null })
    maxUsd   = $(if ($w.PSObject.Properties.Name -contains 'maxUsd')   { $w.maxUsd }   else { $null })
    status   = $(if ($w.PSObject.Properties.Name -contains 'status')   { $w.status }   else { 'default' })
  }
  return [pscustomobject]$out
}

if ($All) {
  $ids = $policy.workloads.PSObject.Properties.Name
  $rows = foreach ($id in $ids) { Resolve-One -Id $id }
  $rows | Format-Table workload, class, model, effort, maxIters, maxUsd, status -AutoSize
  exit 0
}

if (-not $Workload) { Write-Error "Specify -Workload <id> or -All."; exit 1 }

$r = Resolve-One -Id $Workload

if ($Field -eq 'json') {
  $r | ConvertTo-Json -Depth 5
} else {
  $r.$Field
}
exit 0
