<#
.SYNOPSIS
  Kill-check probe for the Exa MCP entry. Class C -- no LLM, no key, no cost.

.DESCRIPTION
  docs/EXA-MCP-AUDIT-REQUEST.md accepts an UNPINNABLE hosted endpoint on one condition:
  that we notice if its tool surface changes. A hosted MCP can widen silently -- that is
  the whole risk, and this is the mitigation.

  Records serverInfo.version and the exact tool list. Exits 1 if the surface is not the
  audited two read-only tools, so it can gate a weekly review or a scheduled task.

  Run at /weekly. Kill check: 2026-09-14.

.EXAMPLE
  ./bin/enrich/exa-probe.ps1
#>
[CmdletBinding()]
param(
    [string]$Endpoint = 'https://mcp.exa.ai/mcp',
    [switch]$Quiet
)

$ErrorActionPreference = 'Stop'
$Expected = @('web_search_exa', 'web_fetch_exa')

$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
if (-not (Test-Path (Join-Path $RepoRoot 'CLAUDE.md'))) { $RepoRoot = (Get-Location).Path }
$LogPath = Join-Path $RepoRoot 'runtime/enrich/exa-probe.jsonl'
$LogDir = Split-Path -Parent $LogPath
if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Force -Path $LogDir | Out-Null }

function Read-SseResult {
    param([string]$Body)
    $dataLines = @($Body -split "[\r\n]+" | Where-Object { $_.StartsWith('data: ') })
    if ($dataLines.Count -eq 0) { return $null }
    return ($dataLines[-1].Substring(6) | ConvertFrom-Json)
}

$headers = @{
    'Content-Type'         = 'application/json'
    'Accept'               = 'application/json, text/event-stream'
    'MCP-Protocol-Version' = '2025-06-18'
}

$initBody = '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"jarvis-exa-probe","version":"1.0"}}}'

try {
    $init = Invoke-WebRequest -Uri $Endpoint -Method Post -Headers $headers -Body $initBody -TimeoutSec 30 -UseBasicParsing
} catch {
    Write-Warning "exa-probe: endpoint unreachable -- $($_.Exception.Message)"
    exit 2
}

$sessionId = $init.Headers['mcp-session-id']
if ($sessionId -is [array]) { $sessionId = $sessionId[0] }
$initResult = Read-SseResult -Body $init.Content
$version = $initResult.result.serverInfo.version
$serverName = $initResult.result.serverInfo.name

$sessionHeaders = $headers.Clone()
if ($sessionId) { $sessionHeaders['Mcp-Session-Id'] = $sessionId }

Invoke-WebRequest -Uri $Endpoint -Method Post -Headers $sessionHeaders -Body '{"jsonrpc":"2.0","method":"notifications/initialized"}' -TimeoutSec 30 -UseBasicParsing | Out-Null

$list = Invoke-WebRequest -Uri $Endpoint -Method Post -Headers $sessionHeaders -Body '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}' -TimeoutSec 30 -UseBasicParsing

$listResult = Read-SseResult -Body $list.Content
$tools = @($listResult.result.tools | ForEach-Object { $_.name } | Sort-Object)

$unexpected = @($tools | Where-Object { $Expected -notcontains $_ })
$missing = @($Expected | Where-Object { $tools -notcontains $_ })
$ok = ($unexpected.Count -eq 0 -and $missing.Count -eq 0)

$record = [ordered]@{
    ts         = (Get-Date).ToString('o')
    endpoint   = $Endpoint
    server     = $serverName
    version    = $version
    tools      = $tools
    tool_count = $tools.Count
    unexpected = $unexpected
    missing    = $missing
    ok         = $ok
}
Add-Content -Path $LogPath -Value ($record | ConvertTo-Json -Compress -Depth 5)

if (-not $Quiet) {
    Write-Host "exa-probe: $serverName v$version -- $($tools.Count) tool(s): $($tools -join ', ')"
}

if (-not $ok) {
    Write-Warning 'exa-probe: TOOL SURFACE CHANGED -- kill condition met.'
    if ($unexpected.Count) { Write-Warning "  new/unexpected: $($unexpected -join ', ')" }
    if ($missing.Count)    { Write-Warning "  missing: $($missing -join ', ')" }
    Write-Warning '  Pull the exa entry from .mcp.json today. See docs/EXA-MCP-AUDIT-REQUEST.md section 6.'
    exit 1
}

if (-not $Quiet) { Write-Host 'exa-probe: surface unchanged (audited 2 read-only tools). OK.' }
exit 0
