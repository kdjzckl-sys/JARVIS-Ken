# git-lock-heal.ps1 - clear a STALE .git/index.lock so the auto-commit Stop hook
# (.claude/hooks/auto-commit.ps1) and the watchdog's git-sync stop dying silently.
#
# WHY (ANVIL, 2026-10-09). A zero-byte index.lock left by a git process that died
# uncleanly blocks every `git add` until a human deletes it. The hook exits 0 by
# design, so the only symptom is a large `git status` next to an old `git log -1`.
# Four recurrences, each longer: 07-29 (~11.5h), 08-30 (~42h / 254 files),
# 09-12 (~4 days / 756 files), 10-07 (~41h / 613 files). Nothing cleared it.
#
# RULE - all three must hold, or nothing is touched:
#   1. the lock is ZERO bytes  (a live git op writes the new index INTO the lock,
#      so a non-empty lock may be a write in flight)
#   2. it is older than -MinAgeMinutes (default 2 since 2026-10-17; a real op holds it for ms-s)
#   3. no git.exe that could OWN it is running: started before the lock's mtime
#      (+5s) and not a `--no-optional-locks` reader. Later processes cannot own it.
#      ("no git at all" never happened with the editor and fleet polling, so the
#      healer starved.)
#
# Output, one line:
#   "git-lock: none"                                    exit 0
#   "HEALED stale .git/index.lock (...)"                exit 0   (also appended to runtime/git-lock-heal.log)
#   "WARN git-lock: index.lock present - <reason> ..."  exit 2   (left in place)
# Never throws. Local only: it removes one file and runs no git command that
# writes; it never commits and never pushes. Class C, no model.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\agents\git-lock-heal.ps1 [-DryRun]
[CmdletBinding()]
param(
  [string]$RepoRoot,
  [int]$MinAgeMinutes = 2,
  [switch]$DryRun
)
$ErrorActionPreference = 'Continue'
# RG8-P1-1 (ultron 2026-11-21): a planted core.fsmonitor or core.hooksPath (repo or global config)
# runs on the next `git status`/`git commit` as Kenneth. Config passed by environment outranks
# every config file, so pin both off for every git this script runs (measured: a planted
# fsmonitor fired without this block and did not fire with it).
$env:GIT_CONFIG_COUNT = '2'
$env:GIT_CONFIG_KEY_0 = 'core.fsmonitor'; $env:GIT_CONFIG_VALUE_0 = 'false'
$env:GIT_CONFIG_KEY_1 = 'core.hooksPath'; $env:GIT_CONFIG_VALUE_1 = 'NUL'
try {
  if (-not $RepoRoot) {
    $sd = $PSScriptRoot; if (-not $sd) { $sd = Split-Path -Parent $MyInvocation.MyCommand.Path }
    $RepoRoot = Join-Path $sd '..\..'
  }
  $RepoRoot = (Resolve-Path $RepoRoot).Path
  $lock = Join-Path $RepoRoot '.git\index.lock'
  if (-not (Test-Path -LiteralPath $lock)) { Write-Output 'git-lock: none'; exit 0 }

  $fi     = Get-Item -LiteralPath $lock -Force
  $ageMin = [math]::Round(((Get-Date) - $fi.LastWriteTime).TotalMinutes, 1)
  $ageTxt = if ($ageMin -ge 120) { '{0:N1}h' -f ($ageMin / 60) } else { '{0}m' -f $ageMin }
  # Only the git process that CREATED the lock can own it, and it must have started before
  # the lock's mtime. A git that started later would have failed to create the lock.
  # "Any git running" starved this healer: editor/Claude UI pollers and fleet `git config`
  # reads run near-constantly (JARVIS, 2026-10-17). So count only git processes that started
  # before the lock (+5s slack) and are not --no-optional-locks readers.
  $gits = @()
  try {
    $cutoff = $fi.LastWriteTime.AddSeconds(5)
    $gits = @(Get-CimInstance Win32_Process -Filter "Name='git.exe'" -ErrorAction Stop |
      Where-Object { $_.CreationDate -le $cutoff -and (-not $_.CommandLine -or $_.CommandLine -notmatch '--no-optional-locks') } |
      ForEach-Object { [pscustomobject]@{ Id = $_.ProcessId } })
  } catch {
    $gits = @(Get-Process -Name git -ErrorAction SilentlyContinue)
  }

  $why = @()
  if ($fi.Length -gt 0)           { $why += ("non-empty ({0} bytes): may be a write in flight" -f $fi.Length) }
  if ($ageMin -lt $MinAgeMinutes) { $why += ("younger than {0}m" -f $MinAgeMinutes) }
  if ($gits.Count -gt 0)          { $why += ("git running (pid {0})" -f (($gits | ForEach-Object { $_.Id }) -join ',')) }

  if ($why.Count -gt 0) {
    Write-Output ("WARN git-lock: index.lock present - {0}; age {1}, left in place" -f ($why -join '; '), $ageTxt)
    exit 2
  }

  $pending = @(& git -C $RepoRoot status --porcelain --untracked-files=no 2>$null).Count
  $line = "HEALED stale .git/index.lock (0 bytes, age {0}, mtime {1}, no git running; {2} tracked changes waiting)" -f `
    $ageTxt, $fi.LastWriteTime.ToString('yyyy-MM-dd HH:mm'), $pending
  if ($DryRun) { Write-Output ("DRY-RUN would have: " + $line); exit 0 }

  Remove-Item -LiteralPath $lock -Force -ErrorAction Stop
  $logDir = Join-Path $RepoRoot 'runtime'
  if (Test-Path $logDir) {
    try { Add-Content -Path (Join-Path $logDir 'git-lock-heal.log') -Value ("{0} {1}" -f (Get-Date -Format s), $line) -Encoding ascii } catch { }
  }
  Write-Output $line
  exit 0
} catch {
  Write-Output ("WARN git-lock: heal failed - {0}" -f $_.Exception.Message)
  exit 2
}
