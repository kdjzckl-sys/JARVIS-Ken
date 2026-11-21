# reflect-gt.ps1 - GROUND-TRUTH reflection. The other reflector (reflect.ps1)
# distills what the JUDGE rewarded; this one distills what the MARKET rewarded, by
# contrasting posts that booked calls against posts that went live and booked none.
# Its lessons are tagged [GT] and, by ledger convention, OVERRIDE judge-taste lessons.
#
# HONEST GUARD: it refuses to draw a conclusion from noise. It needs at least
# MinWinners call-booking posts AND MinDuds zero-call posts before it will contrast
# them; below that it no-ops. Two posts do not a pattern make - don't let the loop
# "learn" from a coin flip.
#
# Reads the performance store written by log-post.ps1. FAIL-SAFE: any shortfall,
# CLI error, or unparseable output writes NOTHING and exits 0.
# PS 5.1 / ASCII-only.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File reflect-gt.ps1 `
#     -Store "areas\content\auctus\performance.jsonl" `
#     -Rubric "bin\loops\rubrics\aston-content.rubric.json" `
#     -Ledger "bin\loops\lessons\aston-content.md"
[CmdletBinding()]
param(
  [Parameter(Mandatory=$true)][string]$Store,
  [Parameter(Mandatory=$true)][string]$Rubric,
  [Parameter(Mandatory=$true)][string]$Ledger,
  [string]$Agent = "",          # cost-ledger attribution only; defaults to the ledger basename.
  [string]$Model = "sonnet",
  [int]$MinWinners = 2,
  [int]$MinDuds    = 2,
  [int]$MaxEach    = 5,
  [int]$MaxChars   = 2000,   # per snapshot
  [int]$MaxLessons = 12,
  # 2026-10-08 - OUTCOME IS A PARAMETER, defaults unchanged. Alt. Ego's own outcome is a
  # beta start, not a booked call; writing it into a field named calls_booked is the
  # semantic-drift bug gt-status already refused. The adapters in bin/loops/mkt/gt-adapt.py
  # write `outcome_value` for Alt. Ego, and reflect-all passes these for that lane.
  [string]$OutcomeField = "calls_booked",
  [string]$Subject      = "Auctus posts",
  [string]$WinPhrase    = "BOOKED CALLS",
  [string]$DudPhrase    = "booked NONE",
  [string]$Tag          = "calls",
  [switch]$Force                 # ignore the evidence fingerprint
)
$ErrorActionPreference = "Stop"
function NoOp([string]$m) { Write-Output ("reflect-gt: no-op - {0}" -f $m); exit 0 }
function ToAscii([string]$s) {
  $s = $s.Replace([char]0x2019,"'").Replace([char]0x2018,"'").Replace([char]0x201B,"'")
  $s = $s.Replace([char]0x201C,'"').Replace([char]0x201D,'"')
  $s = $s.Replace([char]0x2014,'-').Replace([char]0x2013,'-')
  $s = $s.Replace([string][char]0x2192,'->').Replace([string][char]0x2026,'...')
  return ($s -replace '[^\x20-\x7E]','')
}

# --- 1. Load measured posts -------------------------------------------------
if (-not (Test-Path -LiteralPath $Store)) { NoOp "no performance store yet ($Store)" }
$rows = @()
foreach ($ln in (Get-Content -LiteralPath $Store -Encoding UTF8)) {
  $t = $ln -replace "^\xEF\xBB\xBF",""
  if ([string]::IsNullOrWhiteSpace($t)) { continue }
  try { $rows += ($t | ConvertFrom-Json) } catch { }
}
function OV($r) { $p = $r.PSObject.Properties[$OutcomeField]; if ($p) { return $p.Value } return $null }
$measured = $rows | Where-Object { (OV $_) -ne $null }
$winners  = @($measured | Where-Object { [int](OV $_) -gt 0 }  | Sort-Object { [int](OV $_) } -Descending | Select-Object -First $MaxEach)
$duds     = @($measured | Where-Object { [int](OV $_) -eq 0 } | Select-Object -First $MaxEach)
if ($winners.Count -lt $MinWinners -or $duds.Count -lt $MinDuds) {
  NoOp ("not enough signal yet: {0} winning post(s), {1} zero-outcome post(s) on {2}; need >= {3} and >= {4}" -f `
    $winners.Count, $duds.Count, $OutcomeField, $MinWinners, $MinDuds)
}

# --- 2. Pull the snapshot text ----------------------------------------------
$RepoRootForSnap = (Resolve-Path "$PSScriptRoot\..\..").Path.TrimEnd('\')
function Snap($r) {
  # SNAPSHOT PATHS ARE REPO-RELATIVE, so resolve them against the repo root rather than
  # the caller's working directory. The old form silently degraded: run from anywhere but
  # the repo root, every Test-Path missed, and the reflector fell back to the 200-char
  # `hook` for EVERY post - contrasting truncated previews while reporting nothing wrong.
  # reflect-all.ps1 only avoided it by Push-Location'ing first, which is luck, not a
  # contract. Same class as the ledger-lib CWD bug.
  if ($r.snapshot) {
    $p = [string]$r.snapshot
    if (-not [System.IO.Path]::IsPathRooted($p)) { $p = Join-Path $RepoRootForSnap $p }
    if (Test-Path -LiteralPath $p) {
      $c = (Get-Content -LiteralPath $p -Raw -Encoding UTF8) -replace "^\xEF\xBB\xBF",""
      if ($c.Length -gt $MaxChars) { $c = $c.Substring(0,$MaxChars) }
      return $c
    }
    # Write-WARNING, not Write-Output. Snap's return value is concatenated straight into
    # the prompt ("[calls=N] " + (Snap $_)), and PowerShell collects EVERYTHING a function
    # writes to the success stream into that value - so a Write-Output here would splice
    # this warning text into the evidence the reflector reasons over. The warning stream
    # is not collected, so it reaches the log and nothing else.
    Write-Warning ("reflect-gt: snapshot missing for {0} ({1}); falling back to the short hook." -f $r.id, $p)
  }
  return $r.hook
}
$wBlock = ($winners | ForEach-Object { "[$Tag=$(OV $_)] " + (Snap $_) }) -join "`n---`n"
$dBlock = ($duds    | ForEach-Object { "[$Tag=0] " + (Snap $_) }) -join "`n---`n"

$critBlock = ""
try { $rb = ((Get-Content -LiteralPath $Rubric -Raw) -replace "^\xEF\xBB\xBF","") | ConvertFrom-Json
      $critBlock = ($rb.criteria | ForEach-Object { "- {0}: {1}" -f $_.name, $_.guide }) -join "`n" } catch { }

# --- 3. Existing lessons (dedup + header split) -----------------------------
# PHASE 2: read through ledger-lib; curate.ps1 owns every write to a ledger. The old
# parser also matched the `## Retired` section and would have resurrected retired
# lessons on the next age-capped rewrite.
. (Join-Path $PSScriptRoot "lib\ledger-lib.ps1")
$led = Read-Ledger $Ledger
[void](Set-LedgerIds $led)
if (-not $led.Exists) { $led.Header = @("# Lessons","","## Lessons (newest first)") }
$ledgerView = Get-LedgerPrompt $led
if (-not $ledgerView) { $ledgerView = "(none yet)" }

# EVIDENCE FINGERPRINT (2026-10-08). reflect-gt-decisions has had one since 08-15; this
# script had none, so once a content lane crossed the floor it would have spent a Sonnet
# call EVERY night re-deriving lessons from the same rows. Same outcome set -> no-op.
$fpSrc = "{0}|w={1}|d={2}" -f $OutcomeField, `
  ((@($winners | ForEach-Object { "{0}:{1}" -f $_.id, (OV $_) }) | Sort-Object) -join ','), `
  ((@($duds    | ForEach-Object { [string]$_.id }) | Sort-Object) -join ',')
$sha = [System.Security.Cryptography.SHA256]::Create()
$evFp = "gt-" + (-join ($sha.ComputeHash([Text.Encoding]::UTF8.GetBytes($fpSrc))[0..7] | ForEach-Object { $_.ToString('x2') }))
if (-not $Force -and $led.Fingerprint -eq $evFp) { NoOp ("outcome evidence unchanged since last pass ({0}) - not re-asking" -f $evFp) }

# --- 4. Contrast winners vs duds -------------------------------------------
$prompt = @"
You find what actually drives real-world outcomes. Below are $Subject that $WinPhrase and $Subject that went live and $DudPhrase, plus the quality rubric.

Name at most 2 concrete, FALSIFIABLE lessons that distinguish the call-bookers from the duds - a rule the next draft can apply. Ground each in the actual text (quote the tell). Ignore differences that are plausibly noise given the small sample. If there is no honest, non-obvious distinction, respond with exactly: NONE

RUBRIC (for shared vocabulary):
$critBlock

POSTS THAT $($WinPhrase.ToUpper()):
$wBlock

POSTS THAT $($DudPhrase.ToUpper()):
$dBlock

LESSONS ALREADY ON FILE (id, then how often the evidence has supported or undercut each):
$ledgerView

Judge these outcomes against the existing lessons FIRST. A lesson that keeps holding is worth more than a new phrasing of it, so prefer REINFORCE over ADD whenever these outcomes support something already on file.

Respond with ONLY delta operations, one per line, pipe-delimited, no preamble:
  REINFORCE  | <id> | <what in these outcomes supports it again>
  CONTRADICT | <id> | <what these outcomes say instead>
  RETIRE     | <id> | <why it should stop constraining drafts>
  ADD        | <a concrete, FALSIFIABLE rule the next draft can apply, quoting the tell that proves it>

An ADD must be one complete sentence ending in a period, under 400 characters. If these outcomes change nothing, respond with exactly: NONE
"@

$out=""
$prev=$ErrorActionPreference; $ErrorActionPreference='Continue'
# PROMPT VIA STDIN (the fallback path below; the lib does it too). Windows caps a
# command line at 8191 chars; this prompt carries the full evidence distribution
# plus the ledger and can exceed that on a large store. Passed as an argument it
# arrives TRUNCATED, and the failure does not look like truncation - the model
# answers confidently from a partial prompt. Found in optimize.ps1 at ~19k chars,
# where the model reported receiving "only a truncated agent definition".
# clipping-watcher.ps1 documents the same trap.
$ledgerLib = Join-Path (Split-Path -Parent $PSScriptRoot) "lib\usage-ledger.ps1"
$ledgerAgent = if ($Agent) { $Agent } else { [IO.Path]::GetFileNameWithoutExtension($Ledger) }
if (Test-Path $ledgerLib) {
  # Cost ledger + the stdin/encoding/EAP traps all centralised. See reflect.ps1.
  . $ledgerLib
  $call = Invoke-ClaudeLedgered -Prompt $prompt -Agent $ledgerAgent -Lane "reflect-gt" `
            -Model $Model -MaxTurns 4 -PermissionMode bypassPermissions `
            -RepoRoot (Split-Path -Parent (Split-Path -Parent $PSScriptRoot))
  $out = $call.Text
  $ErrorActionPreference=$prev
} else {
  Write-Host "WARN: usage-ledger.ps1 not found; reflector spend will NOT be ledgered."
  $prevOutEnc = [Console]::OutputEncoding
  $prevInEnc  = [Console]::InputEncoding
  [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
  [Console]::InputEncoding  = New-Object System.Text.UTF8Encoding($false)
  # RG5-P1-1: the fallback carries the guard hook too; no hook = no call (the catch below).
  $fbGuard = @(); try { . (Join-Path $PSScriptRoot 'guard-settings.ps1'); $fbGuard = @(Get-GuardSettingsArgs -Deny ('mcp__claude_ai_Higgsfield,mcp__claude_ai_Higgsfield__*,mcp__vercel__vercel_promote,mcp__vercel__vercel_rollback,mcp__vercel__vercel_redeploy,mcp__vercel__vercel_set_env' -split ',')) } catch { $fbGuard = @() }
  try { if ($fbGuard.Count -ne 2) { throw 'refused: no guard hook (bin/loops/guard-settings.ps1)' }
        $out = $prompt | & claude -p --output-format text --permission-mode bypassPermissions --disallowedTools 'mcp__claude_ai_Higgsfield,mcp__claude_ai_Higgsfield__*,mcp__vercel__vercel_promote,mcp__vercel__vercel_rollback,mcp__vercel__vercel_redeploy,mcp__vercel__vercel_set_env' --max-turns 4 --model $Model @fbGuard 2>&1 | Out-String }
  catch { $ErrorActionPreference=$prev; NoOp "reflector threw: $_" }
  $ErrorActionPreference=$prev
}
if ([string]::IsNullOrWhiteSpace($out)) { NoOp "reflector returned nothing" }

$curate = Join-Path $PSScriptRoot "curate.ps1"
$cands = $out.Trim() -split "`n" | ForEach-Object { $_.Trim() } | Where-Object { $_ }
$deltas=@()
foreach ($c in $cands) {
  $l = ($c -replace '\*\*','' -replace '^\s*-\s*','')
  $l = (ToAscii $l).Trim()
  if ($l -match '^\s*NONE\s*$') { continue }
  if ($l -match '(?i)^(error|api error|reached max turns|rate limit|overloaded|request failed)') { continue }
  # Must be a delta op - prose is the model narrating, and narration became a lesson
  # under the old newline-split parser.
  if ($l -notmatch '^(ADD|REINFORCE|CONTRADICT|RETIRE)\s*\|') { continue }
  $deltas += $l
}
if (-not $deltas) {
  # A NONE on this evidence is a real answer: stamp the fingerprint (curate is the only
  # writer) so the same rows are not re-asked tomorrow.
  & powershell -NoProfile -ExecutionPolicy Bypass -File $curate -Ledger $Ledger -RetireOnly -Cap $MaxLessons -Fingerprint $evFp | Out-Null
  NoOp "no honest ground-truth distinction found (fingerprinted $evFp)"
}

# --- 5. Hand the deltas to the curator -------------------------------------
# -FromGt: these are REAL outcomes (booked calls, beta starts), so a CONTRADICT here
# retires a conflicting judge-taste OR [MKT] lesson outright. Delta goes via a FILE -
# `powershell -File` cannot bind a [string[]] (memory/project_ps1_file_array_param_trap.md).
$deltaFile = Join-Path $env:TEMP ("gtcontent-delta-" + [guid]::NewGuid().ToString("N") + ".txt")
[System.IO.File]::WriteAllText($deltaFile, (($deltas -join "`r`n") + "`r`n"), (New-Object System.Text.UTF8Encoding($false)))
try {
  & powershell -NoProfile -ExecutionPolicy Bypass -File $curate `
      -Ledger $Ledger -DeltaFile $deltaFile -FromGt -Cap $MaxLessons -Fingerprint $evFp
} finally { Remove-Item -LiteralPath $deltaFile -Force -ErrorAction SilentlyContinue }
Write-Output ("reflect-gt: {0} delta(s) from {1} winner / {2} dud posts" -f $deltas.Count, $winners.Count, $duds.Count)
exit 0
