# reflect-all.ps1 - fleet-wide self-improvement pass. The generalization of
# reflect-content.ps1 from one hardcoded loop (aston) to EVERY loop.
#
# Two lanes:
#   1. CONTENT lane (taste loops with an eval rubric): full treatment via
#      reflect.ps1 (judge-taste) + reflect-gt.ps1 (real outcomes) + log-post nudge.
#      Add a row to $ContentLoops when a new taste loop gets a rubric.
#   2. OPERATIONAL lane (every active goal that declares `artifact:` in its
#      frontmatter): reflect.ps1 with NO rubric - distills a durable operational
#      lesson from the winning artifact into bin/loops/lessons/<slug>.md. A goal
#      joins the lane the moment Kenneth adds one `artifact:` line; nothing else.
#
# reflect.ps1 is fail-safe + dedup + saturation-aware + capped, so running this
# nightly can only sharpen a ledger - it never bloats or pollutes one. That is why
# nightly (vs weekly) is safe even though a lesson-a-day would otherwise overfit.
#
# Lane 0 (2026-10-08) runs first: gt-adapt.py captures own outcomes from other OSes'
# stores into derived [GT] stores, and reflect-mkt.ps1 moves gated market-lab cells into
# ledgers as [MKT] lessons. Both Class C. See bin/loops/mkt/README.md.
#
# PS 5.1 / ASCII-only. Read-mostly: writes the lessons ledgers (always via curate.ps1),
# plus the derived stores + reports under bin/loops/mkt/ (only when they change).
$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Reflect   = Join-Path $PSScriptRoot "reflect.ps1"
$ReflectGt = Join-Path $PSScriptRoot "reflect-gt.ps1"
$ReflectGtD= Join-Path $PSScriptRoot "reflect-gt-decisions.ps1"
$LogPost   = Join-Path $PSScriptRoot "log-post.ps1"
$LessonDir = Join-Path $PSScriptRoot "lessons"
$GoalsDir  = Join-Path $RepoRoot "goals"
. (Join-Path $PSScriptRoot 'lib\goals-lib.ps1')

if (-not (Test-Path $LessonDir)) { New-Item -ItemType Directory -Path $LessonDir -Force | Out-Null }

# --- lane 1: content taste loops (rubric + ground truth) --------------------
$ContentLoops = @(
  @{ agent = "aston"
     artifact = "areas\content\auctus\drafts\post.md"
     rubric   = "bin\loops\rubrics\aston-content.rubric.json"
     ledger   = "bin\loops\lessons\aston-content.md"
     store    = "areas\content\auctus\performance.jsonl"
     gtStore  = "bin\loops\mkt\gt\auctus-content.jsonl" }   # merged /posted + inbound.py view (gt-adapt.py)
  # @{ agent = "ferrari"; artifact = "..."; rubric = "bin\loops\rubrics\ferrari-content.rubric.json"; ledger = "bin\loops\lessons\ferrari-content.md"; store = "..." }
)

Push-Location $RepoRoot
try {
  # --- lane 0: capture own outcomes + the [MKT] market-evidence bridge (2026-10-08) --
  # CAPTURE BEFORE REFLECT, same rule as lane 1b. gt-adapt.py (Class C) regenerates the
  # derived [GT] stores from sources other OSes write outside areas/content/ (Auctus
  # inbound.py, Alt. Ego ?via= readout) so reflect-gt below reads tonight's outcomes.
  # Then reflect-mkt.ps1 (Class C, no model) moves gated market-lab cells into the
  # ferrari/midas/pagani ledgers as [MKT] lessons. It runs BEFORE the [GT] reflectors on
  # purpose: precedence is enforced in ledger-lib either way, but this order lets ground
  # truth overrule a market lesson the same night. Both no-op on unchanged inputs.
  $MktDir = Join-Path $PSScriptRoot "mkt"
  Write-Output "reflect-all[gt-capture]: gt-adapt.py"
  & python -I -B (Join-Path $MktDir "gt-adapt.py")
  Write-Output "reflect-all[mkt]: reflect-mkt.ps1"
  & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot "reflect-mkt.ps1")

  foreach ($l in $ContentLoops) {
    # -Agent is cost-ledger attribution only. Without it the reflectors fall back
    # to the ledger's basename, which names the LANE (career-pipeline) rather than
    # the agent (hunter) - the money still lands, just under a vaguer label.
    Write-Output ("reflect-all[content]: {0} - judge-taste" -f $l.agent)
    & powershell -NoProfile -ExecutionPolicy Bypass -File $Reflect `
        -Artifact $l.artifact -Rubric $l.rubric -Ledger $l.ledger -Agent $l.agent -Model sonnet
    # The [GT] read uses the merged view when gt-adapt produced one: the /posted store
    # PLUS inbound.py's attributed calls. Falls back to the /posted store alone.
    $gtStore = $l.store
    if ($l.gtStore -and (Test-Path -LiteralPath $l.gtStore)) { $gtStore = $l.gtStore }
    Write-Output ("reflect-all[content]: {0} - ground-truth ({1})" -f $l.agent, $gtStore)
    & powershell -NoProfile -ExecutionPolicy Bypass -File $ReflectGt `
        -Store $gtStore -Rubric $l.rubric -Ledger $l.ledger -Agent $l.agent -Model sonnet
    & powershell -NoProfile -ExecutionPolicy Bypass -File $LogPost pending -Store $l.store
  }

  # --- lane 1-altego: [GT] for the Alt. Ego content agents (2026-10-08) -------------
  # The outcome is a signed-in beta start attributed by ?via= tag (gt-adapt.py), NOT a
  # booked call, so the field and the prompt wording are passed explicitly. Until PRISM's
  # via-readout persists a snapshot the store does not exist and this is a free no-op;
  # once it does, rows flow here with nothing else to wire. reflect-gt fingerprints the
  # outcome set, so an unchanged store costs no model call.
  $AltegoGtStore = Join-Path $MktDir "gt\altego-content.jsonl"
  foreach ($g in @(
      @{ agent = "ferrari"; ledger = "bin\loops\lessons\ferrari-content.md" }
      @{ agent = "midas";   ledger = "bin\loops\lessons\midas-briefs.md" }
      @{ agent = "pagani";  ledger = "bin\loops\lessons\pagani-briefs.md" })) {
    if (-not (Test-Path -LiteralPath $AltegoGtStore)) { Write-Output ("reflect-all[altego-gt]: {0} - no-op (no ?via= snapshot yet; see bin\loops\mkt\gt\STATUS.md)" -f $g.agent); continue }
    Write-Output ("reflect-all[altego-gt]: {0} - ground-truth" -f $g.agent)
    & powershell -NoProfile -ExecutionPolicy Bypass -File $ReflectGt `
        -Store $AltegoGtStore -Rubric "bin\loops\rubrics\ferrari-content.rubric.json" -Ledger $g.ledger -Agent $g.agent -Model sonnet `
        -OutcomeField outcome_value -Subject "Alt. Ego reels" -WinPhrase "STARTED THE BETA SIGNED IN" -DudPhrase "started NONE" -Tag "signed_starts"
  }

  # --- lane 1b: DECISION loops (agents that judge, not write) ----------------
  # A decision lane has no draft and no rubric - its ground truth is whether an
  # independent downstream check upheld the call. reflect-gt.ps1 cannot read these
  # rows (it is keyed on calls_booked and post snapshots), so they go through
  # reflect-gt-decisions.ps1 instead. Each is fail-safe: below the 2-upheld /
  # 2-overruled floor it no-ops and writes nothing.
  $DecisionLanes = @(
    @{ lane = "bmw"
       what = "sourcing a lead worth working"
       store  = "areas\learning\bmw\performance.jsonl"
       ledger = "bin\loops\lessons\bmw-sourcing.md" }
    @{ lane = "dyno"
       what = "verifying whether a lead clears for outbound"
       store  = "areas\learning\dyno\performance.jsonl"
       ledger = "bin\loops\lessons\dyno-routing.md" }
    @{ lane = "clipper"
       what = "whether a clipping is worth ingesting into the wiki"
       store  = "areas\learning\clipper\performance.jsonl"
       ledger = "bin\loops\lessons\clipper-ingest.md" }
    @{ lane = "hunter"
       what = "whether Kenneth is eligible for a role and it is worth a packet"
       store  = "areas\learning\hunter\performance.jsonl"
       ledger = "bin\loops\lessons\hunter-sourcing.md" }
  )
  # CAPTURE BEFORE REFLECT. clipper's outcomes resolve from the wiki artifact trail,
  # and a resolver that runs AFTER the reflector means every lane reflects on
  # yesterday's evidence - the fingerprint then reads "unchanged" and the pass
  # no-ops on signal that arrived hours earlier. dyno/bmw already capture in
  # dyno-pass.ps1 for the same reason; clipper has no such cycle of its own.
  # hunter captures AND resolves in one pass (role files are both the decision record
  # and the verdict record), so it runs here rather than on a lane cycle of its own.
  foreach ($cap in @("gt-clipper.ps1","gt-hunter.ps1")) {
    Write-Output ("reflect-all[decision]: {0} - capture/resolve" -f $cap)
    & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot $cap)
  }

  foreach ($d in $DecisionLanes) {
    Write-Output ("reflect-all[decision]: {0} - ground-truth" -f $d.lane)
    & powershell -NoProfile -ExecutionPolicy Bypass -File $ReflectGtD `
        -Store $d.store -Ledger $d.ledger -Lane $d.lane -What $d.what
  }

  # --- lane 1c: RUBRIC-REUSE agents (LEARNING-SPEC Phase 3a) ------------------
  # EVAL-STANDARD.md has named these reuses for months without wiring them:
  # mercedes/bugatti/spotter/vision reuse research-quality, midas/pagani reuse
  # ferrari-content. All six write real briefs to JARVIS/wiki/raw/agents/<agent>/, so
  # the rubric has something to score and reflect.ps1 has something to distill.
  #
  # No new loop configs and no new scheduled tasks: these agents are dispatched on
  # demand, not looped, and standing up six autonomous loops to satisfy a coverage
  # checkbox would add burn for nothing. They get the rubric + ledger half here; the
  # outcome store half is the verify-claims wiring, still open.
  #
  # COST: reflect.ps1 fingerprints the last artifact it reflected, so an agent with
  # nothing newer costs $0. These six produce a brief every few days, so most nights all
  # six no-op without a single call.
  #
  # 2026-08-19: -Artifact is a DIRECTORY here, and until today that meant "newest file
  # only" - an agent that wrote two briefs between passes lost all but the newest,
  # permanently. reflect.ps1 now walks every artifact above the watermark, oldest-first,
  # capped at -MaxArtifacts (default 3) with the remainder DEFERRED to the next pass and
  # named in the output. Worst case per agent per night is therefore 3 Sonnet calls
  # instead of 1, and only on a night that agent actually produced 3 briefs.
  $ReuseAgents = @(
    @{ agent = "mercedes"; rubric = "bin\loops\rubrics\research-quality.rubric.json" }
    @{ agent = "bugatti";  rubric = "bin\loops\rubrics\research-quality.rubric.json" }
    @{ agent = "spotter";  rubric = "bin\loops\rubrics\research-quality.rubric.json" }
    @{ agent = "vision";   rubric = "bin\loops\rubrics\research-quality.rubric.json" }
    @{ agent = "ford";     rubric = "bin\loops\rubrics\research-quality.rubric.json" }
    @{ agent = "midas";    rubric = "bin\loops\rubrics\ferrari-content.rubric.json" }
    @{ agent = "pagani";   rubric = "bin\loops\rubrics\ferrari-content.rubric.json" }
  )
  foreach ($r in $ReuseAgents) {
    $dir = "JARVIS\wiki\raw\agents\{0}" -f $r.agent
    if (-not (Test-Path -LiteralPath (Join-Path $RepoRoot $dir))) { continue }
    $ledger = "bin\loops\lessons\{0}-briefs.md" -f $r.agent
    Write-Output ("reflect-all[reuse]: {0} -> {1}" -f $r.agent, $ledger)
    & powershell -NoProfile -ExecutionPolicy Bypass -File $Reflect `
        -Artifact $dir -Rubric $r.rubric -Ledger $ledger -Agent $r.agent -Model sonnet
  }

  # --- lane 2: operational loops (any active goal with an artifact) ----------
  $contentArtifacts = $ContentLoops | ForEach-Object { $_.artifact }
  $goalFiles = Get-ChildItem -Path $GoalsDir -Filter '*.md' -File | Where-Object { $_.Name -ne 'README.md' }
  foreach ($g in $goalFiles) {
    $text = Get-Content $g.FullName -Raw
    if ((Get-Field $text 'status') -ne 'active') { continue }
    $artifact = Get-Field $text 'artifact'
    if (-not $artifact) { continue }                       # no artifact declared -> not in the lane
    if ($contentArtifacts -contains $artifact) { continue } # already covered by lane 1
    $rubric = Get-Field $text 'rubric'                     # optional
    $ledger = "bin\loops\lessons\$($g.BaseName).md"
    Write-Output ("reflect-all[op]: {0} -> {1}" -f $g.BaseName, $ledger)
    $args = @('-NoProfile','-ExecutionPolicy','Bypass','-File', $Reflect,
              '-Artifact', $artifact, '-Ledger', $ledger, '-Model','sonnet')
    if ($rubric) { $args += @('-Rubric', $rubric) }
    & powershell @args
  }
} finally { Pop-Location }
Write-Output "reflect-all: done."
