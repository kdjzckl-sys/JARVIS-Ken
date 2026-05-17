# Blocks Write/Edit on compass.md unless the active slash command is /compass refresh.
#
# Wired in .claude/settings.json as a PreToolUse hook matching Write|Edit.
# Returns exit code 2 to deny; 0 to allow.
#
# Reads the hook input (a JSON blob on stdin) and inspects tool_input.file_path.
# Lets through anything that isn't writing the literal compass.md at repo root.

$ErrorActionPreference = "Stop"

try {
    $raw = [Console]::In.ReadToEnd()
    if ([string]::IsNullOrWhiteSpace($raw)) { exit 0 }
    $payload = $raw | ConvertFrom-Json

    $path = $payload.tool_input.file_path
    if (-not $path) { exit 0 }

    # Only protect compass.md at the repo root (areas/.../compass.md is fine).
    $leaf = Split-Path -Leaf $path
    $parent = Split-Path -Parent $path
    if ($leaf -ne "compass.md") { exit 0 }

    # Allow if the parent directory is NOT the repo root JARVIS folder.
    $repoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path.TrimEnd('\')
    $parentResolved = ""
    try { $parentResolved = (Resolve-Path $parent -ErrorAction SilentlyContinue).Path.TrimEnd('\') } catch {}
    if ($parentResolved -ne $repoRoot) { exit 0 }

    # Allow if the user invoked /compass refresh — Claude Code sets this in env when
    # a slash command is active. If unset, deny.
    if ($env:CLAUDE_SLASH_COMMAND -eq "compass") { exit 0 }

    Write-Error "compass.md is sacred. Run /compass refresh to update it."
    exit 2
} catch {
    # Fail open — don't block legitimate edits if the hook itself crashes.
    Write-Warning "compass-protect hook crashed: $($_.Exception.Message)"
    exit 0
}
