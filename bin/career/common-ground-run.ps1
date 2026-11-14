# OUTCRY common-ground refresh, unattended. Kenneth 2026-11-12: "create a workflow that updates by itself".
#   powershell -NoProfile -File bin/career/common-ground-run.ps1            # weekly sweep (Claude, Opus)
#   powershell -NoProfile -File bin/career/common-ground-run.ps1 -Tracker  # tracker rebuild only (Class C, no model)
# Guards: skips (exit 0, logged) under 1500 MB free RAM or while another run holds the lock.
# Drafts only. The prompt forbids sends, posts and any browser/LinkedIn automation, and the tool list blocks them too.
param([switch]$Tracker, [int]$MaxTurns = 120, [string]$Model = "claude-opus-5-5")
$ErrorActionPreference = "Continue"
$Repo = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Set-Location $Repo
$Dir = Join-Path $Repo "os\career\common-ground"
$Log = Join-Path $Dir "runs.log"
$Lock = Join-Path $Dir ".run.lock"
function Note($m) { Add-Content -Path $Log -Value ("{0}  {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm"), $m) -Encoding utf8 }

if ($Tracker) {
  # START line first: on 2026-11-13 a Windows restart killed the 16:17 catch-up run mid-build and left no trace.
  Note "tracker rebuild START"
  $out = & py -3 os/career/st-workbook/build.py 2>&1 | Out-String
  Note ("tracker rebuild: " + (($out -split "`n" | Where-Object { $_ -match "wrote|inputs" }) -join " | ").Trim())
  exit 0
}

$free = [int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024)
if ($free -lt 1500) { Note "SKIPPED weekly sweep: RAM $free MB free (floor 1500)"; exit 0 }
if (Test-Path $Lock) {
  if (((Get-Date) - (Get-Item $Lock).LastWriteTime).TotalHours -lt 4) { Note "SKIPPED weekly sweep: another run holds the lock"; exit 0 }
  Remove-Item $Lock -Force
}
Set-Content -Path $Lock -Value $PID
try {
  Note "weekly sweep START (RAM $free MB)"
  $prompt = (Get-Content (Join-Path $Dir "weekly-prompt.md") -Raw) + "`n`nToday is $(Get-Date -Format yyyy-MM-dd)."
  # ALLOWLIST, not bypass: anything not named here is auto-denied (no browser, no LinkedIn, no mail, no sends,
  # no writes outside the CRM contacts and os/career, no shell beyond the two Class C helpers and BrokerCheck reads).
  $allow = "Read,Grep,Glob,WebSearch,WebFetch,Agent," +
           "Write(areas/network/contacts/**),Edit(areas/network/contacts/**),Write(os/career/**),Edit(os/career/**)," +
           "Bash(py -3 bin/career/common_ground.py:*),Bash(py -3 bin/career/brokercheck_confirm.py:*),Bash(py -3 os/career/st-workbook/build.py:*)," +
           "Bash(curl -s https://api.brokercheck.finra.org/*),Bash(grep:*),Bash(ls:*)"
  $out = $prompt | & claude -p --output-format text --permission-mode dontAsk --allowedTools $allow `
                     --max-turns $MaxTurns --model $Model 2>&1 | Out-String
  $tail = ($out.Trim() -split "`n" | Select-Object -Last 8) -join " "
  Note ("weekly sweep DONE: " + $tail)
  $stats = & py -3 bin/career/common_ground.py stats 2>&1 | Out-String
  Note ("store: " + $stats.Trim())
} finally {
  Remove-Item $Lock -Force -ErrorAction SilentlyContinue
}
