# The Auctus morning run (JARVIS-Auctus-Desk, weekdays 07:00 ET). Deterministic, zero-token: no `claude` call.
#   1. shu_drafts_index.ps1   read-only Outlook index: Drafts, Sent Items, Inbox (replies + bounces)
#   2. desk.py                today's list: calls, emails, LinkedIn, replies, dead drafts
#   3. followup.py            writes follow-ups 2-5 for today's due threads
#   4. followup_drafts.ps1    saves them to SHU Outlook Drafts as replies in each thread. NEVER sends.
# Needs classic Outlook open in Kenneth's logged-on session (COM), so the task runs only when he is logged on.
# Skips itself on a weekend or holiday, and when the box has under 1 GB free. Log: %LOCALAPPDATA%\jarvis\auctus-desk.log
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\auctus\outreach\morning.ps1
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$Repo = (Resolve-Path (Join-Path $S '..\..\..')).Path
$logDir = Join-Path $env:LOCALAPPDATA 'jarvis'
New-Item -ItemType Directory -Force $logDir | Out-Null
$log = Join-Path $logDir 'auctus-desk.log'
function Log([string]$m) { Add-Content -Path $log -Value ("{0}  {1}" -f (Get-Date -Format s), $m) -Encoding UTF8 }
$env:PYTHONIOENCODING = 'utf-8'
$freeMB = [int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024)
if ($freeMB -lt 1024) { Log "skip: $freeMB MB free"; exit 0 }
Push-Location $Repo
try {
  $today = (Get-Date).ToString('yyyy-MM-dd')
  Log ("index: " + (& powershell -NoProfile -File (Join-Path $S 'shu_drafts_index.ps1') 2>&1 | Out-String).Trim())
  Log ("desk: " + (& py -3 -I (Join-Path $S 'desk.py') --date $today 2>&1 | Out-String).Trim())
  $desk = Join-Path $S "desk\$today.json"
  if (-not (Test-Path $desk)) { Log 'no desk written: stop'; exit 1 }
  if (-not ((Get-Content -Raw -Encoding UTF8 $desk) | ConvertFrom-Json).business_day) { Log 'not a business day: no drafts'; exit 0 }
  Log ("followup: " + (& py -3 -I (Join-Path $S 'followup.py') --date $today 2>&1 | Out-String).Trim())
  Log ("precall reviews: " + (& py -3 -I (Join-Path $Repo 'os\auctus\reviewmine\precall.py') 2>&1 | Out-String).Trim())
  $out = Join-Path $S "followups\$today.json"
  if (Test-Path $out) {
    Log ("drafts: " + (& powershell -NoProfile -File (Join-Path $S 'followup_drafts.ps1') -File $out -Create 2>&1 | Out-String).Trim())
  }
} catch {
  Log ("ERROR: " + $_.Exception.Message); exit 1
} finally { Pop-Location }
