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
  [string]$Model = "sonnet",
  [int]$MinWinners = 2,
  [int]$MinDuds    = 2,
  [int]$MaxEach    = 5,
  [int]$MaxChars   = 2000,   # per snapshot
  [int]$MaxLessons = 12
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
$measured = $rows | Where-Object { $_.calls_booked -ne $null }
$winners  = @($measured | Where-Object { [int]$_.calls_booked -gt 0 }  | Sort-Object { [int]$_.calls_booked } -Descending | Select-Object -First $MaxEach)
$duds     = @($measured | Where-Object { [int]$_.calls_booked -eq 0 } | Select-Object -First $MaxEach)
if ($winners.Count -lt $MinWinners -or $duds.Count -lt $MinDuds) {
  NoOp ("not enough signal yet: {0} call-booking post(s), {1} zero-call post(s); need >= {2} and >= {3}" -f `
    $winners.Count, $duds.Count, $MinWinners, $MinDuds)
}

# --- 2. Pull the snapshot text ----------------------------------------------
function Snap($r) {
  if ($r.snapshot -and (Test-Path -LiteralPath $r.snapshot)) {
    $c = (Get-Content -LiteralPath $r.snapshot -Raw -Encoding UTF8) -replace "^\xEF\xBB\xBF",""
    if ($c.Length -gt $MaxChars) { $c = $c.Substring(0,$MaxChars) }
    return $c
  }
  return $r.hook
}
$wBlock = ($winners | ForEach-Object { "[calls=$($_.calls_booked)] " + (Snap $_) }) -join "`n---`n"
$dBlock = ($duds    | ForEach-Object { "[calls=0] " + (Snap $_) }) -join "`n---`n"

$critBlock = ""
try { $rb = ((Get-Content -LiteralPath $Rubric -Raw) -replace "^\xEF\xBB\xBF","") | ConvertFrom-Json
      $critBlock = ($rb.criteria | ForEach-Object { "- {0}: {1}" -f $_.name, $_.guide }) -join "`n" } catch { }

# --- 3. Existing lessons (dedup + header split) -----------------------------
$headerLines=@(); $bullets=@()
if (Test-Path -LiteralPath $Ledger) {
  $seen=$false
  foreach ($ln in (Get-Content -LiteralPath $Ledger -Encoding UTF8)) {
    if ($ln -match '^\s*-\s*\[') { $seen=$true; $bullets += $ln } elseif (-not $seen) { $headerLines += $ln }
  }
} else { $headerLines = @("# Lessons","","## Lessons (newest first)") }

# --- 4. Contrast winners vs duds -------------------------------------------
$prompt = @"
You find what actually drives real-world outcomes. Below are Auctus posts that BOOKED CALLS and posts that went live and booked NONE, plus the quality rubric.

Name at most 2 concrete, FALSIFIABLE lessons that distinguish the call-bookers from the duds - a rule the next draft can apply. Ground each in the actual text (quote the tell). Ignore differences that are plausibly noise given the small sample. If there is no honest, non-obvious distinction, respond with exactly: NONE

RUBRIC (for shared vocabulary):
$critBlock

POSTS THAT BOOKED CALLS:
$wBlock

POSTS THAT BOOKED NONE:
$dBlock

Respond with ONLY the lesson(s), one per line, no bullets/dates/preamble, or exactly NONE.
"@

$out=""
$prev=$ErrorActionPreference; $ErrorActionPreference='Continue'
try { $out = $null | & claude -p $prompt --output-format text --permission-mode bypassPermissions --max-turns 4 --model $Model 2>&1 | Out-String }
catch { $ErrorActionPreference=$prev; NoOp "reflector threw: $_" }
$ErrorActionPreference=$prev
if ([string]::IsNullOrWhiteSpace($out)) { NoOp "reflector returned nothing" }

$cands = $out.Trim() -split "`n" | ForEach-Object { $_.Trim() } | Where-Object { $_ }
$new=@()
foreach ($c in $cands) {
  $l = $c -replace '\*\*','' -replace '^\s*-\s*','' -replace '^\[[^\]]*\]\s*',''
  $l = ($l -replace '(?i)^\s*(new\s+lesson|lesson)\s*[:\-]\s*','')
  $l = (ToAscii $l).Trim()
  if ($l -match '^\s*NONE\s*$') { continue }
  if ($l -match '(?i)^(error|api error|reached max turns|rate limit|overloaded|request failed)') { continue }
  if ($l.Length -lt 25) { continue }
  $new += "[GT] $l"
}
if (-not $new) { NoOp "no honest ground-truth distinction found" }

# --- 5. Dedup, prepend, cap, write -----------------------------------------
function Norm([string]$s){ (($s.ToLower() -replace '\[gt\]','') -replace '[^a-z0-9 ]','' -replace '\s+',' ').Trim() }
$existingNorm = $bullets | ForEach-Object { Norm (($_ -replace '^\s*-\s*\[[^\]]*\]\s*','') -replace 'evidence.*$','') }
$date = Get-Date -Format 'yyyy-MM-dd'
$added=@()
foreach ($n in $new) {
  $nn = Norm $n
  if ($existingNorm -contains $nn) { continue }
  $added += "- [$date] $n"; $existingNorm += $nn
}
if (-not $added) { NoOp "all ground-truth lessons already on file" }
$bullets = @($added) + $bullets
if ($bullets.Count -gt $MaxLessons) { $bullets = $bullets[0..($MaxLessons-1)] }
$body = ($headerLines -join "`n").TrimEnd() + "`n" + ($bullets -join "`n") + "`n"
[System.IO.File]::WriteAllText((Resolve-Path -LiteralPath (Split-Path $Ledger)).Path + "\" + (Split-Path $Ledger -Leaf), $body, (New-Object System.Text.UTF8Encoding($false)))
Write-Output ("reflect-gt: +{0} [GT] lesson(s) from {1} winner / {2} dud posts" -f $added.Count, $winners.Count, $duds.Count)
$added | ForEach-Object { Write-Output "  $_" }
exit 0
