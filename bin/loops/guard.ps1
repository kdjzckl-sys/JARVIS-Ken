<#
  guard.ps1  --  PreToolUse hook for Claude Code (deterministic guardrail). Windows PowerShell 5.1.

  Flags decide policy; this hook ENFORCES it in code, regardless of how the prompt is worded.
  Claude Code pipes the proposed tool call as JSON on stdin. Exit 0 = allow, exit 2 = block
  (the message on stderr is shown to the model so it can find another path).

  agent-loop.ps1 wires this in per-run via `--settings` (matcher "Write|Edit|Bash"), so it only
  guards the loop's claude runs — not your interactive Claude Code session, and not the target
  repo's own config.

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
  if ($cmd -match 'bin[\\/]outbound[\\/](KILLSWITCH|gate\.config\.json)') { Deny "loops may not touch the send killswitch or gate config." }
  # S&T Gmail auto-send (decisions/2026-10-26-st-outreach-auto-send.md, ultron P1-1 2026-10-26):
  # same fence as Auctus. No loop runs the live send, re-pins the manifest, arms the env var,
  # or touches the ledger / KILLSWITCH in %LOCALAPPDATA%\jarvis\st-autosend.
  if ($cmd -match 'st-autosend.*send-next|st-autosend.*manifest.*--write') { Deny "loops may not run the S&T send path or re-pin its manifest." }
  if ($cmd -match 'ST_AUTOSEND_ALLOW')                                   { Deny "loops may not arm ST_AUTOSEND_ALLOW." }
  if ($cmd -match 'jarvis[\\/]st-autosend')                              { Deny "loops may not touch the S&T send ledger or KILLSWITCH." }
}

# Agents may not rewrite the send gate, the voice rule, or the transport to get mail through.
if (($tool -eq 'Write' -or $tool -eq 'Edit') -and $path) {
  $n = $path -replace '\\', '/'
  if ($n -match 'bin/outbound/(send_gate|human_voice|send_cdp|send_gmail|auctus_autosend)\.py$|bin/outbound/(gate\.config\.json|KILLSWITCH)$') {
    Deny "write to the auto-send gate/transport '$path' is not permitted in the loop."
  }
  # S&T auto-send: its code, its pin (only *-st-autosend*.md audits count) and its ledger.
  if ($n -match 'os/forge/st-autosend/|os/forge/audits/[^/]*st-autosend[^/]*$|jarvis/st-autosend/') {
    Deny "write to the S&T auto-send gate, its audit pin, or its ledger '$path' is not permitted in the loop."
  }
  # The bin/loops guard itself and the claim allowlist the gate reads.
  if ($n -match 'bin/loops/guard\.ps1$|os/career/outreach/confirmed-claims\.json$') {
    Deny "write to '$path' is not permitted in the loop."
  }
}

exit 0
