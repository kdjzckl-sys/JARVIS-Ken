# usage-ledger.ps1 -- the shared cost-ledger writer for every `claude -p` call
# site that is NOT bin/agents/_runner.ps1.
#
# WHY THIS EXISTS (2026-08-17):
#   runtime/agent-usage.log was built as the cost audit trail and it is what
#   /usage, the /dash AI-OPS panel (jarvis-ui/apps/web/lib/usage.ts), the
#   jarvis-office floor and _runner.ps1's own budget guard all read. But only
#   _runner.ps1 ever WROTE to it. Every other path that spends money -- the loop
#   harness, the eval judges, the reflectors, the agent-definition optimizer, the
#   clipping ingester -- called `claude -p` directly and threw the cost envelope
#   away.
#
#   Measured on the night of 2026-08-16: 45 autonomous sessions ran, 7 of them
#   landed in the ledger ($14.16). The other 38 spent 674,630 output tokens and
#   49,635,281 cache-read tokens and left NO ledger line at all. `/usage` was
#   reporting a number that was wrong by construction, and the budget guard that
#   decides whether an agent may run was deciding it on a fraction of the truth.
#
# ATTRIBUTION MODEL -- read this before changing it.
#   Lines are written under a LANE-SUFFIXED agent token: `agent=aston-loop`,
#   `agent=aston-judge`, not `agent=aston`. That is deliberate:
#     * /usage and the UI sum every line, so TOTAL burn becomes truthful, and
#       each lane shows as its own row -- which is more diagnostic than one
#       merged number, since "aston cost $9" does not tell you that $5 of it was
#       the judge scoring aston's output rather than aston producing it.
#     * _runner.ps1's per-agent guard matches `$lineAgent -eq $Agent` exactly, so
#       a lane line does NOT silently retune a dedicated DailyBudgetUsd that was
#       set against the old under-counted accounting. Turning visibility ON does
#       not halt a lane as a side effect.
#     * The lane token is NOT in $carvedAgents, so it DOES count against the
#       $30/day shared pool in _runner.ps1. That is intended -- the shared pool
#       is the real ceiling and it should see real burn.
#   To merge a lane into its agent's own budget instead, drop the suffix in
#   Get-LedgerAgentToken. One line, one place.
#
# FIELD ORDER MATTERS. Every reader uses an unanchored `agent=(\S+)` and takes
# the FIRST match, so `agent=` must come before any other field whose name ends
# in "agent". `base=` is used rather than `base_agent=` for exactly that reason.
#
# The seal below is the same chain _runner.ps1 and bin/ledger-seal.ps1 implement:
# h(n) = SHA256(h(n-1) + "\n" + line(n)), kept OUTSIDE the repo so a restore does
# not take the evidence with it. It is a third implementation of one algorithm,
# which is a real smell -- the mitigation is that `bin/ledger-seal.ps1 -Verify`
# checks all three against one chain, so a divergence is loud rather than silent.
#
# Usage:
#   . "$PSScriptRoot\..\lib\usage-ledger.ps1"
#   $r = Invoke-ClaudeLedgered -Prompt $p -Agent aston -Lane judge -Model $Model -MaxTurns 3
#   $text = $r.Text        # what --output-format text used to give you
#
# THIS FILE IS PURE ASCII BY CONTRACT. It carries no BOM, so PS 5.1 reads it in
# the ANSI codepage; a non-ASCII literal here would mangle on read
# (memory/project_ps1_bom_edit_trap.md). Build code points at runtime if needed.

Set-StrictMode -Off

# Fleet-wide tool denies (bin/lib/fleet-deny.json; the Higgsfield ban). Every
# Invoke-ClaudeLedgered call passes them, so the loop harness, the judges, the
# reflectors and reel-nightly's pagani lane are all covered by this one line.
# If the helper is missing, Invoke-ClaudeLedgered still denies the built-in floor.
$fleetDenyLib = Join-Path $PSScriptRoot 'fleet-deny.ps1'
if (Test-Path -LiteralPath $fleetDenyLib) { . $fleetDenyLib }

function Get-JarvisRepoRootForLedger {
    if ($global:JarvisRepoRoot) { return $global:JarvisRepoRoot }
    # bin\lib\usage-ledger.ps1 -> bin\lib -> bin -> <repo>
    return (Split-Path -Parent (Split-Path -Parent $PSScriptRoot))
}

function Get-LedgerAgentToken {
    param([string]$Agent, [string]$Lane)
    if (-not $Lane) { return $Agent }
    return "$Agent-$Lane"
}

# Same chain as bin/ledger-seal.ps1's Get-ChainHash. Best-effort by design: a
# seal failure must never fail an otherwise-successful run.
function Add-LedgerSealLine {
    param([string]$Line, [switch]$NoLock)
    try {
        $chainDir  = Join-Path $env:LOCALAPPDATA "jarvis\ledger"
        $chainPath = Join-Path $chainDir "agent-usage.chain"
        if (-not (Test-Path $chainDir)) { New-Item -ItemType Directory -Path $chainDir -Force | Out-Null }
        # Cross-process mutex, same name _runner.ps1 uses. Loops, judges and the
        # cron runner append concurrently; an interleaved read-tail/append would
        # chain off a stale predecessor and corrupt every hash after it.
        # -NoLock: the caller already holds it across the file append too, which is
        # the stronger guarantee. See the note in Add-LedgerLineSafe.
        $mtx = $null
        if (-not $NoLock) { $mtx = New-Object System.Threading.Mutex($false, "Global\JarvisLedgerChain") }
        try {
            if ($mtx) { [void]$mtx.WaitOne(5000) }
            $prev = ""
            if (Test-Path $chainPath) {
                $tail = Get-Content $chainPath -Tail 1 -Encoding UTF8 -ErrorAction SilentlyContinue
                if ($tail) { $prev = $tail.Trim() }
            }
            $sha = [System.Security.Cryptography.SHA256]::Create()
            try {
                $bytes = [Text.Encoding]::UTF8.GetBytes($prev + "`n" + $Line)
                $hash  = -join ($sha.ComputeHash($bytes) | ForEach-Object { $_.ToString("x2") })
            } finally { $sha.Dispose() }
            Add-Content -Path $chainPath -Value $hash -Encoding utf8 -ErrorAction Stop
        } finally { if ($mtx) { $mtx.ReleaseMutex(); $mtx.Dispose() } }
    } catch {
        # DURABLE, not just host output. Ledger line 56 (2026-07-31) lost its seal
        # and the only notice was a Write-Host inside a headless scheduled task --
        # i.e. nowhere. -Verify then read as TAMPERING for 17 days with no record
        # of why. Land it next to the chain (outside the repo, so a restore does
        # not take it), and keep it best-effort: a logging failure must not fail
        # the run.
        Write-Host "WARN: ledger seal failed (run continues): $($_.Exception.Message)"
        try {
            $failLog = Join-Path (Join-Path $env:LOCALAPPDATA "jarvis\ledger") "seal-failures.log"
            Add-Content -Path $failLog -Encoding utf8 -ErrorAction Stop `
                -Value "$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') seal_failed pid=$PID msg=`"$(($_.Exception.Message -replace '\s+',' ').Replace('"',''''))`" line=`"$(($Line -replace '\s+',' ').Replace('"',''''))`""
        } catch { }
    }
}

# Append tolerating transient locks, and normalise a missing trailing newline
# first -- Add-Content adds no leading newline, so appending to a file whose last
# line is unterminated GLUES the new entry onto it and silently corrupts the
# previous record. Both hazards are documented in _runner.ps1's Add-LineSafe.
function Add-LedgerLineSafe {
    param([string]$Path, [string]$Value, [switch]$Seal)

    # ONE LOCK ACROSS BOTH WRITES. _runner.ps1 locks the CHAIN append but not the
    # LEDGER append, so two concurrent writers can land their lines in the file in
    # one order and their hashes in the chain in the other -- after which every
    # hash from that point on diverges and `ledger-seal.ps1 -Verify` reports
    # "TAMPERING DETECTED" for what was only a race.
    #
    # That is not hypothetical. The live chain diverges at ledger line 56, and
    # lines 55/56 are a bmw and a dyno stall-error written in the SAME SECOND
    # (2026-07-31T09:51:50) -- exactly the signature. Holding the lock across the
    # normalise + append + seal closes the window for writers that use this
    # function. It does NOT close it against _runner.ps1, which still appends
    # unlocked; fixing that means the same change on the critical path.
    $mtx = $null
    if ($Seal) {
        try {
            $mtx = New-Object System.Threading.Mutex($false, "Global\JarvisLedgerChain")
            [void]$mtx.WaitOne(5000)
        } catch { $mtx = $null }
    }
    try {
        try {
            if (Test-Path $Path) {
                $raw = [System.IO.File]::ReadAllText($Path)
                if ($raw.Length -gt 0 -and -not $raw.EndsWith("`n")) {
                    [System.IO.File]::AppendAllText($Path, [Environment]::NewLine)
                }
            }
        } catch { }   # best-effort; the append below is what matters
        for ($i = 0; $i -lt 6; $i++) {
            $appended = $false
            # The seal MUST NOT sit inside this try. A throw from it would land in
            # the catch and re-append the very line it was protecting.
            try { Add-Content -Path $Path -Value $Value -Encoding utf8 -ErrorAction Stop; $appended = $true }
            catch { Start-Sleep -Milliseconds (150 * ($i + 1)) }
            if ($appended) {
                # Seal ONLY the canonical repo ledger. The chain is a single global
                # file outside the repo; sealing a line appended to some OTHER
                # ledger (a test scratch dir, a copy) pushes a hash with no matching
                # record and makes -Verify report deleted lines -- a false tamper
                # alarm. Found the hard way on 2026-08-17 while unit-testing this
                # very function against a scratch RepoRoot.
                if ($Seal) { Add-LedgerSealLine -Line $Value -NoLock }
                return $true
            }
        }
        Write-Host "WARN: could not append to ledger after retries: $Value"
        return $false
    } finally {
        if ($mtx) { try { $mtx.ReleaseMutex() } catch {}; $mtx.Dispose() }
    }
}

function Format-LedgerCost {
    param($Cost)
    # Readers match cost_usd=([0-9.]+). A double rendered under a comma-decimal
    # locale, or in scientific notation, silently reads as 0 -- so pin the format
    # and the culture.
    $c = 0.0
    try { $c = [double]$Cost } catch { $c = 0.0 }
    if ($c -lt 0) { $c = 0.0 }
    return $c.ToString('0.########', [System.Globalization.CultureInfo]::InvariantCulture)
}

function Format-LedgerDetail {
    param([string]$Text, [int]$MaxLen = 160)
    if (-not $Text) { return "" }
    # One line, no double quotes: the value is emitted inside detail="..." and a
    # newline would split one record into two unparseable ones.
    $t = ($Text -replace '\s+', ' ').Replace('"', "'").Trim()
    $t = ($t -replace '[^\x20-\x7E]', '')
    if ($t.Length -gt $MaxLen) { $t = $t.Substring(0, $MaxLen) }
    return $t
}

<#
.SYNOPSIS
  Append one canonical line to runtime/agent-usage.log and seal it.
.DESCRIPTION
  The only supported way for a non-_runner.ps1 call site to record spend.
  Never throws: a ledger failure must not fail the work that was already done.
#>
function Write-AgentUsage {
    param(
        [Parameter(Mandatory)][string]$Agent,
        [Parameter(Mandatory)][string]$Lane,
        [string]$Status = "ok",
        $CostUsd = 0.0,
        $Turns = $null,
        $DurationMs = $null,
        [string]$Reason = "",
        [string]$Detail = "",
        [string]$Brief = "",
        [hashtable]$Extra = @{},
        # Per-value cap for $Extra. 60 is right for a tag (retry=2, src=autoresearch).
        # It is NOT right for a packed series -- eval-gate's
        # eval_dims=hook:78,specificity:92,psychology:80,voice:85,cta:75 is 52 chars
        # for FIVE criteria and a six-criterion rubric would be silently truncated
        # mid-number, which is worse than not recording it. Callers writing a packed
        # value raise this deliberately; nothing else changes.
        [int]$ExtraMaxLen = 60,
        [string]$RepoRoot
    )
    try {
        if (-not $RepoRoot) { $RepoRoot = Get-JarvisRepoRootForLedger }
        $usageLog = Join-Path $RepoRoot "runtime\agent-usage.log"
        $runtimeDir = Split-Path -Parent $usageLog
        if (-not (Test-Path $runtimeDir)) { New-Item -ItemType Directory -Path $runtimeDir -Force | Out-Null }

        $token = Get-LedgerAgentToken -Agent $Agent -Lane $Lane
        $parts = New-Object System.Collections.Generic.List[string]
        $parts.Add((Get-Date -Format 'yyyy-MM-ddTHH:mm:ss'))
        $parts.Add("agent=$token")               # MUST be first field (see header)
        $parts.Add("status=$Status")
        if ($Reason) { $parts.Add("reason=$Reason") }
        $parts.Add("cost_usd=$(Format-LedgerCost $CostUsd)")
        if ($null -ne $Turns -and "$Turns" -ne "") { $parts.Add("turns=$([int]$Turns)") }
        if ($null -ne $DurationMs -and "$DurationMs" -ne "") { $parts.Add("duration_ms=$([int]$DurationMs)") }
        $parts.Add("lane=$Lane")
        $parts.Add("base=$Agent")
        foreach ($k in $Extra.Keys) {
            $v = Format-LedgerDetail ([string]$Extra[$k]) $ExtraMaxLen
            if ($v) { $parts.Add("$k=$($v -replace '\s','_')") }
        }
        if ($Brief) { $parts.Add("brief=$Brief") }
        $d = Format-LedgerDetail $Detail
        if ($d) { $parts.Add("detail=`"$d`"") }

        $line = [string]::Join(' ', $parts)
        $canonical = Join-Path (Get-JarvisRepoRootForLedger) "runtime\agent-usage.log"
        $isCanonical = ([IO.Path]::GetFullPath($usageLog) -eq [IO.Path]::GetFullPath($canonical))
        [void](Add-LedgerLineSafe -Path $usageLog -Value $line -Seal:$isCanonical)
        return $line
    } catch {
        # A broken ledger write must never take down the caller.
        Write-Host "WARN: Write-AgentUsage failed (work continues): $($_.Exception.Message)"
        return $null
    }
}

<#
.SYNOPSIS
  Parse a `claude -p --output-format json` envelope out of raw captured output.
.DESCRIPTION
  Callers merge stderr via 2>&1, so claude.exe warnings ("no stdin data received
  in 3s") arrive AHEAD of the JSON and a straight ConvertFrom-Json throws on
  them. Match the outermost brace pair instead. Returns $null if there is no
  parseable envelope -- the caller then falls back to treating the raw text as
  the answer, which is exactly what --output-format text used to give it.
#>
function Get-ClaudeEnvelope {
    param([string]$Raw)
    if ([string]::IsNullOrWhiteSpace($Raw)) { return $null }
    $m = [regex]::Match($Raw, '(?s)\{.*\}')
    if (-not $m.Success) { return $null }
    try { return ($m.Value | ConvertFrom-Json) } catch { return $null }
}

<#
.SYNOPSIS
  Invoke `claude -p` headlessly, ledger the spend, and return the answer text.
.DESCRIPTION
  Replaces a hand-rolled `--output-format text` call. Returns an object:
    .Text        the final assistant message (drop-in for the old text output)
    .Cost        total_cost_usd as a double (0.0 if the envelope was unreadable)
    .Turns       num_turns
    .DurationMs  duration_ms
    .IsError     $true if claude reported an error OR the envelope was unreadable
    .Envelope    the parsed envelope, or $null
    .Raw         everything captured, stderr included
    .LedgerStatus / .LedgerReason / .LedgerDetail
                 exactly what this function did (or, under -DeferLedger, WOULD
                 have) write to the ledger, so a deferring caller reproduces the
                 same row rather than inventing a second dialect.
    .Deferred    $true when nothing was written and the caller owes the line.

  Centralises four traps that were previously copy-pasted per call site:
    1. Prompt via STDIN. Windows caps a command line at 8191 chars; passed as an
       argument a long prompt arrives TRUNCATED and the model answers
       confidently from the fragment. Observed in optimize.ps1 at ~19k chars.
    2. UTF-8 console encodings. PS 5.1 defaults to the ANSI codepage and mangles
       em-dashes / smart quotes / arrows on the way to the model, corrupting the
       very content being judged.
    3. $ErrorActionPreference='Continue' around the call. Under 'Stop', a
       claude.exe stderr warning merged by 2>&1 becomes a fatal
       NativeCommandError that kills the call before any work happens.
    4. Never throws. On any failure it returns .IsError with .Text set to the raw
       output, so the caller's existing parser sees no less than it did before.
#>
function Invoke-ClaudeLedgered {
    param(
        [Parameter(Mandatory)][string]$Prompt,
        [Parameter(Mandatory)][string]$Agent,
        [Parameter(Mandatory)][string]$Lane,
        [string]$Model,
        [int]$MaxTurns = 4,
        [string]$PermissionMode,
        [switch]$SkipPermissions,
        [switch]$NoTools,
        [string[]]$ExtraArgs = @(),
        [hashtable]$LedgerExtra = @{},
        # DEFER THE WRITE, do not skip it. A caller that only knows half the row at
        # call time -- eval-gate knows the COST here and the SCORE twenty lines
        # later -- would otherwise have to write two rows for one event, and every
        # reader that counts rows would then double-count the judge. With this set
        # the function returns everything the row needs (.LedgerStatus,
        # .LedgerReason, .Cost, .Turns, .DurationMs) and the caller writes exactly
        # one complete line via Write-AgentUsage.
        #
        # THE CONTRACT IS ON THE CALLER AND IT IS NOT OPTIONAL: it must write that
        # line on EVERY exit path, success and failure alike. Dropping it recreates
        # the exact blind spot this file exists to close -- see the 2026-08-16
        # measurement in the header.
        [switch]$DeferLedger,
        [string]$RepoRoot,
        # clipping-watcher.ps1 honours a $env:CLAUDE_EXE override; do not silently
        # ignore it and invoke a different binary than the caller intended.
        [string]$ClaudeExe = ""
    )
    if (-not $ClaudeExe) { $ClaudeExe = if ($env:CLAUDE_EXE) { $env:CLAUDE_EXE } else { "claude" } }

    # NOT named $args: that is an automatic variable, and a generic List does not
    # splat with @ the way a real array does.
    $cliList = New-Object System.Collections.Generic.List[string]
    $cliList.Add('-p')
    $cliList.Add('--output-format'); $cliList.Add('json')
    if ($MaxTurns -gt 0)   { $cliList.Add('--max-turns');       $cliList.Add("$MaxTurns") }
    if ($Model)            { $cliList.Add('--model');           $cliList.Add($Model) }
    if ($PermissionMode)   { $cliList.Add('--permission-mode'); $cliList.Add($PermissionMode) }
    if ($SkipPermissions)  { $cliList.Add('--dangerously-skip-permissions') }
    if ($NoTools)          { $cliList.Add('--tools'); $cliList.Add('none') }
    # Fleet-wide denies, always (fails closed to the Higgsfield floor). --tools none
    # only trims the BUILT-IN set, so the deny is still needed on a no-tools call.
    $denyArg = if (Get-Command Get-FleetDenyArg -ErrorAction SilentlyContinue) { Get-FleetDenyArg } `
               else { 'mcp__claude_ai_Higgsfield,mcp__claude_ai_Higgsfield__*,mcp__vercel__vercel_promote,mcp__vercel__vercel_rollback,mcp__vercel__vercel_redeploy,mcp__vercel__vercel_set_env' }
    $cliList.Add('--disallowedTools'); $cliList.Add($denyArg)
    # Guard hook (ultron RG5-P1-1, 2026-11-20): every headless launch through this helper carries
    # bin/loops/guard.ps1 as an inline PreToolUse hook (reflect, reflect-gt, eval-gate judges,
    # optimize, reel-nightly, wow-nightly, clipping-watcher, the modellab/revolver judges). If the
    # hook can't be built the call is refused and ledgered as no_guard, never run unguarded.
    $guardErr = $null
    try {
        . (Join-Path (Split-Path -Parent $PSScriptRoot) 'loops\guard-settings.ps1')
        foreach ($g in @(Get-GuardSettingsArgs -Deny ($denyArg -split ','))) { $cliList.Add($g) }
    } catch { $guardErr = ("$($_.Exception.Message)" -replace '[\r\n"]+', ' ').Trim() }
    if ($guardErr -or -not $cliList.Contains('--settings')) {
        if (-not $guardErr) { $guardErr = 'guard arguments missing' }
        $gmsg = "refused: no guard hook (bin/loops/guard-settings.ps1): $guardErr"
        if (-not $DeferLedger) {
            Write-AgentUsage -Agent $Agent -Lane $Lane -Status "error" -Reason "no_guard" -CostUsd 0 `
                -DurationMs 0 -Extra $LedgerExtra -Detail (Format-LedgerDetail $gmsg) -RepoRoot $RepoRoot | Out-Null
        }
        return [pscustomobject]@{
            Text = $gmsg; Cost = 0.0; Turns = 0; DurationMs = 0
            IsError = $true; Envelope = $null; Raw = $gmsg
            LedgerStatus = "error"; LedgerReason = "no_guard"
            LedgerDetail = (Format-LedgerDetail $gmsg); Deferred = [bool]$DeferLedger
        }
    }
    foreach ($a in $ExtraArgs) { if ($a) { $cliList.Add($a) } }
    $cliArgs = $cliList.ToArray()

    $raw = ""
    $prevEAP = $ErrorActionPreference
    $prevOutEnc = $null; $prevInEnc = $null
    try { $prevOutEnc = [Console]::OutputEncoding; $prevInEnc = [Console]::InputEncoding } catch {}
    $ErrorActionPreference = 'Continue'
    $sw = [System.Diagnostics.Stopwatch]::StartNew()
    try {
        try {
            $utf8 = New-Object System.Text.UTF8Encoding($false)
            [Console]::OutputEncoding = $utf8; [Console]::InputEncoding = $utf8
        } catch {}
        $raw = $Prompt | & $ClaudeExe @cliArgs 2>&1 | Out-String
    } catch {
        $raw = "$raw`n$($_.Exception.Message)"
    } finally {
        $sw.Stop()
        $ErrorActionPreference = $prevEAP
        try {
            if ($prevOutEnc) { [Console]::OutputEncoding = $prevOutEnc }
            if ($prevInEnc)  { [Console]::InputEncoding  = $prevInEnc }
        } catch {}
    }

    $envelope = Get-ClaudeEnvelope $raw

    if (-not $envelope) {
        # No readable envelope: still record that money may have been spent, with
        # cost_usd=0 and a reason that says the cost is UNKNOWN rather than zero.
        # A silent skip here would recreate the exact blind spot this file exists
        # to close.
        if (-not $DeferLedger) {
            Write-AgentUsage -Agent $Agent -Lane $Lane -Status "error" `
                -Reason "envelope_unreadable" -CostUsd 0 `
                -DurationMs $sw.ElapsedMilliseconds -Extra $LedgerExtra `
                -Detail (Format-LedgerDetail $raw) -RepoRoot $RepoRoot | Out-Null
        }
        return [pscustomobject]@{
            Text = $raw; Cost = 0.0; Turns = 0; DurationMs = $sw.ElapsedMilliseconds
            IsError = $true; Envelope = $null; Raw = $raw
            LedgerStatus = "error"; LedgerReason = "envelope_unreadable"
            LedgerDetail = (Format-LedgerDetail $raw); Deferred = [bool]$DeferLedger
        }
    }

    $cost  = if ($null -ne $envelope.total_cost_usd) { [double]$envelope.total_cost_usd } else { 0.0 }
    $turns = if ($null -ne $envelope.num_turns) { [int]$envelope.num_turns } else { 0 }
    $dur   = if ($null -ne $envelope.duration_ms) { [int]$envelope.duration_ms } else { [int]$sw.ElapsedMilliseconds }
    $isErr = [bool]$envelope.is_error
    $text  = [string]$envelope.result
    $ledgerStatus = "ok"; $ledgerReason = ""; $ledgerDetail = ""

    if ($isErr) {
        # `subtype` is NOT a reliable error name: a self-test on 2026-08-17 hit a
        # prompt-too-long failure whose envelope carried is_error=true AND
        # subtype="success", which rendered as the nonsense reason=api_success.
        # Prefer api_error_status, then a subtype that is not literally "success",
        # then a plain api_error.
        $sub = "api_error"
        if ($envelope.api_error_status) { $sub = "api_$($envelope.api_error_status)" }
        elseif ($envelope.subtype -and "$($envelope.subtype)" -ne "success") { $sub = "api_$($envelope.subtype)" }
        $ledgerStatus = "error"; $ledgerReason = $sub
        $ledgerDetail = (Format-LedgerDetail $text)
        if (-not $DeferLedger) {
            Write-AgentUsage -Agent $Agent -Lane $Lane -Status "error" -Reason $sub `
                -CostUsd $cost -Turns $turns -DurationMs $dur -Extra $LedgerExtra `
                -Detail $ledgerDetail -RepoRoot $RepoRoot | Out-Null
        }
    } else {
        if (-not $DeferLedger) {
            Write-AgentUsage -Agent $Agent -Lane $Lane -Status "ok" `
                -CostUsd $cost -Turns $turns -DurationMs $dur -Extra $LedgerExtra `
                -RepoRoot $RepoRoot | Out-Null
        }
    }

    return [pscustomobject]@{
        Text = $text; Cost = $cost; Turns = $turns; DurationMs = $dur
        IsError = $isErr; Envelope = $envelope; Raw = $raw
        LedgerStatus = $ledgerStatus; LedgerReason = $ledgerReason
        LedgerDetail = $ledgerDetail; Deferred = [bool]$DeferLedger
    }
}
