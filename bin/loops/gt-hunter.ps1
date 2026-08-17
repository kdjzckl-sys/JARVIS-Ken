# gt-hunter.ps1 - ground-truth capture for the hunter career lane. LEARNING-SPEC Phase 3a.
#
# WHAT HUNTER IS JUDGED ON. Not "did Kenneth get the job" - that is months away and
# mostly not hunter's doing. Its judgment is the ELIGIBILITY CALL: hunter reads a
# posting, decides whether Kenneth can actually apply (class of 2029, rising
# sophomore, Math Finance), and scores fit. That call is verifiable, and it has
# already been WRONG in a way that mattered: the 2026-07-13 monitor put Jane Street
# FOCUS in Tier 1 when it is restricted to first-year students, and hunter's later
# pass killed it. That correction is exactly the row this store exists to hold.
#
# SOURCE OF TRUTH: areas/career/roles/*.md frontmatter, which every role carries
# (43/43 have status, eligible, score, packet, applied). One row per role, keyed by
# the file slug - idempotent, and a re-run updates rather than duplicates.
#
# THE OUTCOME RULE. Four states carry signal. Everything else stays pending.
#
#   eligible=yes + applied           -> 1  Kenneth actually submitted it. His act, not
#                                          hunter's, so it is independent evidence.
#   eligible=yes + status=killed     -> 0  hunter cleared it and it turned out dead or
#                                          ineligible. This is the FOCUS class of error.
#   eligible=no  + status=killed     -> 1  correctly declined.
#   eligible=no  + applied           -> 0  hunter wrongly declined something Kenneth
#                                          went after anyway.
#
# REFUSED, and each for a reason:
#   eligible=unclear -> anything. Hunter deliberately did NOT decide. Scoring a refusal
#       to decide teaches it to guess, which is the opposite of what the five-field
#       verification gate is for.
#   "status=closed without applying -> hunter was wrong". The deadline passing is a
#       PIPELINE failure (nobody acted), not a SOURCING failure. Charging it to hunter
#       teaches it to stop surfacing anything with a near deadline - the exact opposite
#       of the behaviour that caught the Pear VC 8-day window nothing else was watching.
#   "high score + never applied -> the score was wrong". Silence. Same dyno trap.
#
# resolver = auto: these resolve from the role files, not from Kenneth answering a
# nag. A nag he cannot action is a nag he learns to ignore.
#
# PS 5.1 / ASCII-only. Idempotent - safe on a cron.
[CmdletBinding()]
param([switch]$WhatIf, [switch]$Quiet)
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path.TrimEnd('\')
. (Join-Path $PSScriptRoot "gt-write.ps1")

$RolesDir = Join-Path $RepoRoot "areas\career\roles"
$Store    = Get-GtStorePath -Root $RepoRoot -Lane "hunter"

function Say([string]$m) { if (-not $Quiet) { Write-Output $m } }
if (-not (Test-Path -LiteralPath $RolesDir)) { Say "gt-hunter: no roles dir - nothing to capture."; exit 0 }

function Get-Frontmatter {
  param([string]$Path)
  $fm = @{}
  $text = [System.IO.File]::ReadAllText($Path, (New-Object System.Text.UTF8Encoding($false)))
  $m = [regex]::Match($text, "(?s)\A---\s*\r?\n(.*?)\r?\n---\s*\r?\n")
  if (-not $m.Success) { return $fm }
  foreach ($ln in ($m.Groups[1].Value -split "`r?`n")) {
    $mm = [regex]::Match($ln, '^([a-z_]+):\s*(.*)$')
    if ($mm.Success) { $fm[$mm.Groups[1].Value] = $mm.Groups[2].Value.Trim().Trim('"').Trim() }
  }
  return $fm
}

$existing = @{}
foreach ($r in (Read-GtStore $Store)) { $existing[[string]$r.id] = $r }

$new = 0; $outcomes = @{}; $pending = 0
foreach ($f in (Get-ChildItem -LiteralPath $RolesDir -Filter '*.md' -File | Where-Object { $_.Name -ne 'ROLE-SPEC.md' })) {
  $fm   = Get-Frontmatter $f.FullName
  if ($fm.Count -eq 0) { continue }
  $slug = [IO.Path]::GetFileNameWithoutExtension($f.Name)
  $elig = ([string]$fm['eligible']).ToLowerInvariant()
  $stat = ([string]$fm['status']).ToLowerInvariant()
  $applied = -not [string]::IsNullOrWhiteSpace([string]$fm['applied'])

  $decision = switch ($elig) {
    'yes' { 'cleared' }
    'no'  { 'declined' }
    default { 'undecided' }
  }
  $title = "{0} - {1}" -f $fm['employer'], $fm['role']

  if (-not $existing.ContainsKey($slug)) {
    $extra = @{ lane = [string]$fm['lane']; score = $(if ($fm['score'] -match '^\d+$') { [int]$fm['score'] } else { $null })
                date_confidence = [string]$fm['date_confidence']; role_status = $stat }
    if (-not $WhatIf) {
      [void](Write-GtDecision -Store $Store -Id $slug -Agent "hunter" -Surface "career-sourcing" `
              -Decision $decision -Title $title -Artifact ("areas/career/roles/{0}.md" -f $slug) `
              -Resolver "auto" -Extra $extra)
    }
    $new++
  }

  # Resolve. Re-checked every run: a role that gets killed next week resolves then.
  $val = $null; $note = ""
  if ($elig -eq 'yes' -and $applied)              { $val = 1; $note = "cleared and Kenneth submitted it" }
  elseif ($elig -eq 'yes' -and $stat -eq 'killed'){ $val = 0; $note = "cleared by hunter but later killed (status=killed)" }
  elseif ($elig -eq 'no'  -and $stat -eq 'killed'){ $val = 1; $note = "correctly declined - role killed" }
  elseif ($elig -eq 'no'  -and $applied)          { $val = 0; $note = "declined by hunter but Kenneth applied anyway" }
  if ($null -ne $val) {
    $prior = $existing[$slug]
    if (-not $prior -or $null -eq $prior.outcome_value) { $outcomes[$slug] = @{ value = $val; note = "[role-file-verdict] $note" } }
  } else { $pending++ }
}

if ($WhatIf) {
  Say ("gt-hunter: WHATIF - {0} new row(s), {1} resolvable, {2} pending." -f $new, $outcomes.Count, $pending)
  foreach ($k in $outcomes.Keys) { Say ("  {0} -> {1}  {2}" -f $k, $outcomes[$k].value, $outcomes[$k].note) }
  exit 0
}

$changed = 0
if ($outcomes.Count -gt 0) {
  $changed = Resolve-GtOutcome -Store $Store -Outcomes $outcomes
  # Label the evidence. These are role-file verdicts, not offers - a downstream record
  # rather than the market, same discipline as bmw's dyno-heuristic-gate label.
  $lines = New-Object System.Collections.Generic.List[string]
  foreach ($r in (Read-GtStore $Store)) {
    if ($outcomes.ContainsKey([string]$r.id)) {
      if (-not $r.PSObject.Properties['outcome_source']) {
        $r | Add-Member -NotePropertyName outcome_source -NotePropertyValue "role-file-verdict" -Force
      } else { $r.outcome_source = "role-file-verdict" }
    }
    $lines.Add(($r | ConvertTo-Json -Compress -Depth 6)) | Out-Null
  }
  [System.IO.File]::WriteAllText($Store, (($lines -join "`r`n") + "`r`n"), (New-Object System.Text.UTF8Encoding($false)))
}

$problems = Test-GtStore $Store
if ($problems.Count -gt 0) {
  Write-Error ("gt-hunter: store invariants BROKEN:`n  " + ($problems -join "`n  "))
  exit 1
}
Say ("gt-hunter: +{0} row(s), {1} resolved, {2} pending." -f $new, $changed, $pending)
exit 0
