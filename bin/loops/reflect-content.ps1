# reflect-content.ps1 - weekly self-improvement pass over the eval-driven content
# loops. For each entry it runs reflect.ps1 on that loop's latest winning artifact,
# distilling at most one new, deduped, ASCII lesson into the agent's ledger. The
# agent reads that ledger before every future draft, so its craft compounds.
#
# reflect.ps1 is fail-safe + saturation-aware (it no-ops when there's nothing new),
# so running this weekly can only help - it never bloats or pollutes a ledger.
#
# Add a row to $Loops when a new agent (ferrari, nissan) gets an eval loop.
# PS 5.1 / ASCII-only.
$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$Reflect  = Join-Path $PSScriptRoot "reflect.ps1"

$ReflectGt = Join-Path $PSScriptRoot "reflect-gt.ps1"
$LogPost   = Join-Path $PSScriptRoot "log-post.ps1"

$Loops = @(
  @{ agent = "aston"
     artifact = "areas\content\auctus\drafts\post.md"
     rubric   = "bin\loops\rubrics\aston-content.rubric.json"
     ledger   = "bin\loops\lessons\aston-content.md"
     store    = "areas\content\auctus\performance.jsonl" }
  @{ agent = "ford"
     artifact = "areas\content\research\drafts\brief.md"
     rubric   = "bin\loops\rubrics\research-quality.rubric.json"
     ledger   = "bin\loops\lessons\ford-research.md"
     store    = "areas\content\research\performance.jsonl" }
  @{ agent = "nissan"
     artifact = "areas\content\nissan\drafts\draft.md"
     rubric   = "bin\loops\rubrics\nissan-draft.rubric.json"
     ledger   = "bin\loops\lessons\nissan-draft.md"
     store    = "areas\content\nissan\performance.jsonl" }
  @{ agent = "ferrari"
     artifact = "areas\content\altego\drafts\post.md"
     rubric   = "bin\loops\rubrics\ferrari-content.rubric.json"
     ledger   = "bin\loops\lessons\ferrari-content.md"
     store    = "areas\content\altego\performance.jsonl" }
)

Push-Location $RepoRoot
try {
  foreach ($l in $Loops) {
    # 1. Judge-taste reflection - distills the latest winning draft into a craft lesson.
    Write-Output ("reflect-content: {0} - judge-taste pass" -f $l.agent)
    & powershell -NoProfile -ExecutionPolicy Bypass -File $Reflect `
        -Artifact $l.artifact -Rubric $l.rubric -Ledger $l.ledger -Model sonnet

    # 2. Ground-truth reflection - distills REAL outcomes (booked calls) into [GT]
    #    lessons that override judge-taste. No-ops until there's real sample.
    Write-Output ("reflect-content: {0} - ground-truth pass" -f $l.agent)
    & powershell -NoProfile -ExecutionPolicy Bypass -File $ReflectGt `
        -Store $l.store -Rubric $l.rubric -Ledger $l.ledger -Model sonnet

    # 3. Nudge: which posted pieces still need an outcome logged. A ground-truth loop
    #    is only as good as the outcomes Kenneth feeds it - surface the gap.
    & powershell -NoProfile -ExecutionPolicy Bypass -File $LogPost pending -Store $l.store
  }
} finally { Pop-Location }
Write-Output "reflect-content: done."
