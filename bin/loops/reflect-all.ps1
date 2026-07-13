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
# PS 5.1 / ASCII-only. Read-mostly: only writes to the lessons ledgers.
$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Reflect   = Join-Path $PSScriptRoot "reflect.ps1"
$ReflectGt = Join-Path $PSScriptRoot "reflect-gt.ps1"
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
     store    = "areas\content\auctus\performance.jsonl" }
  # @{ agent = "ferrari"; artifact = "..."; rubric = "bin\loops\rubrics\ferrari-content.rubric.json"; ledger = "bin\loops\lessons\ferrari-content.md"; store = "..." }
)

Push-Location $RepoRoot
try {
  foreach ($l in $ContentLoops) {
    Write-Output ("reflect-all[content]: {0} - judge-taste" -f $l.agent)
    & powershell -NoProfile -ExecutionPolicy Bypass -File $Reflect `
        -Artifact $l.artifact -Rubric $l.rubric -Ledger $l.ledger -Model sonnet
    Write-Output ("reflect-all[content]: {0} - ground-truth" -f $l.agent)
    & powershell -NoProfile -ExecutionPolicy Bypass -File $ReflectGt `
        -Store $l.store -Rubric $l.rubric -Ledger $l.ledger -Model sonnet
    & powershell -NoProfile -ExecutionPolicy Bypass -File $LogPost pending -Store $l.store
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
