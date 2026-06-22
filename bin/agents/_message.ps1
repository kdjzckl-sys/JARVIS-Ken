# Agent message bus helpers - dot-source this file to get Send-AgentDispatch,
# Send-AgentEscalate, Send-AgentQuestion, and Get-AgentReply.
#
# All four functions append one JSONL line to runtime/agent-bus.jsonl using
# the same jittered-retry pattern as _autoresearch.ps1's Write-LoopLog so
# simultaneous fires from parallel Task Scheduler tasks never deadlock.
#
# Usage from an agent prompt (via the PowerShell tool):
#   . C:/Users/lionelke/Downloads/JARVIS/bin/agents/_message.ps1
#   Send-AgentEscalate -From "ultron" -Severity "P0" -Surface "alt-ego" `
#       -Headline "No RLS on users table" -Brief "JARVIS/wiki/raw/agents/ultron/..."

$ErrorActionPreference = "Stop"

# Bus file lives in runtime/ at repo root, one level above bin/.
$script:_BusFile = Join-Path $PSScriptRoot "..\..\runtime\agent-bus.jsonl"
$script:_BusFile = [System.IO.Path]::GetFullPath($script:_BusFile)

$script:_RepliesDir = Join-Path $PSScriptRoot "..\..\runtime\agent-replies"
$script:_RepliesDir = [System.IO.Path]::GetFullPath($script:_RepliesDir)

# Script-scope counter for unique IDs within one process invocation.
$script:_MsgCounter = 0

# Profile-less agents: chiefs of staff + the outbound channel team exist ONLY as
# Claude-Code agent defs (.claude/agents/<code>.md) — they have NO Hermes profile
# under ~/.hermes/profiles/. Dispatching them on the "hermes" engine is dead on
# arrival ("Unknown agent"). This list MUST stay in sync with
# jarvis_voice.subagent_client._CLAUDE_ONLY_AGENTS — the daemon-side router uses
# the same set to auto-correct. ultron/vision also run claude-engine but keep a
# Hermes profile, so they're omitted here (either engine works for them).
$script:_ClaudeOnlyAgents = @(
    "rolls", "maybach", "dyno", "cruise", "apex", "paddock", "spark", "spotter"
)

function _Get-MsgId {
    param([string]$From)
    $ts = Get-Date -Format "yyyyMMdd-HHmmss"
    $id = "$ts-$From-$script:_MsgCounter"
    $script:_MsgCounter++
    return $id
}

function _Append-Bus {
    param([string]$Json)
    # Retry with jittered backoff - identical logic to Write-LoopLog in
    # _autoresearch.ps1 so parallel Task Scheduler fires never deadlock.
    $MaxAttempts = 8
    # UTF-8 WITHOUT BOM. `Add-Content -Encoding UTF8` (PS 5.1) prepends a BOM on
    # a fresh file, which lands on line 0 of the JSONL and makes the Python
    # watcher's json.loads drop the first message. AppendAllText with a no-BOM
    # encoding keeps the bus clean; it also creates the file if missing.
    $utf8NoBom = New-Object System.Text.UTF8Encoding($false)
    for ($i = 0; $i -lt $MaxAttempts; $i++) {
        try {
            [System.IO.File]::AppendAllText($script:_BusFile, $Json + "`n", $utf8NoBom)
            return
        } catch {
            if ($i -eq ($MaxAttempts - 1)) {
                Write-Warning "[_message.ps1] Failed to append to agent-bus after $MaxAttempts attempts: $_"
                return
            }
            $jitter = Get-Random -Minimum 50 -Maximum (200 * ($i + 1))
            Start-Sleep -Milliseconds $jitter
        }
    }
}

function Send-AgentDispatch {
    <#
    .SYNOPSIS
    Chain-dispatch another agent immediately (don't wait for its next cron).
    The jarvis-voice AgentBusWatcher picks this up within ~4s and fires Hermes.

    .PARAMETER From
    Codename of the agent sending the message (e.g. "vision").

    .PARAMETER To
    Codename of the target agent (e.g. "ultron").

    .PARAMETER Task
    Full task string to pass to the target agent.

    .PARAMETER ContextBrief
    Optional repo-relative path to a brief whose first 2000 chars will be
    prepended as context before the task.

    .PARAMETER Priority
    "high" flags the dispatch as urgent on the dashboard. Default "normal".
    #>
    param(
        [Parameter(Mandatory)][string]$From,
        [Parameter(Mandatory)][string]$To,
        [Parameter(Mandatory)][string]$Task,
        [string]$ContextBrief = "",
        [string]$Priority = "normal",
        # Empty = auto-resolve from $To (claude for profile-less agents, else
        # hermes). Pass an explicit value only to force a specific engine.
        [ValidateSet("","hermes","claude")][string]$Engine = ""
    )
    # Engine resolution. Profile-less agents (chiefs + outbound team) have no
    # Hermes profile, so a "hermes" dispatch to them dies on arrival. Auto-route
    # them to claude, and hard-correct an explicit -Engine hermes that names one
    # of them (the daemon-side watcher applies the same guard as defense in depth).
    if ($script:_ClaudeOnlyAgents -contains $To) {
        if ($Engine -eq "hermes") {
            Write-Warning "[_message.ps1] '$To' has no Hermes profile; overriding -Engine hermes -> claude."
        }
        $Engine = "claude"
    } elseif ([string]::IsNullOrEmpty($Engine)) {
        $Engine = "hermes"
    }
    $id = _Get-MsgId $From
    $ts = Get-Date -Format "yyyy-MM-ddTHH:mm:ss"
    $obj = [ordered]@{
        id            = $id
        ts            = $ts
        from          = $From
        type          = "agent.dispatch"
        to            = $To
        task          = $Task
        context_brief = $ContextBrief
        priority      = $Priority
        engine        = $Engine
    }
    $json = $obj | ConvertTo-Json -Compress
    _Append-Bus $json
    Write-Host "[bus] dispatch: $From -> $To ($Priority, $Engine)"
}

function Send-AgentEscalate {
    <#
    .SYNOPSIS
    Escalate an urgent finding to Kenneth (written to inbox.md + the live
    dashboard) immediately. Use for P0/P1 security findings, critical pipeline
    blocks, etc.

    .PARAMETER From
    Codename of the agent escalating (e.g. "ultron").

    .PARAMETER Severity
    P0, P1, or P2.

    .PARAMETER Surface
    The surface where the finding lives (e.g. "alt-ego", "auctus", "jarvis").

    .PARAMETER Headline
    One-line description of the finding.

    .PARAMETER Brief
    Repo-relative path to the agent brief containing the full finding.
    #>
    param(
        [Parameter(Mandatory)][string]$From,
        [Parameter(Mandatory)][ValidateSet("P0","P1","P2")][string]$Severity,
        [Parameter(Mandatory)][string]$Surface,
        [Parameter(Mandatory)][string]$Headline,
        [Parameter(Mandatory)][string]$Brief
    )
    $id = _Get-MsgId $From
    $ts = Get-Date -Format "yyyy-MM-ddTHH:mm:ss"
    $obj = [ordered]@{
        id       = $id
        ts       = $ts
        from     = $From
        type     = "agent.escalate"
        severity = $Severity
        surface  = $Surface
        headline = $Headline
        brief    = $Brief
    }
    $json = $obj | ConvertTo-Json -Compress
    _Append-Bus $json
    Write-Host "[bus] escalate: $From $Severity on $Surface"
}

function Send-AgentQuestion {
    <#
    .SYNOPSIS
    Post a question to Kenneth (written to inbox.md + the dashboard's
    pending-questions card; answered via the dashboard reply input).
    Returns the reply_file path - save this to state.md as "pending reply: <path>"
    so the agent can check for an answer on its next run via Get-AgentReply.

    .PARAMETER From
    Codename of the agent asking (e.g. "rolls").

    .PARAMETER Question
    The question for Kenneth, as a full sentence.

    .PARAMETER Brief
    Repo-relative path to the brief that prompted this question.
    #>
    param(
        [Parameter(Mandatory)][string]$From,
        [Parameter(Mandatory)][string]$Question,
        [Parameter(Mandatory)][string]$Brief
    )
    $id = _Get-MsgId $From
    $ts = Get-Date -Format "yyyy-MM-ddTHH:mm:ss"
    $replyFile = Join-Path $script:_RepliesDir "$id.md"
    $obj = [ordered]@{
        id         = $id
        ts         = $ts
        from       = $From
        type       = "agent.question"
        question   = $Question
        reply_file = $replyFile
        brief      = $Brief
    }
    $json = $obj | ConvertTo-Json -Compress
    _Append-Bus $json
    Write-Host "[bus] question from $From - reply_file: $replyFile"
    return $replyFile
}

function Get-AgentReply {
    <#
    .SYNOPSIS
    Check whether Kenneth has answered a pending question.
    Returns $null if no reply yet, or the reply text if Kenneth answered.
    Call at the start of the agent's next run to close the loop.

    .PARAMETER ReplyFile
    Full path to the reply file (the value returned by Send-AgentQuestion).
    #>
    param(
        [Parameter(Mandatory)][string]$ReplyFile
    )
    if (-not (Test-Path $ReplyFile)) {
        return $null
    }
    $content = Get-Content -LiteralPath $ReplyFile -Raw -Encoding UTF8
    if ([string]::IsNullOrWhiteSpace($content)) {
        return $null
    }
    return $content.Trim()
}
