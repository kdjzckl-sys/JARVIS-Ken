# eval-gate.ps1 - LLM-judge rubric gate. The "eval-driven loop" primitive.
#
# The rest of bin/loops/gates/*.ps1 are BINARY gates: a command exits 0 or 1
# (typecheck, boot smoke, lead validator). That works when "done" is a fact.
# It does NOT work for taste/copy/strategy output - LOOPING.md deliberately
# refused to loop aston/ferrari/nissan for exactly this reason.
#
# This gate closes that hole. It hands the freshest artifact + a weighted rubric
# to a judge model (headless `claude -p`), gets a 0-100 score per criterion,
# computes the weighted total, and exits 0 ONLY when it clears the threshold.
# That turns a judgment agent into a loopable one WITHOUT lying about "done":
# the loop now multiplies whatever the rubric measures, so the rubric is the
# contract - write it sharp.
#
# FAIL-CLOSED: no artifact, empty content, judge error, or unparseable score all
# exit 1. A loop should never go green on ambiguity (JARVIS rule: no fabrication).
#
# PS 5.1 / ASCII-only, to match the other gates.
#
# Standalone:
#   powershell -NoProfile -ExecutionPolicy Bypass -File eval-gate.ps1 `
#     -Artifact "C:\path\to\drafts\*.md" -Rubric ".\rubrics\aston-content.rubric.json" -Threshold 82
#
# As a loop gate (in a *.loop.json "gate" array), the cmd is that same line.
[CmdletBinding()]
param(
  [Parameter(Mandatory = $true)] [string]$Artifact,   # file, dir, or glob; newest match is judged
  [Parameter(Mandatory = $true)] [string]$Rubric,     # path to a rubric json (see rubric.template.json)
  [int]$Threshold = 0,                                 # 0 => use the rubric's own threshold
  [string]$Model = "sonnet",                           # judge model: opus | sonnet | haiku
  [int]$MaxChars = 16000,                              # cap artifact chars fed to the judge (cost bound)
  [string]$JudgePersona = "",                          # optional: ".claude/agents/<x>.md" lens for the judge
  [int]$MaxAgeHours = 0,                               # 0 = off; >0 => a stale artifact fails (forces fresh output on daily loops)
  [string]$Agent = ""                                  # cost-ledger attribution only; defaults to the rubric's slug.
                                                       # The judge is the most-fired unledgered caller in the harness:
                                                       # every loop iteration triggers one.
)
$ErrorActionPreference = "Stop"

# --- 0. The deferred ledger row --------------------------------------------
# WHY THIS IS NOT JUST A Write-Output. Until 2026-09-17 this gate computed a
# weighted quality score, printed it, and threw it away: the ledger row written
# by Invoke-ClaudeLedgered carried cost, lane and status=ok, and `status=ok`
# means the PROCESS exited 0 -- never that the output was any good. 56 scored
# runs on auctus-content-quality (2026-07-30 .. 2026-09-16) existed only as
# prose inside UTF-16 .log files, and the only way to see the series was to
# reconstruct it by hand. A series you had to reconstruct is not a series you
# were watching.
#
# The score is known ~20 lines AFTER the spend is. Writing it as a second row
# would make every reader that counts rows double-count the judge, so the write
# is DEFERRED instead and flushed exactly once, here, on every exit path.
#
# PROVENANCE IS PART OF THE ROW, not a footnote. outcome_source=judge-rubric is
# the literal token os/afferent.py lists in its PROXY set. This is an LLM
# grading an LLM: it measures consistency against a rubric and it cannot tell
# you a post landed. Nothing here may ever be counted as external truth.
$script:JudgeLedger  = $null    # hashtable of the pending row, or $null
$script:JudgeFlushed = $false

function Flush-JudgeLedger {
  param([hashtable]$Eval = @{})
  if ($script:JudgeFlushed -or -not $script:JudgeLedger) { return }
  $script:JudgeFlushed = $true
  try {
    $j = $script:JudgeLedger
    $extra = @{}
    foreach ($k in $j.Extra.Keys) { $extra[$k] = $j.Extra[$k] }
    foreach ($k in $Eval.Keys)    { $extra[$k] = $Eval[$k] }
    $extra["outcome_source"] = "judge-rubric"
    # 200, not the 60 default: eval_dims packs every criterion into one value and
    # a truncated dimension list is corrupt data, not partial data.
    Write-AgentUsage -Agent $j.Agent -Lane $j.Lane -Status $j.Status -Reason $j.Reason `
      -CostUsd $j.Cost -Turns $j.Turns -DurationMs $j.DurationMs `
      -Detail $j.Detail -Extra $extra -ExtraMaxLen 200 -RepoRoot $j.RepoRoot | Out-Null
  } catch {
    Write-Host "WARN: eval-gate could not flush the judge ledger row: $($_.Exception.Message)"
  }
}

function Fail([string]$msg) {
  # An unscored judge call still SPENT. Flush with eval_result=unscored so the
  # row says "we paid and learned nothing", which is a finding, not a gap.
  Flush-JudgeLedger @{ eval_result = "unscored" }
  Write-Output ("eval-gate: FAIL - {0}" -f $msg); exit 1
}

# Backstop for a terminating error that does NOT come through Fail. With
# $ErrorActionPreference='Stop' any stray error kills the script outright, and a
# killed script that has already paid for a judge call is precisely the silent
# hole the ledger exists to close. `break` rethrows, so behaviour is otherwise
# unchanged; before the judge call this is a no-op.
trap { Flush-JudgeLedger @{ eval_result = "unscored" }; break }

# --- 1. Resolve the freshest artifact --------------------------------------
$item = $null
try {
  if (Test-Path -LiteralPath $Artifact -PathType Container) {
    $item = Get-ChildItem -LiteralPath $Artifact -File -Recurse -ErrorAction Stop |
            Sort-Object LastWriteTime -Descending | Select-Object -First 1
  } else {
    $item = Get-ChildItem -Path $Artifact -File -ErrorAction Stop |
            Sort-Object LastWriteTime -Descending | Select-Object -First 1
  }
} catch { Fail "no artifact matched '$Artifact' ($_)" }
if (-not $item) { Fail "no artifact matched '$Artifact'" }

# Freshness bound: on a daily loop, yesterday's green post must not keep the gate
# green forever. If the newest artifact is older than MaxAgeHours, it's stale ->
# fail -> the loop writes a fresh one. Off (0) for one-shot/standalone runs.
if ($MaxAgeHours -gt 0) {
  $ageH = ((Get-Date) - $item.LastWriteTime).TotalHours
  if ($ageH -gt $MaxAgeHours) {
    Fail ("artifact is stale ({0:N1}h old > {1}h): {2}" -f $ageH, $MaxAgeHours, $item.Name)
  }
}

$content = (Get-Content -LiteralPath $item.FullName -Raw -ErrorAction SilentlyContinue)
if ([string]::IsNullOrWhiteSpace($content)) { Fail "artifact is empty: $($item.FullName)" }
if ($content.Length -gt $MaxChars) { $content = $content.Substring(0, $MaxChars) + "`n...[truncated]" }

# --- 2. Load + validate the rubric -----------------------------------------
if (-not (Test-Path -LiteralPath $Rubric)) { Fail "rubric not found: $Rubric" }
try {
  $raw = Get-Content -LiteralPath $Rubric -Raw
  $raw = $raw -replace "^\xEF\xBB\xBF", ""   # strip UTF-8 BOM (PS-written json)
  $rb = $raw | ConvertFrom-Json
} catch { Fail "rubric is not valid json: $_" }
if (-not $rb.criteria -or @($rb.criteria).Count -eq 0) { Fail "rubric has no criteria[]" }
$thr = if ($Threshold -gt 0) { $Threshold } elseif ($rb.threshold) { [int]$rb.threshold } else { 80 }

# --- 2b. Class C pre-pass: the slop gate ------------------------------------
# Runs BEFORE the judge, costs nothing, and can fail the artifact outright.
#
# Why here: the `voice` criterion in aston-content.rubric.json reads
# "30=reads AI-generated", and roughly half of that judgment -- delve, an em-dash
# pile-up, a "not just X, but Y" antithesis, an unfilled [INSERT COMPANY]
# placeholder -- is a lookup, not a judgment. docs/token-optimization.md's
# routing law says to ask "does this need an LLM at all" FIRST. When the answer
# is no and the artifact fails anyway, this saves the whole judge call.
#
# OPT-IN. A rubric without `slop_max` behaves exactly as before, so no existing
# loop changes behaviour. See docs/slop-layer.md.
if ($rb.slop_max) {
  $slopScript = Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) "slop\score.py"
  if (Test-Path -LiteralPath $slopScript) {
    $slopOut = & python $slopScript $Artifact --max ([double]$rb.slop_max) --no-limits 2>&1
    if ($LASTEXITCODE -ne 0) {
      Write-Output ($slopOut | Out-String)
      Fail ("slop pre-pass over rubric slop_max={0} - judge not called (saved one model call)" -f $rb.slop_max)
    }
    Write-Output ("eval-gate: slop pre-pass OK (<= {0})" -f $rb.slop_max)
  } else {
    # Do NOT silently skip a declared gate. A rubric that asks for a slop check
    # and does not get one must say so, or "no signal" and "signal absent"
    # become indistinguishable -- the exact failure docs/learning-layers-audit.md
    # is about.
    Write-Output "eval-gate: WARNING - rubric declares slop_max but bin/slop/score.py is missing; pre-pass SKIPPED"
  }
}

$critLines = foreach ($c in $rb.criteria) {
  $w = if ($c.weight) { $c.weight } else { 1 }
  "- {0} (weight {1}): {2}" -f $c.name, $w, $c.guide
}
$critBlock = ($critLines -join "`n")
$names = @($rb.criteria | ForEach-Object { $_.name })

# --- 3. Build the judge prompt ---------------------------------------------
$personaLine = if ($JudgePersona) {
  "Adopt the evaluation lens of the $JudgePersona subagent. "
} else { "" }
$ctx = if ($rb.context) { "Context for this artifact: " + $rb.context + "`n`n" } else { "" }

$prompt = @"
You are a strict, impartial evaluator. ${personaLine}Score the ARTIFACT below against each rubric criterion from 0 to 100 (100 = excellent, 60 = mediocre, below 40 = unacceptable). Be harsh: reserve 90+ for genuinely excellent work. Judge only what is present; do not reward intent.

${ctx}RUBRIC CRITERIA:
$critBlock

ARTIFACT (between the fences):
<<<ARTIFACT
$content
ARTIFACT

Respond with ONLY a single JSON object, no prose, no code fences, in exactly this shape:
{"scores":[$([string]::Join(",", ($names | ForEach-Object { '{"name":"' + $_ + '","score":<0-100>}' })))],"verdict":"<one sentence: the single biggest reason for the score>"}
The verdict value must be valid JSON string content: never put a literal double-quote character inside it (quote a phrase from the artifact with single quotes instead), and never use a backslash.
"@

# --- 4. Invoke the judge (headless, single-shot, no tools) ------------------
# Pipe the prompt via STDIN, not as a CLI arg. PS 5.1's native-command argument
# quoting mangles any embedded double-quote, which truncated the artifact at its
# first " before the judge saw it (silent garbage scores on any quoted content -
# research briefs, emails, code). Reading the prompt from stdin sidesteps it.
$judgeOut = ""
# COST LEDGER. Every loop iteration fires one judge call, which made this the
# highest-frequency spender in the harness and, until 2026-08-17, an entirely
# invisible one: runtime/agent-usage.log - the file /usage, the /dash AI-OPS panel
# and _runner.ps1's budget guard all read - never received a judge line. The
# UTF-8 console handling below (PS 5.1 defaults to ~Windows-1252 and mangles
# em-dashes / smart quotes / arrows on the way to the judge, corrupting the very
# content being scored) now lives in the lib alongside it.
$ledgerLib = Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) "lib\usage-ledger.ps1"
$ledgerAgent = if ($Agent) { $Agent } else { ([IO.Path]::GetFileNameWithoutExtension($Rubric) -replace '\.rubric$','') }
if (Test-Path $ledgerLib) {
  . $ledgerLib
  $repoRootForLedger = (Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)))
  $judgeCall = Invoke-ClaudeLedgered -Prompt $prompt -Agent $ledgerAgent -Lane "judge" `
                 -Model $Model -MaxTurns 3 -PermissionMode bypassPermissions `
                 -DeferLedger -RepoRoot $repoRootForLedger
  # The row is now OWED. Every path out of this script from here on goes through
  # Flush-JudgeLedger (Fail does it; the two exits at the bottom do it).
  $script:JudgeLedger = @{
    Agent = $ledgerAgent; Lane = "judge"; Status = $judgeCall.LedgerStatus
    Reason = $judgeCall.LedgerReason; Detail = $judgeCall.LedgerDetail
    Cost = $judgeCall.Cost; Turns = $judgeCall.Turns; DurationMs = $judgeCall.DurationMs
    RepoRoot = $repoRootForLedger
    Extra = @{ eval_rubric = ([IO.Path]::GetFileNameWithoutExtension($Rubric) -replace '\.rubric$','') }
  }
  $judgeOut = $judgeCall.Text
} else {
  Write-Host "WARN: usage-ledger.ps1 not found; judge spend will NOT be ledgered."
  $prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
  $prevOut = [Console]::OutputEncoding; $prevIn = [Console]::InputEncoding
  try {
    $utf8 = New-Object System.Text.UTF8Encoding($false)
    [Console]::OutputEncoding = $utf8; [Console]::InputEncoding = $utf8
  } catch {}
  try {
    # RG5-P1-1: the fallback carries the guard hook too; no hook = throw into the catch below.
    $fbGuard = @(); try { . (Join-Path (Split-Path -Parent $PSScriptRoot) 'guard-settings.ps1'); $fbGuard = @(Get-GuardSettingsArgs -Deny ('mcp__claude_ai_Higgsfield,mcp__claude_ai_Higgsfield__*,mcp__vercel__vercel_promote,mcp__vercel__vercel_rollback,mcp__vercel__vercel_redeploy,mcp__vercel__vercel_set_env' -split ',')) } catch { $fbGuard = @() }
    if ($fbGuard.Count -ne 2) { throw 'refused: no guard hook (bin/loops/guard-settings.ps1)' }
    $judgeOut = $prompt | & claude -p --output-format text `
                  --permission-mode bypassPermissions --disallowedTools 'mcp__claude_ai_Higgsfield,mcp__claude_ai_Higgsfield__*,mcp__vercel__vercel_promote,mcp__vercel__vercel_rollback,mcp__vercel__vercel_redeploy,mcp__vercel__vercel_set_env' --max-turns 3 --model $Model @fbGuard 2>&1 | Out-String
  } catch {
    $ErrorActionPreference = $prev
    try { [Console]::OutputEncoding = $prevOut; [Console]::InputEncoding = $prevIn } catch {}
    Fail "judge invocation threw: $_"
  }
  $ErrorActionPreference = $prev
  try { [Console]::OutputEncoding = $prevOut; [Console]::InputEncoding = $prevIn } catch {}
}
if ([string]::IsNullOrWhiteSpace($judgeOut)) { Fail "judge returned nothing (model=$Model)" }

# --- 5. Parse the judge's JSON ---------------------------------------------
$m = [regex]::Match($judgeOut, '(?s)\{.*\}')
if (-not $m.Success) { Fail ("judge output had no json:`n{0}" -f $judgeOut.Trim()) }
try {
  $res = $m.Value | ConvertFrom-Json
} catch {
  # Judges occasionally ignore the "no literal quotes in verdict" instruction and
  # emit a raw " inside the verdict sentence (e.g. quoting a phrase from the
  # artifact), which breaks JSON even though scores[] is fine. Repair by escaping
  # any unescaped " found strictly between "verdict":" and the closing "} , then
  # retry once before failing. Recurred 2026-08-17/08-22/08-25/09-09.
  $repaired = [regex]::Replace($m.Value, '(?s)("verdict"\s*:\s*")(.*)("\s*\})\s*$', {
    param($vm)
    $inner = $vm.Groups[2].Value -replace '"', '\"'
    $vm.Groups[1].Value + $inner + $vm.Groups[3].Value
  })
  try { $res = $repaired | ConvertFrom-Json }
  catch { Fail ("judge json unparseable (repair also failed): {0}" -f $m.Value) }
}
if (-not $res.scores) { Fail "judge json had no scores[]" }

# --- 6. Weighted total + scorecard -----------------------------------------
$scoreByName = @{}
foreach ($s in $res.scores) { $scoreByName[$s.name] = [double]$s.score }
$weightSum = 0.0; $acc = 0.0; $chips = @()
foreach ($c in $rb.criteria) {
  $w = if ($c.weight) { [double]$c.weight } else { 1.0 }
  if (-not $scoreByName.ContainsKey($c.name)) { Fail "judge skipped criterion '$($c.name)'" }
  $sc = $scoreByName[$c.name]
  $weightSum += $w; $acc += ($w * $sc)
  $chips += ("{0}={1}" -f $c.name, [math]::Round($sc))
}
if ($weightSum -le 0) { Fail "total weight is zero" }
$total = [math]::Round($acc / $weightSum, 1)
$verdict = if ($res.verdict) { $res.verdict } else { "" }
$card = "score=$total/$thr [" + ($chips -join " ") + "]"

# --- 7. The quality series -------------------------------------------------
# `eval_dims` packs every criterion as name:score, comma-separated, no spaces --
# one field that survives whatever a rubric declares, instead of a column per
# criterion that only fits aston-content. Parse it by splitting on ',' then ':'.
$dims = ($rb.criteria | ForEach-Object {
  "{0}:{1}" -f $_.name, [int][math]::Round($scoreByName[$_.name])
}) -join ","
$passed = ($total -ge $thr)
# PER-CRITERION FLOOR (opt-in, 2026-10-08). A weighted average lets a strong post on
# every other axis buy its way past one disqualifying failure. A rubric criterion that
# declares "floor": N fails the artifact outright when it scores below N, whatever the
# total. Introduced for aston's `sourcing` criterion: an invented client story must not
# pass on the strength of its hook. A rubric with no `floor` behaves exactly as before.
$floorFails = @()
foreach ($c in $rb.criteria) {
  if ($c.PSObject.Properties['floor'] -and $null -ne $c.floor) {
    if ($scoreByName[$c.name] -lt [double]$c.floor) { $floorFails += ("{0}={1}<{2}" -f $c.name, [math]::Round($scoreByName[$c.name]), $c.floor) }
  }
}
if ($floorFails.Count -gt 0) { $passed = $false; $card += " FLOOR-FAIL[" + ($floorFails -join " ") + "]" }
Flush-JudgeLedger @{
  eval_score     = ("{0}" -f $total)
  eval_threshold = ("{0}" -f $thr)
  eval_result    = $(if ($passed) { "pass" } elseif ($floorFails.Count -gt 0) { "below_floor" } else { "below_bar" })
  eval_dims      = $dims
  eval_artifact  = $item.Name
}

if ($passed) {
  Write-Output ("eval-gate: PASS - {0} :: {1} | {2}" -f $card, $verdict, $item.Name)
  exit 0
} else {
  Write-Output ("eval-gate: BELOW BAR - {0} :: {1} | {2}" -f $card, $verdict, $item.Name)
  exit 1
}
