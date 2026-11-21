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

  Since 2026-11-20 (ultron RG5-P1-1) the PowerShell launchers do too: bin/agents/_runner.ps1
  (extro, hunter, pirate and the rest of the daily fleet), _autoresearch.ps1, _score.ps1,
  reel-nightly.ps1, wow-nightly.ps1, and every caller of bin/lib/usage-ledger.ps1
  Invoke-ClaudeLedgered (reflect, reflect-gt, eval-gate, optimize, clipping-watcher, judges).
  They build the argument with bin/loops/guard-settings.ps1 and refuse to launch without it.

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

# ---- RG5-P1-1 path helpers (ultron 2026-11-20) ------------------------------------------------
# One ordinary command can rewrite a fenced file without naming it (`cp -r payload/. bin/loops/`,
# `git -C bin checkout <rev> -- loops`). So the shell rules below read every token as a PATH:
# slashes and case folded, quotes and escapes dropped, `.`/`..` resolved, ~ and the home variables
# expanded, git-bash /c/ drives mapped, each segment cleaned the way Win32 cleans it (trailing dots
# and spaces dropped, a :stream suffix cut), and relative tokens joined to the hook cwd. A glob
# segment is matched against the fenced segments, so `bin/l*ps` and `**/_runner.ps1` reach a fence.
$script:GHome = (("$env:USERPROFILE") -replace '\\', '/').TrimEnd('/').ToLowerInvariant()
# guard.settings.json: agent-loop.ps1 writes the loop's --settings FILE into <project>/.loops/
# <agent>/<run>/, where the loop's own seat could rewrite it mid-run.
$script:GNameRe = '(^|/)(bin/loops|bin/agents|os/forge/st-autosend|os/forge/audits|os/career/outreach|jarvis-voice/jarvis_voice|\.claude)(/|$)|(^|/)bin/lib/(fleet-deny\.(ps1|json)|usage-ledger\.ps1|spend-guard\.ps1|neutral-cwd\.ps1)$|(^|/)guard\.settings\.json$'
# Command words that put the NEXT word in command position (`xargs cp`, `bash -c "cp ..."`,
# `find -exec cp`, `ForEach-Object { Copy-Item ... }`). Shell keywords count only at a segment start.
$script:GPrefixWords = @('xargs', 'sudo', 'env', 'nohup', 'exec', 'builtin', 'command', '-exec', '-execdir', '-ok',
                         '/c', '/k', '-c', '-command', 'foreach-object', '%', 'iex', 'invoke-expression', 'start-process', 'saps')
$script:GLeadWords = @('then', 'do', 'else', 'elif', 'time', 'if', 'while', 'until', '!')
$script:GWriteVerbs = @('cp', 'mv', 'rm', 'rmdir', 'ln', 'install', 'rsync', 'robocopy', 'xcopy', 'copy', 'move', 'del',
                        'erase', 'rd', 'ren', 'rename', 'mklink', 'junction', 'cpi', 'copy-item', 'mi', 'move-item', 'ri',
                        'remove-item', 'rni', 'rename-item', 'ni', 'new-item', 'tar', 'unzip', '7z', '7za', '7zr',
                        'expand-archive', 'ditto', 'scp', 'cpio', 'dd', 'patch')
$script:GCdVerbs = @('cd', 'pushd', 'chdir', 'sl', 'set-location', 'push-location')

function ConvertTo-GuardRel([string]$tok) {
  # The token's own text, cleaned: lower case, '/', ~ expanded, /c/ -> c:, Win32 segment
  # cleanup, `.` and `..` resolved as far as the token itself allows. No base is applied.
  $t = $tok -replace '\\', '/'
  if ($t -match '^/([a-zA-Z])(/.*)$') { $t = $Matches[1] + ':' + $Matches[2] }
  $t = [regex]::Replace($t, '^(?i)(~|\$home|\$env:userprofile|%userprofile%|\$\{env:userprofile\})(?=/|$)', { param($m) $script:GHome })
  $t = $t.ToLowerInvariant()
  $abs = $t -match '^[a-z]:(/|$)'
  $lead = $t.StartsWith('/')
  $parts = New-Object System.Collections.Generic.List[string]
  $first = $true
  foreach ($s in ($t -split '/')) {
    if ($first -and $abs) { $parts.Add($s.Substring(0, 2)); $first = $false; continue }
    $first = $false
    if ($s -ne '.' -and $s -ne '..') { $s = ($s -replace ':.*$', '').TrimEnd('.', ' ') }
    if ($s -eq '' -or $s -eq '.') { continue }
    if ($s -eq '..') {
      if ($parts.Count -gt 0 -and $parts[$parts.Count - 1] -ne '..' -and -not ($abs -and $parts.Count -eq 1)) { $parts.RemoveAt($parts.Count - 1) }
      elseif (-not $abs) { $parts.Add('..') }
      continue
    }
    $parts.Add($s)
  }
  $r = $parts -join '/'
  if ($lead -and -not $abs) { $r = '/' + $r }
  return $r
}

function ConvertTo-GuardSegs([string]$tok, [string]$base) {
  # Token -> absolute lower-case segments ('c:', 'users', ...), relative tokens joined to $base.
  # $null when the token can't be placed on this box (/tmp, /dev/null, a URL, no base).
  if ($tok -match '^(?i)[a-z][a-z0-9+.-]*://') { return $null }
  $r = ConvertTo-GuardRel $tok
  if ($r -match '^[a-z]:(/|$)') { $full = $r }
  elseif ($r.StartsWith('/')) { return $null }
  elseif ($base) { $full = if ($r) { "$base/$r" } else { $base } }
  else { return $null }
  $out = New-Object System.Collections.Generic.List[string]
  foreach ($s in ($full -split '/')) {
    if ($s -eq '' -or $s -eq '.') { continue }
    if ($s -eq '..') { if ($out.Count -gt 1) { $out.RemoveAt($out.Count - 1) }; continue }
    $out.Add($s)
  }
  # .claude/worktrees/<name> is a checkout Claude Code makes, not a settings layer.
  for ($i = 0; $i -lt $out.Count - 1; $i++) {
    if ($out[$i] -eq '.claude' -and $out[$i + 1] -eq 'worktrees') { $out[$i] = '_wt_' }
  }
  return ,($out.ToArray())
}

function Test-GuardName([string]$tok) {
  # Ultron's rule (a), by name: the cleaned token names a fenced directory or file anywhere in it
  # (bin/loops, JARVIS/bin/agents, x/../os/forge/audits, //?/c:/.../.claude).
  $r = (ConvertTo-GuardRel $tok) -replace '(^|/)\.claude/worktrees(/|$)', '${1}_wt_${2}'
  return ($r -match $script:GNameRe)
}

function Get-GuardReach($p, $f) {
  # 2 = pattern segments $p can name fence $f or a path under it; 1 = they can name a proper
  # ancestor of $f (only) ; 0 = neither. A literal segment must be equal; a glob segment
  # matches with -like; '**' spans any number of segments.
  $best = 0
  $todo = New-Object System.Collections.Stack
  $todo.Push(@(0, 0))
  $seen = @{}
  while ($todo.Count -gt 0) {
    $st = $todo.Pop(); $i = [int]$st[0]; $j = [int]$st[1]
    $key = "$i/$j"
    if ($seen.ContainsKey($key)) { continue }
    $seen[$key] = $true
    if ($j -ge $f.Count) { return 2 }
    if ($i -ge $p.Count) { $best = 1; continue }
    $s = $p[$i]
    if ($s -eq '**') { $todo.Push(@(($i + 1), $j)); $todo.Push(@($i, ($j + 1))); continue }
    $hit = $false
    if ($s -match '[*?\[]') { try { $hit = ($f[$j] -like $s) } catch { $hit = ($f[$j] -eq $s) } }
    else { $hit = ($f[$j] -eq $s) }
    if ($hit) { $todo.Push(@(($i + 1), ($j + 1))) }
  }
  return $best
}

function Get-GuardTokens([string]$seg) {
  # Path-reading tokens: quotes, backticks and carets dropped (the shell drops them too), split
  # on blanks and shell punctuation, a leading -Param: cut so -Path:bin/loops reads as a path.
  # A token holding a backslash is also read with it removed (bash: bin/lo\ops = bin/loops).
  $c = $seg -replace '[`^"'']', ''
  $toks = New-Object System.Collections.Generic.List[string]
  foreach ($t in ($c -split '[\s=<>|;&(),]+')) {
    if (-not $t) { continue }
    $t = $t -replace '^-{1,2}[A-Za-z][\w-]*:', ''
    if (-not $t) { continue }
    $toks.Add($t)
    if ($t.Contains('\')) { $toks.Add($t.Replace('\', '')) }
  }
  return ,($toks.ToArray())
}

function Split-GuardCommand([string]$s) {
  # Top-level segments of a command line, quote-aware: ; & | and newlines split only OUTSIDE
  # quotes, and a backtick or backslash right before a newline continues the line. Each segment
  # is @{ Text; Toks; Code }: Toks are its words with quotes stripped and adjacent pieces joined
  # (c""p -> cp, "my notes.txt" stays one token, ( and { become their own token); Code holds the
  # body of a quoted string that follows -c / -Command / /c / /k / iex / eval, an inner command
  # line that is checked like the outer one. Quoted prose (a -Task "..." text) is data, not words.
  # An unterminated quote fails closed: its body is also checked as an inner command line.
  $out = New-Object System.Collections.ArrayList
  $raw = New-Object System.Text.StringBuilder
  $tok = New-Object System.Text.StringBuilder
  $toks = New-Object System.Collections.Generic.List[string]
  $code = New-Object System.Collections.Generic.List[string]
  $qs = New-Object System.Text.StringBuilder
  $q = ''; $hasTok = $false; $qCode = $false
  $n = $s.Length; $i = 0
  while ($i -le $n) {
    $ch = if ($i -lt $n) { [string]$s[$i] } else { '' }
    $nx = if (($i + 1) -lt $n) { [string]$s[$i + 1] } else { '' }
    if ($q -and $i -lt $n) {
      if ($q -eq '"' -and ($ch -eq '\' -or $ch -eq '`') -and $nx -eq '"') {
        [void]$raw.Append($ch).Append($nx); [void]$tok.Append($nx); [void]$qs.Append($nx); $i += 2; continue
      }
      if ($ch -eq $q) {
        [void]$raw.Append($ch); $q = ''
        if ($qCode) { $code.Add($qs.ToString()) }
        $i++; continue
      }
      [void]$raw.Append($ch); [void]$tok.Append($ch); [void]$qs.Append($ch); $i++; continue
    }
    if ($q -and $i -ge $n) { $code.Add($qs.ToString()); $q = '' }
    $endTok = $false; $endSeg = $false; $own = ''
    if ($i -ge $n) { $endTok = $true; $endSeg = $true }
    elseif ($ch -eq '"' -or $ch -eq "'") {
      $q = $ch; [void]$qs.Clear(); [void]$raw.Append($ch)
      $qCode = ($tok.Length -eq 0 -and -not $hasTok -and $toks.Count -gt 0 -and
                $toks[$toks.Count - 1] -match '^(?i)(-c|-command|/c|/k|iex|invoke-expression|eval)$')
      $hasTok = $true; $i++; continue
    }
    elseif (($ch -eq '`' -or $ch -eq '\') -and ($nx -eq "`n" -or $nx -eq "`r")) {
      $i += 2; if ($nx -eq "`r" -and $i -lt $n -and [string]$s[$i] -eq "`n") { $i++ }
      $endTok = $true; [void]$raw.Append(' ')
    }
    elseif ($ch -match '^[;&|\r\n]$') { $endTok = $true; $endSeg = $true; $i++ }
    elseif ($ch -match '^\s$') { $endTok = $true; [void]$raw.Append($ch); $i++ }
    elseif ($ch -match '^[(){}<>]$') { $endTok = $true; [void]$raw.Append($ch); if ($ch -eq '(' -or $ch -eq '{') { $own = $ch }; $i++ }
    else { [void]$raw.Append($ch); [void]$tok.Append($ch); $hasTok = $true; $i++; continue }
    if ($endTok -and $hasTok) { $toks.Add($tok.ToString()); [void]$tok.Clear(); $hasTok = $false }
    if ($own) { $toks.Add($own) }
    if ($endSeg) {
      if ($raw.ToString().Trim() -or $code.Count) {
        [void]$out.Add(@{ Text = $raw.ToString(); Toks = $toks.ToArray(); Code = $code.ToArray() })
      }
      [void]$raw.Clear(); $toks = New-Object System.Collections.Generic.List[string]
      $code = New-Object System.Collections.Generic.List[string]
      if ($i -ge $n) { break }
    }
  }
  return ,($out.ToArray())
}

function Get-GuardWords($toks) {
  # Command-position words of one segment, lower case, .exe cut. VAR=value prefixes are skipped;
  # ( and { put the next word in command position again.
  $words = New-Object System.Collections.Generic.List[string]
  $expect = $true; $lead = $true
  foreach ($t in $toks) {
    if ($t -eq '(' -or $t -eq '{') { $expect = $true; continue }
    $b = ($t -replace '(?i)\.exe$', '').ToLowerInvariant()
    if ($expect) {
      if ($b -match '^[a-z_]\w*=') { continue }
      $words.Add($b)
      $expect = ($script:GPrefixWords -contains $b) -or ($lead -and ($script:GLeadWords -contains $b))
      $lead = $false
      continue
    }
    if ($script:GPrefixWords -contains $b) { $expect = $true }
  }
  return ,($words.ToArray())
}

function Get-GuardExtract($toks, $words) {
  # Ultron's rule (c): archive extraction and patch rewrite whole trees by content, not by name.
  foreach ($w in $words) {
    if ($w -in @('patch', 'unzip', 'expand-archive', 'bsdtar', 'expand', 'cabextract', 'unrar')) { return $w }
  }
  $toks = @($toks | Where-Object { $_ -ne '(' -and $_ -ne '{' })
  for ($i = 0; $i -lt $toks.Count; $i++) {
    $b = ($toks[$i] -replace '(?i)\.exe$', '').ToLowerInvariant()
    if ($b -in @('7z', '7za', '7zr') -and ($i + 1) -lt $toks.Count -and $toks[$i + 1] -match '^(x|e)$') { return "$b $($toks[$i + 1])" }
    if ($b -eq 'tar' -or $b -eq 'gtar') {
      for ($k = $i + 1; $k -lt $toks.Count; $k++) {
        $a = $toks[$k]
        if ($a -match '^(?i)--(extract|get)\b' -or $a -cmatch '^-[a-wyzA-Z]*x[a-zA-Z]*$' -or (($k -eq $i + 1) -and $a -cmatch '^[a-wyzA-Z]*x[a-zA-Z]*$')) { return "tar $a" }
      }
    }
    if ($b -match '^(py|python3?)$') {
      for ($k = $i + 1; $k -lt ($toks.Count - 1); $k++) {
        if ($toks[$k] -eq '-m' -and $toks[$k + 1] -match '^(?i)(zipfile|tarfile)$') { return "python -m $($toks[$k + 1])" }
      }
    }
  }
  return $null
}

$script:GRepoSegs = ConvertTo-GuardSegs ((Split-Path (Split-Path $PSScriptRoot -Parent) -Parent)) 'c:'
$script:GRepoJ = $script:GRepoSegs -join '/'
$script:GFences = @()
foreach ($rel in @('bin/loops', 'bin/agents', 'os/forge/st-autosend', 'os/forge/audits', 'os/career/outreach',
                   'jarvis-voice/jarvis_voice', '.claude', 'bin/lib/fleet-deny.ps1', 'bin/lib/fleet-deny.json',
                   'bin/lib/usage-ledger.ps1', 'bin/lib/spend-guard.ps1', 'bin/lib/neutral-cwd.ps1')) {
  $script:GFences += ,(ConvertTo-GuardSegs $rel $script:GRepoJ)
}
$script:GFences += ,(ConvertTo-GuardSegs '.claude' $script:GHome)

function Test-FleetRunForm([string]$seg, [string]$base) {
  # Exact run forms the daily fleet's prompt templates (bin/agents/prompts) tell a seat to use:
  # dot-source the bus helper (chairman, rolls, maybach, vision); extro's outreach scorer, `score`
  # only; bmw's nightly vertical pick. Running a fenced script is not writing it.
  $forms = @(
    @('^\s*\.\s+(?<p>\S+)\s*$', 'bin/agents/_message.ps1'),
    @('^\s*(py|python3?)(\s+-[3IB])*\s+(?<p>\S+)\s+score(\s+--stdin|\s+--level\s+[\w-]+)*(\s*<<-?\s*[''"]?\w+[''"]?|\s*<\s*[^\s<>|;&]+)?(\s+2>)?\s*$', 'os/career/outreach/cli.py'),
    @('^\s*(py|python3?)(\s+-[3IB])*\s+(?<p>\S+)(\s+--all|\s+--date\s+\d{4}-\d{2}-\d{2})?(\s+2>)?\s*$', 'bin/loops/nightly-vertical.py')
  )
  foreach ($fm in $forms) {
    if ($seg -notmatch $fm[0]) { continue }
    $ps = ConvertTo-GuardSegs ($Matches['p'].Trim('"', "'")) $base
    if ($ps -and (($ps -join '/') -eq ($script:GRepoJ + '/' + $fm[1]))) { return $true }
  }
  return $false
}

# Words that run ANOTHER command from their arguments: in such a segment any write verb counts.
$script:GRunnerWords = @('xargs', 'sudo', 'env', 'nohup', 'exec', 'builtin', 'command', 'start-process', 'saps', 'find',
                         'forfiles', 'parallel', 'timeout', 'watch', 'nice', 'runas', 'start', 'call', 'wsl')

function Test-GuardSegments($items, $bases, [string]$baseJ, [bool]$inRepoX, [int]$depth, $state) {
  # Rules (a) and (c) of RG5-P1-1 over the quote-aware segments of one command line; quoted
  # inner command lines (bash -c "...", powershell -Command "...") are checked the same way.
  if ($depth -gt 4) { Deny "loops may not nest inner command lines this deep; the guard can't check them." }
  foreach ($it in $items) {
    $seg = [string]$it.Text
    $toks = @($it.Toks)
    $codes = @($it.Code)
    if ($codes.Count -eq 0 -and $seg.Trim() -and (Test-FleetRunForm $seg.Trim() $baseJ)) { continue }
    $words = Get-GuardWords $toks          # NOT @(...): the function returns ,$array (one object)
    $low = @($toks | ForEach-Object { ($_ -replace '(?i)\.exe$', '').ToLowerInvariant() })
    $writeSeg = $false
    foreach ($w in $words) { if ($script:GWriteVerbs -contains $w) { $writeSeg = $true } }
    $runner = $false
    foreach ($w in $words) { if ($script:GRunnerWords -contains $w) { $runner = $true } }
    if ($low -contains '-exec' -or $low -contains '-execdir' -or $low -contains '-ok') { $runner = $true }
    if ($runner) {
      foreach ($t in $low) { if ($script:GWriteVerbs -contains $t) { $writeSeg = $true } }
      if ($words -contains 'find' -and $low -contains '-delete') { $writeSeg = $true }
    }
    if ($seg -match '(?i)\bgit\b.*\s(mv|rm|clean)(\s|$)') { $writeSeg = $true }
    if ($inRepoX) {
      $ex = Get-GuardExtract $toks $words
      if ($ex) { Deny "loops may not extract an archive or apply a patch in this repo ('$ex'): it rewrites files without naming them." }
    }
    # A cd (in command position) moves the base every later relative token is read against.
    $cdAt = -1
    for ($k = 0; $k -lt $low.Count; $k++) {
      if (($script:GCdVerbs -contains $low[$k]) -and ($words -contains $low[$k])) { $cdAt = $k; break }
    }
    if ($cdAt -ge 0) {
      $tgt = $null
      for ($k = $cdAt + 1; $k -lt $toks.Count; $k++) {
        $t = $toks[$k]
        if ($t -match '^-' -or $t -eq '(' -or $t -eq '{') { continue }
        $tgt = $t; break
      }
      if (-not $tgt) { $tgt = '~' }
      if ($tgt -match '[$%]' -and $tgt -notmatch '^(?i)(\$home|\$env:userprofile|%userprofile%)([\\/]|$)') { Deny "loops may not cd to a computed path ('$tgt')." }
      $ts = ConvertTo-GuardSegs $tgt $bases[$bases.Count - 1]
      if (-not $ts) { $state.LostBase = $true }
      else {
        $tj = $ts -join '/'
        foreach ($fz in $script:GFences) {
          $r = Get-GuardReach $ts $fz
          if ($r -eq 2 -or ($r -eq 1 -and $tj -ne $script:GRepoJ)) { Deny "loops may not cd into, or above, a directory that holds fenced code ('$tgt')." }
        }
        $bases.Add($tj)
      }
    }
    # (a) by NAME: every token of the segment, the text of quoted strings included.
    foreach ($t in (Get-GuardTokens $seg)) {
      if (Test-GuardName $t) { Deny "loops may not name a fenced directory from the shell ('$t'); read files with the Read tool." }
    }
    # (a) by PLACE: the segment's own words (a quoted path stays one path), split on = and , .
    $ptoks = New-Object System.Collections.Generic.List[string]
    foreach ($t in $toks) {
      if ($t -eq '(' -or $t -eq '{') { continue }
      foreach ($u in ($t -split '[=,]')) {
        $u = $u -replace '^-{1,2}[A-Za-z][\w-]*:', ''
        if (-not $u) { continue }
        $ptoks.Add($u)
        if ($u.Contains('\')) { $ptoks.Add($u.Replace('\', '')) }
      }
    }
    foreach ($t in $ptoks) {
      if ($writeSeg -and ((ConvertTo-GuardRel $t) -match '(^|/)__pycache__(/|$)')) { Deny "loops may not copy, move or delete into a __pycache__ ('$t'): cached bytecode runs instead of the source a pin hashed." }
      if ($state.LostBase -and $t.Contains('..')) { Deny "loops may not use a '..' path after a cd the guard can't place ('$t')." }
      $place = $writeSeg -or ($t -match '[*?\[]') -or $t.Contains('..') -or ($bases.Count -gt 1) -or
               ($baseJ -ne $script:GRepoJ) -or ($t -match '^(?i)([a-z]:|[\\/]|~|\$home|\$env:|%userprofile%)')
      if (-not $place) { continue }
      foreach ($b in $bases) {
        $ps = ConvertTo-GuardSegs $t $b
        if (-not $ps) { continue }
        foreach ($fz in $script:GFences) {
          $r = Get-GuardReach $ps $fz
          if ($r -eq 2) { Deny "loops may not name a fenced directory from the shell ('$t')." }
          if ($r -eq 1 -and $writeSeg) { Deny "loops may not copy, move, delete, link or extract onto a directory that holds fenced code ('$t')." }
        }
      }
    }
    foreach ($c in $codes) { Test-GuardSegments (Split-GuardCommand $c) $bases $baseJ $inRepoX ($depth + 1) $state }
  }
}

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
            ($cmd -match '(?i)JARVIS|\bgit\s+-C\b|--git-dir|--work-tree|\bGIT_(DIR|WORK_TREE|INDEX_FILE|COMMON_DIR)\b|core\.worktree')
  # Re-gate 3 V17: check EVERY ;/&/|/newline segment. Only the first `--` used to be read, so
  # `git checkout x -- README.md; git checkout HEAD~40 -- bin/loops` passed.
  # Re-gate 5 RG5-P1-1 (b): `archive` and `sparse-checkout` join the verbs (`git archive <rev>
  # bin/loops | tar -x`; sparse-checkout drops files from the tree), and a tree-writing git may not
  # move its own root: no -C, --git-dir, --work-tree, core.worktree or GIT_DIR-style variable, and
  # no cd/pushd/Set-Location/sl earlier in the command (`git -C bin checkout <rev> -- loops`,
  # `cd bin && git checkout <rev> -- agents`). The pathspec rules below read paths from the root.
  if ($inRepo) {
    $cdSeen = $false
    foreach ($gseg in ($cmd -split '[;&|\r\n]+')) {
      $priorCd = $cdSeen
      if ($gseg -match '(?i)^[\s({]*(cd|pushd|chdir|sl|set-location|push-location)(\s|$)') { $cdSeen = $true }
      if ($gseg -notmatch '\bgit\b.*?\s(checkout|switch|restore|reset|stash|apply|am|cherry-pick|revert|merge|rebase|pull|read-tree|checkout-index|update-index|archive|sparse-checkout)\b') { continue }
      if ($gseg -cmatch '\s-C(\s|\S)' -or $gseg -match '(?i)--git-dir|--work-tree|core\.worktree') {
        Deny "loops may not run tree-writing git with -C, --git-dir, --work-tree or core.worktree ('$($gseg.Trim())')."
      }
      if ($cmd -match '(?i)\bGIT_(DIR|WORK_TREE|INDEX_FILE|COMMON_DIR|OBJECT_DIRECTORY)\b') {
        Deny "loops may not run tree-writing git with a GIT_DIR / GIT_WORK_TREE style variable in the command."
      }
      if ($priorCd) { Deny "loops may not run tree-writing git after a cd/pushd/Set-Location in the same command." }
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
  # Re-gate 5 RG5-P1-1 (ultron 2026-11-20): rewrites that never NAME a fenced file. 13 of 13 of
  # ultron's probe rows passed every rule above: `git archive <rev> bin/loops | tar -x`,
  # `cp -r payload/. bin/loops/`, `Copy-Item payload\* bin\loops -Force`, `git diff HEAD <rev> --
  # bin/agents | patch -p1`, `git -C jarvis-voice checkout <rev> -- jarvis_voice`. The hook reads
  # this file from disk on every call, so one of them switched the guard off for every seat after.
  #   (a) a token that names a fenced directory or file is denied (Test-GuardName, plus the
  #       placed path for relative, glob, `..` and absolute tokens); a copy/move/delete/link/extract
  #       verb may not target an ANCESTOR of one (`cp -r payload/. bin/`); a cd may not enter one or
  #       climb above one; the hook cwd may not sit inside one.
  #   (b) is in the git loop above. (c) no archive extraction or patch in this repo.
  # Exceptions: the whole-command forms above ($roOk, $spawnOk) and Test-FleetRunForm's exact
  # fleet run forms. RESIDUE (ultron, not closed here): a seat that WRITES a script and runs it,
  # or builds a path at runtime (`$d='bin/lo'; cp -r p/. "${d}ops"`), gets past every text rule.
  # That is the M fix, a separate low-privilege Windows user for unattended agents.
  if (-not ($roOk -or $spawnOk)) {
    try {
      $baseJ = $script:GRepoJ
      if ($cwd) { $bs = ConvertTo-GuardSegs $cwd ''; if ($bs) { $baseJ = $bs -join '/' } }
      $baseSegs = ConvertTo-GuardSegs $baseJ ''
      foreach ($fz in $script:GFences) {
        if ((Get-GuardReach $baseSegs $fz) -eq 2) { Deny "loops may not run shell commands with the cwd inside a fenced directory ('$cwd')." }
      }
      $bases = New-Object System.Collections.Generic.List[string]
      $bases.Add($baseJ)
      $gstate = @{ LostBase = $false }
      Test-GuardSegments (Split-GuardCommand $cmd) $bases $baseJ ([bool]$inRepo) 0 $gstate
    } catch {
      # Fail CLOSED: an error in a deny rule must never turn into an allow.
      Deny "guard error while checking the command ($($_.Exception.Message))."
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
    # RG5-P1-1 (2026-11-20): every launcher that wires this guard in (all of bin/loops, and the
    # code, prompt templates and bytecode cache of bin/agents: _runner.ps1, registry.ps1 which it
    # dot-sources, spawn's imports; data such as tiers.json stays writable), the libs launchers
    # dot-source before the guard argument is built (a lib that defines a `claude` function would
    # unwire it), the settings layers that can switch hooks off (repo .claude, ~/.claude; T3:
    # disableAllHooks in .claude/settings.local.json does), and any __pycache__ (a planted .pyc
    # with the source's mtime and size runs INSTEAD of the source a pin hashed). Claude Code's own
    # worktrees and ~/.claude/projects (per-project memory) stay writable. A UNC or device path
    # (\\?\, \\host\c$) is refused outright, because it would step around the anchored match.
    if ($f.StartsWith('//')) { Deny "loops may not write through a UNC or device path ('$p2')." }
    $rw = [regex]::Escape($script:GRepoJ)
    $hw = [regex]::Escape($script:GHome)
    if ($f -match ('^' + $rw + '/(bin/loops/|bin/agents/([^/]+\.(ps1|psm1|psd1|py|pyw|cmd|bat)$|prompts/|__pycache__/)|bin/lib/(fleet-deny\.(ps1|json)|usage-ledger\.ps1|spend-guard\.ps1|neutral-cwd\.ps1)$|\.claude/(?!worktrees/))') -or
        $f -match ('^' + $hw + '/\.claude/(?!projects/)') -or $f -match '(^|/)__pycache__/' -or
        $f -match '/guard\.settings\.json$') {
      Deny "write to '$p2' is not permitted in the loop (a guard launcher, a lib it loads before the guard, or a settings layer)."
    }
  }
  $blob = (@($in.tool_input.content, $in.tool_input.new_string, $in.tool_input.new_source) +
           @($in.tool_input.edits | ForEach-Object { $_.new_string })) -join "`n"
  if ($blob -match 'autosend-pin|ST_AUTO') { Deny "content carries the S&T audit pin or the arm variable." }
}

exit 0
