<#
.SYNOPSIS
  Land (or revert) the audited Exa MCP entry in .mcp.json. Dry-run by default.

.DESCRIPTION
  Merges config/staged/exa.mcp.json into .mcp.json. Refuses to run unless the probe
  confirms the endpoint still exposes exactly the audited two read-only tools -- landing
  a surface we did not audit is the one failure mode docs/EXA-MCP-AUDIT-REQUEST.md exists
  to prevent.

  Restart Claude Code after applying so the server is picked up.

.EXAMPLE
  ./bin/enrich/stage-exa-mcp.ps1                  # dry run: show the change, write nothing
  ./bin/enrich/stage-exa-mcp.ps1 -Apply           # land it
  ./bin/enrich/stage-exa-mcp.ps1 -Revert -Apply   # pull it back out
#>
[CmdletBinding()]
param(
    [switch]$Apply,
    [switch]$Revert,
    [switch]$SkipProbe
)

$ErrorActionPreference = 'Stop'

$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
if (-not (Test-Path (Join-Path $RepoRoot 'CLAUDE.md'))) { $RepoRoot = (Get-Location).Path }

$McpPath = Join-Path $RepoRoot '.mcp.json'
$StagedPath = Join-Path $RepoRoot 'config/staged/exa.mcp.json'
if (-not (Test-Path $McpPath)) { throw "stage-exa: .mcp.json not found at $McpPath" }

$mcpRaw = Get-Content -Path $McpPath -Raw
$mcp = $mcpRaw | ConvertFrom-Json
$present = [bool]($mcp.mcpServers.PSObject.Properties.Name -contains 'exa')

if ($Revert) {
    if (-not $present) { Write-Host 'stage-exa: exa is not in .mcp.json -- nothing to revert.'; exit 0 }
    if (-not $Apply) { Write-Host 'stage-exa: DRY RUN -- would REMOVE the exa entry. Re-run with -Apply.'; exit 0 }
    $mcp.mcpServers.PSObject.Properties.Remove('exa')
    $json = $mcp | ConvertTo-Json -Depth 12
    [System.IO.File]::WriteAllText($McpPath, $json, (New-Object System.Text.UTF8Encoding $false))
    Write-Host 'stage-exa: removed. Restart Claude Code.'
    exit 0
}

if ($present) { Write-Host 'stage-exa: exa is already in .mcp.json. Nothing to do.'; exit 0 }
if (-not (Test-Path $StagedPath)) { throw "stage-exa: staged config missing at $StagedPath" }

# Gate: never land a tool surface we did not audit.
if (-not $SkipProbe) {
    Write-Host 'stage-exa: verifying the audited tool surface before landing...'
    & (Join-Path $PSScriptRoot 'exa-probe.ps1') -Quiet
    if ($LASTEXITCODE -ne 0) {
        throw "stage-exa: REFUSED -- probe exit $LASTEXITCODE. The endpoint no longer matches the audited surface. See docs/EXA-MCP-AUDIT-REQUEST.md."
    }
    Write-Host 'stage-exa: surface verified (2 read-only tools).'
}

$staged = (Get-Content -Path $StagedPath -Raw | ConvertFrom-Json)
$entry = $staged.exa

if (-not $Apply) {
    Write-Host 'stage-exa: DRY RUN -- would add to .mcp.json:'
    Write-Host ''
    Write-Host ('  "exa": ' + ($entry | ConvertTo-Json -Depth 6))
    Write-Host ''
    Write-Host 'Re-run with -Apply to write. Reverse with -Revert -Apply.'
    exit 0
}

$backup = "$McpPath.bak-$((Get-Date).ToString('yyyyMMddHHmmss'))"
[System.IO.File]::WriteAllText($backup, $mcpRaw, (New-Object System.Text.UTF8Encoding $false))

$mcp.mcpServers | Add-Member -MemberType NoteProperty -Name 'exa' -Value $entry
$json = $mcp | ConvertTo-Json -Depth 12
[System.IO.File]::WriteAllText($McpPath, $json, (New-Object System.Text.UTF8Encoding $false))

# Fail loudly rather than leaving a corrupt .mcp.json behind.
try { Get-Content -Path $McpPath -Raw | ConvertFrom-Json | Out-Null }
catch {
    [System.IO.File]::WriteAllText($McpPath, $mcpRaw, (New-Object System.Text.UTF8Encoding $false))
    throw "stage-exa: wrote invalid JSON -- restored from backup. $($_.Exception.Message)"
}

Write-Host "stage-exa: landed. Backup at $backup"
Write-Host 'stage-exa: restart Claude Code to pick up the exa server.'
