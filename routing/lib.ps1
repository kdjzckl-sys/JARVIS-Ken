<#
  Shared routing logic. Dot-sourced by resolve.ps1 and apply.ps1 so the
  sensitivity gate has exactly one implementation. Never duplicate a gate.

  Resolve-Workload returns a route object with .blocked / .blockCode / .blockReason
  rather than exiting, so callers can decide what a block means:
    resolve.ps1 turns it into an exit code (2 = sensitivity, 3 = dead lane)
    apply.ps1   turns it into a skip
#>

Set-StrictMode -Version Latest

function Import-RoutingConfig {
  param([string]$Dir)
  $policyPath  = Join-Path $Dir 'policy.json'
  $catalogPath = Join-Path $Dir 'catalog.json'
  foreach ($p in @($policyPath, $catalogPath)) {
    if (-not (Test-Path $p)) { throw "Missing $p" }
  }
  return [pscustomobject]@{
    policy  = Get-Content $policyPath  -Raw -Encoding UTF8 | ConvertFrom-Json
    catalog = Get-Content $catalogPath -Raw -Encoding UTF8 | ConvertFrom-Json
  }
}

function Get-RouteSpec {
  param($Catalog, [string]$RouteName)
  if ($Catalog.routes.PSObject.Properties.Name -contains $RouteName) {
    return $Catalog.routes.$RouteName
  }
  # Staged omniroute routes are nested and deliberately unreachable until the
  # lane flips live. Return them anyway so the lane gate can produce a
  # specific error instead of a vague "unknown route".
  $staged = $Catalog.routes.'_staged_omniroute'
  if ($staged -and ($staged.PSObject.Properties.Name -contains $RouteName)) {
    return $staged.$RouteName
  }
  return $null
}

function Resolve-Workload {
  param($Policy, $Catalog, [string]$Id)

  $w = $null
  if ($Policy.workloads.PSObject.Properties.Name -contains $Id) {
    $w = $Policy.workloads.$Id
  }

  $fellBack = $false
  if ($null -eq $w) {
    # Unknown workload inherits defaults: Class A, Claude. Never guess cheap.
    $w = [pscustomobject]@{
      class    = $Policy.defaults.class
      route    = $Policy.defaults.route
      effort   = $Policy.defaults.effort
      optimize = $Policy.defaults.optimize
    }
    $fellBack = $true
  }

  $routeName = $w.route
  $spec = Get-RouteSpec -Catalog $Catalog -RouteName $routeName
  if ($null -eq $spec) { throw "Route '$routeName' not in catalog for workload '$Id'." }

  $laneName = $spec.lane
  $lane = $Catalog.lanes.$laneName
  if ($null -eq $lane) { throw "Lane '$laneName' not in catalog." }

  $blocked = $false; $blockCode = 0; $blockReason = $null

  # --- Gate 1: the sensitivity gate. Not overridable, not -Force-able. ---
  if ($w.class -eq 'A' -and $laneName -ne 'anthropic' -and $laneName -ne 'local') {
    $blocked = $true; $blockCode = 2
    $blockReason = "workload '$Id' is Class A and cannot route to lane '$laneName'. See routing/COUNCIL.md section 2."
  }
  elseif ($lane.carries -notcontains $w.class) {
    $blocked = $true; $blockCode = 2
    $blockReason = "lane '$laneName' does not carry Class $($w.class) (workload '$Id')."
  }
  # --- Gate 2: lane must actually be live. ---
  elseif ($lane.status -ne 'live') {
    $why = if ($lane.PSObject.Properties.Name -contains 'blocked_on') { ($lane.blocked_on -join '; ') } else { 'not live' }
    $blocked = $true; $blockCode = 3
    $blockReason = "lane '$laneName' status is '$($lane.status)' - $why"
  }

  $effort = if (($w.PSObject.Properties.Name -contains 'effort') -and $w.effort) { $w.effort } else { $spec.default_effort }

  return [pscustomobject]([ordered]@{
    workload    = $Id
    class       = $w.class
    lane        = $laneName
    route       = $routeName
    model       = $spec.model
    effort      = $effort
    optimize    = $(if ($w.PSObject.Properties.Name -contains 'optimize') { $w.optimize } else { $Policy.defaults.optimize })
    maxIters    = $(if ($w.PSObject.Properties.Name -contains 'maxIters') { $w.maxIters } else { $null })
    maxUsd      = $(if ($w.PSObject.Properties.Name -contains 'maxUsd')   { $w.maxUsd }   else { $null })
    status      = $(if ($w.PSObject.Properties.Name -contains 'status')   { $w.status }   else { 'default' })
    fellBack    = $fellBack
    blocked     = $blocked
    blockCode   = $blockCode
    blockReason = $blockReason
  })
}
