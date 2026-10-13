# reflect-mkt.ps1 - the [MKT] market-evidence bridge. Class C: NO model call anywhere.
#
# THE GAP IT CLOSES (2026-10-08). The Alt. Ego labs measure what actually wins on other
# accounts (os/altego/showcase-lab: 100 videos / 16 accounts; startup-reels-lab: 222
# reels / 32 accounts; reach = views / each account's OWN median, bootstrap-gated). None
# of it reached an agent: ferrari/midas/pagani read bin/loops/lessons/<agent>*.md, and
# every lesson there was judge-taste or empty. Same failure as LEARNING-SPEC's 08-16
# READ-side bug - signal in files nobody opens - in a new place.
#
# WHAT IT DOES. bin/loops/mkt/extract.py reads each lab's GATED output read-only and
# re-applies the bridge gate (mkt-bridge.json). This script takes the cells that survive,
# routes them to target ledgers by field, ranks them, keeps the top -MktMax per ledger,
# and emits ADD / REVISE / REINFORCE / RETIRE deltas BY FILE to `curate.ps1 -FromMkt`.
# curate.ps1 stays the single ledger writer; this script writes no ledger and only one
# other file (bin/loops/mkt/REPORT.md, when its content changes).
#
# PRECEDENCE: [GT] > [MKT] > judge-taste, enforced in ledger-lib, not here. A lesson that
# ground truth retired is never re-added by a lab re-run (curate refuses the duplicate,
# and this script does not even try - it reports it as "overruled by [GT]").
#
# WHAT NEVER BECOMES [MKT]: a FRAGILE cell (fails drop->100x), an anecdote (n<5), a cell
# below either gate, a config exclusion, a cell judged on OUR posts (that is [GT]), and a
# cell that conflicts with a standing Kenneth preference - that one is HELD and surfaced
# in REPORT.md and the morning brief (coverage.ps1 -Markdown) until he rules on it.
#
# NO-OP WHEN UNCHANGED. The extractor fingerprints every input (lab outputs, the srl
# corpus + analyzer, the config, both scripts). A ledger whose <!-- mkt-fingerprint -->
# matches is not touched - no curate call, no write. Same pattern as reflect.ps1.
#
# FAIL-SAFE: an extractor failure writes nothing and exits 0. A lab that errors moves
# none of its keys this run (its existing lessons are left exactly as they are), and the
# fingerprint is NOT stamped, so the next pass retries.
#
# PS 5.1 / ASCII-only. Deltas travel by FILE (powershell -File cannot bind [string[]]).
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\reflect-mkt.ps1 [-WhatIf] [-Force]
[CmdletBinding()]
param(
  [switch]$WhatIf,     # compute and print the deltas; write nothing (curate -WhatIf)
  [switch]$Force       # ignore the stored fingerprint (re-derive even if nothing changed)
)
$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path.TrimEnd('\')
$MktDir   = Join-Path $PSScriptRoot "mkt"
$Extract  = Join-Path $MktDir "extract.py"
$Report   = Join-Path $MktDir "REPORT.md"
$Curate   = Join-Path $PSScriptRoot "curate.ps1"
. (Join-Path $PSScriptRoot "lib\ledger-lib.ps1")
function NoOp([string]$m) { Write-Output ("reflect-mkt: no-op - {0}" -f $m); exit 0 }
$enc = New-Object System.Text.UTF8Encoding($false)

# BRAND WALL (2026-10-13). Each lab carries a brand in mkt-bridge.json. Alt. Ego labs feed
# ferrari/midas/pagani; the Auctus lab (os/auctus/reels-lab, aston's) feeds aston only.
# extract.py routes by brand and section 2 below re-checks it in code, so a config edit
# alone can never cross the wall.

# --- 1. Extract (read-only, Class C) ------------------------------------------
$prevEap = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
Push-Location $MktDir
try {
  $raw = & python -I -B $Extract 2>$null | Out-String
  $code = $LASTEXITCODE
} finally { Pop-Location; $ErrorActionPreference = $prevEap }
if ($code -ne 0 -or [string]::IsNullOrWhiteSpace($raw)) { NoOp "extract.py failed (exit $code); nothing written" }
try { $doc = $raw | ConvertFrom-Json } catch { NoOp "extract.py output is not JSON; nothing written" }

$fp      = [string]$doc.fingerprint
$mktMax  = [int]$doc.mkt_max_per_ledger
$okSrc   = @($doc.sources | Where-Object { $_.ok } | ForEach-Object { $_.id })
$badSrc  = @($doc.sources | Where-Object { -not $_.ok })
$cands   = @($doc.candidates)
foreach ($b in $badSrc) { Write-Output ("reflect-mkt: SOURCE ERROR {0} ({1}) - its lessons are left untouched: {2}" -f $b.id, $b.path, $b.error) }

function Get-Cand([string]$key) { return @($cands | Where-Object { $_.key -eq $key })[0] }
function Get-EvidenceN([string]$text) { if ($text -match '; n=(\d+), \d+ accounts') { return [int]$Matches[1] } return -1 }
function Get-EvidenceDir([string]$text) { if ($text -match 'Evidence: mkt-key=[^;]+; [^;]*? (wins|loses)[:;]') { return $Matches[1] } return "" }

# --- 2. Per target ledger -----------------------------------------------------
$results = @()
foreach ($t in @($doc.targets)) {
  $name = Split-Path $t -Leaf
  $path = Join-Path $RepoRoot ($t -replace '/','\')
  $led  = Read-Ledger $path
  [void](Set-LedgerIds $led)
  $res = [pscustomobject]@{ Ledger = $t; Name = $name; Status = ""; Ops = @(); Curate = ""; Desired = @(); Queued = @(); Overruled = @() }

  $mine = @($cands | Where-Object { @($_.targets) -contains $t })
  # HARD BRAND WALL, independent of config and of extract.py's own routing (2026-10-13,
  # replacing the blanket aston refusal now that an Auctus lab exists): an aston* ledger
  # takes ONLY Auctus-lab candidates, and every other ledger takes NONE. An Alt. Ego lab
  # still never feeds aston, and the Auctus lab never feeds ferrari/midas/pagani.
  $isAston = ($name -like 'aston*')
  $wrong = @($mine | Where-Object { (([string]$_.brand) -eq 'auctus') -ne $isAston })
  foreach ($w in $wrong) { Write-Output ("reflect-mkt: REFUSED {0} -> {1} - a {2} lab never feeds this ledger" -f $w.key, $t, $(if ([string]$w.brand) { $w.brand } else { 'unbranded' })) }
  $mine = @($mine | Where-Object { (([string]$_.brand) -eq 'auctus') -eq $isAston })
  # Keys ground truth already overruled in THIS ledger: never re-offered, never take a slot.
  $gtRetired = @{}
  foreach ($l in $led.Retired) {
    $k = Get-LedgerMktKey $l.Text
    if ($k -and $l.RetiredReason -like 'contradicted by ground truth*') { $gtRetired[$k] = $l.Id }
  }
  $admitted = @($mine | Where-Object { $_.state -eq 'admitted' -and -not $gtRetired.ContainsKey($_.key) } |
    Sort-Object @{ Expression = { [int]$_.rank[0] }; Descending = $true },
                @{ Expression = { [int]$_.rank[1] }; Descending = $true },
                @{ Expression = { [int]$_.rank[2] }; Descending = $true },
                @{ Expression = { $_.key }; Descending = $false })
  $res.Overruled = @($mine | Where-Object { $gtRetired.ContainsKey($_.key) } | ForEach-Object { "{0} ({1})" -f $_.key, $gtRetired[$_.key] })

  # Unkeyed [MKT] lines (a hand edit) still count against the budget.
  $active   = @($led.Active | Where-Object { $_.Mkt })
  $unkeyed  = @($active | Where-Object { -not (Get-LedgerMktKey $_.Text) })
  $slots    = [Math]::Max(0, $mktMax - $unkeyed.Count)
  $desired  = @($admitted | Select-Object -First $slots)
  $res.Desired = $desired
  $res.Queued  = @($admitted | Select-Object -Skip $slots)
  $desiredKeys = @($desired | ForEach-Object { $_.key })

  # The ranking above is pure computation and runs every pass, so the report renders the
  # same on a no-op pass; only the WRITE is skipped when the evidence is unchanged.
  if (-not $Force -and $led.MktFingerprint -and $led.MktFingerprint -eq $fp) {
    $res.Status = "no-op (evidence unchanged, fingerprint $fp)"
    Write-Output ("reflect-mkt[{0}]: {1}" -f $name, $res.Status)
    $results += $res; continue
  }

  $retire = @(); $keep = @(); $add = @()
  $haveKeys = @{}
  foreach ($l in $active) {
    $k = Get-LedgerMktKey $l.Text
    if (-not $k) { continue }
    $haveKeys[$k] = $l
    $c = Get-Cand $k
    $srcId = ($k -split ':')[0]
    if ($okSrc -notcontains $srcId) { continue }            # lab errored: leave its lessons alone
    if ($desiredKeys -contains $k) {
      $newText = ConvertTo-LedgerAscii $c.text
      $oldDir  = Get-EvidenceDir $l.Text
      if ($oldDir -and $oldDir -ne $c.direction) {
        # The lab flipped the cell. Same lab, same evidence base, opposite verdict: the old
        # rule is wrong by its own source, so it is retired, not argued with.
        $retire += ("RETIRE | {0} | mkt: {1} flipped to '{2}' in {3} run {4}" -f $l.Id, $k, $c.direction, $c.lab, $c.date)
        $add    += ("ADD | {0}" -f $c.text)
        continue
      }
      if ($newText -cne $l.Text) {
        $keep += ("REVISE | {0} | {1}" -f $l.Id, $c.text)
        if ((Get-EvidenceN $newText) -gt (Get-EvidenceN $l.Text)) {
          $keep += ("REINFORCE | {0} | {1} re-run: n {2} -> {3}, still {4}" -f $l.Id, $c.lab, (Get-EvidenceN $l.Text), (Get-EvidenceN $newText), $c.direction)
        }
      }
      continue
    }
    $why =
      if (-not $c)                    { "mkt: $k is no longer in the lab's output" }
      elseif ($c.state -eq 'admitted') { "mkt: outranked within the $mktMax-slot [MKT] budget" }
      elseif ($c.state -eq 'held')     { "mkt: held for Kenneth - " + $c.state_reason }
      else                             { "mkt: {0} - {1}" -f $c.state, $c.state_reason }
    $retire += ("RETIRE | {0} | {1}" -f $l.Id, $why)
  }
  foreach ($c in $desired) { if (-not $haveKeys.ContainsKey($c.key)) { $add += ("ADD | {0}" -f $c.text) } }

  # RETIREs first so they free slots, then in-place updates, then ADDs (curate applies
  # in file order and checks the budget at each ADD).
  $ops = @($retire) + @($keep) + @($add)
  $res.Ops = $ops
  $deltaFile = Join-Path $env:TEMP ("mkt-delta-" + [guid]::NewGuid().ToString("N") + ".txt")
  [System.IO.File]::WriteAllText($deltaFile, ((@($ops) -join "`r`n") + "`r`n"), $enc)
  try {
    $a = @('-NoProfile','-ExecutionPolicy','Bypass','-File', $Curate, '-Ledger', $path, '-DeltaFile', $deltaFile,
           '-FromMkt', '-MktMax', $mktMax)
    # Stamp the fingerprint only when every source read cleanly - a lab that errored must
    # be retried next pass, not marked as seen.
    if ($badSrc.Count -eq 0) { $a += @('-MktFingerprint', $fp) }
    if ($WhatIf) { $a += '-WhatIf' }
    $out = & powershell @a 2>&1 | Out-String
  } finally { Remove-Item -LiteralPath $deltaFile -Force -ErrorAction SilentlyContinue }
  $res.Curate = $out.Trim()
  $res.Status = ("{0} op(s): {1} retire, {2} update, {3} add" -f $ops.Count, $retire.Count, $keep.Count, $add.Count)
  Write-Output ("reflect-mkt[{0}]: {1}" -f $name, $res.Status)
  foreach ($ln in ($out.Trim() -split "`r?`n")) { if ($ln.Trim()) { Write-Output ("  " + $ln.Trim()) } }
  $results += $res
}

if ($WhatIf) { Write-Output "reflect-mkt: WHATIF - nothing written (ledgers or report)"; exit 0 }
$changed = @($results | Where-Object { $_.Status -notlike 'no-op*' })
if ($changed.Count -eq 0) { Write-Output "reflect-mkt: every target ledger already at fingerprint $fp - no ledger written" }

# --- 3. REPORT.md (only if its content changes) ---------------------------------
function Fmt-Cand($c) {
  $s = $c.sensitivity
  $eff = if ($c.metric -in @('share rate','save rate')) { "{0:N2}% vs {1:N2}% {2}" -f (100*[double]$c.cell), (100*[double]$c.rest), $c.metric } else { "{0}x vs {1}x own-median reach ({2}x)" -f $c.cell, $c.rest, $c.effect }
  return ("{0}={1} {2}: {3}; n={4}, {5} accounts, P(direction)={6}; drop>100x P={7} n={8}; {9} run {10}" -f `
    $c.field, $c.level, $c.direction, $eff, $c.n, $c.accounts, $c.p_direction, $s.p_direction, $s.n, $c.lab, $c.date)
}
$Rpt = New-Object System.Collections.Generic.List[string]
$Rpt.Add("# [MKT] market-evidence bridge - report")
$Rpt.Add("")
$Rpt.Add("Written by ``bin/loops/reflect-mkt.ps1`` (Class C, no model) whenever the evidence fingerprint changes. Config and holds: ``bin/loops/mkt/mkt-bridge.json``. Design: ``bin/loops/mkt/README.md``.")
$Rpt.Add("Precedence [GT] > [MKT] > judge-taste. Budget: $mktMax [MKT] lessons per ledger. Fingerprint ``$fp``.")
$Rpt.Add("")
$held = @($cands | Where-Object { $_.state -eq 'held' })
$Rpt.Add(("## Held for Kenneth ({0})" -f $held.Count))
$Rpt.Add("")
$Rpt.Add("Gated market rules that conflict with a standing preference. They are NOT in any ledger. To rule on one, set that hold's ``status`` in mkt-bridge.json: ``cleared`` = the market rule is written on the next nightly pass; ``upheld`` = your preference wins and it stops being surfaced.")
$Rpt.Add("")
foreach ($c in ($held | Sort-Object key)) {
  $p = if ($c.phrase) { $c.phrase } else { "{0} = {1} {2}" -f $c.field, $c.level, $c.direction }
  $Rpt.Add(("- **{0}** - market says: {1}. ({2}) Conflicts with: {3} [{4}]." -f $c.key, $p, (Fmt-Cand $c), $c.hold.preference, $c.hold.preference_source))
}
$Rpt.Add("")
$Rpt.Add("## In the ledgers")
$Rpt.Add("")
foreach ($r in $results) {
  $after = Read-Ledger (Join-Path $RepoRoot ($r.Ledger -replace '/','\'))
  $mk = @($after.Active | Where-Object { $_.Mkt })
  $Rpt.Add(("### {0} ({1}/{2} [MKT] active)" -f $r.Name, $mk.Count, $mktMax))
  $Rpt.Add("")
  foreach ($l in $mk) { $Rpt.Add(("- {0} ``{1}`` {2}" -f $l.Id, (Get-LedgerMktKey $l.Text), (($l.Text -split ' Evidence: ')[0]))) }
  if ($r.Queued.Count -gt 0) { $Rpt.Add(("- queued (admitted, over budget, strongest first): {0}" -f ((@($r.Queued) | ForEach-Object { $_.key }) -join ', '))) }
  if ($r.Overruled.Count -gt 0) { $Rpt.Add(("- overruled by [GT], never re-offered: {0}" -f ($r.Overruled -join ', '))) }
  $Rpt.Add("")
}
$Rpt.Add("## Hypotheses, not constraints")
$Rpt.Add("")
$Rpt.Add("Never written to a ledger. FRAGILE = does not survive dropping >100x posts. Anecdote = n<5.")
$Rpt.Add("")
foreach ($c in (@($cands | Where-Object { $_.state -in @('fragile','anecdote') }) | Sort-Object key)) {
  $Rpt.Add(("- {0} **{1}** - {2}. Why not evidence: {3}." -f $c.state.ToUpper(), $c.key, (Fmt-Cand $c), $c.state_reason))
}
$Rpt.Add("")
$Rpt.Add("## Sources")
$Rpt.Add("")
$Rpt.Add("| lab | file | output date | age (d) | cells | admitted | held | fragile | anecdote | below gate | excluded | read |")
$Rpt.Add("|---|---|---|---|---|---|---|---|---|---|---|---|")
foreach ($s in $doc.sources) {
  $st = $s.states
  function V($n) { $v = $st.$n; if ($v) { return $v } return 0 }
  $Rpt.Add(("| {0} | ``{1}`` | {2} | {3} | {4} | {5} | {6} | {7} | {8} | {9} | {10} | {11} |" -f `
    $s.lab, $s.path, $s.mtime, $s.age_days, $s.cells, (V 'admitted'), (V 'held'), (V 'fragile'), (V 'anecdote'), (V 'below_gate'), (V 'excluded'), $(if ($s.pending) { "pending (not built yet)" } elseif ($s.ok) { "ok" } else { "ERROR: " + $s.error })))
}
$Rpt.Add("")
$Rpt.Add("Excluded by config: " + ((@($cands | Where-Object { $_.state -eq 'excluded' }) | ForEach-Object { "{0} ({1})" -f $_.key, $_.state_reason }) -join '; '))
$Rpt.Add("")
$Rpt.Add("[GT] wiring for our own outcomes (Auctus inbound, Alt. Ego ?via=): ``bin/loops/mkt/gt/STATUS.md``.")
$text = ($Rpt -join "`r`n") + "`r`n"
# Parenthesised on purpose: after a function call, a bare -replace parses as one more
# ARGUMENT to the function and is silently ignored (first live run wrote <<NL>> literally).
$text = (ConvertTo-LedgerAscii ($text -replace "`r`n", "<<NL>>")) -replace "<<NL>>", "`r`n"
$prior = if (Test-Path -LiteralPath $Report) { [System.IO.File]::ReadAllText($Report, $enc) } else { "" }
if ($prior -cne $text) { [System.IO.File]::WriteAllText($Report, $text, $enc); Write-Output "reflect-mkt: REPORT.md updated ($($held.Count) held for Kenneth)" }
else { Write-Output "reflect-mkt: REPORT.md unchanged" }
Write-Output "reflect-mkt: done."
exit 0
