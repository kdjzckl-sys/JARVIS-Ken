# fleet-deny.ps1 -- tools NO headless fleet run may call, whatever the agent file,
# the prompt or a bus message asks for. Dot-source it; ASCII-only (PS 5.1).
#
# Why (2026-10-09): Kenneth banned Higgsfield for the fleet on 2026-06-20. The ban
# lived only in prose (agent files, areas/alt-ego/marketing-stack.md), while a
# headless `claude -p` keeps the claude.ai connectors. So every scheduled run under
# --dangerously-skip-permissions could still call mcp__claude_ai_Higgsfield__*.
# A deny rule is enforced in every permission mode, bypassPermissions included
# (same mechanism _runner.ps1 already relies on for its Agent($Agent) self-spawn
# deny), so this is the enforcement and the prose is only the explanation.
#
# Scope: headless dispatch only. Kenneth's interactive sessions are NOT bound here.
# Source of truth: fleet-deny.json next to this file (the Python bus reads it too).
# Fail CLOSED: if the json is missing or unreadable, the floor below still applies,
# so a broken file can only ever deny MORE than intended, never less.
#
# Callers:
#   Get-FleetDeniedTools          -> string[] of rule names
#   Get-FleetDenyArg [-Also x,y]  -> ONE comma-joined string for --disallowedTools.
#     One argument, not several: the flag is variadic, and a second --disallowedTools
#     occurrence or a space-split list is the kind of argv detail that breaks quietly.

$global:JarvisFleetDenyJson  = Join-Path $PSScriptRoot 'fleet-deny.json'
$global:JarvisFleetDenyFloor = @('mcp__claude_ai_Higgsfield', 'mcp__claude_ai_Higgsfield__*',
                                 'mcp__claude_ai_Base44', 'mcp__claude_ai_Base44__*', 'mcp__base44', 'mcp__base44__*',
                                 'mcp__vercel__vercel_promote', 'mcp__vercel__vercel_rollback',
                                 'mcp__vercel__vercel_redeploy', 'mcp__vercel__vercel_set_env')

function Get-FleetDeniedTools {
    $denyList = New-Object System.Collections.Generic.List[string]
    foreach ($t in $global:JarvisFleetDenyFloor) { $denyList.Add($t) }
    try {
        if ($global:JarvisFleetDenyJson -and (Test-Path -LiteralPath $global:JarvisFleetDenyJson)) {
            # ReadAllText strips a UTF-8 BOM itself; TrimStart covers a stray U+FEFF.
            $raw = ([System.IO.File]::ReadAllText($global:JarvisFleetDenyJson)).TrimStart([char]0xFEFF)
            $obj = $raw | ConvertFrom-Json
            foreach ($t in @($obj.deny)) {
                $s = "$t".Trim()
                # A comma would split the joined argument; anything outside the rule
                # alphabet is a typo, not a rule. Skip it rather than pass garbage.
                if ($s -and $s -notmatch ',' -and $s -match '^[A-Za-z0-9_*().:/ -]+$' -and -not $denyList.Contains($s)) {
                    $denyList.Add($s)
                }
            }
        }
    } catch { }
    # Unrolled on purpose: callers wrap with @(). A unary-comma return here plus a
    # caller's @() double-wraps into [[...]], which a settings deny would not match.
    return $denyList.ToArray()
}

function Get-FleetDenyArg {
    param([string[]]$Also = @())
    $all = New-Object System.Collections.Generic.List[string]
    foreach ($a in $Also) { if ($a -and -not $all.Contains($a)) { $all.Add($a) } }
    foreach ($t in (Get-FleetDeniedTools)) { if (-not $all.Contains($t)) { $all.Add($t) } }
    return ($all.ToArray() -join ',')
}
