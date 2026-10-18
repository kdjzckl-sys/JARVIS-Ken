# neutral-cwd.ps1 -- a working directory for headless `claude -p` calls that need
# NO repo files. Dot-source it; ASCII-only (PS 5.1).
#
# Why (2026-10-15, ANVIL, routed by PRISM from /usage): a headless call started at
# the repo root loads the project CLAUDE.md, every project .mcp.json tool
# definition and the project hooks on EVERY call. Measured floor for a one-word
# Sonnet reply: $0.299 from the repo root vs $0.131 from a neutral cwd
# (docs/jarvis-usage-control.md, "per-call preamble floor"). app_bridge.py already
# does this. Use it only for self-contained prompts (a scorer, a judge, a
# classifier). An agent that reads or writes the repo keeps $RepoRoot.
#
# The directory is outside any git tree and has no CLAUDE.md / .mcp.json in its
# parent chain (checked 2026-10-15: C:\Users\lionelke\{CLAUDE.md,.mcp.json} absent).
#
# Project hooks do NOT load from here either (compass-protect, escape-guard,
# auto-commit). A caller running --dangerously-skip-permissions over untrusted text
# must therefore deny itself exec/write tools; see $global:JarvisNeutralCwdDeny.

$global:JarvisNeutralCwdDeny = @('Bash', 'PowerShell', 'Write', 'Edit', 'NotebookEdit')

function Get-NeutralCwd {
    param([string]$Name = 'score-cwd')
    $base = $env:LOCALAPPDATA
    if (-not $base) { $base = $env:TEMP }
    if (-not $base) { return $null }
    $dir = Join-Path (Join-Path $base 'jarvis') $Name
    try {
        if (-not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
        return $dir
    } catch {
        return $null
    }
}
