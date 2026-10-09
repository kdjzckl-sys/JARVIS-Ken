# ledger-lib.ps1 - curator semantics for the lessons ledgers. LEARNING-SPEC Phase 2.
#
# WHAT THIS REPLACES. Today a ledger is a newest-first markdown list capped at 12, and
# the cap evicts the OLDEST entry. That is the sharpest defect in the layer: a lesson
# proven over months is thrown away to make room for a fresh unproven one, purely on
# age. Reflection also REWRITES the list wholesale, so there is no way to say "this
# one held up again" - only "here is the list now".
#
# WHAT IT ADDS (ported from ace-agent/ace's curator semantics - read, never installed;
# the Python harness does not fit this fleet, only the design does):
#   - stable ids, so a lesson can be referenced across runs and counted
#   - helpful/harmful counters, so retirement has an evidence basis instead of a date
#   - delta merge (ADD/REINFORCE/CONTRADICT/RETIRE) instead of wholesale rewrite
#   - deterministic retirement that never evicts a proven lesson for being old
#   - [GT] precedence enforced in CODE rather than asserted in a header comment
#
# LINE FORMAT (one lesson, one line - still hand-editable, still git-diffable):
#   - [les-00007] helpful=5 harmful=0 seen=2026-08-16 [GT] [2026-08-14] <text>
#     ^id          ^counters           ^last reinforced  ^src ^created
#
# Legacy lines (`- [2026-08-14] [GT] <text>`) parse fine and are assigned an id on
# first write. Nothing is lost, and a hand-written line stays legal.
#
# RETIREMENT ORDER, and it is strict:
#   1. harmful > helpful          -> the evidence says it is wrong
#   2. [GT] contradiction          -> ground truth beats judge taste, outright
#   3. over cap                    -> evict LOWEST (helpful - harmful), oldest `seen`
#                                     breaks the tie. NEVER by age alone.
#   4. stale AND unproven          -> seen older than StaleDays with helpful=0
# A lesson with helpful>0 and harmful=0 is unreachable by 3 and 4 while any weaker
# lesson exists. That is the whole point.
#
# Retired lessons move to a `## Retired` section rather than vanishing. Two reasons:
# the reason is auditable, and the dedup check reads them - otherwise the reflector
# happily re-derives a lesson that was retired last week, forever.
#
# EVIDENCE TIERS (2026-10-08). Three, and the order is enforced here, not in prose:
#   [GT]   2  our own outcomes (performance.jsonl, booked calls, beta starts)
#   [MKT]  1  gated market labs: other accounts' posts, reach vs each account's own
#             median, written ONLY by reflect-mkt.ps1 via `curate.ps1 -FromMkt`
#   (none) 0  judge-taste: what the rubric rewarded
# A delta from a LOWER tier can never CONTRADICT, RETIRE or REVISE a lesson of a higher
# tier. A delta from a HIGHER tier that CONTRADICTs a lower one retires it outright. Same
# tier = counters. Before this, a judge-taste RETIRE could silently delete a [GT] lesson.
# Over cap, the higher tier survives first; the [MKT] slot budget (curate -MktMax) is
# what stops borrowed market evidence from evicting all of the craft.
#
# PS 5.1 / ASCII-only. Dot-source it:  . "$PSScriptRoot\lib\ledger-lib.ps1"

$script:LedgerActiveHeading  = '## Lessons (newest first)'
$script:LedgerRetiredHeading = '## Retired'
# Write-Ledger emits this line under `## Retired`. Read-Ledger used to keep it as a Tail
# line, so every write appended one more copy (aston-content.md had 10, network-outreach
# 26 on 2026-10-08). It is regenerated on write, so dropping it on read is lossless.
$script:LedgerRetiredBoilerplate = 'Kept for audit and to stop the reflector re-deriving what was already ruled out.'
$script:LedgerMktNoteMarker      = '<!-- mkt-tier-note -->'

function Resolve-LedgerPath {
  # POWERSHELL'S CWD IS NOT .NET'S CWD. `cd` moves $PWD; it does not move
  # [Environment]::CurrentDirectory, which is what every [System.IO.File] call resolves a
  # relative path against. Mixing Get-Content (PowerShell, correct) with
  # [System.IO.File]::ReadAllText (.NET, wrong directory) inside one function is how a
  # ledger read succeeds and the write that follows lands somewhere else - observed here
  # as 'bin\loops\bin\loops\lessons\aston-content.md'. reflect-all only avoided it by
  # Push-Location'ing the repo root first, which is luck, not a contract.
  param([Parameter(Mandatory=$true)][string]$Path)
  if ([System.IO.Path]::IsPathRooted($Path)) { return $Path }
  return (Join-Path (Get-Location).ProviderPath $Path)
}

function ConvertTo-LedgerAscii {
  param([string]$text)
  if ([string]::IsNullOrWhiteSpace($text)) { return "" }
  $t = $text
  $t = $t.Replace([char]0x2019,"'").Replace([char]0x2018,"'").Replace([char]0x201B,"'")
  $t = $t.Replace([char]0x201C,'"').Replace([char]0x201D,'"')
  $t = $t.Replace([char]0x2014,'-').Replace([char]0x2013,'-')
  $t = $t.Replace([string][char]0x2192,'->').Replace([string][char]0x2026,'...')
  $t = ($t -replace '[^\x20-\x7E]','')
  return ($t -replace '\s+',' ').Trim()
}

function Get-LedgerNorm {
  # Normalized form for dedup. Strips the evidence clause: two lessons that say the
  # same thing with different supporting numbers are the SAME lesson, and letting
  # both in is how a 12-slot ledger fills with rephrasings of one idea.
  param([string]$text)
  $t = $text -replace '(?i)\s*evidence\s*[:\-].*$',''
  $t = $t.ToLower() -replace '\[gt\]','' -replace '[^a-z0-9 ]','' -replace '\s+',' '
  return $t.Trim()
}

function New-LedgerLesson {
  param(
    # Empty is legal: a legacy line has no id yet and gets one from Set-LedgerIds,
    # which is the only place ids are minted (so they stay unique per ledger).
    [AllowEmptyString()][string]$Id = "",
    [Parameter(Mandatory=$true)][string]$Text,
    [int]$Helpful = 0,
    [int]$Harmful = 0,
    [switch]$Gt,
    [switch]$Mkt,
    [string]$Created = "",
    [string]$Seen    = "",
    [string]$RetiredReason = ""
  )
  if (-not $Created) { $Created = (Get-Date -Format 'yyyy-MM-dd') }
  if (-not $Seen)    { $Seen    = $Created }
  return [pscustomobject]@{
    Id            = $Id
    Helpful       = [int]$Helpful
    Harmful       = [int]$Harmful
    Gt            = [bool]$Gt
    # [GT] wins if a hand edit ever tags a line with both.
    Mkt           = ([bool]$Mkt -and -not [bool]$Gt)
    Created       = $Created
    Seen          = $Seen
    Text          = (ConvertTo-LedgerAscii $Text)
    RetiredReason = $RetiredReason
    # The note on the last same-tier CONTRADICT. Never serialized on an active lesson;
    # it becomes part of the retirement reason if harmful then exceeds helpful, so the
    # audit line says WHY and not just "harmful=1 > helpful=0".
    PendingNote   = ""
  }
}

function Get-LessonTier {
  # 2 = [GT] (our own outcomes), 1 = [MKT] (gated market labs), 0 = judge-taste.
  param([Parameter(Mandatory=$true)]$Lesson)
  if ($Lesson.Gt) { return 2 }
  if ($Lesson.PSObject.Properties['Mkt'] -and $Lesson.Mkt) { return 1 }
  return 0
}

function Get-LedgerTierName {
  param([int]$Tier)
  if ($Tier -ge 2) { return '[GT]' }
  if ($Tier -eq 1) { return '[MKT]' }
  return 'judge-taste'
}

function Get-LedgerMktKey {
  # The stable key reflect-mkt.ps1 writes into every [MKT] lesson's evidence clause
  # (`mkt-key=srl:H01`). It is what lets a lab re-run REVISE or REINFORCE the lesson it
  # already wrote instead of adding a reworded copy of it.
  param([string]$Text)
  if ($Text -match 'mkt-key=([A-Za-z0-9_.:+=-]+)') { return $Matches[1] }
  return ""
}

function ConvertFrom-LedgerLine {
  # Parse one bullet in either the new or the legacy shape. Returns $null for a line
  # that is not a lesson at all, so callers can keep prose untouched.
  param([Parameter(Mandatory=$true)][string]$Line)
  $t = $Line.Trim()
  if ($t -notmatch '^-\s+') { return $null }
  $t = $t -replace '^-\s+',''

  $id = ""; $helpful = 0; $harmful = 0; $seen = ""; $gt = $false; $mkt = $false; $created = ""; $reason = ""

  if ($t -match '^\[(les-\d+)\]\s*') { $id = $Matches[1]; $t = $t.Substring($Matches[0].Length) }
  if ($t -match '^helpful=(\d+)\s+harmful=(\d+)\s*') {
    $helpful = [int]$Matches[1]; $harmful = [int]$Matches[2]; $t = $t.Substring($Matches[0].Length)
  }
  if ($t -match '^seen=(\d{4}-\d{2}-\d{2})\s*') { $seen = $Matches[1]; $t = $t.Substring($Matches[0].Length) }
  if ($t -match '^\[GT\]\s*')                   { $gt = $true;         $t = $t.Substring($Matches[0].Length) }
  elseif ($t -match '^\[MKT\]\s*')              { $mkt = $true;        $t = $t.Substring($Matches[0].Length) }
  if ($t -match '^\[(\d{4}-\d{2}-\d{2})\]\s*')  { $created = $Matches[1]; $t = $t.Substring($Matches[0].Length) }
  # Legacy order put the date before the [GT] tag; accept both.
  if (-not $gt -and $t -match '^\[GT\]\s*')     { $gt = $true;         $t = $t.Substring($Matches[0].Length) }
  # BALANCED to one level. The old lazy `(.*?)\)` stopped at the FIRST ')', so a reason
  # like "evicted at cap 12 (score 0)" lost its tail into the lesson text, which then
  # round-tripped forever as ") Reframe the buyer's..." (aston-content.md, found
  # 2026-10-08). This form also heals those already-mangled lines on their next write.
  if ($t -match '^\(retired:\s*((?:[^()]|\([^()]*\))*?)\s*\)\s*') { $reason = $Matches[1]; $t = $t.Substring($Matches[0].Length) }

  $t = $t.Trim()
  if (-not $t) { return $null }
  if (-not $created) { $created = "0000-00-00" }
  return (New-LedgerLesson -Id $id -Text $t -Helpful $helpful -Harmful $harmful `
            -Gt:$gt -Mkt:$mkt -Created $created -Seen $(if ($seen) { $seen } else { $created }) -RetiredReason $reason)
}

function ConvertTo-LedgerLine {
  param([Parameter(Mandatory=$true)]$Lesson, [switch]$Retired)
  $sb = "- [{0}] helpful={1} harmful={2} seen={3}" -f $Lesson.Id, $Lesson.Helpful, $Lesson.Harmful, $Lesson.Seen
  if ($Lesson.Gt) { $sb += " [GT]" }
  elseif ($Lesson.PSObject.Properties['Mkt'] -and $Lesson.Mkt) { $sb += " [MKT]" }
  $sb += " [{0}]" -f $Lesson.Created
  if ($Retired -and $Lesson.RetiredReason) {
    $why = $Lesson.RetiredReason
    # The parser reads one level of balanced parens; anything else is bracketed so it
    # can never spill into the lesson text. Well-formed reasons serialize unchanged.
    if ($why -notmatch '^(?:[^()]|\([^()]*\))*$') { $why = $why.Replace('(','[').Replace(')',']') }
    $sb += " (retired: {0})" -f $why
  }
  $sb += " " + $Lesson.Text
  return $sb
}

function Read-Ledger {
  # Split a ledger into header prose / active lessons / retired lessons. Anything that
  # is not a lesson bullet stays in the header verbatim - the ledgers carry hand-written
  # instructions the agents actually read, and a curator that eats prose is a curator
  # that silently deletes the contract.
  param([Parameter(Mandatory=$true)][string]$Path)
  $Path = Resolve-LedgerPath $Path
  $res = [pscustomobject]@{
    Header      = @()
    Active      = @()
    Retired     = @()
    # Anything that is neither header prose nor a parseable lesson but appears AFTER
    # the lesson list starts. The old reflect scripts silently dropped these lines.
    # This is now the single writer for every ledger, so dropping is no longer an
    # acceptable default: a wrapped bullet or a trailing note would vanish on the
    # first curate pass with nothing to show it ever existed.
    Tail        = @()
    Fingerprint = $null
    # Separate slot from the [GT] one: reflect-mkt.ps1 and reflect-gt*.ps1 can feed the
    # same ledger, and sharing one fingerprint would make each think the other's
    # evidence was its own and no-op on real change.
    MktFingerprint = $null
    Exists      = $false
  }
  if (-not (Test-Path -LiteralPath $Path)) { return $res }
  $res.Exists = $true
  $section = 'header'
  foreach ($ln in (Get-Content -LiteralPath $Path -Encoding UTF8)) {
    if ($ln -match '^\s*<!--\s*gt-fingerprint:\s*(.+?)\s*-->\s*$') { $res.Fingerprint = $Matches[1]; continue }
    if ($ln -match '^\s*<!--\s*mkt-fingerprint:\s*(.+?)\s*-->\s*$') { $res.MktFingerprint = $Matches[1]; continue }
    if ($section -ne 'header' -and $ln.Trim() -eq $script:LedgerRetiredBoilerplate) { continue }
    if ($ln.Trim() -eq $script:LedgerRetiredHeading) { $section = 'retired'; continue }
    if ($ln.Trim() -eq $script:LedgerActiveHeading)  { $section = 'active'; $res.Header += $ln; continue }
    # A `- ` line is only a LESSON if it is below the lessons heading, or it is
    # self-identifying (`- [les-00007]` / `- [2026-08-14]`).
    #
    # Without this gate the curator eats ordinary prose bullets. propsignal-enterprise
    # opens with a status checklist ("- P0 (org provisioning...): DONE"); those were
    # parsed as seven lessons and would have been RELOCATED out of their section into
    # the lesson list on the first write - destroying the document while the
    # round-trip check passed, because it compares lesson text, not position.
    if ($ln -match '^-\s+') {
      $selfIdentifying = ($ln -match '^-\s+\[(les-\d+|\d{4}-\d{2}-\d{2})\]')
      if ($section -ne 'header' -or $selfIdentifying) {
        $lesson = ConvertFrom-LedgerLine $ln
        if ($lesson) {
          if ($section -eq 'retired') { $res.Retired += $lesson } else { $section = 'active'; $res.Active += $lesson }
          continue
        }
      }
    }
    if ($section -eq 'header') { $res.Header += $ln } elseif ($ln.Trim()) { $res.Tail += $ln }
  }
  return $res
}

function Set-LedgerIds {
  # Assign ids to any lesson missing one, unique within the ledger and never reused -
  # a recycled id would attach one lesson's evidence counters to a different lesson.
  param([Parameter(Mandatory=$true)]$Ledger)
  $max = 0
  foreach ($l in (@($Ledger.Active) + @($Ledger.Retired))) {
    if ($l.Id -match '^les-(\d+)$') { $n = [int]$Matches[1]; if ($n -gt $max) { $max = $n } }
  }
  foreach ($l in (@($Ledger.Active) + @($Ledger.Retired))) {
    if (-not $l.Id) { $max++; $l.Id = ("les-{0:D5}" -f $max) }
  }
  return $Ledger
}

function Invoke-LedgerDelta {
  # Apply ONE delta op. This is the whole reason the phase exists: reflection stops
  # rewriting the list and starts making itemized claims against ids, which is what
  # keeps a ledger from collapsing into whatever the last run happened to say.
  #
  # Ops:  ADD <text> | REINFORCE <id> | CONTRADICT <id> | RETIRE <id> | REVISE <id> <text>
  # $FromGt / $FromMkt mark the delta's SOURCE tier ([GT] 2, [MKT] 1, judge-taste 0).
  # The tier is what decides whether a CONTRADICT retires, counts, or is refused.
  param(
    [Parameter(Mandatory=$true)]$Ledger,
    [Parameter(Mandatory=$true)][ValidateSet("ADD","REINFORCE","CONTRADICT","RETIRE","REVISE")][string]$Op,
    [string]$TargetId = "",
    [string]$Text     = "",
    [string]$Note     = "",
    [switch]$FromGt,
    [switch]$FromMkt,
    [int]$MktMax      = 4,
    [string]$Today    = ""
  )
  if (-not $Today) { $Today = (Get-Date -Format 'yyyy-MM-dd') }
  $result = [pscustomobject]@{ Applied = $false; Message = ""; Id = $TargetId }
  if ($FromGt -and $FromMkt) { $result.Message = "$Op : a delta has ONE source tier, not both -FromGt and -FromMkt"; return $result }
  $src = if ($FromGt) { 2 } elseif ($FromMkt) { 1 } else { 0 }
  $srcName = Get-LedgerTierName $src

  if ($Op -eq 'ADD') {
    $clean = ConvertTo-LedgerAscii $Text
    if (-not $clean) { $result.Message = "ADD: empty text"; return $result }
    $norm = Get-LedgerNorm $clean
    $mktActive = @($Ledger.Active | Where-Object { $_.Mkt }).Count
    foreach ($l in @($Ledger.Active)) {
      if ((Get-LedgerNorm $l.Text) -eq $norm) {
        $result.Message = "ADD: duplicate of $($l.Id)"; $result.Id = $l.Id; return $result
      }
    }
    foreach ($l in @($Ledger.Retired)) {
      if ((Get-LedgerNorm $l.Text) -ne $norm) { continue }
      # Already known. A retired duplicate is the important case: without this the
      # reflector re-derives a lesson Kenneth retired, every single run.
      #
      # ONE EXCEPTION: an [MKT] lesson the bridge itself parked (held for Kenneth, cell
      # fell below the gate, outranked, stale, evicted) comes back when its cell is
      # admitted again - that is the lab re-running, not a reworded re-derivation.
      # A lesson retired by ground truth or by a hand RETIRE never comes back this way.
      $parkedByBridge = ($FromMkt -and $l.Mkt -and
                         $l.RetiredReason -match '^(mkt:|unproven and untouched|evicted at cap)')
      if (-not $parkedByBridge) {
        $why = if ($l.RetiredReason) { " (retired: $($l.RetiredReason))" } else { "" }
        $result.Message = "ADD: duplicate of retired $($l.Id)$why"; $result.Id = $l.Id; return $result
      }
      if ($mktActive -ge $MktMax) {
        $result.Message = ("ADD: [MKT] budget full ({0}/{1} active) - {2} stays retired" -f $mktActive, $MktMax, $l.Id); return $result
      }
      $l.Text = $clean; $l.Seen = $Today; $l.RetiredReason = ""
      $Ledger.Retired = @($Ledger.Retired | Where-Object { $_.Id -ne $l.Id })
      $Ledger.Active  = @($l) + @($Ledger.Active)
      $result.Applied = $true; $result.Id = $l.Id; $result.Message = "ADD: $($l.Id) re-admitted (was parked by the [MKT] bridge)"
      return $result
    }
    # THE [MKT] SLOT BUDGET. Market lessons are borrowed priors about other accounts'
    # audiences; the craft lessons are what the judge and our own drafts taught. Without
    # a cap the bridge could fill all 12 slots and, ranking above judge-taste at cap,
    # evict every craft lesson in one pass.
    if ($FromMkt -and $mktActive -ge $MktMax) {
      $result.Message = ("ADD: [MKT] budget full ({0}/{1} active)" -f $mktActive, $MktMax); return $result
    }
    $max = 0
    foreach ($l in (@($Ledger.Active) + @($Ledger.Retired))) {
      if ($l.Id -match '^les-(\d+)$') { $n = [int]$Matches[1]; if ($n -gt $max) { $max = $n } }
    }
    $id = ("les-{0:D5}" -f ($max + 1))
    $new = New-LedgerLesson -Id $id -Text $clean -Gt:$FromGt -Mkt:$FromMkt -Created $Today -Seen $Today
    $Ledger.Active = @($new) + @($Ledger.Active)
    $result.Applied = $true; $result.Id = $id; $result.Message = "ADD: $id"
    return $result
  }

  $target = @($Ledger.Active | Where-Object { $_.Id -eq $TargetId })[0]
  if (-not $target) { $result.Message = "$Op : no active lesson '$TargetId'"; return $result }
  $tt     = Get-LessonTier $target
  $ttName = Get-LedgerTierName $tt

  # PRECEDENCE, ENFORCED: [GT] > [MKT] > judge-taste. A lower tier may agree with a
  # higher one (REINFORCE) but never overrule it.
  if ($Op -in @('CONTRADICT','RETIRE','REVISE') -and $src -lt $tt) {
    $result.Message = "$Op : $TargetId is $ttName; a $srcName delta cannot overrule it ([GT] > [MKT] > judge-taste)"
    return $result
  }

  switch ($Op) {
    "REINFORCE" {
      $target.Helpful = $target.Helpful + 1
      $target.Seen    = $Today
      $result.Applied = $true; $result.Message = "REINFORCE: $TargetId -> helpful=$($target.Helpful)"
    }
    "CONTRADICT" {
      $target.Harmful = $target.Harmful + 1
      $target.Seen    = $Today
      # A HIGHER tier contradicting a lower one retires it on the spot, no counter race:
      # [GT] over [MKT] or judge-taste, [MKT] over judge-taste.
      if ($src -gt $tt) {
        $by = if ($src -ge 2) { "ground truth" } else { "market evidence [MKT]" }
        $target.RetiredReason = "contradicted by $by" + $(if ($Note) { " - $Note" } else { "" })
        $Ledger.Active  = @($Ledger.Active | Where-Object { $_.Id -ne $TargetId })
        $Ledger.Retired = @($target) + @($Ledger.Retired)
        $result.Message = "CONTRADICT: $TargetId ($ttName) retired by $srcName precedence"
      } else {
        $target.PendingNote = $Note
        $result.Message = "CONTRADICT: $TargetId -> harmful=$($target.Harmful)"
      }
      $result.Applied = $true
    }
    "RETIRE" {
      $target.RetiredReason = $(if ($Note) { $Note } else { "retired by reflection" })
      $Ledger.Active  = @($Ledger.Active | Where-Object { $_.Id -ne $TargetId })
      $Ledger.Retired = @($target) + @($Ledger.Retired)
      $result.Applied = $true; $result.Message = "RETIRE: $TargetId"
    }
    "REVISE" {
      # Same lesson, new numbers: a lab re-run moved n/effect/P on a cell it already
      # taught. Keeps the id and the counters. Only within a tier - a higher tier that
      # disagrees CONTRADICTs; it never rewrites a lower tier's words into its own.
      if ($src -ne $tt) { $result.Message = "REVISE: $TargetId is $ttName; only a $ttName source may revise it"; return $result }
      $clean = ConvertTo-LedgerAscii $Text
      if (-not $clean) { $result.Message = "REVISE: $TargetId - empty text"; return $result }
      $norm = Get-LedgerNorm $clean
      foreach ($l in (@($Ledger.Active) + @($Ledger.Retired))) {
        if ($l.Id -ne $TargetId -and (Get-LedgerNorm $l.Text) -eq $norm) {
          $result.Message = "REVISE: $TargetId would duplicate $($l.Id)"; return $result
        }
      }
      if ($clean -ceq $target.Text) { $result.Message = "REVISE: $TargetId unchanged"; return $result }
      $target.Text = $clean
      $target.Seen = $Today
      $result.Applied = $true; $result.Message = "REVISE: $TargetId"
    }
  }
  return $result
}

function Invoke-LedgerRetirement {
  # Deterministic retirement. Runs AFTER the deltas, every pass. No model involved -
  # an LLM deciding what to forget is how a ledger loses its best lesson to a bad day.
  param(
    [Parameter(Mandatory=$true)]$Ledger,
    [int]$Cap       = 12,
    [int]$StaleDays = 90,
    [string]$Today  = ""
  )
  if (-not $Today) { $Today = (Get-Date -Format 'yyyy-MM-dd') }
  $todayDt = [datetime]::ParseExact($Today,'yyyy-MM-dd',$null)
  $retired = @()

  # 1. Evidence says it is wrong.
  $bad = @($Ledger.Active | Where-Object { $_.Harmful -gt $_.Helpful })
  foreach ($b in $bad) {
    $b.RetiredReason = "harmful=$($b.Harmful) > helpful=$($b.Helpful)"
    if ($b.PSObject.Properties['PendingNote'] -and $b.PendingNote) { $b.RetiredReason += " - " + $b.PendingNote }
    $retired += $b
  }
  if ($bad.Count -gt 0) {
    $badIds = @($bad | ForEach-Object { $_.Id })
    $Ledger.Active = @($Ledger.Active | Where-Object { $badIds -notcontains $_.Id })
  }

  # 2. Stale AND unproven. Never touches a lesson that has ever been reinforced -
  #    age alone is not evidence, which is the defect this whole function replaces.
  $stale = @()
  foreach ($l in $Ledger.Active) {
    if ($l.Helpful -gt 0) { continue }
    if ($l.Seen -notmatch '^\d{4}-\d{2}-\d{2}$') { continue }
    $seenDt = [datetime]::ParseExact($l.Seen,'yyyy-MM-dd',$null)
    if (($todayDt - $seenDt).TotalDays -gt $StaleDays) {
      $l.RetiredReason = "unproven and untouched for $StaleDays+ days (helpful=0)"
      $stale += $l
    }
  }
  if ($stale.Count -gt 0) {
    $staleIds = @($stale | ForEach-Object { $_.Id })
    $Ledger.Active = @($Ledger.Active | Where-Object { $staleIds -notcontains $_.Id })
    $retired += $stale
  }

  # 3. Cap - evict the WEAKEST, not the oldest. Evidence tier first ([GT] > [MKT] >
  #    judge-taste, the same order the deltas obey), then score, then oldest `seen` as
  #    the tie-break, then creation date. Within a tier a 6-month-old helpful=9 harmful=0
  #    lesson outranks everything unproven and survives; that is the acceptance test for
  #    this phase. The [MKT] budget (curate -MktMax) bounds how much craft tier-first
  #    can ever push out.
  if ($Ledger.Active.Count -gt $Cap) {
    $ranked = @($Ledger.Active | Sort-Object `
      @{ Expression = { if ($_.Gt) { 2 } elseif ($_.Mkt) { 1 } else { 0 } }; Descending = $true }, `
      @{ Expression = { $_.Helpful - $_.Harmful }; Descending = $true }, `
      @{ Expression = { $_.Seen };                 Descending = $true }, `
      @{ Expression = { $_.Created };              Descending = $true })
    $keep = $ranked[0..($Cap-1)]
    $drop = $ranked[$Cap..($ranked.Count-1)]
    foreach ($d in $drop) { $d.RetiredReason = "evicted at cap $Cap (score $($d.Helpful - $d.Harmful))" }
    $retired += $drop
    # Preserve display order (newest-created first) among survivors.
    $keepIds = @($keep | ForEach-Object { $_.Id })
    $Ledger.Active = @($Ledger.Active | Where-Object { $keepIds -contains $_.Id })
  }

  if ($retired.Count -gt 0) { $Ledger.Retired = @($retired) + @($Ledger.Retired) }
  return $retired
}

function Write-Ledger {
  # Whole-file write, BOM-less. The DELTA discipline is in how Active was mutated, not
  # in how it is serialized - every line that was not touched serializes byte-identical,
  # which is what makes `git diff` a real audit of what the curator did.
  param(
    [Parameter(Mandatory=$true)][string]$Path,
    [Parameter(Mandatory=$true)]$Ledger,
    [int]$MaxRetained = 40
  )
  $Path = Resolve-LedgerPath $Path
  $sb = New-Object System.Text.StringBuilder
  $header = @($Ledger.Header)
  if ($header.Count -eq 0) {
    $header = @("# Lessons", "", $script:LedgerActiveHeading)
  }
  foreach ($h in $header) { [void]$sb.AppendLine($h) }
  if ($Ledger.Fingerprint) { [void]$sb.AppendLine("<!-- gt-fingerprint: $($Ledger.Fingerprint) -->") }
  if ($Ledger.PSObject.Properties['MktFingerprint'] -and $Ledger.MktFingerprint) {
    [void]$sb.AppendLine("<!-- mkt-fingerprint: $($Ledger.MktFingerprint) -->")
  }
  foreach ($l in $Ledger.Active) { [void]$sb.AppendLine((ConvertTo-LedgerLine $l)) }
  if ($Ledger.PSObject.Properties['Tail'] -and @($Ledger.Tail).Count -gt 0) {
    [void]$sb.AppendLine("")
    foreach ($t in $Ledger.Tail) { [void]$sb.AppendLine($t) }
  }
  $ret = @($Ledger.Retired)
  if ($ret.Count -gt 0) {
    if ($ret.Count -gt $MaxRetained) { $ret = $ret[0..($MaxRetained-1)] }
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine($script:LedgerRetiredHeading)
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine($script:LedgerRetiredBoilerplate)
    [void]$sb.AppendLine("")
    foreach ($l in $ret) { [void]$sb.AppendLine((ConvertTo-LedgerLine $l -Retired)) }
  }
  $dir = Split-Path $Path -Parent
  if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
  [System.IO.File]::WriteAllText($Path, $sb.ToString(), (New-Object System.Text.UTF8Encoding($false)))
}

function Set-LedgerArtifactFingerprint {
  # Surgically insert or replace the `<!-- reflect-artifact: ... -->` line. Everything
  # else is left byte-for-byte.
  #
  # WHY THIS IS NOT ROUTED THROUGH curate.ps1, which owns every LESSON write: the
  # fingerprint has to be stamped even when the reflector answers NONE. NONE means no
  # deltas, which means curate is never called - so routing it there would leave the
  # idle case unstamped, and the idle case is the entire reason the fingerprint exists.
  # It is a comment, not a lesson, so no ownership rule is being bent.
  param(
    [Parameter(Mandatory=$true)][string]$Path,
    [Parameter(Mandatory=$true)][string]$Fingerprint
  )
  $Path = Resolve-LedgerPath $Path
  $enc  = New-Object System.Text.UTF8Encoding($false)
  $line = "<!-- reflect-artifact: $Fingerprint -->"
  if (-not (Test-Path -LiteralPath $Path)) {
    [System.IO.File]::WriteAllText($Path, ("# Lessons`r`n`r`n$line`r`n`r`n" + $script:LedgerActiveHeading + "`r`n"), $enc)
    return
  }
  $text = [System.IO.File]::ReadAllText($Path, $enc)
  if ($text -match '(?m)^<!--\s*reflect-artifact:.*?-->\s*$') {
    $text = [regex]::Replace($text, '(?m)^<!--\s*reflect-artifact:.*?-->\s*$', $line, 1)
  } else {
    # Put it directly above the lessons heading so it rides in the header on every
    # subsequent Read-Ledger/Write-Ledger round-trip.
    $h = [regex]::Escape($script:LedgerActiveHeading)
    if ($text -match "(?m)^$h\s*$") {
      $text = [regex]::Replace($text, "(?m)^$h\s*$", ($line + "`r`n" + $script:LedgerActiveHeading), 1)
    } else {
      $text = $text.TrimEnd() + "`r`n`r`n" + $line + "`r`n"
    }
  }
  [System.IO.File]::WriteAllText($Path, $text, $enc)
}

function Get-LedgerPrompt {
  # The view an AGENT gets: active lessons only, ids included so a reflector can
  # reference them, counters included so the agent can weigh a proven lesson over a
  # fresh one. Retired lessons are never shown - they are audit, not instruction.
  param([Parameter(Mandatory=$true)]$Ledger)
  return (@($Ledger.Active | ForEach-Object { ConvertTo-LedgerLine $_ }) -join "`n")
}

function Add-LedgerMktNote {
  # Put the [MKT] tier explanation in the ledger header once, above the lessons heading,
  # and add the heading itself if the ledger never had one (ferrari-content.md predates
  # it). The agents read the header on the dispatch path; on the looped path agent-loop
  # inlines active lessons only, which is why every [MKT] lesson ALSO carries its own
  # scope and provenance in its text. Called by curate.ps1 -FromMkt, so curate stays the
  # only thing that writes a ledger. Returns $true when it changed the header.
  param([Parameter(Mandatory=$true)]$Ledger, [int]$MktMax = 4)
  $h = @($Ledger.Header)
  if (@($h | Where-Object { $_.Trim() -eq $script:LedgerMktNoteMarker }).Count -gt 0) { return $false }
  $note = @(
    $script:LedgerMktNoteMarker,
    ("[MKT] lessons come from gated market labs (other accounts' posts, reach measured against each account's own median), " +
     "written only by bin/loops/reflect-mkt.ps1. Precedence: [GT] (our own posts) > [MKT] > judge-taste. Apply an [MKT] lesson " +
     "as a hard constraint within the scope it states; its evidence is inline. At most $MktMax [MKT] lessons are active here, " +
     "so craft lessons keep the other slots. Market rules that conflict with Kenneth's standing preferences are held for him, not written here."),
    ""
  )
  $idx = -1
  for ($i = 0; $i -lt $h.Count; $i++) { if ($h[$i].Trim() -eq $script:LedgerActiveHeading) { $idx = $i; break } }
  if ($idx -ge 0) {
    $before = if ($idx -gt 0) { $h[0..($idx-1)] } else { @() }
    $Ledger.Header = @($before) + $note + @($h[$idx..($h.Count-1)])
  } else {
    while ($h.Count -gt 0 -and -not $h[$h.Count-1].Trim()) { $h = if ($h.Count -gt 1) { $h[0..($h.Count-2)] } else { @() } }
    if ($h.Count -eq 0) { $h = @("# Lessons") }
    $Ledger.Header = @($h) + @("") + $note + @($script:LedgerActiveHeading)
  }
  return $true
}
