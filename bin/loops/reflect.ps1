# reflect.ps1 - the self-improving-loop primitive. Distills a WINNING artifact into
# one durable lesson and appends it to an agent's lessons ledger, which the agent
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
# writes NOTHING and exits 0. A no-op is success - never pollute the ledger.
#
# PS 5.1 / ASCII-only.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File reflect.ps1 `
#     -Artifact "areas\content\auctus\drafts\post.md" `
#     -Rubric   "bin\loops\rubrics\aston-content.rubric.json" `
#     -Ledger   "bin\loops\lessons\aston-content.md"
[CmdletBinding()]
param(
  [Parameter(Mandatory = $true)] [string]$Artifact,  # the artifact that PASSED (file/dir/glob; newest wins)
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
  [int]$MaxLessonChars = 750                          # run-on guard; see the calibration note below
)
$ErrorActionPreference = "Stop"
function NoOp([string]$msg) { Write-Output ("reflect: no-op - {0}" -f $msg); exit 0 }

# --- 1. Resolve the winning artifact ---------------------------------------
try {
  if (Test-Path -LiteralPath $Artifact -PathType Container) {
    $item = Get-ChildItem -LiteralPath $Artifact -File -Recurse -EA Stop | Sort-Object LastWriteTime -Descending | Select-Object -First 1
  } else {
    $item = Get-ChildItem -Path $Artifact -File -EA Stop | Sort-Object LastWriteTime -Descending | Select-Object -First 1
  }
} catch { NoOp "no artifact matched '$Artifact'" }
if (-not $item) { NoOp "no artifact matched '$Artifact'" }
$content = Get-Content -LiteralPath $item.FullName -Raw -EA SilentlyContinue
if ([string]::IsNullOrWhiteSpace($content)) { NoOp "artifact empty" }
if ($content.Length -gt $MaxChars) { $content = $content.Substring(0, $MaxChars) }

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

# --- 3. Existing lessons (dedup source + header split) ----------------------
# PHASE 2: read through ledger-lib, and DO NOT WRITE from here.
#
# The old parser matched any `- [` line, which now includes the `## Retired` section.
# Left alone it would have read retired lessons back as active, re-capped by age, and
# resurrected exactly the lessons the curator retired on evidence - while evicting the
# proven ones. Two writers with different retirement rules is worse than either.
. (Join-Path $PSScriptRoot "lib\ledger-lib.ps1")
$led = Read-Ledger $Ledger
[void](Set-LedgerIds $led)
if (-not $led.Exists) { $led.Header = @("# Lessons", "", "## Lessons (newest first)") }
$existingText = Get-LedgerPrompt $led
if (-not $existingText) { $existingText = "(none yet)" }

# ARTIFACT FINGERPRINT. Same artifact -> same lesson, so re-asking is pure waste. This
# matters now that the research agents (mercedes/bugatti/spotter/vision/midas/pagani)
# are in the nightly pass: they produce a brief every few DAYS, so without this each one
# spends a Sonnet call every night to re-read the same file and correctly answer NONE.
# Six idle agents x 365 nights is a standing cost for nothing. Proven on the decision
# lanes, where the evidence fingerprint took a nightly re-derivation down to 1.8s and $0.
$fp = "{0}|{1}|{2}" -f $item.Name, $item.Length, $item.LastWriteTimeUtc.ToString('yyyyMMddHHmmss')
$fpLine = "<!-- reflect-artifact: $fp -->"
if ($led.Exists) {
  $rawLedger = [System.IO.File]::ReadAllText($Ledger, (New-Object System.Text.UTF8Encoding($false)))
  if ($rawLedger.Contains($fpLine)) { NoOp "artifact unchanged since last pass ($($item.Name)) - not re-asking" }
}

# --- 4. Ask the reflector for ONE new, non-duplicate lesson -----------------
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
# COST LEDGER + the four `claude -p` traps (stdin-not-argv for the 8191-char cap,
# UTF-8 console encodings, ErrorActionPreference around the native call, and
# never-throw) now live in ONE place: bin/lib/usage-ledger.ps1. Before 2026-08-17
# this call spent real money and wrote nothing to runtime/agent-usage.log, so
# /usage and the budget guard could not see reflector spend at all.
$ledgerLib = Join-Path (Split-Path -Parent $PSScriptRoot) "lib\usage-ledger.ps1"
$ledgerAgent = if ($Agent) { $Agent } else { [IO.Path]::GetFileNameWithoutExtension($Ledger) }
if (Test-Path $ledgerLib) {
  . $ledgerLib
  $call = Invoke-ClaudeLedgered -Prompt $prompt -Agent $ledgerAgent -Lane "reflect" `
            -Model $Model -MaxTurns 4 -PermissionMode bypassPermissions `
            -RepoRoot (Split-Path -Parent (Split-Path -Parent $PSScriptRoot))
  $out = $call.Text
} else {
  Write-Host "WARN: usage-ledger.ps1 not found; reflector spend will NOT be ledgered."
  $prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
  $prevOutEnc = [Console]::OutputEncoding
  $prevInEnc  = [Console]::InputEncoding
  [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
  [Console]::InputEncoding  = New-Object System.Text.UTF8Encoding($false)
  try { $out = $prompt | & claude -p --output-format text --permission-mode bypassPermissions --max-turns 4 --model $Model 2>&1 | Out-String }
  catch { $ErrorActionPreference = $prev; NoOp "reflector threw: $_" }
  $ErrorActionPreference = $prev
}

$lesson = ($out.Trim() -split "`n" | Where-Object { $_.Trim() } | Select-Object -Last 1)
if (-not $lesson) { NoOp "reflector returned nothing" }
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
$lesson = $lesson.Trim() -replace '\*\*',''                       # drop markdown bold
$lesson = $lesson -replace '^\s*-\s*','' -replace '^\[[^\]]*\]\s*',''             # stray bullet/date
$lesson = $lesson -replace '(?i)^\s*(new\s+lesson|lesson)\s*[:\-]\s*',''          # "New lesson:" preamble
$lesson = (ToAscii $lesson).Trim()
# Stamp BEFORE the NONE check. A NONE on this artifact is a real, reusable answer - it
# means "nothing new here" - and not recording it is what would make an idle agent
# re-ask the same question every night forever.
Set-LedgerArtifactFingerprint -Path $Ledger -Fingerprint $fp
if ($lesson -match '^\s*NONE\s*$') { NoOp "reflector found no new lesson (artifact fingerprinted; will not re-ask)" }
# Reject CLI/API error strings leaking in as a "lesson" (e.g. a turn-cap message).
if ($lesson -match '(?i)^(error|api error|reached max turns|rate limit|overloaded|execution error|request failed)') {
  NoOp "reflector output looks like a CLI error, not a lesson: $lesson"
}
if ($lesson.Length -lt 25) { NoOp "reflector output too thin to be a real lesson" }

# --- 5. Shape gate ----------------------------------------------------------
# Dedup now lives in the curator (Invoke-LedgerDelta checks the ACTIVE and the RETIRED
# lists), which is strictly better: the old check only saw active bullets, so a lesson
# retired last week was re-added on the next run, every run, forever.
# CAP CALIBRATED, NOT GUESSED. The first cut reused the gt reflectors' 400, and the very
# first nightly pass rejected aston's and ford's output as run-ons. Measured across the
# 24 real lessons on file: p50 = 173, p90 = 559, max = 654 - these lessons carry an
# "Evidence:" clause, so they are legitimately longer than a decision-lane one-liner. A
# 400 cap silently blocks the top ~15% of GOOD lessons, which is worse than the run-on it
# was guarding against: the lane just stops learning and no-ops look normal.
if ($lesson.Length -gt $MaxLessonChars) { NoOp ("reflector output is a run-on ({0} chars > {1}), not one lesson" -f $lesson.Length, $MaxLessonChars) }
if ($lesson -match ':\s*$')        { NoOp "reflector output is a header, not a lesson" }
# Trailing quotes/parens count as a sentence end - these lessons quote the artifact
# constantly because the rubric asks them to cite the tell. The bare [.!?]$ form appended
# a second period to `...structured."`, producing `...structured.".`
if ($lesson -notmatch '[.!?]["'')\]]*\s*$') { $lesson = $lesson.TrimEnd() + "." }

# --- 6. Hand it to the curator ----------------------------------------------
# NOT -FromGt: this is judge-taste, so it must never retire a [GT] lesson.
# Delta goes via a FILE - `powershell -File` cannot bind a [string[]]
# (memory/project_ps1_file_array_param_trap.md).
$curate    = Join-Path $PSScriptRoot "curate.ps1"
$deltaFile = Join-Path $env:TEMP ("reflect-delta-" + [guid]::NewGuid().ToString("N") + ".txt")
[System.IO.File]::WriteAllText($deltaFile, ("ADD | " + $lesson + "`r`n"), (New-Object System.Text.UTF8Encoding($false)))
try {
  & powershell -NoProfile -ExecutionPolicy Bypass -File $curate `
      -Ledger $Ledger -DeltaFile $deltaFile -Cap $MaxLessons
} finally { Remove-Item -LiteralPath $deltaFile -Force -ErrorAction SilentlyContinue }
exit 0
