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
    #
    # Trust assumption: CLAUDE_SLASH_COMMAND is set by the Claude Code harness, not by
    # arbitrary local processes. On a single-user laptop this holds; if you ever grant
    # any local agent or MCP server write access to env vars before Claude is invoked,
    # this check becomes bypassable. Replace with a harness-signed token at that point.
    if ($env:CLAUDE_SLASH_COMMAND -eq "compass") { exit 0 }

    Write-Error "compass.md is sacred. Run /compass refresh to update it."
    exit 2
} catch {
    # Fail closed — compass.md is sacred, so a crashing hook must not silently
    # become a bypass. To unblock an emergency edit, comment out the PreToolUse
    # entry in .claude/settings.json (the hooks.PreToolUse block matching Write|Edit).
    Write-Error "compass-protect hook crashed: $($_.Exception.Message). To bypass intentionally, comment out the PreToolUse hook in .claude/settings.json."
    exit 2
}
