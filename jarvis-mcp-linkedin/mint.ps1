# =============================================================================
# LinkedIn token mint - run this YOURSELF, in a shell you own.
#
#   powershell -ExecutionPolicy Bypass -File .\jarvis-mcp-linkedin\mint.ps1
#
# One command, start to finish: reads your app creds from mint-local.ps1 (local,
# gitignored), runs the OAuth mint, and stores the token as a Windows user env
# var. The token is NEVER printed - get-token.mjs writes it to a temp sink file
# which this script reads and then deletes. Nothing lands in your shell history,
# your scrollback, or an agent transcript.
#
# Do NOT run this as a background/scheduled task. It blocks waiting on a browser
# approval; a reaped listener is a dead auth URL, and that has already cost two
# attempts. Foreground, at the keyboard, or not at all.
# =============================================================================

$ErrorActionPreference = "Stop"
$dir = $PSScriptRoot
$src = Join-Path $dir "mint-local.ps1"

if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
  Write-Host "node is not on PATH. Open a terminal that has it." -ForegroundColor Red
  exit 1
}
if (-not (Test-Path $src)) {
  Write-Host "mint-local.ps1 not found - it holds the Client ID/Secret and is gitignored." -ForegroundColor Red
  exit 1
}

$text   = Get-Content $src -Raw
$id     = ([regex]'\$ClientId\s*=\s*"([^"]+)"').Match($text).Groups[1].Value
$secret = ([regex]'\$ClientSecret\s*=\s*"([^"]+)"').Match($text).Groups[1].Value
if (-not $id)     { $id     = Read-Host "LinkedIn Client ID" }
if (-not $secret) { $secret = Read-Host "LinkedIn Primary Client Secret" }
if (-not $id -or -not $secret) {
  Write-Host "Both values are required (LinkedIn app -> Auth tab)." -ForegroundColor Red
  exit 1
}

$sink = Join-Path ([System.IO.Path]::GetTempPath()) ("li-" + [guid]::NewGuid().ToString("N") + ".token")

Write-Host ""
Write-Host "A URL will print below. Open it in a browser signed in as YOURSELF" -ForegroundColor Cyan
Write-Host "(not the Page) and approve. This window waits for the redirect." -ForegroundColor Cyan
Write-Host ""

$env:LINKEDIN_CLIENT_ID     = $id
$env:LINKEDIN_CLIENT_SECRET = $secret
$env:LINKEDIN_TOKEN_OUT     = $sink
try {
  node (Join-Path $dir "get-token.mjs")
  $mintExit = $LASTEXITCODE
} finally {
  Remove-Item Env:LINKEDIN_CLIENT_ID     -ErrorAction SilentlyContinue
  Remove-Item Env:LINKEDIN_CLIENT_SECRET -ErrorAction SilentlyContinue
  Remove-Item Env:LINKEDIN_TOKEN_OUT     -ErrorAction SilentlyContinue
}

if ($mintExit -ne 0 -or -not (Test-Path $sink)) {
  Write-Host ""
  Write-Host "Mint did not complete. Nothing was stored." -ForegroundColor Red
  if (Test-Path $sink) { Remove-Item $sink -Force -ErrorAction SilentlyContinue }
  exit 1
}

try {
  $token = (Get-Content $sink -Raw).Trim()
  if (-not $token) { throw "sink file was empty" }
  [Environment]::SetEnvironmentVariable("LINKEDIN_ACCESS_TOKEN", $token, "User")
} finally {
  # The sink is the only place the token ever touched disk in the clear. Burn it.
  Remove-Item $sink -Force -ErrorAction SilentlyContinue
}

Write-Host ""
Write-Host ("Stored LINKEDIN_ACCESS_TOKEN ({0} chars) as a Windows user env var." -f $token.Length) -ForegroundColor Green
Write-Host "Sink file deleted. The token was never printed."
Write-Host ""
Write-Host "Next: fully QUIT and relaunch Claude Code / Cursor so the MCP servers" -ForegroundColor Yellow
Write-Host "respawn with it, then call linkedin_whoami to verify."
Write-Host "Posting stays OFF (dry-run) until LINKEDIN_ALLOW_POST=1 and Ultron clears it."
