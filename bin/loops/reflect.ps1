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
  [string]$Model = "sonnet",
  [int]$MaxChars = 16000,
  [int]$MaxLessons = 12                               # cap: keep the newest N, drop the rest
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
$headerLines = @(); $bullets = @()
if (Test-Path -LiteralPath $Ledger) {
  $all = Get-Content -LiteralPath $Ledger -Encoding UTF8   # PS 5.1 default is ANSI -> mangles non-ASCII on round-trip
  $seenBullet = $false
  foreach ($ln in $all) {
    if ($ln -match '^\s*-\s*\[') { $seenBullet = $true; $bullets += $ln }
    elseif (-not $seenBullet)    { $headerLines += $ln }
  }
} else {
  $headerLines = @("# Lessons", "", "## Lessons (newest first)")
}
$existingText = ($bullets -join "`n")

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
$prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
try { $out = $null | & claude -p $prompt --output-format text --permission-mode bypassPermissions --max-turns 4 --model $Model 2>&1 | Out-String }
catch { $ErrorActionPreference = $prev; NoOp "reflector threw: $_" }
$ErrorActionPreference = $prev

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
if ($lesson -match '^\s*NONE\s*$') { NoOp "reflector found no new lesson" }
# Reject CLI/API error strings leaking in as a "lesson" (e.g. a turn-cap message).
if ($lesson -match '(?i)^(error|api error|reached max turns|rate limit|overloaded|execution error|request failed)') {
  NoOp "reflector output looks like a CLI error, not a lesson: $lesson"
}
if ($lesson.Length -lt 25) { NoOp "reflector output too thin to be a real lesson" }

# --- 5. Dedup (normalized) --------------------------------------------------
function Norm([string]$s) { ($s.ToLower() -replace '[^a-z0-9 ]','' -replace '\s+',' ').Trim() }
$newNorm = Norm ($lesson -replace 'evidence.*$','')
foreach ($b in $bullets) {
  $bn = Norm (($b -replace '^\s*-\s*\[[^\]]*\]\s*','') -replace 'evidence.*$','')
  if ($bn -and ($bn -eq $newNorm)) { NoOp "lesson duplicates an existing one" }
}

# --- 6. Prepend (newest first), cap, rewrite --------------------------------
$date = Get-Date -Format 'yyyy-MM-dd'
$entry = "- [$date] $lesson"
$bullets = @($entry) + $bullets
if ($bullets.Count -gt $MaxLessons) { $bullets = $bullets[0..($MaxLessons-1)] }

$body = ($headerLines -join "`n").TrimEnd() + "`n" + ($bullets -join "`n") + "`n"
[System.IO.File]::WriteAllText((Resolve-Path -LiteralPath (Split-Path $Ledger)).Path + "\" + (Split-Path $Ledger -Leaf), $body, (New-Object System.Text.UTF8Encoding($false)))
Write-Output ("reflect: +1 lesson ({0} on file) -> {1}" -f $bullets.Count, (Split-Path $Ledger -Leaf))
Write-Output ("  {0}" -f $entry)
exit 0
