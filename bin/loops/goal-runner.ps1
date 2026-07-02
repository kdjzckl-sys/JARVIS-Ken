<#
  goal-runner.ps1 — drives the goals/ layer.

  For each active goal file in goals/*.md:
    1. parse its frontmatter (owner / gate / status)
    2. evaluate the gate (a command that exits 0, OR a checklist with no unchecked boxes)
    3. if green  -> done, nothing to do
       if short  -> DRY-RUN: report what it WOULD run (no spend)
                    LIVE (-Live): loop the owner agent via agent-loop.ps1 until the
                    gate passes or caps hit

  SAFE BY DEFAULT: without -Live it dispatches nothing and spends nothing. Activation
  (cron) is separate — see install-cron. ASCII-only (Windows PowerShell 5.1 / ANSI).

  Usage:
    # dry-run every goal (default):
    powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\goal-runner.ps1
    # live-run one goal:
    powershell ... -File bin\loops\goal-runner.ps1 -Live -Only auctus-pipeline
#>
[CmdletBinding()]
param(
  [switch]$Live,
  [string]$Only,                                   # run one goal slug (filename without .md)
  [string]$GoalsDir,
  [string]$RepoRoot,
  [int]$MaxItersPerGoal = 12,
  [double]$MaxUsdPerGoal = 8.0,
  [string]$Model = "claude-sonnet-4-6"
)
$ErrorActionPreference = "Stop"
# Resolve paths in the body — $PSScriptRoot is not reliably populated in PS 5.1
# param-default expressions.
$scriptDir = $PSScriptRoot
if (-not $scriptDir) { $scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path }
if (-not $RepoRoot)  { $RepoRoot  = Join-Path $scriptDir '..\..' }
$RepoRoot  = (Resolve-Path $RepoRoot).Path
if (-not $GoalsDir)  { $GoalsDir  = Join-Path $RepoRoot 'goals' }
$AgentLoop = Join-Path $scriptDir "agent-loop.ps1"

function Get-Field([string]$text, [string]$name) {
  $m = [regex]::Match($text, "(?m)^$name`:\s*(.+?)\s*$")
  if ($m.Success) { return $m.Groups[1].Value.Trim() } else { return $null }
}

function Test-Gate([string]$text, [string]$file) {
  # Returns @{ mode; green; detail }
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
  # green" — NOT crash the whole runner. Drop to Continue so NativeCommandError
  # under Stop can't abort, and treat any failure as short.
  $prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
  try { $out = & cmd /c $cmd 2>&1 | Out-String; $code = $LASTEXITCODE }
  catch { $out = "$_"; $code = 1 }
  finally { $ErrorActionPreference = $prev; Pop-Location }
  $detail = ($out.Trim() -replace '\s+',' ')
  # require_checklist:true -> done needs the cmd gate AND no unchecked boxes, so the
  # dry-run report matches the live path (which sets requirePlanComplete).
  $reqField = Get-Field $text 'require_checklist'
  if ($reqField -and ($reqField -match '^(true|yes|1)$')) {
    $unchecked = ([regex]::Matches($text, '(?m)^\s*-\s*\[\s\]')).Count
    return @{ mode='cmd+list'; green=(($code -eq 0) -and ($unchecked -eq 0)); detail="$detail | $unchecked unchecked" }
  }
  return @{ mode='cmd'; green=($code -eq 0); detail=$detail }
}

$files = Get-ChildItem -Path $GoalsDir -Filter '*.md' -File | Where-Object { $_.Name -ne 'README.md' }
if ($Only) { $files = $files | Where-Object { $_.BaseName -eq $Only } }
if (-not $files) { Write-Output "no goal files matched."; exit 0 }

Write-Output ("goal-runner {0} | {1} goal(s) | repo {2}" -f $(if($Live){'LIVE'}else{'DRY-RUN'}), $files.Count, $RepoRoot)
Write-Output ("-" * 70)

foreach ($f in $files) {
  $text   = Get-Content $f.FullName -Raw
  $slug   = $f.BaseName
  $owner  = Get-Field $text 'owner'
  $status = Get-Field $text 'status'
  $goalLn = ([regex]::Match($text, '(?m)^#\s*Goal:\s*(.+?)\s*$')).Groups[1].Value

  if ($status -ne 'active') {
    Write-Output ("[skip] {0,-18} status={1} ({2})" -f $slug, $status, $goalLn); continue
  }
  if (-not $owner) {
    Write-Output ("[skip] {0,-18} no owner field" -f $slug); continue
  }

  $gate = Test-Gate $text $f.FullName
  if ($gate.green) {
    Write-Output ("[green] {0,-18} owner={1,-9} gate OK -> nothing to do | {2}" -f $slug, $owner, $gate.detail)
    continue
  }

  if (-not $Live) {
    Write-Output ("[WOULD-RUN] {0,-14} owner={1,-9} gate {2} SHORT | {3} | up to {4} iters / `$$MaxUsdPerGoal" -f `
      $slug, $owner, $gate.mode, $gate.detail, $MaxItersPerGoal)
    continue
  }

  # --- LIVE: delegate to the tested agent-loop harness -----------------------
  $gateLine = Get-Field $text 'gate'
  $cm = [regex]::Match($gateLine, '`([^`]+)`')
  $gateArr = if ($cm.Success) { @(@{ name = $slug; cmd = $cm.Groups[1].Value }) } else { @() }
  # require_checklist:true makes "done" = gate green AND no unchecked boxes. Without
  # it, a goal with a cmd gate is done the moment the gate passes (correct for
  # count-style gates); a safety gate like altego-smoke needs the checklist too.
  $reqField = Get-Field $text 'require_checklist'
  $requirePlan = if ($reqField) { $reqField -match '^(true|yes|1)$' } else { ($gateArr.Count -eq 0) }
  $cfg = @{
    agent          = $owner
    projectDir     = $RepoRoot
    goalFile       = "goals/$($f.Name)"
    planFile       = "goals/$($f.Name)"           # checkboxes live in the same file
    gate           = $gateArr
    model          = $Model
    maxIters       = $MaxItersPerGoal
    maxUsd         = $MaxUsdPerGoal
    gitCheckpoint  = $false                        # auto-commit Stop hook handles commits
    requirePlanComplete = $requirePlan             # done = gate green (+ checklist if required)
    promptTemplate = "Act as the {agent} subagent (see .claude/agents/{agent}.md). Read {goalFile} " +
                     "(the goal + its checklist). Latest gate (authoritative): {gate}. Make ONE verified " +
                     "increment toward the FIRST unchecked objective, confirm it yourself, check that box " +
                     "off in {goalFile} only if it is truly done, then stop. Never auto-send anything. " +
                     "If blocked by something only Kenneth can do, note it in the file and stop."
  }
  $cfgPath = Join-Path $PSScriptRoot "configs\$slug.loop.json"
  [System.IO.File]::WriteAllText($cfgPath, ($cfg | ConvertTo-Json -Depth 8), (New-Object System.Text.UTF8Encoding($false)))
  Write-Output ("[LIVE] {0,-18} owner={1} -> agent-loop ({2} iters / `$$MaxUsdPerGoal)" -f $slug, $owner, $MaxItersPerGoal)
  & powershell -NoProfile -ExecutionPolicy Bypass -File $AgentLoop -ConfigPath $cfgPath -ProjectDir $RepoRoot
}

Write-Output ("-" * 70)
Write-Output "goal-runner done."
