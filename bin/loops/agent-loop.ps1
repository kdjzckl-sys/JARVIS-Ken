<#
  agent-loop.ps1  —  generic plan -> act -> verify -> repeat harness (Windows PowerShell 5.1).

  Ultron's build-loop, generalized: every loopable agent is a *.loop.json describing its gate,
  its goal, and its per-iteration prompt. The rule that decides whether an agent CAN loop:
  its "done" must be a command that exits 0. Code agents gate on tests; lead-gen on a leads
  validator; queue agents on an empty queue. Taste agents (copy, strategy, prose) have no honest
  gate -> don't loop them unattended.

  Ported from the pwsh original to Windows PowerShell 5.1 (the runtime the rest of JARVIS uses).
  Key changes vs the source doc:
    * permissionMode is mapped/validated against the REAL Claude CLI values
      (default | acceptEdits | plan | bypassPermissions). Legacy "auto"/"dontAsk" are remapped.
    * NotifyUrl defaults to :8350 (the dashboard) so it never collides with the :8300 JARVIS bus.
    * The guard hook is scoped to THIS loop's claude runs via `--settings`, so it never touches
      your interactive Claude Code session or the target repo's own config.

  Requires: Windows PowerShell 5.1+, Claude Code CLI on PATH (authenticated), git (if the config
  sets gitCheckpoint:true).

  Usage:
    powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\agent-loop.ps1 `
      -ConfigPath bin\loops\configs\ultron.loop.json -ProjectDir C:\code\my-product
#>
[CmdletBinding()]
param(
  [Parameter(Mandatory)] [string]$ConfigPath,
  [string]$ProjectDir,
  [string]$NotifyUrl = "http://localhost:8350/event",   # dashboard ingest (see loop_dashboard.py)
  [hashtable]$Override = @{}                              # optional: @{ maxIters=10; maxUsd=5 }
)

$ErrorActionPreference = "Stop"
# RG8-P1-1 (ultron 2026-11-21): a planted core.fsmonitor or core.hooksPath (repo or global config)
# runs on the next `git status`/`git commit` as Kenneth. Config passed by environment outranks
# every config file, so pin both off for every git this script runs (measured: a planted
# fsmonitor fired without this block and did not fire with it).
$env:GIT_CONFIG_COUNT = '2'
$env:GIT_CONFIG_KEY_0 = 'core.fsmonitor'; $env:GIT_CONFIG_VALUE_0 = 'false'
$env:GIT_CONFIG_KEY_1 = 'core.hooksPath'; $env:GIT_CONFIG_VALUE_1 = 'NUL'
$GuardScript = Join-Path $PSScriptRoot "guard.ps1"
$cfg = Get-Content $ConfigPath -Raw | ConvertFrom-Json

# COST LEDGER. Until 2026-08-17 this harness spent real money and recorded it
# nowhere but $spent (in-memory) and the dashboard event stream. runtime/
# agent-usage.log -- which /usage, the /dash AI-OPS panel and _runner.ps1's own
# budget guard all read -- never saw a single loop iteration. On the night of
# 08-16 that was 5 loop sessions and the bulk of 674k unledgered output tokens.
# Iterations are now ledgered one line each under agent=<agent>-loop; see
# bin/lib/usage-ledger.ps1 for why the lane is suffixed rather than merged.
$LedgerLib = Join-Path (Split-Path -Parent $PSScriptRoot) "lib\usage-ledger.ps1"
$LedgerOn  = Test-Path $LedgerLib
if ($LedgerOn) { . $LedgerLib } else { Write-Host "WARN: usage-ledger.ps1 not found; loop spend will NOT be ledgered." }
$JarvisRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)

# resolve settings: param-override > config > default
function Pick($name, $default) {
  if ($Override.ContainsKey($name)) { return $Override[$name] }
  if ($null -ne $cfg.$name)         { return $cfg.$name }
  return $default
}
$agent        = $cfg.agent
$ProjectDir   = if ($ProjectDir) { $ProjectDir } elseif ($cfg.projectDir) { $cfg.projectDir } else { throw "ProjectDir not set (param or config)." }
$MaxIters     = [int]   (Pick 'maxIters'     25)
$MaxUsd       = [double](Pick 'maxUsd'       15)
# 30 -> 60 on 2026-10-28. Over the prior 30 days the successful runs of the turn-heavy
# loops used 24-47 turns, so a 30 cap killed about half of them mid-edit (auctus-content-quality
# 15 of 23 runs, network-outreach 11 of 21, wall-street-os 7 of 9) and the spend bought nothing.
# The money bound is unchanged: every iteration also gets --max-budget-usd = what is left of maxUsd.
$MaxTurns     = [int]   (Pick 'maxTurns'     60)
$TurnCapStop  = [int]   (Pick 'turnCapStop'  2)   # stop after this many max-turns iterations in a row
# Wall-clock ceiling per iteration. Turns and dollars don't bound time: on 2026-10-28 one
# iteration ran 131 min on a RAM-starved box, outlived Task Scheduler's limit and left every
# later goal unrun. The longest successful iteration in the prior 30 days took 42 min.
$IterTimeoutMin = [int] (Pick 'iterTimeoutMin' 75)
$StallWindow  = [int]   (Pick 'stallWindow'  3)
$Model        =          Pick 'model'        'opus'
$RawPerm      =          Pick 'permissionMode' 'bypassPermissions'
$GitCheckpoint= [bool]  (Pick 'gitCheckpoint' $true)
$RequirePlan  = [bool]  (Pick 'requirePlanComplete' $false)
$Checks       = $cfg.gate

# --- permission mode: map legacy values, validate against the real CLI set ---
# The source doc used "auto"/"dontAsk", which the CLI rejects. Headless `claude -p` cannot answer
# an interactive prompt, so an unattended loop needs bypassPermissions; the guard hook below is
# the deterministic safety net that makes that safe (blocks protected paths + dangerous commands).
$permMap = @{ auto = 'bypassPermissions'; dontAsk = 'bypassPermissions' }
$PermMode = if ($permMap.ContainsKey($RawPerm)) { $permMap[$RawPerm] } else { $RawPerm }
$validPerm = @('default','acceptEdits','plan','bypassPermissions')
if ($validPerm -notcontains $PermMode) {
  throw "permissionMode '$RawPerm' is not valid. Use one of: $($validPerm -join ', ') (or legacy auto/dontAsk -> bypassPermissions)."
}

if (-not (Test-Path $GuardScript)) { throw "guard.ps1 not found next to this script: $GuardScript" }

Set-Location $ProjectDir
$runId  = Get-Date -Format "yyyyMMdd-HHmmss"
$runKey = "$agent-$runId"
$branch = "loop/$agent-$runId"
$logDir = Join-Path $ProjectDir ".loops/$agent/$runId"
New-Item -ItemType Directory -Force -Path $logDir | Out-Null

# --- guard hook, scoped to this loop only (passed via --settings) -----------
# This applies the deterministic guardrail to the loop's claude runs WITHOUT editing the target
# repo's settings.json or affecting any interactive session.
$guardSettings = Join-Path $logDir "guard.settings.json"
# Fleet-wide tool denies (bin/lib/fleet-deny.json: the Higgsfield connector, banned
# 2026-06-20, enforced 2026-10-09). Deny rules hold under bypassPermissions. The
# floor applies even if usage-ledger.ps1 (which loads the helper) is missing.
$loopDenyTools = if (Get-Command Get-FleetDeniedTools -ErrorAction SilentlyContinue) { @(Get-FleetDeniedTools) } `
                 else { @('mcp__claude_ai_Higgsfield', 'mcp__claude_ai_Higgsfield__*', 'mcp__vercel__vercel_promote', 'mcp__vercel__vercel_rollback', 'mcp__vercel__vercel_redeploy', 'mcp__vercel__vercel_set_env') }
$guardObj = @{
  permissions = @{ deny = $loopDenyTools }
  hooks = @{
    PreToolUse = @(
      @{
        matcher = "Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell"
        hooks   = @(
          @{ type = "command"; command = "powershell -NoProfile -ExecutionPolicy Bypass -File `"$GuardScript`"" }
        )
      }
    )
  }
}
# Write WITHOUT a BOM — PS 5.1 `Set-Content -Encoding utf8` prepends one, and the
# `claude --settings` JSON parser can choke on a leading BOM.
[System.IO.File]::WriteAllText($guardSettings, ($guardObj | ConvertTo-Json -Depth 10), (New-Object System.Text.UTF8Encoding($false)))

function Notify($obj) {
  $obj.agent = $agent; $obj.run_id = $runKey; $obj.ts = [int][double]::Parse((Get-Date -UFormat %s))
  if ($NotifyUrl) {
    try {
      Invoke-RestMethod -Uri $NotifyUrl -Method Post -TimeoutSec 4 `
        -ContentType "application/json" -Body ($obj | ConvertTo-Json -Depth 6) | Out-Null
    } catch { }
  }
}

# --- the gate verdict, written down -----------------------------------------
# THE EXIT CODE IS THE ONLY GROUND TRUTH IN THIS HARNESS, and until 2026-09-17
# it lived for four lines and died. Every gate printed its verdict in its own
# prose dialect - "SMOKE GATE: GO", "eval-gate: PASS - score=83.2/82",
# "people=339/20", "106 verified-dialable / target 100 [OK]" - into a UTF-16
# .log that nothing parsed, while the one unambiguous fact, $LASTEXITCODE, was
# read once for the loop's own branching and discarded. 203 runs accumulated
# that way. A build gate passing or failing is external reality and it is free:
# it is already produced on every iteration. See os/AFFERENT.md.
#
# So each check now emits two things. `gate.jsonl` in the run directory is the
# machine record, one object per check per iteration, carrying the exit code.
# A normalized GATE-VERDICT line is appended to the gate's own log so a human
# tailing it sees the same verdict in the same shape whatever dialect the gate
# speaks. os/gates.py reads the first and falls back to the second.
#
# `kind` says what the check MEASURES, which the harness cannot infer: a gate
# that exits 0 because the tests passed and a gate that exits 0 because we
# drafted two posts today are not the same evidence, and filing the second as an
# outcome is how a fleet runs green forever and learns nothing. Declare it on
# the check in the loop config ("kind": "build" | "judge" | "volume"); left out,
# it is written as `unspecified` and os/gates.py classifies from the prose
# instead of guessing here.
function Write-GateVerdict {
  param([string]$Check, [string]$Kind, [int]$ExitCode, [int]$Iter,
        [string]$Cmd, [string]$LogPath, [string]$VerdictPath)
  $res = if ($ExitCode -eq 0) { "PASS" } else { "FAIL" }
  $ts  = Get-Date -Format 'yyyy-MM-ddTHH:mm:ss'
  $line = "GATE-VERDICT run=$runKey check=$Check iter=$Iter exit=$ExitCode result=$res kind=$Kind ts=$ts"
  try {
    # Match the log's existing encoding. PS 5.1's `*>` writes UTF-16LE; a gate
    # that wrote its own file may have used UTF-8. Appending the wrong one makes
    # the tail of the file unreadable, which is the opposite of the point.
    $enc = 'unicode'
    if (Test-Path -LiteralPath $LogPath) {
      $fs = [IO.File]::OpenRead($LogPath)
      try {
        $b = New-Object byte[] 2
        $n = $fs.Read($b, 0, 2)
        if ($n -ge 2 -and -not ($b[0] -eq 0xFF -and $b[1] -eq 0xFE) -and $b[1] -ne 0) { $enc = 'utf8' }
      } finally { $fs.Close() }
    }
    $line | Out-File -FilePath $LogPath -Append -Encoding $enc -ErrorAction Stop
  } catch { Write-Host "WARN: could not append gate verdict to $LogPath : $($_.Exception.Message)" }
  try {
    $obj = [ordered]@{
      ts = $ts; run = $runKey; agent = $agent; check = $Check; kind = $Kind
      iter = $Iter; exit = $ExitCode; result = $res.ToLower(); cmd = $Cmd
    }
    # BOM-less UTF-8, LF. Every jsonl reader in this repo opens utf-8 and a BOM
    # makes the first record unparseable (memory/project_deals_bom_verified_wipe).
    [IO.File]::AppendAllText($VerdictPath,
      (($obj | ConvertTo-Json -Compress -Depth 4) + "`n"),
      (New-Object System.Text.UTF8Encoding($false)))
  } catch { Write-Host "WARN: could not write gate.jsonl: $($_.Exception.Message)" }
}

function Run-Gate {
  param([int]$Iter = 0)
  $results = @(); $failing = 0
  $verdictPath = Join-Path $logDir "gate.jsonl"
  foreach ($c in $Checks) {
    $logPath = Join-Path $logDir "gate-$($c.name).log"
    cmd /c $c.cmd *> $logPath
    $code = $LASTEXITCODE
    $ok = ($code -eq 0); if (-not $ok) { $failing++ }
    $results += [pscustomobject]@{ name = $c.name; pass = $ok }
    $kind = if ($c.PSObject.Properties.Name -contains 'kind' -and $c.kind) { [string]$c.kind } else { 'unspecified' }
    Write-GateVerdict -Check $c.name -Kind $kind -ExitCode $code -Iter $Iter `
      -Cmd ([string]$c.cmd) -LogPath $logPath -VerdictPath $verdictPath
  }
  [pscustomobject]@{ failing = $failing; results = $results; allPass = ($failing -eq 0) }
}

function Plan-Complete {
  if (-not $RequirePlan -or -not $cfg.planFile) { return $true }
  $p = Join-Path $ProjectDir $cfg.planFile
  if (-not (Test-Path $p)) { return $false }
  -not (Select-String -Path $p -Pattern '^\s*-\s*\[\s\]' -Quiet)
}

function Get-LessonsBlock {
  # THE READ SIDE OF THE LEARNING LAYER. Everything else in bin/loops writes lessons;
  # this is what puts them in front of the agent.
  #
  # WHY IT RESOLVES INSTEAD OF NAMING A FILE. Every promptTemplate used to hardcode
  # `bin/loops/lessons/<something>.md`, and on 2026-08-16 an audit found **10 of the 18
  # referenced ledgers did not exist** (dyno-content.md, hunter-content.md,
  # stark-content.md, auctus-content.md ...) while **11 real ledgers were referenced by
  # nothing** - including bmw-sourcing.md, which holds the only two [GT] lessons this
  # repo has ever produced, distilled from 859 measured decisions. The layer was
  # recording, reflecting and curating into files no agent ever opened.
  #
  # A hardcoded filename cannot survive a reflector that names its own output
  # (`<agent>-sourcing.md`, `<agent>-briefs.md`), and the failure is SILENT: the agent
  # is told to read a file, finds nothing, and carries on. So the harness resolves by
  # PREFIX against what is actually on disk, and INLINES the text rather than asking the
  # agent to go read it - an instruction to read a file is a request; text in the prompt
  # is a fact.
  param([string]$agentName)
  $dir = Join-Path $PSScriptRoot "lessons"
  if (-not (Test-Path -LiteralPath $dir)) { return "" }
  $libPath = Join-Path $PSScriptRoot "lib\ledger-lib.ps1"
  $hits = @(Get-ChildItem -LiteralPath $dir -Filter "$agentName*.md" -File -ErrorAction SilentlyContinue)
  # Also pick up a ledger named for the LOOP rather than the agent (career-pipeline.md,
  # rev-engine.md), which is how the operational lane names its output.
  if ($cfg.goalFile) {
    $goalSlug = [IO.Path]::GetFileNameWithoutExtension([string]$cfg.goalFile)
    $hits += @(Get-ChildItem -LiteralPath $dir -Filter "$goalSlug.md" -File -ErrorAction SilentlyContinue)
  }
  $hits = @($hits | Sort-Object FullName -Unique)
  if ($hits.Count -eq 0) { return "" }

  # Dot-source ONCE, outside the loop. Re-sourcing per ledger re-defines every function
  # on each iteration for no benefit, and it meant a single unreadable ledger could take
  # the library down mid-loop for the ones after it.
  if (-not (Test-Path -LiteralPath $libPath)) { return "" }
  try { . $libPath } catch { return "" }

  $blocks = @()
  foreach ($h in $hits) {
    $body = ""
    try {
      # Active lessons only. Retired ones are audit, not instruction - replaying a
      # lesson the curator retired on evidence is worse than showing none.
      $body = Get-LedgerPrompt (Read-Ledger $h.FullName)
    } catch { $body = "" }
    if (-not $body) { continue }
    $blocks += ("--- {0} ---`n{1}" -f $h.Name, $body)
  }
  if ($blocks.Count -eq 0) { return "" }
  return @"

=== YOUR LESSONS LEDGER (hard constraints, earned from past runs) ===
These are rules this agent has already paid for. Each carries helpful/harmful counters -
how often the evidence has supported or undercut it - and a [GT] tag means it came from a
REAL OUTCOME, not a quality rubric. A [GT] lesson OVERRIDES any judge-taste lesson it
conflicts with. Apply them; do not relearn what they already teach.

$($blocks -join "`n`n")
=== END LESSONS ===

"@
}

function Build-Prompt($iter, $gateText) {
  $t = $cfg.promptTemplate
  if (-not $t) {
    $t = "Act as the {agent} subagent (see .claude/agents/{agent}.md). Read {goalFile}. " +
         "Latest gate (authoritative, run by the harness): {gate}. Make ONE verified increment " +
         "toward the goal, confirm it yourself, update {planFile} and JOURNAL.md, then stop. " +
         "If blocked by something you can't resolve, log it and stop instead of guessing."
  }
  $lessons = Get-LessonsBlock $agent
  # Appended when the template does not place it explicitly, so EVERY loop gets its
  # lessons without touching 14 config files - including the ones (bmw, inbox, ultron)
  # whose templates never mentioned a ledger at all.
  if ($lessons -and $t -notmatch '\{lessons\}') { $t = $t + "`n" + $lessons }
  # Set when the previous iteration hit max-turns; without it the next iteration re-explores
  # from zero and dies at the same point (wall-street-os did that 7 nights running).
  if ($script:Handoff) { $t = $t + "`n" + $script:Handoff }
  $t.Replace('{iter}', "$iter").Replace('{gate}', $gateText).Replace('{agent}', $agent).
     Replace('{goalFile}', [string]$cfg.goalFile).Replace('{planFile}', [string]$cfg.planFile).
     Replace('{lessons}', $lessons)
}

# What a max-turns iteration already did, handed to the next one so it continues instead of
# starting over. Built from the in-memory stream, not iter-N.jsonl: Tee-Object writes that
# file as UTF-16 on PS 5.1.
function Get-Handoff($lines) {
  $read = New-Object System.Collections.Generic.List[string]
  $edited = New-Object System.Collections.Generic.List[string]
  $cmds = New-Object System.Collections.Generic.List[string]
  $lastText = ""
  foreach ($l in $lines) {
    try { $o = $l | ConvertFrom-Json -ErrorAction Stop } catch { continue }
    if ($o.type -ne "assistant" -or -not $o.message.content) { continue }
    foreach ($c in $o.message.content) {
      if ($c.type -eq "text" -and $c.text) { $lastText = [string]$c.text; continue }
      if ($c.type -ne "tool_use" -or -not $c.input) { continue }
      $fp = [string]$c.input.file_path
      if ($fp) {
        if (@('Edit','Write','MultiEdit','NotebookEdit') -contains $c.name) { if (-not $edited.Contains($fp)) { $edited.Add($fp) } }
        elseif (-not $read.Contains($fp)) { $read.Add($fp) }
      } elseif ($c.input.command) {
        $cmd = ([string]$c.input.command) -replace '\s+', ' '
        if ($cmd.Length -gt 140) { $cmd = $cmd.Substring(0, 140) + '...' }
        $cmds.Add($cmd)
      }
    }
  }
  $last = { param($list, $n) if ($list.Count -le $n) { $list } else { $list.GetRange($list.Count - $n, $n) } }
  $note = ($lastText -replace '\s+', ' ').Trim()
  if ($note.Length -gt 600) { $note = $note.Substring(0, 600) + '...' }
  $out = @("=== HANDOFF: the previous iteration ran out of turns before it finished ===",
           "Continue its work. Do not re-read or re-explore what it already covered.")
  if ($edited.Count) { $out += "Files it already edited (check their current state, then finish the change): " + ($edited -join '; ') }
  if ($read.Count)   { $out += "Files it already read: " + ((& $last $read 25) -join '; ') }
  if ($cmds.Count)   { $out += "Its last commands: " + ((& $last $cmds 8) -join ' | ') }
  if ($note)         { $out += "Its last note: $note" }
  $out += "Orient in at most 5 tool calls, then make the change and verify it. If you cannot finish, write a 3-line status into {planFile} before you stop."
  $out += "=== END HANDOFF ==="
  return ($out -join "`n")
}

# A hidden helper process that kills this iteration's claude.exe if it is still running at the
# deadline, after writing $marker so the loop can tell a timeout from a crash. A separate
# process because the engine can't run a timer while it is blocked on a native pipeline.
# The command goes in -EncodedCommand so none of it needs quoting.
function Start-IterWatchdog($parentPid, $seconds, $marker, $procName = 'claude.exe') {
  $cmd = "Start-Sleep -Seconds $seconds; " +
         "Get-CimInstance Win32_Process -Filter `"ParentProcessId=$parentPid AND Name='$procName'`" | ForEach-Object { " +
         "Set-Content -LiteralPath '$marker' -Value `$_.ProcessId; & taskkill.exe /F /T /PID `$_.ProcessId | Out-Null }"
  $enc = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($cmd))
  Start-Process -FilePath powershell.exe -ArgumentList @('-NoProfile', '-NonInteractive', '-WindowStyle', 'Hidden', '-EncodedCommand', $enc) `
    -WindowStyle Hidden -PassThru
}

function Run-Agent($prompt, $iter, $budgetUsd) {
  $iterLog = Join-Path $logDir "iter-$iter.jsonl"
  $budgetArg = ([math]::Max([double]$budgetUsd, 0.25)).ToString("0.##", [System.Globalization.CultureInfo]::InvariantCulture)
  # Two things, both learned from _runner.ps1:
  #  1. Pipe empty stdin ($null |) so claude.exe doesn't block 3s waiting on stdin
  #     and emit "no stdin data received" to stderr.
  #  2. Drop to Continue around the call: under $ErrorActionPreference='Stop', that
  #     stderr warning merged via 2>&1 becomes a fatal NativeCommandError that kills
  #     the iteration before the agent does any work (observed 2026-06-27 live test).
  $timeoutMarker = Join-Path $logDir "iter-$iter.timeout"
  $watchdog = $null
  if ($IterTimeoutMin -gt 0) {
    try { $watchdog = Start-IterWatchdog $PID ($IterTimeoutMin * 60) $timeoutMarker }
    catch { Write-Host "WARN: iteration watchdog did not start ($($_.Exception.Message)); no wall-clock limit this iteration." }
  }
  $prevEAP = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
  try {
    $lines = $null | & claude -p $prompt --output-format stream-json --verbose `
              --permission-mode $PermMode --max-turns $MaxTurns --model $Model `
              --max-budget-usd $budgetArg `
              --settings $guardSettings `
              2>&1 | Tee-Object -FilePath $iterLog
  } finally {
    $ErrorActionPreference = $prevEAP
    if ($watchdog -and -not $watchdog.HasExited) { try { $watchdog.Kill() } catch {} }
  }
  $script:IterTimedOut = Test-Path $timeoutMarker
  $result = $null
  foreach ($l in $lines) {
    try { $o = $l | ConvertFrom-Json -ErrorAction Stop } catch { continue }
    if ($o.type -eq "result") { $result = $o }
  }
  $script:Handoff = if ($result -and $result.subtype -eq "error_max_turns") { Get-Handoff $lines } else { $null }
  return $result
}

# --- preflight -------------------------------------------------------------
foreach ($f in @($cfg.goalFile)) {
  if ($f -and -not (Test-Path (Join-Path $ProjectDir $f))) { throw "$f (goalFile) is missing in $ProjectDir." }
}
if ($GitCheckpoint) {
  & git rev-parse --is-inside-work-tree *> $null
  if ($LASTEXITCODE -ne 0) { throw "gitCheckpoint:true but $ProjectDir isn't a git repo." }
  & git checkout -b $branch
}

$spent = 0.0; $history = New-Object System.Collections.Generic.List[int]; $status = "running"
$turnCapStreak = 0; $script:Handoff = $null; $script:IterTimedOut = $false
Write-Host "`n[$agent] loop  caps: $MaxIters iters / `$$MaxUsd / $MaxTurns turns  perm=$PermMode  gate: $($Checks.Count) checks" -ForegroundColor Green

$gate = Run-Gate 0   # iter 0 = the seed gate, before the agent has touched anything
Write-Host ("seed gate: {0}/{1} failing" -f $gate.failing, $Checks.Count) -ForegroundColor Yellow

for ($iter = 1; $iter -le $MaxIters; $iter++) {
  if ($gate.allPass -and (Plan-Complete)) { $status = "success"; break }

  $gateText = ($gate.results | ForEach-Object { "{0}:{1}" -f $_.name, (@("FAIL","pass")[[int]$_.pass]) }) -join "; "
  Write-Host "`n[$agent] === iteration $iter ===" -ForegroundColor Cyan
  Notify @{ event="iter_start"; iter=$iter; max_iters=$MaxIters; max_usd=$MaxUsd; branch=$branch; gate=$gate.results; spent=[math]::Round($spent,2) }

  $r = Run-Agent (Build-Prompt $iter $gateText) $iter ($MaxUsd - $spent)
  if ($r -and $r.total_cost_usd) { $spent += [double]$r.total_cost_usd }

  # Ledger BEFORE the gate re-run and before any break below. A `break` on
  # cost_cap / agent_error / stall must not be able to skip the accounting for an
  # iteration that already spent -- that is the same class of bug as a dead run
  # logging cost_usd=0.
  if ($LedgerOn) {
    if ($r) {
      $iterStatus = if ($r.is_error) { "error" } else { "ok" }
      $iterReason = if ($r.is_error) { if ($r.subtype) { "api_$($r.subtype)" } else { "api_error" } } else { "" }
      Write-AgentUsage -Agent $agent -Lane "loop" -Status $iterStatus -Reason $iterReason `
        -CostUsd $r.total_cost_usd -Turns $r.num_turns -DurationMs $r.duration_ms `
        -Extra @{ iter = $iter; loop = ([IO.Path]::GetFileNameWithoutExtension($ConfigPath) -replace '\.loop$','') } `
        -RepoRoot $JarvisRoot | Out-Null
    } else {
      # No result envelope in the stream. Money may well have been spent; record
      # it as unknown rather than not at all.
      $noEnvReason = if ($script:IterTimedOut) { "iter_timeout" } else { "no_result_envelope" }
      $noEnvDetail = if ($script:IterTimedOut) { "killed by the $IterTimeoutMin-min iteration watchdog; cost UNKNOWN, not zero" }
                     else { "claude stream carried no type=result line; cost UNKNOWN, not zero" }
      Write-AgentUsage -Agent $agent -Lane "loop" -Status "error" -Reason $noEnvReason `
        -CostUsd 0 -Extra @{ iter = $iter } -RepoRoot $JarvisRoot `
        -Detail $noEnvDetail | Out-Null
    }
  }

  if ($GitCheckpoint) { & git add -A; & git commit -m "$agent iter $iter" *> $null }

  $gate = Run-Gate $iter
  $history.Add([int]$gate.failing)
  $line = "[$agent] iter {0}: {1}/{2} failing | `$$([math]::Round($spent,2)) | turns={3}" -f $iter, $gate.failing, $Checks.Count, $r.num_turns
  Write-Host $line -ForegroundColor Yellow; Add-Content (Join-Path $logDir "loop.log") $line
  Notify @{ event="iter_end"; iter=$iter; failing=$gate.failing; total_checks=$Checks.Count; max_iters=$MaxIters; max_usd=$MaxUsd; spent=[math]::Round($spent,2); gate=$gate.results }

  # guardrails
  if ($spent -ge $MaxUsd) { $status = "cost_cap"; break }
  # A timed-out iteration means the box or the task is too slow tonight. Stop this loop so the
  # goals queued after it still get their turn inside the Goal-Runner window.
  if ($script:IterTimedOut) { $status = "iter_timeout"; break }
  if ($r -and $r.subtype -eq "error_max_budget_usd") { $status = "cost_cap"; break }
  if ($r -and $r.is_error -and ($r.subtype -ne "error_max_turns")) { $status = "agent_error"; break }
  # Same task overrunning its turns twice in a row is a task that doesn't fit, not bad luck.
  # Stop and escalate instead of paying for a third identical failure.
  if ($r -and $r.subtype -eq "error_max_turns") { $turnCapStreak++ } else { $turnCapStreak = 0 }
  if ($turnCapStreak -ge $TurnCapStop) { $status = "turn_cap_repeat"; break }
  if ($history.Count -ge $StallWindow -and $gate.failing -gt 0) {
    $arr = $history.ToArray(); $win = $arr[($arr.Count-$StallWindow)..($arr.Count-1)]; $improved = $false
    for ($i=1; $i -lt $win.Count; $i++) { if ($win[$i] -lt $win[$i-1]) { $improved = $true; break } }
    if (-not $improved) { $status = "stalled"; break }
  }
}
if ($status -eq "running") { $status = "max_iters" }

Notify @{ event="done"; status=$status; iter=$iter; spent=[math]::Round($spent,2); branch=$branch }
if ($status -eq "success") {
  Write-Host "`n[$agent] DONE - gate green$(if($RequirePlan){' and plan complete'})." -ForegroundColor Green
} else {
  "[$agent] stopped: $status | iter $iter/$MaxIters | spent `$$([math]::Round($spent,2)) | logs: $logDir" |
    Tee-Object (Join-Path $ProjectDir "ESCALATION-$agent.md")
  Write-Host "`n[$agent] STOPPED ($status). See ESCALATION-$agent.md" -ForegroundColor Red
}
