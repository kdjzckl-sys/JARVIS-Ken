# reflect.ps1 - the self-improving-loop primitive. Distills WINNING artifacts into
# durable lessons and appends them to an agent's lessons ledger, which the agent
# reads before its next run. That closes the loop: act -> judge -> reflect -> the
# next run stands on the lesson instead of relearning it.
#
# Pair with eval-gate.ps1: eval-gate decides IF an artifact is good; reflect.ps1
# extracts WHY so the agent gets better, not just repeats. Deterministic writer -
# dedups against existing lessons and caps the ledger so context can't bloat.
#
# HONEST LIMIT: with no ground-truth (real post performance), the reflector is the
# same model family that judged - it distills what the JUDGE rewards, not what the
# MARKET rewards. Lessons Kenneth tags [GT] (from real outcomes) are meant to win
# any conflict. Until then, treat the ledger as accumulated craft, not proven ROI.
#
# FAIL-SAFE: on any doubt (no artifact, judge error, unparseable, or "NONE") it
# writes NOTHING for that artifact and exits 0. A no-op is success - never pollute
# the ledger.
#
# 2026-08-19 - THE SKIPPED-ARTIFACT BUG. Until today this script resolved -Artifact
# to exactly ONE file (Sort-Object LastWriteTime -Descending, Select-Object -First 1)
# and stamped a single fingerprint comment in the ledger. So any agent that produced
# TWO artifacts between nightly passes had all but the newest silently dropped - not
# queued, not deferred, DROPPED, and unreachable forever after, because the next pass
# started from the newest again. Real casualty: vision wrote a shadcn/Radix dossier on
# 08-17 at 11:26 and an app-router-authorization dossier at 21:58; the nightly reflected
# only the second, and the first entered the ledger days later only because a main
# session pointed -Artifact at its exact path by hand. Same family as the ledger-filename
# bug in memory: every stage reports success and the output goes where nothing opens.
#
# THE FIX IS A WATERMARK, NOT A SEEN-SET. The obvious repair - remember every artifact
# already reflected - grows one comment line per artifact forever, and the ledger file
# is read WHOLE by the agent it belongs to, so that cost lands in agent context every
# run. The stored fingerprint already ends in the artifact's mtime, so it doubles as a
# high-water mark for free: reflect every artifact NEWER than the last one reflected,
# oldest-first, and advance the mark as you go. One stored value, no growth, and a
# capped run defers the remainder to tomorrow instead of jumping over it.
#
# WHAT THE WATERMARK DELIBERATELY DOES NOT DO: it will not reach backwards. Artifacts
# older than the current mark that were never reflected (vision's July backlog, for
# one) stay unreflected. That is a choice, not an oversight - draining a 19-file backlog
# would fire 19 Sonnet calls per agent dir against the ceiling in
# docs/jarvis-usage-control.md, for lessons about work a month stale. To pull one in,
# point -Artifact at its exact path; that path still works and still bypasses the mark.
#
# PS 5.1 / ASCII-only.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File reflect.ps1 `
#     -Artifact "areas\content\auctus\drafts\post.md" `
#     -Rubric   "bin\loops\rubrics\aston-content.rubric.json" `
#     -Ledger   "bin\loops\lessons\aston-content.md"
[CmdletBinding()]
param(
  [Parameter(Mandatory = $true)] [string]$Artifact,  # the artifact(s) that PASSED. A file, a glob,
                                                     # or a DIRECTORY - a directory now reflects every
                                                     # artifact newer than the watermark, not just the
                                                     # newest one. See the skipped-artifact note above.
  [string]$Rubric,                                   # taste rubric the eval gate used (OPTIONAL; omit for
                                                     # operational loops with no taste gate - pipeline/drafts)
  [Parameter(Mandatory = $true)] [string]$Ledger,    # the lessons markdown file (created if absent)
  [string]$Agent = "",                               # who this reflection is FOR; cost-ledger attribution only.
                                                     # Defaults to the ledger's basename, which names the LANE
                                                     # (career-pipeline) rather than the agent (hunter) - honest,
                                                     # if less useful. reflect-all.ps1 passes the real name.
  [string]$Model = "sonnet",
  [int]$MaxChars = 16000,
  [int]$MaxLessons = 12,                              # cap: active lessons retained (curate.ps1 evicts the WEAKEST)
  [int]$MaxLessonChars = 750,                         # run-on guard; see the calibration note below
  [int]$MaxArtifacts = 3,                             # SPEND CEILING per invocation. The steady state is 0-1 new
                                                      # artifacts a night, so this is not a throttle on normal
                                                      # operation - it is a guard against a directory that
                                                      # suddenly gains many files. Anything over the cap is
                                                      # DEFERRED (still newer than the mark, so tomorrow's pass
                                                      # takes it), never dropped, and is named in the output.
  [string]$ExcludeNames = "README.md"                 # comma-separated basenames to skip in directory mode.
                                                      # Agent artifact dirs keep a README.md for provenance;
                                                      # it is documentation, not a research artifact, and asking
                                                      # a model to distill a lesson from it burns a call to
                                                      # correctly answer NONE. Single string, NOT [string[]] -
                                                      # powershell -File cannot bind an array parameter
                                                      # (memory/project_ps1_file_array_param_trap.md).
)
$ErrorActionPreference = "Stop"
function NoOp([string]$msg) { Write-Output ("reflect: no-op - {0}" -f $msg); exit 0 }
function Note([string]$msg) { Write-Output ("reflect: {0}" -f $msg) }
function Get-ArtifactFp($i) {
  return ("{0}|{1}|{2}" -f $i.Name, $i.Length, $i.LastWriteTimeUtc.ToString('yyyyMMddHHmmss'))
}

# --- 1. Resolve candidate artifacts ----------------------------------------
try {
  if (Test-Path -LiteralPath $Artifact -PathType Container) {
    $all = @(Get-ChildItem -LiteralPath $Artifact -File -Recurse -EA Stop)
    $skip = @($ExcludeNames -split ',' | ForEach-Object { $_.Trim() } | Where-Object { $_ })
    if ($skip.Count) { $all = @($all | Where-Object { $skip -notcontains $_.Name }) }
  } else {
    $all = @(Get-ChildItem -Path $Artifact -File -EA Stop)
  }
} catch { NoOp "no artifact matched '$Artifact'" }
if ($all.Count -eq 0) { NoOp "no artifact matched '$Artifact'" }

# --- 1b. The watermark ------------------------------------------------------
# ARTIFACT FINGERPRINT. Same artifact -> same lesson, so re-asking is pure waste. This
# matters now that the research agents (mercedes/bugatti/spotter/vision/midas/pagani)
# are in the nightly pass: they produce a brief every few DAYS, so without this each one
# spends a Sonnet call every night to re-read the same file and correctly answer NONE.
# Six idle agents x 365 nights is a standing cost for nothing. Proven on the decision
# lanes, where the evidence fingerprint took a nightly re-derivation down to 1.8s and $0.
#
# The mtime tail of that same fingerprint is the watermark. String compare is valid and
# cheap because the stamp is a zero-padded yyyyMMddHHmmss - lexical order IS chronological
# order, with no DateTime parse and no culture to get wrong.
$enc      = New-Object System.Text.UTF8Encoding($false)
$storedFp = ""
if (Test-Path -LiteralPath $Ledger) {
  $rawLedger = [System.IO.File]::ReadAllText($Ledger, $enc)
  $m = [regex]::Match($rawLedger, '(?m)^<!--\s*reflect-artifact:\s*(.+?)\s*-->\s*$')
  if ($m.Success) { $storedFp = $m.Groups[1].Value }
}
$watermark = ""
if ($storedFp -match '\|(\d{14})$') { $watermark = $Matches[1] }

if (-not $watermark) {
  # COLD START - no mark on file, so every artifact in the directory looks new. Taking
  # them all would fire one model call per file on the very first pass of a ledger that
  # has never run. Take the newest only and set the mark; from the next pass on, the
  # normal rule applies.
  $queue = @($all | Sort-Object LastWriteTime -Descending | Select-Object -First 1)
  Note ("cold start (no watermark) - reflecting newest artifact only: {0}" -f $queue[0].Name)
} else {
  # Newer than the mark, OR same second but different bytes (a same-second rewrite is
  # a real change and the length in the fingerprint is what catches it).
  $queue = @($all | Where-Object {
      $s = $_.LastWriteTimeUtc.ToString('yyyyMMddHHmmss')
      ($s -gt $watermark) -or (($s -eq $watermark) -and ((Get-ArtifactFp $_) -ne $storedFp))
    } | Sort-Object LastWriteTime)
}
if ($queue.Count -eq 0) { NoOp "no artifact newer than the last reflected one - not re-asking" }

# OLDEST FIRST, and the cap DEFERS rather than drops. Processing oldest-first is what
# makes the cap safe: the mark advances only as far as the last artifact actually
# reflected, so everything past the cap is still above the mark tomorrow. Reversing the
# order would advance the mark past unreflected files - which is the exact bug this
# rewrite exists to kill.
$deferred = @()
if ($queue.Count -gt $MaxArtifacts) {
  $deferred = @($queue | Select-Object -Skip $MaxArtifacts)
  $queue    = @($queue | Select-Object -First $MaxArtifacts)
}
Note ("{0} artifact(s) queued for {1}" -f $queue.Count, [IO.Path]::GetFileName($Ledger))
if ($deferred.Count) {
  # NO SILENT CAPS. A capped run that says nothing reads as "covered everything".
  Note ("{0} deferred to the next pass (still above the watermark): {1}" -f $deferred.Count, (($deferred | ForEach-Object { $_.Name }) -join ', '))
}

# --- 2. Rubric criteria (context for the reflector) ------------------------
# With a rubric, the reflector distills what the rubric rewards (taste loops).
# Without one, it distills a durable OPERATIONAL lesson from the winning run
# (pipeline/drafts loops) - what method/decision made this increment land.
$critBlock = ""
if ($Rubric) {
  try {
    $rb = ((Get-Content -LiteralPath $Rubric -Raw) -replace "^\xEF\xBB\xBF","") | ConvertFrom-Json
    $critBlock = ($rb.criteria | ForEach-Object { "- {0}: {1}" -f $_.name, $_.guide }) -join "`n"
  } catch { NoOp "rubric unreadable: $_" }
} else {
  $critBlock = @"
(No taste rubric - this is an operational loop.) Judge the artifact on whether it
advanced the loop's real-world goal: correctness, verifiability, and reusability
of the method. A good lesson names a concrete decision or technique that made this
increment succeed and would speed or de-risk the next one.
"@
}

# Force ASCII (PS 5.1 mangles smart quotes / dashes / arrows on round-trip; the
# ledger is re-read and re-written every run, so one non-ASCII char compounds).
function ToAscii([string]$s) {
  # Build the offending code points at runtime so THIS script stays pure ASCII
  # (a non-ASCII literal here would itself mangle when PS 5.1 reads the file).
  $s = $s.Replace([char]0x2019, "'").Replace([char]0x2018, "'").Replace([char]0x201B, "'")
  $s = $s.Replace([char]0x201C, '"').Replace([char]0x201D, '"')
  $s = $s.Replace([char]0x2014, '-').Replace([char]0x2013, '-')
  $s = $s.Replace([string][char]0x2192, '->').Replace([string][char]0x2026, '...')
  return ($s -replace '[^\x20-\x7E]', '')   # drop anything still non-ASCII
}

# --- 3. Load the writers ONCE ----------------------------------------------
# PHASE 2: read through ledger-lib, and DO NOT WRITE from here.
#
# The old parser matched any `- [` line, which now includes the `## Retired` section.
# Left alone it would have read retired lessons back as active, re-capped by age, and
# resurrected exactly the lessons the curator retired on evidence - while evicting the
# proven ones. Two writers with different retirement rules is worse than either.
. (Join-Path $PSScriptRoot "lib\ledger-lib.ps1")

# COST LEDGER + the four `claude -p` traps (stdin-not-argv for the 8191-char cap,
# UTF-8 console encodings, ErrorActionPreference around the native call, and
# never-throw) now live in ONE place: bin/lib/usage-ledger.ps1. Before 2026-08-17
# this call spent real money and wrote nothing to runtime/agent-usage.log, so
# /usage and the budget guard could not see reflector spend at all.
$ledgerLib   = Join-Path (Split-Path -Parent $PSScriptRoot) "lib\usage-ledger.ps1"
$ledgerAgent = if ($Agent) { $Agent } else { [IO.Path]::GetFileNameWithoutExtension($Ledger) }
$repoRoot    = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$haveLedger  = Test-Path $ledgerLib
if ($haveLedger) { . $ledgerLib } else { Write-Host "WARN: usage-ledger.ps1 not found; reflector spend will NOT be ledgered." }
$curate = Join-Path $PSScriptRoot "curate.ps1"

# --- 4. Reflect each queued artifact ---------------------------------------
# Per-artifact failures continue; they must NOT abort the queue, or one unreadable
# file would re-create the very skipping this rewrite removes.
$added = 0
foreach ($item in $queue) {
  $content = Get-Content -LiteralPath $item.FullName -Raw -EA SilentlyContinue
  if ([string]::IsNullOrWhiteSpace($content)) {
    # Deliberately NOT fingerprinted: an empty artifact is usually a stub an agent is
    # still filling in. Leaving it unmarked costs nothing (no model call was made) and
    # lets the next pass pick it up once it has content.
    Note ("skip {0} - artifact empty" -f $item.Name); continue
  }
  if ($content.Length -gt $MaxChars) { $content = $content.Substring(0, $MaxChars) }

  $fp     = Get-ArtifactFp $item
  $fpLine = "<!-- reflect-artifact: $fp -->"
  if (Test-Path -LiteralPath $Ledger) {
    $rawNow = [System.IO.File]::ReadAllText($Ledger, $enc)
    if ($rawNow.Contains($fpLine)) { Note ("skip {0} - unchanged since last pass" -f $item.Name); continue }
  }

  # Re-read the ledger per artifact: the previous iteration may have just added a
  # lesson, and the reflector is asked not to duplicate what is already on file.
  $led = Read-Ledger $Ledger
  [void](Set-LedgerIds $led)
  if (-not $led.Exists) { $led.Header = @("# Lessons", "", "## Lessons (newest first)") }
  $existingText = Get-LedgerPrompt $led
  if (-not $existingText) { $existingText = "(none yet)" }

  $prompt = @"
You improve an agent by writing durable lessons. Below is an artifact that ALREADY PASSED the quality bar, the rubric it was judged on, and the lessons already on file.

Name at most ONE new lesson that this artifact demonstrates - a concrete, reusable, FALSIFIABLE rule that would help the next draft score higher, WITH the evidence from this artifact. It must NOT duplicate or merely reword an existing lesson. If there is no genuinely new, non-obvious lesson, respond with exactly: NONE

RUBRIC:
$critBlock

EXISTING LESSONS (do not duplicate):
$existingText

ARTIFACT:
<<<ARTIFACT
$content
ARTIFACT

Respond with ONLY the lesson as a single line (no bullet, no date, no preamble), or exactly NONE.
"@

  $out = ""
  if ($haveLedger) {
    $call = Invoke-ClaudeLedgered -Prompt $prompt -Agent $ledgerAgent -Lane "reflect" `
              -Model $Model -MaxTurns 4 -PermissionMode bypassPermissions `
              -RepoRoot $repoRoot
    $out = $call.Text
  } else {
    $prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
    $prevOutEnc = [Console]::OutputEncoding
    $prevInEnc  = [Console]::InputEncoding
    [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
    [Console]::InputEncoding  = New-Object System.Text.UTF8Encoding($false)
    # RG5-P1-1: the fallback carries the guard hook too; no hook = no call (the catch below).
    $fbGuard = @(); try { . (Join-Path $PSScriptRoot 'guard-settings.ps1'); $fbGuard = @(Get-GuardSettingsArgs -Deny ('mcp__claude_ai_Higgsfield,mcp__claude_ai_Higgsfield__*,mcp__vercel__vercel_promote,mcp__vercel__vercel_rollback,mcp__vercel__vercel_redeploy,mcp__vercel__vercel_set_env' -split ',')) } catch { $fbGuard = @() }
    try { if ($fbGuard.Count -ne 2) { throw 'refused: no guard hook (bin/loops/guard-settings.ps1)' }
          $out = $prompt | & claude -p --output-format text --permission-mode bypassPermissions --disallowedTools 'mcp__claude_ai_Higgsfield,mcp__claude_ai_Higgsfield__*,mcp__vercel__vercel_promote,mcp__vercel__vercel_rollback,mcp__vercel__vercel_redeploy,mcp__vercel__vercel_set_env' --max-turns 4 --model $Model @fbGuard 2>&1 | Out-String }
    catch { $out = "" }
    $ErrorActionPreference = $prev
    [Console]::OutputEncoding = $prevOutEnc
    [Console]::InputEncoding  = $prevInEnc
  }

  $lesson = ($out.Trim() -split "`n" | Where-Object { $_.Trim() } | Select-Object -Last 1)
  if (-not $lesson) { Note ("skip {0} - reflector returned nothing" -f $item.Name); continue }
  $lesson = $lesson.Trim() -replace '\*\*',''                                        # drop markdown bold
  $lesson = $lesson -replace '^\s*-\s*','' -replace '^\[[^\]]*\]\s*',''              # stray bullet/date
  $lesson = $lesson -replace '(?i)^\s*(new\s+lesson|lesson)\s*[:\-]\s*',''           # "New lesson:" preamble
  $lesson = (ToAscii $lesson).Trim()

  # Stamp BEFORE the NONE check. A NONE on this artifact is a real, reusable answer - it
  # means "nothing new here" - and not recording it is what would make an idle agent
  # re-ask the same question every night forever. Stamping here is also what advances
  # the watermark, so a NONE still lets the queue move forward.
  Set-LedgerArtifactFingerprint -Path $Ledger -Fingerprint $fp

  if ($lesson -match '^\s*NONE\s*$') { Note ("{0} - no new lesson (fingerprinted; will not re-ask)" -f $item.Name); continue }
  # Reject CLI/API error strings leaking in as a "lesson" (e.g. a turn-cap message).
  # The anchored list missed the spend-cap message: on 2026-09-04 "You've hit your monthly
  # spend limit ... resets 2:20pm" became aston les-00012 and was read as a hard
  # constraint for a month. Unanchored CLI phrasings now count too (curate.ps1 also
  # refuses them, as the single-writer backstop).
  if ($lesson -match '(?i)^(error|api error|reached max turns|rate limit|overloaded|execution error|request failed)' -or
      $lesson -match "(?i)(hit your (monthly )?(spend|usage) limit|session limit resets|claude\.ai/settings/usage|credit balance is too low)") {
    Note ("skip {0} - reflector output looks like a CLI error, not a lesson: {1}" -f $item.Name, $lesson); continue
  }
  if ($lesson.Length -lt 25) { Note ("skip {0} - reflector output too thin to be a real lesson" -f $item.Name); continue }

  # --- 5. Shape gate --------------------------------------------------------
  # Dedup now lives in the curator (Invoke-LedgerDelta checks the ACTIVE and the RETIRED
  # lists), which is strictly better: the old check only saw active bullets, so a lesson
  # retired last week was re-added on the next run, every run, forever.
  # CAP CALIBRATED, NOT GUESSED. The first cut reused the gt reflectors' 400, and the very
  # first nightly pass rejected aston's and ford's output as run-ons. Measured across the
  # 24 real lessons on file: p50 = 173, p90 = 559, max = 654 - these lessons carry an
  # "Evidence:" clause, so they are legitimately longer than a decision-lane one-liner. A
  # 400 cap silently blocks the top ~15% of GOOD lessons, which is worse than the run-on it
  # was guarding against: the lane just stops learning and no-ops look normal.
  if ($lesson.Length -gt $MaxLessonChars) {
    Note ("skip {0} - reflector output is a run-on ({1} chars > {2}), not one lesson" -f $item.Name, $lesson.Length, $MaxLessonChars); continue
  }
  if ($lesson -match ':\s*$') { Note ("skip {0} - reflector output is a header, not a lesson" -f $item.Name); continue }
  # Trailing quotes/parens count as a sentence end - these lessons quote the artifact
  # constantly because the rubric asks them to cite the tell. The bare [.!?]$ form appended
  # a second period to a quoted clause, producing a doubled period.
  if ($lesson -notmatch '[.!?]["'')\]]*\s*$') { $lesson = $lesson.TrimEnd() + "." }

  # --- 6. Hand it to the curator -------------------------------------------
  # NOT -FromGt: this is judge-taste, so it must never retire a [GT] lesson.
  # Delta goes via a FILE - powershell -File cannot bind a [string[]]
  # (memory/project_ps1_file_array_param_trap.md).
  $deltaFile = Join-Path $env:TEMP ("reflect-delta-" + [guid]::NewGuid().ToString("N") + ".txt")
  [System.IO.File]::WriteAllText($deltaFile, ("ADD | " + $lesson + "`r`n"), $enc)
  try {
    & powershell -NoProfile -ExecutionPolicy Bypass -File $curate `
        -Ledger $Ledger -DeltaFile $deltaFile -Cap $MaxLessons
    $added++
  } finally { Remove-Item -LiteralPath $deltaFile -Force -ErrorAction SilentlyContinue }
}

Note ("done - {0} artifact(s) processed, {1} lesson(s) added" -f $queue.Count, $added)
exit 0
