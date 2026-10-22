<#
  goals-lib.ps1 — shared goal-file parsing + gate evaluation.

  The single source of truth for "is this goal done?". Dot-sourced by BOTH
  goal-runner.ps1 (drives short goals) and goal-reap.ps1 (retires done goals) so
  the two can never disagree about whether a gate is green. ASCII-only, PS 5.1.
#>

function Get-Field([string]$text, [string]$name) {
  $m = [regex]::Match($text, "(?m)^$name`:\s*(.+?)\s*$")
  if ($m.Success) { return $m.Groups[1].Value.Trim() } else { return $null }
}

function Test-Gate([string]$text, [string]$file, [string]$RepoRoot = $RepoRoot) {
  # Returns @{ mode; green; detail }. $RepoRoot defaults to the caller's scope so
  # goal-runner's existing 2-arg calls keep working; goal-reap passes it explicitly.
  $gateLine = Get-Field $text 'gate'
  # checklist mode
  if (-not $gateLine -or $gateLine -match '^checklist') {
    $unchecked = ([regex]::Matches($text, '(?m)^\s*-\s*\[\s\]')).Count
    return @{ mode='checklist'; green=($unchecked -eq 0); detail="$unchecked unchecked box(es)" }
  }
  # command mode: extract between the first pair of backticks
  $cm = [regex]::Match($gateLine, '`([^`]+)`')
  if (-not $cm.Success) { return @{ mode='cmd'; green=$false; detail="unparseable gate: $gateLine" } }
  $cmd = $cm.Groups[1].Value
  Push-Location $RepoRoot
  # A failing gate command (non-zero exit, missing file, stderr) must mean "not
  # green" — NOT crash the caller. Drop to Continue so NativeCommandError under
  # Stop can't abort, and treat any failure as short.
  $prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
  try { $out = & cmd /c $cmd 2>&1 | Out-String; $code = $LASTEXITCODE }
  catch { $out = "$_"; $code = 1 }
  finally { $ErrorActionPreference = $prev; Pop-Location }
  $detail = ($out.Trim() -replace '\s+',' ')
  # HOLD (2026-10-09): a volume gate may exit 0 with a [HOLD] verdict when the
  # unconsumed backlog is over its cap (bin/loops/gates/content-drop.ps1). Exit 0
  # is what stops an agent-loop already in flight; but a hold is NOT done, so it
  # is never green here - goal-reap must not retire a goal on it, and goal-runner
  # reports it as [hold] with the reason instead of [green].
  if (($code -eq 0) -and ($out -match '\[HOLD\]')) {
    return @{ mode='cmd'; green=$false; hold=$true; detail=$detail }
  }
  # require_checklist:true -> done needs the cmd gate AND no unchecked boxes.
  $reqField = Get-Field $text 'require_checklist'
  if ($reqField -and ($reqField -match '^(true|yes|1)$')) {
    $unchecked = ([regex]::Matches($text, '(?m)^\s*-\s*\[\s\]')).Count
    return @{ mode='cmd+list'; green=(($code -eq 0) -and ($unchecked -eq 0)); detail="$detail | $unchecked unchecked" }
  }
  return @{ mode='cmd'; green=($code -eq 0); detail=$detail }
}

function Test-Cadence([string]$text, [datetime]$When = (Get-Date)) {
  # Returns @{ due; cadence; today }. Shared by goal-runner.ps1 (nightly pass) and
  # goal-watch.ps1 (hourly gate watcher) so the two can never disagree about whether
  # a goal is due today. Absent or 'nightly'/'daily' => due every day. 'weekly:Mon,Thu'
  # => due only on the listed weekdays. Anything else is treated as due (the old
  # inline behavior in goal-runner, kept byte-for-byte in meaning).
  $cadence = Get-Field $text 'cadence'
  $today   = $When.DayOfWeek.ToString().Substring(0,3).ToLower()   # mon,tue,...
  if (-not $cadence -or $cadence -match '^(nightly|daily)$') { return @{ due=$true; cadence=$cadence; today=$today } }
  $wm = [regex]::Match($cadence, '^\s*weekly:\s*(.+)$')
  if (-not $wm.Success) { return @{ due=$true; cadence=$cadence; today=$today } }
  $days = @($wm.Groups[1].Value -split '[,\s]+' | Where-Object { $_ } |
            ForEach-Object { $_.Substring(0, [Math]::Min(3, $_.Length)).ToLower() })
  return @{ due=($today -in $days); cadence=$cadence; today=$today }
}
