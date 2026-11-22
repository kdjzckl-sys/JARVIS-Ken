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
  the site (Resend segment, Kenneth 2026-11-22). The 176-address prospect list is not
  a subscriber list: it is never imported into the segment, and any mail to it stays
  manual, per areas/auctus/newsletter/README.md.

  Hardening (ultron gate 2026-11-22, os/forge/audits/2026-11-22-auctus-resend-forms.md):
    P2-3  -Date is for -DryRun only.
    P3-4  the commit names its paths, so nothing else staged in the site repo ships.
    P1-2  the Resend key is loaded process-scoped around the mail call only, from a
          DPAPI file (%LOCALAPPDATA%\jarvis\resend-newsletter.xml) when it exists.
    11-17 any failure is written to ship.log (the 11-17 run exited 1 with no log line),
          and a render that stages nothing is a clean "no change", not a failed commit.

.PARAMETER DryRun
  Render and report, but do not commit, push or mail.

.PARAMETER Date
  Treat this ISO date as today. For testing a future Tuesday, with -DryRun only.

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

$Jarvis  = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$Site    = 'C:\Users\lionelke\Downloads\Auctus Website New'
$LogDir  = Join-Path $Jarvis 'runtime\newsletter'
$Log     = Join-Path $LogDir 'ship.log'
$KeyFile = Join-Path $env:LOCALAPPDATA 'jarvis\resend-newsletter.xml'

function Write-Log($msg) {
  $line = "{0}  {1}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $msg
  Write-Host $line
  if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Force $LogDir | Out-Null }
  Add-Content -Path $Log -Value $line -Encoding utf8
}

# Every terminating error lands in ship.log before the script exits non-zero.
trap {
  Write-Log "FAILED: $_"
  break
}

if ($PSBoundParameters.ContainsKey('Date') -and -not $DryRun) { throw '-Date is for -DryRun only (a live ship always uses today)' }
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
    Write-Log "DRY RUN - not committing, not pushing, not mailing"
    return
  }

  # Only the newsletter and the sitemap. Never sweep up unrelated edits in the
  # site repo - a scheduled job must not publish work someone left half-done.
  git add -- newsletter sitemap.xml
  if ($LASTEXITCODE -ne 0) { throw "git add failed (exit $LASTEXITCODE)" }

  # A status that shows a change git then normalizes away (line endings) stages nothing;
  # that is "no change", not a failed commit.
  git diff --cached --quiet -- newsletter sitemap.xml
  if ($LASTEXITCODE -eq 0) {
    Write-Log "no staged change after git add (line-ending or stat-only difference) - nothing to publish"
    return
  }

  $msg = "Publish The Bottleneck through $Date ($published issue(s) live)"
  git commit -m $msg -- newsletter sitemap.xml
  if ($LASTEXITCODE -ne 0) { throw "git commit failed (exit $LASTEXITCODE)" }

  git push origin main
  if ($LASTEXITCODE -ne 0) { throw "git push failed (exit $LASTEXITCODE) - site NOT updated, nothing mailed" }

  Write-Log "PUBLISHED - pushed to main; Vercel redeploys on push"

  # Email the new issue to the people who subscribed on the site (Kenneth 2026-11-22). send_issue.py mails only an
  # unheld issue dated in the last 3 days, at most once, only to the Resend newsletter segment. It can never fail the
  # ship: the site is already live at this point.
  $bstr = [IntPtr]::Zero
  $ErrorActionPreference = 'Continue'
  try {
    if (Test-Path $KeyFile) {
      $sec  = Import-Clixml $KeyFile
      $bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($sec)
      $env:RESEND_API_KEY = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($bstr)
      Write-Log "  mail: key loaded for this call only (DPAPI)"
    } elseif ($env:RESEND_API_KEY) {
      Write-Log "  mail: WARN key read from the User environment (P1-2 owed: move it to $KeyFile)"
    }
    $mail = & python (Join-Path $PSScriptRoot 'send_issue.py') 2>&1
    $code = $LASTEXITCODE
    $mail | ForEach-Object { Write-Log "  mail: $_" }
    Write-Log "  mail: send_issue exit $code"
  } catch {
    Write-Log "  mail: error $_"
  } finally {
    if ($bstr -ne [IntPtr]::Zero) { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr) }
    Remove-Item Env:RESEND_API_KEY -ErrorAction SilentlyContinue
    $ErrorActionPreference = 'Stop'
  }
}
finally {
  Pop-Location
}
