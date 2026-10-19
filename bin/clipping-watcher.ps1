# Real-time clipping watcher.
#
# Watches JARVIS/wiki/raw/web/ for new clippings dropped by Obsidian Web Clipper.
# Two-phase, autonomous (no per-clipping approval):
#   Phase 1 (triage): invoke claude headless on Haiku (no tools) to draft the
#     wiki section 4 brief + recommendation, write it to queue/clippings/.
#   Phase 2 (act): on the brief's Recommendation --
#     SKIP   -> mark queue skipped, log, done. No wiki write, no inbox nag.
#     DEFER  -> mark queue deferred, drop a [CLIP-DEFER] line in inbox.md.
#     INGEST -> hand to a tool-enabled claude pass (stronger model,
#               --dangerously-skip-permissions) that runs the full section 4
#               ingest. Its guardrails (no entity link / raw/chats / contradiction)
#               make it FLAG to inbox.md instead of writing, when they trip.
#
# This script never modifies the raw clipping. The INGEST pass writes to wiki/pages/
# unsupervised -- the agent guardrails in .claude/agents/clipper.md are the safety net.
#
# Run: powershell -NoProfile -ExecutionPolicy Bypass -File bin/clipping-watcher.ps1
# Install as logon-trigger Scheduled Task: bin/install-clipping-watcher.ps1

$ErrorActionPreference = "Stop"

$RepoRoot     = (Resolve-Path "$PSScriptRoot\..").Path.TrimEnd('\')
$WatchDir     = Join-Path $RepoRoot "JARVIS\wiki\raw\web"
$ClippingsDir = Join-Path $RepoRoot "JARVIS\Clippings"
$QueueDir     = Join-Path $RepoRoot "queue\clippings"
$InboxFile    = Join-Path $RepoRoot "inbox.md"
$AgentFile    = Join-Path $RepoRoot ".claude\agents\clipper.md"
$IndexFile    = Join-Path $RepoRoot "JARVIS\wiki\index.md"
$LogFile      = Join-Path $QueueDir ".watcher.log"
$GtStore      = Join-Path $RepoRoot "areas\learning\clipper\performance.jsonl"   # LEARNING-SPEC Phase 1
$ClaudeExe    = if ($env:CLAUDE_EXE) { $env:CLAUDE_EXE } else { "claude.exe" }
$Model        = "claude-haiku-4-5-20251001"                                              # phase-1 triage brief
$IngestModel  = if ($env:CLIPPER_INGEST_MODEL) { $env:CLIPPER_INGEST_MODEL } else { "claude-sonnet-4-6" }  # phase-2 wiki write
$DebounceMs   = 3000

# --- retry governor (2026-09-16) ---------------------------------------------
# The poll loop below re-attempts any clipping that has no queue file, every 3s,
# forever. The brief pass writes that queue file only on SUCCESS (see the
# `if ($call.IsError) { ...; return }` in Process-Clipping), so a failure left
# the item un-queued and the next tick tried it again immediately.
#
# Measured cost of that gap: 719 `reason=api_429` lines for agent=clipper-brief
# in runtime/agent-usage.log (282 on 2026-09-03, 352 on 2026-09-04), and the
# watcher's own log shows ONE clipping
# ("2026-09-04-coral-towards-autonomous-multi-agent-evolution...") entering
# Process-Clipping 72 times. Every one of those logged cost_usd=0, which is why
# a ~700-failure outage never showed up in /usage and nobody noticed.
#
# Two independent brakes, because they fail differently:
#   * PER-ITEM backoff  -- a poisoned clipping stops eating ticks on its own.
#   * GLOBAL breaker    -- a spend/rate limit is account-wide, so item-level
#                          backoff alone would still let 500 OTHER clippings
#                          each take their own swing at the same closed door.
$BackoffFile     = Join-Path $QueueDir ".backoff.json"   # dotfile: the *.md scan never sees it
$BreakerBaseMin  = 30      # first cool-down after a limit trip
$BreakerCapMin   = 360     # 6h ceiling (a MONTHLY spend cap does not clear in minutes)
$ItemBaseMin     = 5       # first per-item retry delay
$ItemCapMin      = 120
$ItemMaxAttempts = 8       # after this, stop retrying and ask a human
$NotifyCooldownH = 6       # at most one inbox line per 6h per condition

$script:Backoff         = @{}     # sourceId -> @{ attempts; nextUtc }
$script:BreakerUntilUtc = $null
$script:BreakerTrips    = 0
$script:LastNotifyUtc   = @{}     # condition key -> last inbox write

# Shared ground-truth writer (LEARNING-SPEC Phase 1). Dot-sourced, not copied.
. (Join-Path $RepoRoot "bin\loops\gt-write.ps1")

# Shared cost-ledger writer. Both claude passes below (haiku triage brief, sonnet
# wiki ingest) spent real money and wrote nothing to runtime/agent-usage.log until
# 2026-08-17 -- five clipper sessions on the night of 08-16 alone. Same pattern as
# gt-write.ps1: dot-sourced, not copied.
$LedgerLib = Join-Path $RepoRoot "bin\lib\usage-ledger.ps1"
if (Test-Path $LedgerLib) { . $LedgerLib } else { Write-Host "WARN: usage-ledger.ps1 not found; clipper spend will NOT be ledgered." }

if (-not (Test-Path $WatchDir))  { throw "Watch dir missing: $WatchDir" }
if (-not (Test-Path $QueueDir))  { New-Item -ItemType Directory -Path $QueueDir | Out-Null }
if (-not (Test-Path $AgentFile)) { throw "Clipper agent missing: $AgentFile" }

function Write-Log {
    param([string]$msg)
    $ts = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $line = "[$ts] $msg"
    Write-Host $line
    Add-Content -Path $LogFile -Value $line -Encoding utf8
}

function Strip-Frontmatter {
    param([string]$text)
    return [regex]::Replace($text, "(?ms)\A---\s*\r?\n.*?\r?\n---\s*\r?\n", "")
}

function Wait-ForStableFile {
    param([string]$path, [int]$timeoutMs = 15000)
    $sw = [Diagnostics.Stopwatch]::StartNew()
    $lastLen = -1
    while ($sw.ElapsedMilliseconds -lt $timeoutMs) {
        Start-Sleep -Milliseconds 500
        try {
            $len = (Get-Item $path -ErrorAction Stop).Length
            if ($len -eq $lastLen -and $len -gt 0) { return $true }
            $lastLen = $len
        } catch {
            # file may have been locked or moved mid-read; keep waiting
        }
    }
    return $false
}

function Send-Toast {
    param([string]$title, [string]$message)
    try {
        if (Get-Module -ListAvailable -Name BurntToast) {
            Import-Module BurntToast -ErrorAction Stop
            New-BurntToastNotification -Text $title, $message | Out-Null
            return
        }
    } catch {}
    try {
        Add-Type -AssemblyName System.Windows.Forms -ErrorAction Stop
        Add-Type -AssemblyName System.Drawing -ErrorAction Stop
        $n = New-Object System.Windows.Forms.NotifyIcon
        $n.Icon = [System.Drawing.SystemIcons]::Information
        $n.BalloonTipTitle = $title
        $n.BalloonTipText  = $message
        $n.Visible = $true
        $n.ShowBalloonTip(5000)
        Start-Sleep -Seconds 1
        $n.Dispose()
    } catch {
        Write-Log "notification failed: $($_.Exception.Message)"
    }
}

function Read-Utf8 {
    param([string]$path, [int]$maxChars = 0)
    $enc = New-Object System.Text.UTF8Encoding($false)
    $t = [System.IO.File]::ReadAllText($path, $enc)
    if ($maxChars -gt 0 -and $t.Length -gt $maxChars) {
        $t = $t.Substring(0, $maxChars) + "`r`n... [truncated " + ($t.Length - $maxChars) + " chars]"
    }
    return $t
}

function Write-Utf8NoBom {
    param([string]$path, [string]$content)
    $enc = New-Object System.Text.UTF8Encoding($false)
    [System.IO.File]::WriteAllText($path, $content, $enc)
}

function Append-Utf8NoBom {
    param([string]$path, [string]$content)
    $enc = New-Object System.Text.UTF8Encoding($false)
    $existing = ""
    if (Test-Path $path) { $existing = [System.IO.File]::ReadAllText($path, $enc) }
    if ($existing.Length -gt 0 -and -not $existing.EndsWith("`n")) { $existing += "`r`n" }
    [System.IO.File]::WriteAllText($path, $existing + $content, $enc)
}

function Build-Prompt {
    param([string]$agentBody, [string]$clippingPath, [string]$indexPath)
    $clippingText = Read-Utf8 $clippingPath 12000
    $indexText    = if (Test-Path $indexPath) { Read-Utf8 $indexPath 4000 } else { "(no index.md yet -- wiki is fresh)" }

    # Content first, then single direct ask. Sidesteps headless models treating
    # the agent body's "You will be given paths" line as a cue to wait for a
    # follow-up message.
    $sb = New-Object System.Text.StringBuilder
    [void]$sb.AppendLine("Below are two documents. After them is your task.")
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("=== BEGIN CLIPPING (" + $clippingPath + ") ===")
    [void]$sb.AppendLine($clippingText)
    [void]$sb.AppendLine("=== END CLIPPING ===")
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("=== BEGIN WIKI INDEX (" + $indexPath + ") ===")
    [void]$sb.AppendLine($indexText)
    [void]$sb.AppendLine("=== END WIKI INDEX ===")
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("=== YOUR TASK ===")
    [void]$sb.AppendLine($agentBody)
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("The clipping and index are already pasted above -- you have everything you need. Do not ask for paths, do not call tools. Output only the brief markdown, starting with '# Brief:'.")
    return $sb.ToString()
}

function Build-QueueHeader {
    param([string]$sourceId, [string]$clippingPath)
    $now = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $sb = New-Object System.Text.StringBuilder
    [void]$sb.AppendLine("---")
    [void]$sb.AppendLine("source_id: $sourceId")
    [void]$sb.AppendLine("clipping_path: $clippingPath")
    [void]$sb.AppendLine("queued: $now")
    [void]$sb.AppendLine("status: pending")
    [void]$sb.AppendLine("---")
    [void]$sb.AppendLine("")
    return $sb.ToString()
}

function ConvertTo-Slug {
    param([string]$text, [int]$maxLen = 60)
    if ([string]::IsNullOrWhiteSpace($text)) { return "untitled" }
    $s = $text.ToLowerInvariant()
    $s = [regex]::Replace($s, "['""``]", "")
    $s = [regex]::Replace($s, "[^a-z0-9]+", "-")
    $s = $s.Trim('-')
    if ($s.Length -gt $maxLen) { $s = $s.Substring(0, $maxLen).TrimEnd('-') }
    if ([string]::IsNullOrWhiteSpace($s)) { return "untitled" }
    return $s
}

function Get-FrontmatterField {
    param([string]$text, [string]$key)
    foreach ($ln in ($text -split "`r?`n")) {
        if ($ln -match "^---\s*$") { continue }
        if ($ln -match ("^" + [regex]::Escape($key) + ':\s*"?([^"\r\n]+?)"?\s*$')) {
            return $Matches[1].Trim()
        }
    }
    return $null
}

function Shuttle-Clippings {
    # Obsidian Web Clipper drops files with human-readable filenames into
    # JARVIS/Clippings/. Normalize each to YYYY-MM-DD-slug.md and move into
    # wiki/raw/web/ so the main poll picks it up. Skip dotfiles. Skip files
    # already in the wiki/raw/web/ tree (collision -> rename with -2 suffix).
    if (-not (Test-Path $ClippingsDir)) { return }
    Get-ChildItem $ClippingsDir -Filter "*.md" -File -ErrorAction SilentlyContinue | ForEach-Object {
        if ($_.Name.StartsWith(".")) { return }
        try {
            $head = Read-Utf8 $_.FullName 2000
            $title = Get-FrontmatterField $head "title"
            $created = Get-FrontmatterField $head "created"
            if (-not $title)   { $title   = $_.BaseName }
            if (-not $created) { $created = Get-Date -Format "yyyy-MM-dd" }
            $datePart = if ($created -match "^(\d{4}-\d{2}-\d{2})") { $Matches[1] } else { Get-Date -Format "yyyy-MM-dd" }
            $slug = ConvertTo-Slug $title
            $target = Join-Path $WatchDir "$datePart-$slug.md"
            $n = 2
            while (Test-Path $target) {
                $target = Join-Path $WatchDir "$datePart-$slug-$n.md"
                $n++
                if ($n -gt 99) { Write-Log "shuttle: too many collisions for $($_.Name) -- skipping"; return }
            }
            Move-Item -LiteralPath $_.FullName -Destination $target -ErrorAction Stop
            Write-Log "shuttled: $($_.Name) -> $(Split-Path -Leaf $target)"
        } catch {
            Write-Log "shuttle error on $($_.Name): $($_.Exception.Message)"
        }
    }
}

function Get-Recommendation {
    # Pull INGEST / SKIP / DEFER out of the brief's Recommendation bullet.
    param([string]$briefText)
    $m = [regex]::Match($briefText, '(?is)Recommendation\b.*?\b(INGEST|SKIP|DEFER)\b')
    if ($m.Success) { return $m.Groups[1].Value.ToUpperInvariant() }
    $m2 = [regex]::Match($briefText, '\b(INGEST|SKIP|DEFER)\b')
    if ($m2.Success) { return $m2.Groups[1].Value.ToUpperInvariant() }
    return "UNKNOWN"
}

function Write-GtRow {
    # Ground-truth capture (LEARNING-SPEC.md Phase 1). Records the DECISION clipper
    # made; the OUTCOME (was it right?) stays null until Kenneth overrules or upholds it.
    #
    # Only real judgments are recorded -- skip / defer / flagged / ingested. An
    # ingest-error is an ops failure, not a judgment, and belongs to loop-health; a
    # row for it would sit pending forever and pollute the overdue nag.
    #
    # outcome_value semantics: 1 = decision upheld, 0 = overruled. null = not yet known.
    #
    # The row shape and the write itself live in bin/loops/gt-write.ps1 -- one writer
    # for every lane. A per-lane copy is how the store schema drifts apart, and a
    # drifted field reads as null in gt-status rather than failing loudly.
    #
    # resolver = kenneth: only he can say whether an ingest verdict was right, so
    # these rows SHOULD reach the overdue nag (unlike dyno's, which resolve from
    # deals.json and would bury it).
    param([string]$sourceId, [string]$title, [string]$decision, [string]$artifact)
    try {
        [void](Write-GtDecision -Store $GtStore -Id $sourceId -Agent "clipper" `
            -Surface "wiki-ingest" -Decision $decision -Title $title `
            -Artifact $artifact -Resolver "kenneth")
    } catch {
        # Never let ground-truth capture break the ingest pipeline.
        Write-Log "  gt-row write failed (non-fatal): $_"
    }
}

function Set-QueueStatus {
    # Rewrite the `status:` line in a queue file's frontmatter.
    param([string]$queueFile, [string]$status)
    if (-not (Test-Path $queueFile)) { return }
    $enc = New-Object System.Text.UTF8Encoding($false)
    $t = [System.IO.File]::ReadAllText($queueFile, $enc)
    $t = [regex]::Replace($t, '(?m)^status:\s*.*$', "status: $status", 1)
    [System.IO.File]::WriteAllText($queueFile, $t, $enc)
}

function Build-IngestPrompt {
    param([string]$agentBody, [string]$clippingPath, [string]$indexPath, [string]$repoRoot)
    $sb = New-Object System.Text.StringBuilder
    [void]$sb.AppendLine("You are running headless with full tool access in the JARVIS repo (root: $repoRoot). This is the autonomous INGEST pass for a web clipping -- no human will approve it. Use your tools to do the work. Do not ask questions; do not wait for input.")
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("Clipping to ingest: $clippingPath")
    [void]$sb.AppendLine("Wiki index:         $indexPath")
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("Do this:")
    [void]$sb.AppendLine("1. Read JARVIS/wiki/CLAUDE.md (sections 4, 4a, 7a, 8, 10) for the ingest schema. Follow it exactly.")
    [void]$sb.AppendLine("2. Read the clipping in full and read index.md.")
    [void]$sb.AppendLine("3. GUARDRAILS -- if ANY of these trip, write NO wiki page. Instead append one line to $repoRoot\inbox.md exactly: '[CLIP-REVIEW] <title> -- <one-line why> -- $clippingPath', then end your reply with 'FLAGGED -- <which guardrail>'. The three triggers: (a) you cannot link the source to any entity page and there is no clear entity to stub; (b) the clipping path is under raw/chats/; (c) it contradicts an existing load-bearing claim.")
    [void]$sb.AppendLine("4. Otherwise run the full ingest, section 4 steps 3-7: write pages/sources/<source-id>.md, create/update touched pages, satisfy the 4a connection check (at least one entity link, both directions), update index.md, append to log.md.")
    [void]$sb.AppendLine("5. End your reply with ONE line: 'INGESTED -> <source-id> (touched N pages)' OR 'FLAGGED -- <which guardrail>'.")
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("=== clipper agent contract (your standing rules) ===")
    [void]$sb.AppendLine($agentBody)
    return $sb.ToString()
}

function Invoke-Ingest {
    # Phase 2: tool-enabled, skip-permissions claude pass that actually writes the wiki.
    param([string]$sourceId, [string]$clippingPath)
    $agentBody = Strip-Frontmatter (Read-Utf8 $AgentFile)
    $prompt    = Build-IngestPrompt $agentBody $clippingPath $IndexFile $RepoRoot
    Write-Log "  INGEST pass: invoking claude ($IngestModel, tools on)..."
    $out = ""
    Push-Location $RepoRoot
    if (Get-Command Invoke-ClaudeLedgered -ErrorAction SilentlyContinue) {
        try {
            $call = Invoke-ClaudeLedgered -Prompt $prompt -Agent "clipper" -Lane "ingest" `
                      -Model $IngestModel -MaxTurns 60 -SkipPermissions `
                      -ClaudeExe $ClaudeExe -RepoRoot $RepoRoot `
                      -LedgerExtra @{ source = $sourceId }
            $out = $call.Text
        } finally { Pop-Location }
    } else {
        $prevOut = [Console]::OutputEncoding
        $prevIn  = [Console]::InputEncoding
        [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
        [Console]::InputEncoding  = New-Object System.Text.UTF8Encoding($false)
        try {
            $out = $prompt | & $ClaudeExe -p --model $IngestModel --dangerously-skip-permissions --disallowedTools 'mcp__claude_ai_Higgsfield,mcp__claude_ai_Higgsfield__*,mcp__vercel__vercel_promote,mcp__vercel__vercel_rollback,mcp__vercel__vercel_redeploy,mcp__vercel__vercel_set_env' --max-turns 60 2>&1 | Out-String
        } catch {
            Write-Log "  ingest failed: $($_.Exception.Message)"
            $out = $null
        } finally {
            [Console]::OutputEncoding = $prevOut
            [Console]::InputEncoding  = $prevIn
            Pop-Location
        }
    }
    if ($null -eq $out) { return $null }
    return $out.Trim()
}

function Process-Clipping {
    param([string]$path)

    $leaf = Split-Path -Leaf $path
    if (-not $leaf.EndsWith(".md")) { return }
    if ($leaf.StartsWith("."))      { return }

    $sourceId  = [IO.Path]::GetFileNameWithoutExtension($leaf)
    $queueFile = Join-Path $QueueDir "$sourceId.md"
    if (Test-Path $queueFile) {
        Write-Log "skip $sourceId - already queued"
        return
    }

    Write-Log "new clipping: $leaf"
    if (-not (Wait-ForStableFile $path)) {
        Write-Log "  give up - file never stabilized"
        return
    }

    # Try to pull a friendlier title from the clipping's frontmatter (UTF-8).
    $title = $sourceId
    try {
        $clippingRaw = Read-Utf8 $path 4000
        foreach ($ln in ($clippingRaw -split "`r?`n")) {
            if ($ln -match '^title:\s*"?(.+?)"?\s*$') { $title = $Matches[1]; break }
            if ($ln -match '^---\s*$' -and $title -ne $sourceId) { break }
        }
    } catch {}

    $agentBody = Strip-Frontmatter (Read-Utf8 $AgentFile)
    $prompt    = Build-Prompt $agentBody $path $IndexFile

    Write-Log "  invoking claude ($Model)..."
    $brief = ""
    if (Get-Command Invoke-ClaudeLedgered -ErrorAction SilentlyContinue) {
        # MaxTurns 0 => omit the flag, matching the original call exactly. The lib
        # handles stdin piping (the 8191-char cap) and UTF-8 in/out.
        $call = Invoke-ClaudeLedgered -Prompt $prompt -Agent "clipper" -Lane "brief" `
                  -Model $Model -MaxTurns 0 -ClaudeExe $ClaudeExe -RepoRoot $RepoRoot
        $brief = $call.Text
        if ($call.IsError) { Write-Log "  claude failed: $(($call.Text -split "`n" | Select-Object -First 1))"; return }
    } else {
        try {
            # Pipe prompt via stdin -- bypasses the Windows 8191-char command-line
            # limit. Force UTF-8 in/out so em-dashes survive both ways.
            $prevOut = [Console]::OutputEncoding
            $prevIn  = [Console]::InputEncoding
            [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
            [Console]::InputEncoding  = New-Object System.Text.UTF8Encoding($false)
            try {
                $brief = $prompt | & $ClaudeExe -p --model $Model 2>&1 | Out-String
            } finally {
                [Console]::OutputEncoding = $prevOut
                [Console]::InputEncoding  = $prevIn
            }
        } catch {
            Write-Log "  claude failed: $($_.Exception.Message)"
            return
        }
    }

    if ([string]::IsNullOrWhiteSpace($brief)) {
        Write-Log "  empty brief - skipping queue write"
        return
    }

    $header = Build-QueueHeader $sourceId $path
    Write-Utf8NoBom $queueFile ($header + $brief.Trim() + "`r`n")
    Write-Log "  wrote brief: $queueFile"

    # --- Phase 2: act on the recommendation (autonomous) ---
    $stamp = Get-Date -Format "yyyy-MM-dd HH:mm"
    $rec   = Get-Recommendation $brief
    Write-Log "  recommendation: $rec"

    switch ($rec) {
        "SKIP" {
            Set-QueueStatus $queueFile "skipped"
            Write-Log "  SKIP -- no wiki write, no inbox entry"
            Write-GtRow $sourceId $title "skip" "queue/clippings/$sourceId.md"
            # Deliberately quiet: skips shouldn't nag.
        }
        "DEFER" {
            Set-QueueStatus $queueFile "deferred"
            Append-Utf8NoBom $InboxFile "- [$stamp] [CLIP-DEFER] **$title** -- brief at queue/clippings/$sourceId.md"
            Write-GtRow $sourceId $title "defer" "queue/clippings/$sourceId.md"
            Send-Toast "JARVIS - clipping deferred" $title
        }
        default {
            # INGEST (or UNKNOWN, handled conservatively by the agent's guardrails).
            $result = Invoke-Ingest $sourceId $path
            if ($null -eq $result -or $result -eq "") {
                Set-QueueStatus $queueFile "ingest-error"
                Append-Utf8NoBom $InboxFile "- [$stamp] [CLIP-REVIEW] **$title** -- auto-ingest errored, run ``/ingest $sourceId`` manually"
                Write-Log "  ingest pass returned nothing -- flagged for manual /ingest"
                Send-Toast "JARVIS - clipping ingest failed" $title
            } elseif ($result -notmatch '(?i)\bINGESTED\b' -and $result -notmatch '(?i)\bFLAGGED\b') {
                # FAIL-CLOSED (EVAL-STANDARD.md: never go green on ambiguity).
                # The ingest prompt requires the pass to end with EXACTLY one of
                # 'INGESTED -> <source-id>' or 'FLAGGED -- <guardrail>'. Anything else
                # is a failure wearing a success costume. This branch used to be the
                # `else`, so an API error string ("Can't reach the API server") fell
                # through to "ingested": queue marked done, inbox line written, toast
                # fired, and NOTHING written to the wiki. It fired twice on 2026-08-14.
                Set-QueueStatus $queueFile "ingest-error"
                $tail = ($result -split "`n" | Where-Object { $_.Trim() } | Select-Object -Last 1)
                Append-Utf8NoBom $InboxFile "- [$stamp] [CLIP-REVIEW] **$title** -- auto-ingest returned no verdict (``$tail``), run ``/ingest $sourceId`` manually"
                Write-Log "  ingest pass returned no verdict -- flagged for manual /ingest: $tail"
                Send-Toast "JARVIS - clipping ingest failed" $title
            } elseif ($result -match '(?i)\bFLAGGED\b') {
                Set-QueueStatus $queueFile "flagged"
                Write-Log "  FLAGGED by guardrail: $($result -split "`n" | Select-Object -Last 1)"
                # The agent already appended its own [CLIP-REVIEW] line to inbox.md.
                Write-GtRow $sourceId $title "flagged" "queue/clippings/$sourceId.md"
                Send-Toast "JARVIS - clipping needs review" $title
            } else {
                Set-QueueStatus $queueFile "ingested"
                Write-Log "  INGESTED: $($result -split "`n" | Select-Object -Last 1)"
                Append-Utf8NoBom $InboxFile "- [$stamp] clipping ingested (auto): **$title**"
                Write-GtRow $sourceId $title "ingest" "queue/clippings/$sourceId.md"
                Send-Toast "JARVIS - clipping ingested" $title
            }
        }
    }
}

# --- main ---
#
# Polling loop instead of FileSystemWatcher: Win PS 5.1's Register-ObjectEvent
# action scriptblock runs in a child runspace that loses access to helper
# functions defined here, and silently swallows errors. A 3-second poll is
# plenty responsive for human-pace clipping drops and is much harder to break.

Write-Log "watcher starting on $WatchDir"
Write-Log "shuttling from $ClippingsDir"
Write-Log "polling every 3s"

while ($true) {
    try { Shuttle-Clippings } catch { Write-Log "shuttle pass error: $($_.Exception.Message)" }
    try {
        Get-ChildItem $WatchDir -Filter "*.md" -File -ErrorAction Stop | ForEach-Object {
            $sourceId  = [IO.Path]::GetFileNameWithoutExtension($_.Name)
            $queueFile = Join-Path $QueueDir "$sourceId.md"
            if (-not (Test-Path $queueFile)) {
                try { Process-Clipping $_.FullName }
                catch { Write-Log "process error on $($_.Name): $($_.Exception.Message)" }
            }
        }
    } catch {
        Write-Log "scan error: $($_.Exception.Message)"
    }
    Start-Sleep -Seconds 3
}
