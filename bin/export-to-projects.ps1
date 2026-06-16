# Export key JARVIS files to runtime/projects-export/ for claude.ai Projects upload.
#
# Usage:
#   .\bin\export-to-projects.ps1
#
# Then drag runtime/projects-export/ into your claude.ai Project file list.
# Re-run any time the vault changes to refresh the snapshot.

$ErrorActionPreference = "Stop"
$RepoRoot  = (Resolve-Path "$PSScriptRoot\..").Path
$OutDir    = Join-Path $RepoRoot "runtime\projects-export"

# Clear and recreate the output directory.
if (Test-Path $OutDir) { Remove-Item $OutDir -Recurse -Force }
New-Item -ItemType Directory -Path $OutDir -Force | Out-Null

$copied = 0

function Copy-Vault {
    param([string]$RelPath, [string]$Label)
    $src = Join-Path $RepoRoot $RelPath
    if (-not (Test-Path $src)) {
        Write-Host "  skip  $Label ($RelPath — not found)" -ForegroundColor DarkGray
        return
    }
    # Flatten: replace path separators with __ so filenames stay unique.
    $flatName = $RelPath -replace '[/\\]', '__'
    $dst = Join-Path $OutDir $flatName
    Copy-Item -Path $src -Destination $dst -Force
    Write-Host "  ok    $Label" -ForegroundColor Green
    $script:copied++
}

function Copy-Latest {
    param([string]$RelDir, [string]$Label, [int]$Count = 1)
    $src = Join-Path $RepoRoot $RelDir
    if (-not (Test-Path $src)) {
        Write-Host "  skip  $Label ($RelDir — not found)" -ForegroundColor DarkGray
        return
    }
    $files = Get-ChildItem -Path $src -Filter "*.md" -File |
        Sort-Object LastWriteTime -Descending |
        Select-Object -First $Count
    if (-not $files) {
        Write-Host "  skip  $Label (no .md files in $RelDir)" -ForegroundColor DarkGray
        return
    }
    foreach ($f in $files) {
        $relToRoot = $f.FullName.Replace($RepoRoot + '\', '').Replace($RepoRoot + '/', '')
        $flatName  = $relToRoot -replace '[/\\]', '__'
        Copy-Item -Path $f.FullName -Destination (Join-Path $OutDir $flatName) -Force
        Write-Host "  ok    $Label ($($f.Name))" -ForegroundColor Green
        $script:copied++
    }
}

function Copy-AllStates {
    $areasRoot = Join-Path $RepoRoot "areas"
    if (-not (Test-Path $areasRoot)) { return }
    Get-ChildItem -Path $areasRoot -Recurse -Filter "state.md" -File | ForEach-Object {
        $relToRoot = $_.FullName.Replace($RepoRoot + '\', '').Replace($RepoRoot + '/', '')
        $flatName  = $relToRoot -replace '[/\\]', '__'
        Copy-Item -Path $_.FullName -Destination (Join-Path $OutDir $flatName) -Force
        Write-Host "  ok    area state ($relToRoot)" -ForegroundColor Green
        $script:copied++
    }
}

Write-Host ""
Write-Host "Exporting JARVIS snapshot → $OutDir" -ForegroundColor Cyan
Write-Host ""

# ── Foundation ────────────────────────────────────────────────────────────────
Write-Host "Foundation:" -ForegroundColor Yellow
Copy-Vault "compass.md"                       "compass"
Copy-Vault "memory\MEMORY.md"                 "memory index"
Copy-Vault "CLAUDE.md"                        "JARVIS system prompt"

# ── Wiki index + entity hubs ──────────────────────────────────────────────────
Write-Host ""
Write-Host "Wiki:" -ForegroundColor Yellow
Copy-Vault "JARVIS\wiki\index.md"                                    "wiki index"
Copy-Vault "JARVIS\wiki\pages\entities\auctus-systems-and-ops.md"    "entity: Auctus"
Copy-Vault "JARVIS\wiki\pages\entities\alt-ego.md"                   "entity: Alt. Ego"
Copy-Vault "JARVIS\wiki\pages\entities\jarvis.md"                    "entity: JARVIS"

# ── Area states (all ventures) ────────────────────────────────────────────────
Write-Host ""
Write-Host "Area states:" -ForegroundColor Yellow
Copy-AllStates

# ── Chief rollups (most recent) ───────────────────────────────────────────────
Write-Host ""
Write-Host "Chief rollups:" -ForegroundColor Yellow
Copy-Latest "JARVIS\wiki\raw\agents\rolls"    "Rolls (Auctus)"    1
Copy-Latest "JARVIS\wiki\raw\agents\maybach"  "Maybach (Alt. Ego)" 1

# ── Agent briefs: Vision (last 5) ─────────────────────────────────────────────
Write-Host ""
Write-Host "Recent Vision briefs:" -ForegroundColor Yellow
Copy-Latest "JARVIS\wiki\raw\agents\vision"   "Vision"            5

# ── Agent briefs: Kenny (last 3) ──────────────────────────────────────────────
Write-Host ""
Write-Host "Recent Kenny briefs:" -ForegroundColor Yellow
Copy-Latest "JARVIS\wiki\raw\agents\kenny"    "Kenny"             3

# ── Summary ───────────────────────────────────────────────────────────────────
Write-Host ""
Write-Host "Done. $copied file(s) in $OutDir" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next: drag the folder into your claude.ai Project file list." -ForegroundColor White
Write-Host "      Re-run this script after major vault changes to refresh the snapshot." -ForegroundColor DarkGray
Write-Host ""
