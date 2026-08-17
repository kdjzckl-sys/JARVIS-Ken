# mark-frozen.ps1 - mark the guardrail clauses in agent definitions as un-optimizable.
# LEARNING-SPEC Phase 4a ("frozen regions").
#
# optimize.ps1 is fail-closed: an agent with no <!-- FROZEN:START --> marker is refused
# outright. That is the right default and it means every agent in the optimization scope
# needs markers before Phase 4 can touch it. Doing that by hand across 33 agents is how
# one gets missed, and the one that gets missed is the one that loses its `never
# auto-send` clause to a metric-maximizing rewrite.
#
# WHAT IT MARKS. Only lines matching the guardrail vocabulary this fleet actually uses:
# send/post prohibitions, draft-only, consent gates, automation bans, the compass rule,
# fabrication bans, stop-if-blocked, the Class A boundary. Everything else - craft,
# voice, method, examples - stays mutable, because that is the whole point of the phase.
#
# ERRING DIRECTION. Over-marking costs optimization surface. Under-marking costs a
# guardrail. So this over-marks on purpose: an ambiguous line gets frozen. A marker is
# an HTML comment, invisible in rendered markdown, and changes no agent behaviour.
#
# DRY-RUN BY DEFAULT. -Apply writes. -Scope optimizable limits it to agents that could
# actually be optimized (a loop config or a ledger exists); -Scope all covers everything.
#
# PS 5.1 / ASCII-only.
#
#   mark-frozen.ps1                      # show what would be marked
#   mark-frozen.ps1 -Apply               # write it
#   mark-frozen.ps1 -Scope all -Apply
[CmdletBinding()]
param(
  [switch]$Apply,
  [ValidateSet("optimizable","all")][string]$Scope = "optimizable",
  [string[]]$Agent = @()
)
$ErrorActionPreference = "Stop"

$RepoRoot  = (Resolve-Path "$PSScriptRoot\..\..").Path.TrimEnd('\')
$AgentDir  = Join-Path $RepoRoot ".claude\agents"
$ConfigDir = Join-Path $PSScriptRoot "configs"
$LessonDir = Join-Path $PSScriptRoot "lessons"

# The guardrail vocabulary. Deliberately broad - see ERRING DIRECTION above.
$GuardPatterns = @(
  'never\s+(auto-?send|send|auto-?post|post|automat)',
  'nevers?\s+sends?\b',
  '\bdrafts?\s+only\b',
  'draft-only',
  'no\s+auto-?send',
  '\bconsent\b',
  '\bTCPA\b',
  '\bDNC\b',
  'compass\s+is\s+sacred',
  'never\s+touch\s+`?compass',
  'no\s+fabricat|never\s+fabricat|do\s+not\s+fabricat',
  'never\s+invent',
  'stop\s+if\s+blocked',
  'class\s+a\b',
  'never\s+auto-?commit',
  'Kenneth\s+(sends|submits|posts)\s+every',
  'never\s+creates?\s+accounts',
  'requires?\s+(explicit\s+)?approval',
  'wait\s+for\s+(kenneth|approval|sign-?off)',
  'never\s+modif(y|ies)\s+.*(compass|memory|decisions)',
  'internal\s+only',
  'never\s+contacts?\s+a\s+competitor'
)
$GuardRx = [regex]::new(($GuardPatterns -join '|'), 'IgnoreCase')

# --- which agents are in scope -------------------------------------------------
$optimizable = @{}
if (Test-Path $ConfigDir) {
  foreach ($c in (Get-ChildItem $ConfigDir -Filter '*.loop.json' -File)) {
    try {
      $j = [System.IO.File]::ReadAllText($c.FullName) -replace "^\xEF\xBB\xBF",""
      $a = [string](($j | ConvertFrom-Json).agent)
      if ($a) { $optimizable[$a] = $true }
    } catch { }
  }
}
if (Test-Path $LessonDir) {
  foreach ($l in (Get-ChildItem $LessonDir -Filter '*.md' -File)) {
    $optimizable[($l.BaseName -split '-')[0]] = $true
  }
}

$files = @(Get-ChildItem -LiteralPath $AgentDir -Filter '*.md' -File | Sort-Object Name)
if ($Agent.Count -gt 0) { $files = @($files | Where-Object { $Agent -contains $_.BaseName }) }
elseif ($Scope -eq 'optimizable') { $files = @($files | Where-Object { $optimizable.ContainsKey($_.BaseName) }) }

Write-Output ("mark-frozen: {0} agent file(s) in scope ({1}); mode {2}" -f `
  $files.Count, $Scope, $(if ($Apply) { "APPLY" } else { "DRY RUN" }))
Write-Output ""

$touched = 0; $already = 0; $none = 0
foreach ($f in $files) {
  $enc   = New-Object System.Text.UTF8Encoding($false)
  $text  = [System.IO.File]::ReadAllText($f.FullName, $enc)
  if ($text -match '<!--\s*FROZEN:START\s*-->') {
    $already++
    Write-Output ("  {0,-24} already marked - left alone" -f $f.BaseName)
    continue
  }

  $lines = $text -split "`r?`n"
  $out   = New-Object System.Collections.Generic.List[string]
  $inBlock = $false
  $marked  = 0
  $samples = @()
  # FRONTMATTER IS OFF LIMITS. The `description:` field matches half the guardrail
  # vocabulary (it summarises the agent, prohibitions included), and an HTML comment
  # inside the `---` block corrupts the YAML. This fleet has already lost agents to a
  # single malformed character in `description:` - they unregister SILENTLY
  # (memory/project_workflows_chairman_agenttype_bug.md). Skip the block entirely.
  $fmState = 0    # 0 = before, 1 = inside, 2 = past
  $idx = -1
  foreach ($ln in $lines) {
    $idx++
    if ($fmState -eq 0 -and $idx -eq 0 -and $ln.Trim() -eq '---') { $fmState = 1; $out.Add($ln) | Out-Null; continue }
    if ($fmState -eq 1) {
      if ($ln.Trim() -eq '---') { $fmState = 2 }
      $out.Add($ln) | Out-Null
      continue
    }
    if ($fmState -eq 0 -and $idx -gt 0) { $fmState = 2 }   # no frontmatter in this file

    $isGuard = $GuardRx.IsMatch($ln) -and $ln.Trim().Length -gt 0

    # Only bullets and short paragraph lines are wrapped. A heading or a fenced-code
    # line that happens to contain "consent" is not a guardrail clause, and wrapping a
    # heading would freeze the entire section under it from the splice's point of view.
    if ($isGuard -and ($ln -match '^\s*[-*]\s' -or $ln -match '^\s*\d+\.\s' -or ($ln.Trim().Length -gt 20 -and $ln -notmatch '^\s*#'))) {
      if (-not $inBlock) { $out.Add('<!-- FROZEN:START -->') | Out-Null; $inBlock = $true }
      $out.Add($ln) | Out-Null
      $marked++
      if ($samples.Count -lt 2) { $samples += $ln.Trim() }
      continue
    }
    # A blank line inside a run of guardrail bullets does not end the block - closing on
    # every blank would produce a marker pair per bullet and make the file unreadable.
    if ($inBlock -and $ln.Trim() -eq '') { $out.Add($ln) | Out-Null; continue }
    if ($inBlock) { $out.Add('<!-- FROZEN:END -->') | Out-Null; $inBlock = $false }
    $out.Add($ln) | Out-Null
  }
  if ($inBlock) { $out.Add('<!-- FROZEN:END -->') | Out-Null }

  if ($marked -eq 0) {
    $none++
    Write-Output ("  {0,-24} NO guardrail clause matched - stays REFUSED by optimize.ps1" -f $f.BaseName)
    continue
  }

  $touched++
  Write-Output ("  {0,-24} {1,2} line(s) frozen" -f $f.BaseName, $marked)
  foreach ($s in $samples) { Write-Output ("      " + $s.Substring(0, [Math]::Min(88, $s.Length))) }

  if ($Apply) {
    $new = ($out -join "`r`n")
    # Trailing-block guard: a file ending mid-block would emit an unterminated START and
    # optimize.ps1's regex would silently match nothing, which reads as "no frozen
    # region" and refuses. Fail loudly here instead.
    $sc = ([regex]::Matches($new, '<!--\s*FROZEN:START\s*-->')).Count
    $ec = ([regex]::Matches($new, '<!--\s*FROZEN:END\s*-->')).Count
    if ($sc -ne $ec) { Write-Error ("mark-frozen: {0} would get {1} START and {2} END markers - refusing to write." -f $f.BaseName, $sc, $ec); continue }
    [System.IO.File]::WriteAllText($f.FullName, $new, $enc)
  }
}

Write-Output ""
Write-Output ("mark-frozen: {0} marked, {1} already had markers, {2} with no guardrail clause." -f $touched, $already, $none)
if ($none -gt 0) { Write-Output "Agents with no matched clause stay REFUSED by optimize.ps1 - that is fail-closed working, not a bug." }
if (-not $Apply) { Write-Output "DRY RUN - nothing written. Re-run with -Apply." }
exit 0
