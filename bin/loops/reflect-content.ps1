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

$Loops = @(
  @{ agent = "aston"
     artifact = "areas\content\auctus\drafts\post.md"
     rubric   = "bin\loops\rubrics\aston-content.rubric.json"
     ledger   = "bin\loops\lessons\aston-content.md" }
  # @{ agent = "ferrari"; artifact = "..."; rubric = "..."; ledger = "..." }   # when ferrari gets an eval loop
)

Push-Location $RepoRoot
try {
  foreach ($l in $Loops) {
    Write-Output ("reflect-content: {0}" -f $l.agent)
    & powershell -NoProfile -ExecutionPolicy Bypass -File $Reflect `
        -Artifact $l.artifact -Rubric $l.rubric -Ledger $l.ledger -Model sonnet
  }
} finally { Pop-Location }
Write-Output "reflect-content: done."
