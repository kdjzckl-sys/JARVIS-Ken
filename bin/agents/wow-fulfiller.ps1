# wow-fulfiller.ps1 — drain the WOW multi-tenant "give me new leads" queue.
#
# Thin wrapper around bin/wow-lead-fulfiller.js: allocates fresh master-pool
# copies into each requesting user's private pool + runs standing auto-growth.
# Draft-only, no web ingestion (see the .js header for lethal-trifecta notes).
#
# Needs SUPABASE_SERVICE_ROLE_KEY (or SUPABASE_SERVICE_KEY) in
#   areas/internships/wow-brand/.env.local
# Without it the fulfiller exits 2 and logs a clear SKIP.
#
# Usage:
#   pwsh -File bin/agents/wow-fulfiller.ps1
#   pwsh -File bin/agents/wow-fulfiller.ps1 -DryRun
[CmdletBinding()]
param([switch]$DryRun, [switch]$NoGrowth)
$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$Script   = Join-Path $RepoRoot "bin\wow-lead-fulfiller.js"
$LogDir   = Join-Path $RepoRoot "runtime\wow"
$Stamp    = Get-Date -Format "yyyy-MM-dd_HHmmss"
if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir -Force | Out-Null }
$Log = Join-Path $LogDir "fulfiller-$Stamp.log"

function Write-Log($msg) {
  $line = "[{0}] {1}" -f (Get-Date -Format "HH:mm:ss"), $msg
  Write-Host $line; Add-Content -Path $Log -Value $line
}

if (-not (Test-Path $Script)) { Write-Error "fulfiller not found: $Script" }

$args = @($Script)
if ($DryRun)   { $args += "--dry-run" }
if ($NoGrowth) { $args += "--no-growth" }

Write-Log "=== WOW fulfiller start (dryrun=$DryRun growth=$([bool](-not $NoGrowth))) ==="
$prev = $ErrorActionPreference; $ErrorActionPreference = "Continue"
try {
  Push-Location $RepoRoot
  & node @args 2>&1 | ForEach-Object { Write-Log "  $_" }
  $code = $LASTEXITCODE
} finally { Pop-Location; $ErrorActionPreference = $prev }
Write-Log "=== WOW fulfiller done (exit $code) ==="
exit $code
