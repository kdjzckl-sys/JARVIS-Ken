# Alt. Ego friends beta -- prod database setup (checklist steps 2 + 8). Kenneth runs this.
# Usage (PowerShell):  & "$HOME\Downloads\JARVIS\os\altego\beta-launch\prod-db-setup.ps1"
#
# What it does, against Neon project Alt-Ego, branch `main` (endpoint ep-wild-dew-ay5klm75):
#   1. db:push   -- creates/updates the 12 tables (additive, safe to re-run)
#   2. db:seed   -- upserts the 12 published courses (safe to re-run)
#   3. creates the read-only `altego_metrics` role for `npm run metrics:beta`
#      and saves METRICS_DATABASE_URL into server\.env (never printed)
#
# It derives the main-branch URL from server\.env by swapping the endpoint host;
# your local .env currently points at the TEST copy (ep-ancient-cherry / smoke-signup-2026-09-05).
# Nothing is printed except hostnames and results.

$ErrorActionPreference = 'Stop'
$server = Join-Path $HOME 'Downloads\Alt.-Ego-\server'
Set-Location $server

$TEST_EP = 'ep-ancient-cherry-ayhyqtcw'
$MAIN_EP = 'ep-wild-dew-ay5klm75'

$envLine = (Get-Content .env | Where-Object { $_ -match '^DATABASE_URL=' } | Select-Object -First 1)
if (-not $envLine) { throw 'DATABASE_URL not found in server\.env' }
$localUrl = $envLine.Substring('DATABASE_URL='.Length).Trim().Trim('"')
$mainUrl = $localUrl.Replace($TEST_EP, $MAIN_EP)
if ($mainUrl -notmatch $MAIN_EP) { throw "Could not derive the main-branch URL (expected host $TEST_EP in .env)" }
Write-Host "Target: $(([uri]$mainUrl).Host)  (Neon main)" -ForegroundColor Cyan

$env:DATABASE_URL = $mainUrl

Write-Host "`n[1/3] db:push" -ForegroundColor Yellow
npm run db:push
if ($LASTEXITCODE -ne 0) { throw 'db:push failed' }

Write-Host "`n[2/3] db:seed" -ForegroundColor Yellow
npm run db:seed
if ($LASTEXITCODE -ne 0) { throw 'db:seed failed' }

Write-Host "`n[3/3] read-only metrics role" -ForegroundColor Yellow
$pw = node -e "process.stdout.write(require('crypto').randomBytes(24).toString('base64url'))"
$sql = @"
do `$`$ begin
  if not exists (select 1 from pg_roles where rolname = 'altego_metrics') then
    execute format('create role altego_metrics login password %L', '$pw');
  else
    execute format('alter role altego_metrics with login password %L', '$pw');
  end if;
end `$`$;
grant usage on schema public to altego_metrics;
grant select on public.events, public.feedback, public.users, public.profiles to altego_metrics;
alter role altego_metrics set default_transaction_read_only = on;
"@
$env:SETUP_SQL = $sql
node --input-type=module -e "import pg from 'pg'; const c = new pg.Client({ connectionString: process.env.DATABASE_URL, ssl: { rejectUnauthorized: false } }); await c.connect(); await c.query(process.env.SETUP_SQL); await c.end(); console.log('altego_metrics ready (read-only)');"
if ($LASTEXITCODE -ne 0) { throw 'role setup failed' }
Remove-Item Env:SETUP_SQL

$u = [System.UriBuilder]$mainUrl
$u.UserName = 'altego_metrics'
$u.Password = $pw
$metricsUrl = $u.Uri.AbsoluteUri
$lines = Get-Content .env | Where-Object { $_ -notmatch '^METRICS_DATABASE_URL=' }
# No BOM: a BOM on line 1 would corrupt the first variable for dotenv.
[System.IO.File]::WriteAllLines((Join-Path $server '.env'), [string[]]($lines + "METRICS_DATABASE_URL=$metricsUrl"), (New-Object System.Text.UTF8Encoding($false)))
Write-Host 'METRICS_DATABASE_URL saved to server\.env' -ForegroundColor Green

Write-Host "`nSmoke test of the metrics role:" -ForegroundColor Yellow
$env:METRICS_DATABASE_URL = $metricsUrl
npm run metrics:beta
Remove-Item Env:DATABASE_URL, Env:METRICS_DATABASE_URL
Write-Host "`nDone. For Render, DATABASE_URL = the main-branch pooled string from the Neon console (host $MAIN_EP-pooler...)." -ForegroundColor Green
