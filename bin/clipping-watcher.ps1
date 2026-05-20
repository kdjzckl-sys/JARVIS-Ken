# Real-time clipping watcher.
#
# Watches JARVIS/wiki/raw/web/ for new clippings dropped by Obsidian Web Clipper.
# On a new file: invokes claude.exe headless with the clipper agent prompt to draft
# the wiki section 4 step 2 brief, writes the brief to queue/clippings/, appends a
# one-liner to inbox.md, and fires a Windows toast.
#
# Kenneth approves or skips each brief via /ingest. Nothing touches wiki/pages/ until
# he does. This script never modifies the raw clipping.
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
$ClaudeExe    = if ($env:CLAUDE_EXE) { $env:CLAUDE_EXE } else { "claude.exe" }
$Model        = "claude-haiku-4-5-20251001"
$DebounceMs   = 3000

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

    if ([string]::IsNullOrWhiteSpace($brief)) {
        Write-Log "  empty brief - skipping queue write"
        return
    }

    $header = Build-QueueHeader $sourceId $path
    Write-Utf8NoBom $queueFile ($header + $brief.Trim() + "`r`n")
    Write-Log "  wrote brief: $queueFile"

    $stamp     = Get-Date -Format "yyyy-MM-dd HH:mm"
    $inboxLine = "- [$stamp] clipping queued: **$title** -- run ``/ingest $sourceId``"
    Append-Utf8NoBom $InboxFile $inboxLine

    Send-Toast "JARVIS - clipping queued" $title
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
