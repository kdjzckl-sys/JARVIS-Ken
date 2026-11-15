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
# Claude-Code agent defs (.claude/agents/<code>.md) -- they have NO Hermes profile
# under %LOCALAPPDATA%\hermes\profiles\. Dispatching them on the "hermes" engine is dead on
# arrival ("Unknown agent"). This list MUST stay in sync with
# jarvis_voice.subagent_client._CLAUDE_ONLY_AGENTS -- the daemon-side router uses
# the same set to auto-correct. ultron/vision also run claude-engine but keep a
# Hermes profile, so they're omitted here (either engine works for them).
$script:_ClaudeOnlyAgents = @(
    "rolls", "maybach", "dyno", "cruise", "apex", "paddock", "spark", "spotter",
    # Added 2026-08-17 to close the drift this comment warned about. The Python
    # side already carried chairman + pirate; these 7 were missing from BOTH
    # sides. Derived by diffing .claude/agents/*.md against
    # %LOCALAPPDATA%\hermes\profiles\ (NOT ~/.hermes -- the profiles live
    # under LOCALAPPDATA on this box; the path in the comment above is stale).
    "chairman", "pirate",
    "belfort", "berkshire", "clipper", "hermes-mail", "hunter",
    "inbox-processor", "stark",
    # Added 2026-09-01. bosch (Auctus contact enrichment, between bmw and dyno)
    # shipped with an agent def and a /enrich command but no Hermes profile and
    # no entry on either claude-only list, so every dispatch was dead on arrival.
    # MUST stay in sync with _CLAUDE_ONLY_AGENTS in subagent_client.py --
    # test_claude_only_lists_agree_across_languages fails this file otherwise.
    "bosch",
    # Added 2026-10-09: OS seats + maverick + pitch-seat (no Hermes profiles).
    "anvil", "ballast", "outcry", "prism", "torque", "maverick", "pitch-seat",
    # Added 2026-10-09: midas + pagani moved off Hermes to Claude (decisions/2026-10-09-midas-pagani-claude-lane.md).
    "midas", "pagani",
    # Added 2026-11-15: the rest of the Hermes fleet moves to Claude (decisions/2026-11-15-fleet-on-claude-tiers.md),
    # plus the new forge leaves and dean. MUST stay in sync with _CLAUDE_ONLY_AGENTS in subagent_client.py.
    "aston", "bmw", "bolt", "bugatti", "extro", "ferrari", "ford", "kenny", "lambo",
    "mercedes", "nissan", "structuro", "ultron", "vision",
    "scout", "worker", "checker", "dean",
    # Pre-existing drift found 2026-11-15 (gordon, eng-seat were on neither list).
    "gordon", "eng-seat"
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

    .PARAMETER RelayTo
    Optional. The agent codename(s) that should ACT on Kenneth's decision once he
    answers this flag from the cockpit (comma-separated for several). Pre-fills the
    target selector on the dashboard's answer box so a Chairman flag becomes a
    one-tap dispatch. Omit if the flag is informational (no downstream action).
    #>
    param(
        [Parameter(Mandatory)][string]$From,
        [Parameter(Mandatory)][ValidateSet("P0","P1","P2")][string]$Severity,
        [Parameter(Mandatory)][string]$Surface,
        [Parameter(Mandatory)][string]$Headline,
        [Parameter(Mandatory)][string]$Brief,
        [string]$RelayTo = ""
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
        relay_to = $RelayTo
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

function Send-FlagAnswer {
    <#
    .SYNOPSIS
    Answer a Chairman flag (escalation or question) from the CLI/voice and RELAY
    the decision to the agent(s) that should act on it. The CLI twin of the
    cockpit's /api/flag-answer route: it closes the passive question loop (writes
    the reply file so the asking agent sees it on its next run) AND fires an
    agent.dispatch to each target so the decision is acted on now -- not on the
    next cron.

    .PARAMETER MsgId
    The flag id (from inbox.md / the dashboard card). If it maps to a pending
    question, its reply file is written and the pending entry cleared.

    .PARAMETER Answer
    Kenneth's decision text.

    .PARAMETER To
    One or more agent codenames to relay the decision to. Omit to record-only.

    .PARAMETER Brief
    Optional repo-relative brief path to pass as dispatch context.

    .EXAMPLE
    Send-FlagAnswer -MsgId "20260621-183459-maybach-0" `
        -Answer "Yes -- Brotherhood is the load-bearing beta differentiator." `
        -To maybach,ferrari,midas
    #>
    param(
        [Parameter(Mandatory)][string]$MsgId,
        [Parameter(Mandatory)][string]$Answer,
        [string[]]$To = @(),
        [string]$Brief = ""
    )
    # 1. Close the passive question loop if this id is a pending question.
    $replyFile = Join-Path $script:_RepliesDir "$MsgId.md"
    $utf8NoBom = New-Object System.Text.UTF8Encoding($false)
    try {
        [System.IO.File]::WriteAllText($replyFile, $Answer, $utf8NoBom)
    } catch {
        Write-Warning "[_message.ps1] Could not write reply file $replyFile : $_"
    }
    $pendingFile = Join-Path $PSScriptRoot "..\..\runtime\pending-questions\$MsgId.json"
    $pendingFile = [System.IO.Path]::GetFullPath($pendingFile)
    if (Test-Path $pendingFile) { Remove-Item $pendingFile -Force -ErrorAction SilentlyContinue }

    # 2. Relay to each target agent via a real dispatch.
    $task = "[Kenneth's decision on flag $MsgId] $Answer`n`nAct on this now. This is " +
            "Kenneth answering a Chairman flag -- treat it as a direct instruction, execute " +
            "your part, and write your brief. Do not re-ask; if ambiguous, make the smallest " +
            "reasonable interpretation and note it."
    foreach ($agent in $To) {
        if ([string]::IsNullOrWhiteSpace($agent)) { continue }
        Send-AgentDispatch -From "kenneth" -To $agent.Trim() -Task $task -ContextBrief $Brief -Priority "high"
    }

    # 3. Durable audit line.
    $relayLabel = if ($To.Count) { "-> relayed to $($To -join ', ')" } else { "(recorded, no relay)" }
    $inbox = Join-Path $PSScriptRoot "..\..\inbox.md"
    $inbox = [System.IO.Path]::GetFullPath($inbox)
    $ts = Get-Date -Format "yyyy-MM-ddTHH:mm:ss"
    $short = if ($Answer.Length -gt 240) { $Answer.Substring(0, 240) } else { $Answer }
    try {
        [System.IO.File]::AppendAllText($inbox, "`n[$ts] [kenneth answered flag $MsgId] $relayLabel`: $short`n", $utf8NoBom)
    } catch { }
    Write-Host "[flag-answer] $MsgId $relayLabel"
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
