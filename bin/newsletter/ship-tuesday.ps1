<#
.SYNOPSIS
  Publish the week's Bottleneck issue to auctussystemsops.com.

.DESCRIPTION
  Renders every issue with bin/newsletter/build.py, then commits and pushes the
  site repo. Vercel redeploys on every push to main, so the push IS the publish.

  An issue goes live when its send date is on or before today. Future issues are
  written to disk as noindex previews and are not linked from the hub, so this is
  safe to run any day - it only ever changes what is already due.

  After the push, send_issue.py emails the new issue to the people who SUBSCRIBED on
  the site (Resend segment, Kenneth 2026-11-22). It is off until its keys are set.
  The 176-address prospect list is not a subscriber list: it is never imported into
  the segment, and any mail to it stays manual, per areas/auctus/newsletter/README.md.

.PARAMETER DryRun
  Render and report, but do not commit or push.

.PARAMETER Date
  Treat this ISO date as today. For testing a future Tuesday.

.EXAMPLE
  pwsh bin/newsletter/ship-tuesday.ps1 -DryRun
  pwsh bin/newsletter/ship-tuesday.ps1 -Date 2026-09-01 -DryRun
#>
[CmdletBinding()]
param(
  [switch]$DryRun,
  [string]$Date = (Get-Date -Format 'yyyy-MM-dd')
)

$ErrorActionPreference = 'Stop'

$Jarvis = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$Site   = 'C:\Users\lionelke\Downloads\Auctus Website New'
$LogDir = Join-Path $Jarvis 'runtime\newsletter'
$Log    = Join-Path $LogDir 'ship.log'

function Write-Log($msg) {
  $line = "{0}  {1}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $msg
  Write-Host $line
  if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Force $LogDir | Out-Null }
  Add-Content -Path $Log -Value $line -Encoding utf8
}

if (-not (Test-Path $Site)) { throw "Site repo not found: $Site" }

# ---- render -----------------------------------------------------------------
Write-Log "render (as of $Date)"
$out = & python (Join-Path $PSScriptRoot 'build.py') --date $Date 2>&1
if ($LASTEXITCODE -ne 0) {
  Write-Log "BUILD FAILED"
  $out | ForEach-Object { Write-Log "  $_" }
  throw "build.py exited $LASTEXITCODE"
}
$out | ForEach-Object { Write-Log "  $_" }

$published = ($out | Select-String -Pattern '^\s+published:\s+(\d+)').Matches.Groups[1].Value

# ---- has anything actually changed? -----------------------------------------
Push-Location $Site
try {
  $dirty = git status --porcelain -- newsletter sitemap.xml
  if (-not $dirty) {
    Write-Log "no change - nothing to publish this week"
    return
  }
  Write-Log "changed files:"
  $dirty -split "`n" | Where-Object { $_ } | ForEach-Object { Write-Log "  $_" }

  if ($DryRun) {
    Write-Log "DRY RUN - not committing, not pushing"
    return
  }

  # Only the newsletter and the sitemap. Never sweep up unrelated edits in the
  # site repo - a scheduled job must not publish work someone left half-done.
  git add newsletter sitemap.xml
  if ($LASTEXITCODE -ne 0) { throw "git add failed" }

  $msg = "Publish The Bottleneck through $Date ($published issue(s) live)"
  git commit -m $msg
  if ($LASTEXITCODE -ne 0) { throw "git commit failed" }

  git push origin main
  if ($LASTEXITCODE -ne 0) { throw "git push failed - site NOT updated" }

  Write-Log "PUBLISHED - pushed to main; Vercel redeploys on push"

  # Email the new issue to the people who subscribed on the site (Kenneth 2026-11-22). send_issue.py mails only an
  # issue dated in the last 3 days, only once, only to the Resend newsletter segment, and exits 4 until its keys are
  # set. It can never fail the ship: the site is already live at this point.
  try {
    $mail = & python (Join-Path $PSScriptRoot 'send_issue.py') --date $Date 2>&1
    $mail | ForEach-Object { Write-Log "  mail: $_" }
  } catch {
    Write-Log "  mail: error $_"
  }
}
finally {
  Pop-Location
}
