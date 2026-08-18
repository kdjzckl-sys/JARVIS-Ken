# mail-activity.ps1 - cron wrapper for bin/crm/mail_activity.py
#
# The linker itself is Python (stdlib imaplib). PowerShell has no native IMAP
# client, and pulling in MailKit would add a dependency for zero benefit when
# jarvis-voice already proves the stdlib path. This wrapper exists only so the
# job joins the existing scheduled-task fleet the same way everything else does.
#
# ASCII only, deliberately: Write/Edit strips the UTF-8 BOM from .ps1 files and
# any non-ASCII character then decodes as mojibake that can terminate a string.
#
# Usage:
#   .\mail-activity.ps1                 # dry run - prints rows, writes nothing
#   .\mail-activity.ps1 -Commit         # append to log.csv
#   .\mail-activity.ps1 -SinceDays 90 -Commit
#
# Credential: $env:JARVIS_MAIL_ACTIVITY_PASSWORD (Gmail app password).
# See bin/crm/README.md.

[CmdletBinding()]
param(
    [switch]$Commit,
    [int]$SinceDays = 30,
    [string]$Pipeline = "auctus",
    [switch]$Verbose_
)

$ErrorActionPreference = "Stop"

$scriptDir = $PSScriptRoot
$py = Join-Path $scriptDir "mail_activity.py"
if (-not (Test-Path $py)) { throw "mail_activity.py not found next to this wrapper" }

if (-not $env:JARVIS_MAIL_ACTIVITY_PASSWORD) {
    Write-Host "JARVIS_MAIL_ACTIVITY_PASSWORD is not set - see bin/crm/README.md" -ForegroundColor Yellow
    exit 2
}

$python = (Get-Command python -ErrorAction SilentlyContinue).Source
if (-not $python) { throw "python not found on PATH" }

$cmdArgs = @($py, "--since-days", $SinceDays, "--pipeline", $Pipeline)
if ($Commit)   { $cmdArgs += "--commit" }
if ($Verbose_) { $cmdArgs += "--verbose" }

& $python @cmdArgs
exit $LASTEXITCODE
