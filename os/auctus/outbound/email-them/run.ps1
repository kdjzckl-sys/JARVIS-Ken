param([Parameter(Mandatory = $true)][ValidatePattern('^[a-z0-9][a-z0-9-]{0,120}$')][string]$Id)
# Kenneth 2026-11-12: "it should automatically draft it when the note saves".
# Fired detached by the cockpit when a pipeline save lands a note that says "email them/her/him"
# (jarvis-ui/apps/web/lib/emailThem.ts). Builds that one lead's draft, then saves it to SHU Outlook
# Drafts. Never sends. One run at a time (named mutex), so two quick saves can't draft twice.
# Log: runtime/email-them.log
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$R = (Resolve-Path (Join-Path $S '..\..\..\..')).Path
$log = Join-Path $R 'runtime\email-them.log'
function Log([string]$m) { Add-Content -Path $log -Encoding utf8 -Value ("{0}  {1}  {2}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $Id, $m) }
$mx = New-Object System.Threading.Mutex($false, 'Local\jarvis-email-them')
try { $got = $mx.WaitOne([TimeSpan]::FromMinutes(5)) } catch [System.Threading.AbandonedMutexException] { $got = $true }
if (-not $got) { Log 'skipped: another draft run held the lock for 5 min'; exit 0 }
try {
  $py = (Get-Command python -ErrorAction SilentlyContinue).Source
  if (-not $py) { $py = (Get-Command py -ErrorAction SilentlyContinue).Source }
  if (-not $py) { Log 'ERROR no python on PATH'; exit 1 }
  $out = & $py -X utf8 (Join-Path $S 'build.py') --id $Id 2>&1 | Out-String
  Log ('build: ' + ($out.Trim() -replace '\s+', ' '))
  $pending = Join-Path $S "pending\$Id.json"
  if (Test-Path $pending) {
    $o = & (Join-Path $S 'outlook_drafts.ps1') -File $pending -Create 2>&1 | Out-String
    Log ('outlook: ' + ($o.Trim() -replace '\s+', ' '))
    Remove-Item $pending -Force
  }
} catch {
  Log ('ERROR ' + $_.Exception.Message)
} finally {
  $mx.ReleaseMutex(); $mx.Dispose()
}
