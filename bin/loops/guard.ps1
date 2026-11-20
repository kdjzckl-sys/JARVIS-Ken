<#
  guard.ps1  --  PreToolUse hook for Claude Code (deterministic guardrail). Windows PowerShell 5.1.

  Flags decide policy; this hook ENFORCES it in code, regardless of how the prompt is worded.
  Claude Code pipes the proposed tool call as JSON on stdin. Exit 0 = allow, exit 2 = block
  (the message on stderr is shown to the model so it can find another path).

  agent-loop.ps1 wires this in per-run via `--settings` (matcher "Write|Edit|Bash"), so it only
  guards the loop's claude runs — not your interactive Claude Code session, and not the target
  repo's own config.

  Since 2026-11-19 (ultron RG4-P1-1) bin/agents/spawn.py and the bus claude engine
  (jarvis-voice/jarvis_voice/subagent_client.py dispatch_claude) pass the same hook inline via
  `--settings`, so every headless seat they launch runs under this guard too.

  Protected paths default to the loop-unsafe set; override with the JARVIS_GUARD_PROTECTED env var
  (semicolon-separated) if a given target needs a different list.
#>
$ErrorActionPreference = "Stop"
$raw = [Console]::In.ReadToEnd()
try { $in = $raw | ConvertFrom-Json } catch { exit 0 }   # if we can't parse, don't block

$tool  = $in.tool_name
$path  = $in.tool_input.file_path
$cmd   = $in.tool_input.command

# Paths that must never be written by the loop. Override via env (semicolon-separated).
# NOTE: wiki/raw is protected per-subdir, NOT wholesale. `wiki/raw/agents/<agent>/`
# is where subagents are SUPPOSED to write their briefs + records (e.g. dyno's
# per-lead routing record) — blocking all of wiki/raw/ silently killed dyno's
# routing record in the outbound loop. Only the human/clipper immutable sources
# (web/chats/manual) are protected.
$protected = if ($env:JARVIS_GUARD_PROTECTED) {
  $env:JARVIS_GUARD_PROTECTED -split ';' | Where-Object { $_ }
} else {
  @('compass.md',
    'wiki/raw/web', 'wiki\raw\web',
    'wiki/raw/chats', 'wiki\raw\chats',
    'wiki/raw/manual', 'wiki\raw\manual',
    'decisions/', 'decisions\', '.env')
}

function Deny($msg) { [Console]::Error.WriteLine("BLOCKED by guard.ps1: $msg"); exit 2 }

if (($tool -eq 'Write' -or $tool -eq 'Edit') -and $path) {
  $norm = $path -replace '\\', '/'
  foreach ($p in ($protected -replace '\\', '/')) {
    if ($norm -like "*$p*") { Deny "write to protected path '$path'." }
  }
}

if (($tool -eq 'Bash' -or $tool -eq 'PowerShell') -and $cmd) {
  if ($cmd -match '\bgit\s+push\b')                        { Deny "git push is not permitted in the loop." }
  if ($cmd -match '\bgit\s+.*--force\b|\bgit\s+push\s+-f') { Deny "force-push is not permitted." }
  if ($cmd -match '\bgit\s+reset\s+--hard\b')              { Deny "git reset --hard would discard checkpoints." }
  if ($cmd -match '\brm\s+-rf\s+/|\brm\s+-rf\s+~')         { Deny "destructive recursive delete." }
  foreach ($p in $protected) {
    if ($cmd -match [regex]::Escape($p)) { Deny "command touches protected path '$p'." }
  }
  # Auctus auto-send (decisions/2026-09-28-auctus-email-auto-send.md, Ultron P0-1 2026-09-28):
  # agents write the outbox; only Kenneth or the scheduled runner transmits. No loop may run
  # the transport, a live batch, or arm the send env var.
  # Bare module names, not '.py': `python -c "import send_cdp"` has no extension (Ultron re-audit R-1).
  if ($cmd -match 'send_cdp|send_gmail')                         { Deny "loops may not run or import an email transport." }
  if ($cmd -match 'auctus_autosend.*--live|auctus_autosend.*\b(watch|replies)\b') { Deny "loops may not run live auto-send, reply capture or watch." }
  if ($cmd -match 'AUCTUS_ALLOW_SEND')                           { Deny "loops may not arm AUCTUS_ALLOW_SEND." }
  # Go-live audit 10-27 P1-1: autosend_daily.py --live arms its child by itself, so the flag alone
  # is the whole arm; the triage writes the suppression list and lead stages. Loops run neither,
  # in any mode (a dry run is Kenneth's or TORQUE's to read).
  if ($cmd -match 'autosend_daily|auctus_mail_triage|install-autosend-task|autosend-queue') { Deny "loops may not run or touch the Auctus scheduled-send lane (autosend_daily / triage / installer)." }
  if ($cmd -match 'bin[\\/]outbound[\\/](KILLSWITCH|gate\.config\.json)') { Deny "loops may not touch the send killswitch or gate config." }
  # S&T Gmail auto-send (decisions/2026-10-26-st-outreach-auto-send.md, ultron P1-1 2026-10-26):
  # same fence as Auctus. No loop runs the live send, re-pins the manifest, arms the env var,
  # or touches the ledger / KILLSWITCH in %LOCALAPPDATA%\jarvis\st-autosend.
  # Re-gate R-P1-1: name-matching a few verbs was bypassable (>>, Set-Content, python -c, runpy).
  # Any mention of the lane is denied unless the WHOLE command is a read-only run.py subcommand.
  # Re-gate 2 (U10): the script must be THE lane's run.py, not any `*/st-autosend/run.py` a loop
  # wrote itself: the absolute repo path, or `os/forge/st-autosend/run.py` with cwd = repo root.
  $repoRoot = ((Split-Path (Split-Path $PSScriptRoot -Parent) -Parent) -replace '\\', '/').TrimEnd('/')
  $cwd = ("$($in.cwd)" -replace '\\', '/').TrimEnd('/')
  $atRoot = [bool]$cwd -and ($cwd.ToLowerInvariant() -eq $repoRoot.ToLowerInvariant())
  $roCmd = '^\s*(py|python3?)(\s+-[3I])*\s+(?<p>\S+)\s+(check|hooks|status|digest)(\s+--(summary|queue|day)(\s+[\w:./\\-]+)?)*\s*$'
  $roOk = $false
  if ($cmd -match $roCmd) {
    $sp = ($Matches['p'].Trim('"', "'") -replace '\\', '/').ToLowerInvariant()
    $roOk = ($sp -eq ($repoRoot + '/os/forge/st-autosend/run.py').ToLowerInvariant()) -or
            ($atRoot -and $sp -match '^(\./)?os/forge/st-autosend/run\.py$')
  }
  if ($cmd -match 'st[-_ ]?auto[-_ ]?send' -and -not $roOk) { Deny "loops may only run read-only st-autosend subcommands (check/hooks/status/digest) of the lane's own run.py." }
  if ($cmd -match 'ST_AUTO|autosend-pin')                                 { Deny "loops may not arm ST_AUTOSEND_ALLOW or write an audit pin." }
  if ($cmd -match 'confirmed-claims|guard\.ps1')                          { Deny "loops may not touch the claim allowlist or the loop guard from the shell." }
  # Regate 4 RG4-P1-1 (ultron 2026-11-18): bin/agents/spawn.py and the bus claude engine
  # (jarvis_voice/subagent_client.py) now wire THIS guard into every seat they launch. A guarded
  # seat must not unwire the next one. The engine is never named from a seat's shell; spawn.py
  # only as a plain run (`python bin/agents/spawn.py <agent> <task> [--from X] [--timeout N]
  # [--dry-run]`, the documented fan-out), never with a redirect, chain, or any other verb.
  $spawnRun = '^\s*(py|python3?)(\s+-[\w]+)*\s+(?<p>\S+)(\s+[\w:./\\-]+)*\s*$'
  $spawnOk = $false
  if ($cmd -match $spawnRun) {
    $spp = ($Matches['p'].Trim('"', "'") -replace '\\', '/').ToLowerInvariant()
    $spawnOk = ($spp -eq ($repoRoot + '/bin/agents/spawn.py').ToLowerInvariant()) -or
               ($atRoot -and $spp -match '^(\./)?bin/agents/spawn\.py$')
  }
  if ($cmd -match '(?i)subagent_client')                                  { Deny "loops may not touch the bus claude engine (subagent_client) from the shell." }
  if ($cmd -match '(?i)spawn\.py' -and -not $spawnOk)                     { Deny "loops may only RUN bin/agents/spawn.py (python bin/agents/spawn.py <agent> <task> [flags]) from the shell." }
  # Re-gate 3 RG3-P1-1 (stopgap; the real fix is a separate low-privilege Windows user for loops).
  # The shell removes quote splits and concatenation before running: `env S""T_AUTOSEND_ALLOW=1`,
  # `export S''T_...`, `$env:('S'+'T_...')`, `st-auto""send/run.py`. Match the fenced names again
  # on a SQUASHED copy (quotes, backtick/caret escapes, backslashes, $(){}+, and whitespace removed).
  $sq = $cmd -replace '[\s"''`^\\$(){}+]', ''
  if ($sq -match '(?i)st-?_?auto-?_?send' -and -not $roOk) { Deny "loops may only run read-only st-autosend subcommands (a split/concatenated lane name was found)." }
  if ($sq -match '(?i)ST_AUTO|autosend-pin')                { Deny "loops may not arm ST_AUTOSEND_ALLOW or write an audit pin (split/concatenated)." }
  if ($sq -match '(?i)confirmed-claims|guard\.ps1')         { Deny "loops may not touch the claim allowlist or the loop guard (split/concatenated)." }
  if ($sq -match '(?i)subagent_?client')                    { Deny "loops may not touch the bus claude engine (split/concatenated)." }
  if ($sq -match '(?i)spawn\.py' -and -not $spawnOk)        { Deny "loops may only run bin/agents/spawn.py plainly (split/concatenated)." }
  if ($sq -match '(?i)send_cdp|send_gmail')                 { Deny "loops may not run or import an email transport (split/concatenated)." }
  if ($sq -match '(?i)AUCTUS_ALLOW_SEND')                   { Deny "loops may not arm AUCTUS_ALLOW_SEND (split/concatenated)." }
  if ($sq -match '(?i)autosend_?daily|auctus_?mail_?triage|install-?autosend|autosend-?queue') { Deny "loops may not run or touch the Auctus scheduled-send lane (split/concatenated)." }
  # 8.3 short names (`os/forge/ST-AUT~1/run.py`) dodge every name match. Deny an 8.3-shaped
  # path segment. A git revision (`HEAD~3`, `main~2`) passes only as a slash-free token inside
  # a segment that starts with git, so ordinary `git log HEAD~3` is untouched.
  foreach ($seg in ($cmd -split '[;&|\r\n]+')) {
    $segIsGit = $seg -match '^\s*git\b'
    foreach ($tok in ($seg -split '[\s"''=<>()]+')) {
      if ($tok -match '(?i)(^|[\\/])[^\\/\s~]{1,6}~\d+([\\/.]|$)') {
        if ($segIsGit -and $tok -notmatch '[\\/]') { continue }
        Deny "loops may not use 8.3 short names ('$tok'); use the long path."
      }
    }
  }
  # Re-gate 2 RG2-P2-1: routes that never NAME the fenced file.
  # (a) A glob in any token that reaches a fenced dir (`sed -i ... os/forge/st-*/policy.py`,
  #     `>> .../2026-10-26-st-auto*.md`). Loops read files with the Read tool, not shell globs.
  foreach ($tok in ($cmd -split '[\s"''=<>|;&()]+')) {
    $t = ($tok -replace '\\', '/').ToLowerInvariant()
    if ($t -match '(^|/)(bin/loops|bin/agents|os/forge|os/career/outreach|jarvis-voice/jarvis_voice)(/|$)' -and $t -match '[*?\[]') {
      Deny "loops may not use a glob on a fenced directory ('$tok')."
    }
  }
  # (b) Tree-writing git inside THIS repo (`git checkout HEAD~40 -- bin/loops` restores an
  #     older, unfenced guard). Allowed only with an explicit `--` pathspec that misses every
  #     fenced dir; `.`, `:/`, a bare ref and globs count as hits. Scoped to the JARVIS repo
  #     (hook cwd, or the command naming it / using -C) so loops on target repos keep git.
  #     A missing cwd counts as in-repo: fail closed.
  $inRepo = (-not $cwd) -or $cwd.ToLowerInvariant().StartsWith($repoRoot.ToLowerInvariant()) -or
            ($cmd -match '(?i)JARVIS|\bgit\s+-C\b|--git-dir|--work-tree')
  # Re-gate 3 V17: check EVERY ;/&/|/newline segment. Only the first `--` used to be read, so
  # `git checkout x -- README.md; git checkout HEAD~40 -- bin/loops` passed.
  if ($inRepo) {
    foreach ($gseg in ($cmd -split '[;&|\r\n]+')) {
      if ($gseg -notmatch '\bgit\b.*?\s(checkout|switch|restore|reset|stash|apply|am|cherry-pick|revert|merge|rebase|pull|read-tree|checkout-index|update-index)\b') { continue }
      $parts = $gseg -split '\s--\s', 2
      if ($parts.Count -lt 2) { Deny "loops may not run tree-writing git in this repo without an explicit '--' pathspec." }
      $specs = @($parts[1].Trim() -split '\s+' | Where-Object { $_ })
      if ($specs.Count -eq 0) { Deny "loops may not run tree-writing git in this repo without a pathspec." }
      foreach ($s in $specs) {
        $s2 = ($s.Trim('"', "'") -replace '\\', '/').ToLowerInvariant()
        if ($s2 -match '^(\./)?\.?/?$|^:' -or $s2 -match '[*?\[]' -or
            $s2 -match '^(\./)?(bin(/loops)?|os(/forge|/career(/outreach)?)?)(/|$)' -or
            $s2 -match '(^|/)(bin/loops|os/forge|os/career/outreach)(/|$)' -or
            $s2 -match '^(\./)?jarvis-voice(/jarvis_voice(/subagent_client\.py)?)?/?$') {
          Deny "loops may not restore or rewrite fenced paths with git ('$s')."
        }
      }
    }
  }
}

# Agents may not rewrite the send gate, the voice rule, or the transport to get mail through.
# 10-27: all four file-writing tools, path normalized (.. and case via GetFullPath), as the S&T
# fence below already does. GetFullPath does NOT expand 8.3 short names, so an 8.3-shaped segment
# in a write path is denied outright (`bin/OUTBOU~1/AUTOSE~1.PY` would otherwise miss every name).
$opath = if ($in.tool_input.file_path) { $in.tool_input.file_path } else { $in.tool_input.notebook_path }
if ($tool -in @('Write', 'Edit', 'MultiEdit', 'NotebookEdit') -and $opath) {
  try { $n = ([System.IO.Path]::GetFullPath($opath) -replace '\\', '/') } catch { Deny "unresolvable path '$opath'." }
  if ($n -match '(^|/)[^/~]{1,6}~\d+(/|\.|$)') { Deny "loops may not write through an 8.3 short name ('$opath'); use the long path." }
  if ($n -match '(?i)bin/outbound/(send_gate|human_voice|send_cdp|send_gmail|auctus_autosend|autosend_daily|auctus_mail_triage)\.py$|bin/outbound/(gate\.config\.json|KILLSWITCH|install-autosend-task\.ps1|autosend-queue\.json)$') {
    Deny "write to the auto-send gate/transport '$path' is not permitted in the loop."
  }
}

# S&T auto-send (ultron 10-26 P1-1 + re-gate R-P1-1). Every file-writing tool, the path
# NORMALIZED (.. and case), and the written content scanned for the pin and the arm variable.
if ($tool -in @('Write', 'Edit', 'MultiEdit', 'NotebookEdit')) {
  $p2 = if ($in.tool_input.file_path) { $in.tool_input.file_path } else { $in.tool_input.notebook_path }
  if ($p2) {
    try { $full = [System.IO.Path]::GetFullPath($p2) } catch { Deny "unresolvable path '$p2'." }
    $f = ($full -replace '\\', '/').ToLowerInvariant()
    if ($f -match 'os/forge/st-autosend/|os/forge/audits/[^/]*st-?autosend[^/]*$|jarvis/st-autosend/') {
      Deny "write to the S&T auto-send gate, its audit pin, or its ledger '$p2' is not permitted in the loop."
    }
    if ($f -match 'bin/loops/guard\.ps1$|bin/loops/agent-loop\.ps1$|os/career/outreach/confirmed-claims\.json$') {
      Deny "write to '$p2' is not permitted in the loop."
    }
    # RG4-P1-1: the two launchers that wire this guard into spawned seats, and spawn.py's
    # in-process import (fleet.py runs inside spawn before the command is built).
    if ($f -match 'bin/agents/spawn\.py$|bin/agents/fleet\.py$|jarvis-voice/jarvis_voice/subagent_client\.py$') {
      Deny "write to the seat launcher '$p2' is not permitted in the loop (it wires guard.ps1 into spawned seats)."
    }
  }
  $blob = (@($in.tool_input.content, $in.tool_input.new_string, $in.tool_input.new_source) +
           @($in.tool_input.edits | ForEach-Object { $_.new_string })) -join "`n"
  if ($blob -match 'autosend-pin|ST_AUTO') { Deny "content carries the S&T audit pin or the arm variable." }
}

exit 0
