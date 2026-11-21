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
# RG6-P3-2 (ultron 2026-11-20): unreadable hook input BLOCKS. It used to allow (exit 0).
try { $in = $raw | ConvertFrom-Json } catch { [Console]::Error.WriteLine("BLOCKED by guard.ps1: the hook input was not readable JSON (fail closed)."); exit 2 }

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
$script:GHomeRepl = $script:GHome.Replace('$', '$$')
$script:GAppDataRepl = ($script:GHome + '/appdata/roaming').Replace('$', '$$')
$script:GLocalAppDataRepl = ($script:GHome + '/appdata/local').Replace('$', '$$')
# guard.settings.json: agent-loop.ps1 writes the loop's --settings FILE into <project>/.loops/
# <agent>/<run>/, where the loop's own seat could rewrite it mid-run.
$script:GNameRe = '(^|/)(bin/loops|bin/agents|os/forge/st-autosend|os/forge/audits|os/career/outreach|jarvis-voice/jarvis_voice|\.claude)(/|$)|(^|/)bin/lib/(fleet-deny\.(ps1|json)|usage-ledger\.ps1|spend-guard\.ps1|neutral-cwd\.ps1)$|(^|/)guard\.settings\.json$|(^|/)browser-use-agent/\.venv(/|$)|(^|/)appdata/roaming/uv/python(/|$)|(^|/)\.gitconfig$|(^|/)\.config/git(/|$)|(^|/)uv/python(/|$)|(^|/)cpython-3\.\d+[^/]*-windows-[^/]*(/|$)'
# Command words that put the NEXT word in command position (`xargs cp`, `bash -c "cp ..."`,
# `find -exec cp`, `ForEach-Object { Copy-Item ... }`). Shell keywords count only at a segment start.
$script:GPrefixWords = @('xargs', 'sudo', 'env', 'nohup', 'exec', 'builtin', 'command', '-exec', '-execdir', '-ok',
                         '/c', '/k', '-c', '-command', 'foreach-object', '%', 'iex', 'invoke-expression', 'start-process', 'saps')
$script:GLeadWords = @('then', 'do', 'else', 'elif', 'time', 'if', 'while', 'until', '!')
$script:GWriteVerbs = @('cp', 'mv', 'rm', 'rmdir', 'ln', 'install', 'rsync', 'robocopy', 'xcopy', 'copy', 'move', 'del',
                        'erase', 'rd', 'ren', 'rename', 'mklink', 'junction', 'cpi', 'copy-item', 'mi', 'move-item', 'ri',
                        'remove-item', 'rni', 'rename-item', 'ni', 'new-item', 'tar', 'unzip', '7z', '7za', '7zr',
                        'expand-archive', 'ditto', 'scp', 'cpio', 'dd', 'patch',
                        # RG7-P1-2 (a): the file writers that are not copy verbs
                        'tee', 'tee-object', 'set-content', 'add-content', 'out-file', 'mkdir', 'md')
# RG7-P1-2 (a): the gate dirs the sender imports may be NAMED only by a run or read command
# (`py -3 bin/network/linkedin_graph.py`, `cat bin/slop/score.py`). Any other word that reaches one
# (Set-Content, tee, sed w, mkdir, `>|`, `git log --output`) is refused, whatever the verb list says.
$script:GGateRe = '(^|/)(bin/(outbound|slop|career|network)|os/career/connect|\.git)(/|$)'
# RG8-P2-3: no powershell/pwsh/node (inline code), no less/more (LESSOPEN runs a program).
$script:GRunRead = @('py', 'python', 'python3', '.', 'cat', 'type', 'get-content', 'gc', 'head',
                     'tail', 'grep', 'egrep', 'rg', 'findstr', 'select-string', 'sls', 'ls', 'dir', 'get-childitem', 'gci',
                     'wc', 'test-path', 'get-item', 'gi', 'get-filehash', 'sha256sum', 'md5sum', 'file',
                     'stat', 'echo', 'write-host', 'write-output', 'git')
$script:GCdVerbs = @('cd', 'pushd', 'chdir', 'sl', 'set-location', 'push-location')

function ConvertTo-GuardRel([string]$tok) {
  # The token's own text, cleaned: lower case, '/', ~ expanded, /c/ -> c:, Win32 segment
  # cleanup, `.` and `..` resolved as far as the token itself allows. No base is applied.
  $t = $tok -replace '\\', '/'
  if ($t -match '^/([a-zA-Z])(/.*)$') { $t = $Matches[1] + ':' + $Matches[2] }
  # -replace with a pre-escaped home, NOT [regex]::Replace with a scriptblock evaluator: that cost
  # ~45 ms a call on PS 5.1 and ran for every token (measured 2026-11-20).
  if ($t.StartsWith('~') -or $t.StartsWith('$') -or $t.StartsWith('%')) {
    $t = $t -replace '^(?i)(~|\$home|\$env:userprofile|%userprofile%|\$\{env:userprofile\}|\$userprofile|\$\{userprofile\}|\$\{home\})(?=/|$)', $script:GHomeRepl
    # RG8-P2-1: the uv base was reachable as $APPDATA/..., $env:APPDATA/..., %APPDATA%/... .
    $t = $t -replace '^(?i)(\$env:appdata|\$\{env:appdata\}|\$appdata|\$\{appdata\}|%appdata%)(?=/|$)', $script:GAppDataRepl
    $t = $t -replace '^(?i)(\$env:localappdata|\$\{env:localappdata\}|\$localappdata|\$\{localappdata\}|%localappdata%)(?=/|$)', $script:GLocalAppDataRepl
  }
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

$script:GSepChars = ";&|`r`n"
function Split-GuardCommand([string]$s, [string]$shell) {
  # Top-level segments of one command line, read with the QUOTING RULES OF ONE SHELL (RG6-P1-1 #3):
  #   bash: '...' is literal; inside "..." a backslash escapes only \ " $ ` and a newline; outside
  #         quotes a backslash escapes the next character; backslash-newline continues the line.
  #   ps:   '...' with '' as a literal quote; inside "..." a backtick escapes and "" is a literal
  #         quote; outside quotes a backtick escapes; backtick-newline continues; \ is literal.
  # The caller checks the command under BOTH models, so text that one shell reads as a quoted
  # string and the other as a command (`echo "a\" ; cp ...`) is checked as a command either way.
  # ; & | and newlines split only outside quotes. Each segment is
  #   @{ Text; Toks; Data; Code; Viol }
  # Toks: words, quotes and escapes resolved (c""p -> cp). Data[i]: token i holds whitespace that
  # came from inside quotes, i.e. prose such as a -Task "..." text, not a word. ( ) < > (and { }
  # in PowerShell, or a standalone { } in bash) are their own tokens. Code: the body of a quoted
  # string after -c / -Command / /c / /k / iex / eval, or after <<<, an inner command line.
  # Viol: bash syntax the guard can't place, seen unquoted: $'...', ~+ / ~-, {a,b} / {a..b}, [! [^ [[:.
  # An unterminated quote fails closed: its body is also checked as an inner command line.
  $out = New-Object System.Collections.ArrayList
  $raw = New-Object System.Text.StringBuilder
  $tok = New-Object System.Text.StringBuilder
  $toks = New-Object System.Collections.Generic.List[string]
  $data = New-Object System.Collections.Generic.List[bool]
  $code = New-Object System.Collections.Generic.List[string]
  $viol = New-Object System.Collections.Generic.List[string]
  $qs = New-Object System.Text.StringBuilder
  $bash = ($shell -eq 'bash')
  $q = ''; $hasTok = $false; $qCode = $false; $tokWS = $false; $tokBrace = $false
  $n = $s.Length; $i = 0
  while ($true) {
    $ch = if ($i -lt $n) { [string]$s[$i] } else { '' }
    $nx = if (($i + 1) -lt $n) { [string]$s[$i + 1] } else { '' }
    if ($q -and $i -lt $n) {
      if ($q -eq '"') {
        if ($bash -and $ch -eq '\' -and ($nx -eq '\' -or $nx -eq '"' -or $nx -eq '$' -or $nx -eq '`' -or $nx -eq "`n")) {
          [void]$raw.Append($ch).Append($nx)
          if ($nx -ne "`n") { [void]$tok.Append($nx); [void]$qs.Append($nx) }
          $i += 2; continue
        }
        if ((-not $bash) -and $ch -eq '`' -and $nx) {
          [void]$raw.Append($ch).Append($nx); [void]$tok.Append($nx); [void]$qs.Append($nx); $i += 2; continue
        }
        if ((-not $bash) -and $ch -eq '"' -and $nx -eq '"') {
          [void]$raw.Append('""'); [void]$tok.Append('"'); [void]$qs.Append('"'); $i += 2; continue
        }
      } elseif ((-not $bash) -and $ch -eq "'" -and $nx -eq "'") {
        [void]$raw.Append("''"); [void]$tok.Append("'"); [void]$qs.Append("'"); $i += 2; continue
      }
      if ($ch -eq $q) {
        [void]$raw.Append($ch); $q = ''
        if ($qCode) { $code.Add($qs.ToString()) }
        $i++; continue
      }
      if ([char]::IsWhiteSpace($ch[0])) { $tokWS = $true }
      [void]$raw.Append($ch); [void]$tok.Append($ch); [void]$qs.Append($ch); $i++; continue
    }
    if ($q -and $i -ge $n) { $code.Add($qs.ToString()); $q = '' }
    $endTok = $false; $endSeg = $false; $own = ''
    if ($i -ge $n) { $endTok = $true; $endSeg = $true }
    elseif ($ch -eq '"' -or $ch -eq "'") {
      $q = $ch; [void]$qs.Clear(); [void]$raw.Append($ch)
      $last3 = ''
      if ($toks.Count -ge 3) { $last3 = $toks[$toks.Count - 3] + $toks[$toks.Count - 2] + $toks[$toks.Count - 1] }
      $qCode = ($tok.Length -eq 0 -and -not $hasTok -and ($last3 -eq '<<<' -or
                ($toks.Count -gt 0 -and $toks[$toks.Count - 1] -match '^(?i)(-c|-command|/c|/k|iex|invoke-expression|eval)$')))
      $hasTok = $true; $i++; continue
    }
    elseif ((($bash -and $ch -eq '\') -or ((-not $bash) -and $ch -eq '`')) -and ($nx -eq "`n" -or $nx -eq "`r")) {
      $i += 2; if ($nx -eq "`r" -and $i -lt $n -and [string]$s[$i] -eq "`n") { $i++ }
      $endTok = $true; [void]$raw.Append(' ')
    }
    elseif ($bash -and $ch -eq '\' -and $nx) {
      [void]$raw.Append($ch).Append($nx); [void]$tok.Append($nx); $hasTok = $true; $i += 2; continue
    }
    elseif ((-not $bash) -and $ch -eq '`' -and $nx) {
      [void]$raw.Append($ch).Append($nx); [void]$tok.Append($nx); $hasTok = $true; $i += 2; continue
    }
    elseif ($script:GSepChars.IndexOf($ch) -ge 0) { $endTok = $true; $endSeg = $true; $i++ }
    elseif ([char]::IsWhiteSpace($ch[0])) { $endTok = $true; [void]$raw.Append($ch); $i++ }
    elseif ('()<>'.IndexOf($ch) -ge 0 -or ((-not $bash) -and '{}'.IndexOf($ch) -ge 0) -or
            ($bash -and '{}'.IndexOf($ch) -ge 0 -and $tok.Length -eq 0 -and -not $hasTok -and ($nx -eq '' -or $nx -eq ';' -or [char]::IsWhiteSpace($nx[0])))) {
      $endTok = $true; [void]$raw.Append($ch); $own = $ch; $i++
    }
    else {
      if ($bash) {
        if ($ch -eq '$' -and $nx -eq "'") { $viol.Add("ANSI-C quoting `$'...'") }
        if ($ch -eq '{') { $tokBrace = $true }
        if ($ch -eq '[' -and ($nx -eq '!' -or $nx -eq '^' -or $nx -eq ':' -or ($nx -eq '[' -and ($i + 2) -lt $n -and [string]$s[$i + 2] -eq ':'))) { $viol.Add('a glob class ([! [^ [[:)') }
        if ($ch -eq '~' -and $tok.Length -eq 0 -and -not $hasTok -and ($nx -eq '+' -or $nx -eq '-')) { $viol.Add('~+ / ~-') }
      }
      [void]$raw.Append($ch); [void]$tok.Append($ch); $hasTok = $true; $i++; continue
    }
    if ($endTok -and $hasTok) {
      $t = $tok.ToString()
      if ($tokBrace -and ($t.Contains(',') -or $t.Contains('..'))) { $viol.Add("brace expansion ($t)") }
      $toks.Add($t); $data.Add($tokWS)
      [void]$tok.Clear(); $hasTok = $false; $tokWS = $false; $tokBrace = $false
    }
    if ($own) { $toks.Add($own); $data.Add($false) }
    if ($endSeg) {
      if ($raw.ToString().Trim() -or $code.Count -or $viol.Count) {
        [void]$out.Add(@{ Text = $raw.ToString(); Toks = $toks.ToArray(); Data = $data.ToArray(); Code = $code.ToArray(); Viol = $viol.ToArray() })
      }
      [void]$raw.Clear()
      $toks = New-Object System.Collections.Generic.List[string]
      $data = New-Object System.Collections.Generic.List[bool]
      $code = New-Object System.Collections.Generic.List[string]
      $viol = New-Object System.Collections.Generic.List[string]
      if ($i -ge $n) { break }
    }
  }
  return ,($out.ToArray())
}

function Get-GuardWords($toks) {
  # Command-position words of one segment, lower case, .exe cut. VAR=value prefixes are skipped;
  # ( and { put the next word in command position again. Used for cd only: write verbs, git and
  # extraction are read ANYWHERE among the unquoted words (RG6-P1-1 #2), not by position.
  $words = New-Object System.Collections.Generic.List[string]
  $expect = $true; $lead = $true
  foreach ($t in $toks) {
    if ($t -eq '(' -or $t -eq '{') { $expect = $true; continue }
    if ($t -eq ')' -or $t -eq '}' -or $t -eq '<' -or $t -eq '>') { continue }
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

function Get-GuardExtract($toks, $bare) {
  # Ultron's rule (c): archive extraction and patch rewrite whole trees by content, not by name.
  # $bare: each token's basename, lower case, .exe cut ('' for prose). Read anywhere in the segment.
  for ($i = 0; $i -lt $bare.Count; $i++) {
    $b = $bare[$i]
    if (-not $b) { continue }
    if ($b -in @('unzip', 'expand-archive', 'bsdtar', 'cabextract', 'unrar')) { return $b }
    if ($b -eq 'patch' -and -not ($i -gt 0 -and $bare[$i - 1] -in @('version', 'bump', '--bump'))) { return 'patch' }
    if ($b -in @('7z', '7za', '7zr') -and ($i + 1) -lt $bare.Count -and $bare[$i + 1] -match '^(x|e)$') { return "$b $($bare[$i + 1])" }
    if ($b -eq 'tar' -or $b -eq 'gtar') {
      for ($k = $i + 1; $k -lt $toks.Count; $k++) {
        $a = [string]$toks[$k]
        if ($a -match '^(?i)--(extract|get)\b' -or $a -cmatch '^-[a-wyzA-Z]*x[a-zA-Z]*$' -or (($k -eq $i + 1) -and $a -cmatch '^[a-wyzA-Z]*x[a-zA-Z]*$')) { return "tar $a" }
      }
    }
    if ($b -match '^(py|python3?(\.\d+)?)$') {
      for ($k = $i + 1; $k -lt ($bare.Count - 1); $k++) {
        if ($bare[$k] -eq '-m' -and $bare[$k + 1] -in @('zipfile', 'tarfile')) { return "python -m $($bare[$k + 1])" }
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
  $script:GFences += ,(($script:GRepoJ + '/' + $rel).Split('/'))   # clean literals: a split, not the normalizer (speed)
}
$script:GFences += ,(($script:GHome + '/.claude').Split('/'))
# RG7-P1-2 (a)/(b): the send interpreter. The browser-use venv, and its base: pyvenv.cfg `home`
# is the uv junction AppData/Roaming/uv/python/cpython-3.11-windows-x86_64-none (-> ...3.11.15...),
# not AppData/Local/Python (ultron's own correction). No seat names either, so ANY mention is refused.
$script:GFences += ,(($script:GHome + '/browser-use-agent/.venv').Split('/'))
$script:GFences += ,(($script:GHome + '/appdata/roaming/uv/python').Split('/'))

function Test-FleetRunForm([string]$seg, [string]$base) {
  # Exact run forms the daily fleet's prompt templates (bin/agents/prompts) tell a seat to use:
  # dot-source the bus helper (chairman, rolls, maybach, vision); extro's outreach scorer, `score`
  # only; bmw's nightly vertical pick. Running a fenced script is not writing it. RG6-P1-1 #5: a
  # `<` operand is a plain path only ([\w./\\:-]), so `<$({cp,-r,payload/.,bin/})` is no form.
  $forms = @(
    @('^\s*\.\s+(?<p>[\w./\\:-]+)\s*$', 'bin/agents/_message.ps1'),
    @('^\s*(py|python3?)(\s+-[3IB])*\s+(?<p>[\w./\\:-]+)\s+score(\s+--stdin|\s+--level\s+[\w-]+)*(\s*<<-?\s*[''"]?\w+[''"]?|\s*<\s*[\w./\\:-]+)?(\s+2>)?\s*$', 'os/career/outreach/cli.py'),
    @('^\s*(py|python3?)(\s+-[3IB])*\s+(?<p>[\w./\\:-]+)(\s+--all|\s+--date\s+\d{4}-\d{2}-\d{2})?(\s+2>)?\s*$', 'bin/loops/nightly-vertical.py')
  )
  foreach ($fm in $forms) {
    if ($seg -notmatch $fm[0]) { continue }
    $ps = ConvertTo-GuardSegs ($Matches['p'].Trim('"', "'")) $base
    if ($ps -and (($ps -join '/') -eq ($script:GRepoJ + '/' + $fm[1]))) { return $true }
  }
  return $false
}

# WRITE-only fences (RG6-P1-2 #4, RG6-P3-1): code a seat may RUN but must never copy, move,
# extract or redirect into. The six gate dirs the S&T sender imports (a package dir, a stdlib-named
# module or a .pyd there runs instead of the pinned file), os/career/connect (the write-through
# child imports it), the two interpreters the send lane runs on (a .pth in site-packages runs at
# startup, even under -I), and the repo's .git (hooks and config run code on the next git call).
$script:GWFences = @()
foreach ($rel in @('bin/outbound', 'bin/slop', 'bin/career', 'bin/network', 'os/career/connect', '.git')) {
  $script:GWFences += ,(($script:GRepoJ + '/' + $rel).Split('/'))
}
$script:GWFences += ,(($script:GHome + '/browser-use-agent/.venv').Split('/'))
$script:GWFences += ,(($script:GHome + '/appdata/local/python').Split('/'))
$script:GWFences += ,(($script:GHome + '/appdata/roaming/uv/python').Split('/'))
# The repo gate dirs alone (the first six above), for the run/read-only operand rule.
$script:GGateFences = @($script:GWFences[0..5])
# Every stdlib module name on BOTH send-lane interpreters (3.14.3 and 3.11.15, sys.stdlib_module_names, 328).
$script:GStdlib = ' __future__ _abc _aix_support _android_support _apple_support _ast _ast_unparse _asyncio _bisect _blake2 _bootsubprocess _bz2 _codecs _codecs_cn _codecs_hk _codecs_iso2022 _codecs_jp _codecs_kr _codecs_tw _collections _collections_abc _colorize _compat_pickle _compression _contextvars _crypt _csv _ctypes _curses _curses_panel _datetime _dbm _decimal _elementtree _frozen_importlib _frozen_importlib_external _functools _gdbm _hashlib _heapq _hmac _imp _interpchannels _interpqueues _interpreters _io _ios_support _json _locale _lsprof _lzma _markupbase _md5 _msi _multibytecodec _multiprocessing _opcode _opcode_metadata _operator _osx_support _overlapped _pickle _posixshmem _posixsubprocess _py_abc _py_warnings _pydatetime _pydecimal _pyio _pylong _pyrepl _queue _random _remote_debugging _scproxy _sha1 _sha2 _sha256 _sha3 _sha512 _signal _sitebuiltins _socket _sqlite3 _sre _ssl _stat _statistics _string _strptime _struct _suggestions _symtable _sysconfig _thread _threading_local _tkinter _tokenize _tracemalloc _types _typing _uuid _warnings _weakref _weakrefset _winapi _wmi _zoneinfo _zstd abc aifc annotationlib antigravity argparse array ast asynchat asyncio asyncore atexit audioop base64 bdb binascii bisect builtins bz2 calendar cgi cgitb chunk cmath cmd code codecs codeop collections colorsys compileall compression concurrent configparser contextlib contextvars copy copyreg cprofile crypt csv ctypes curses dataclasses datetime dbm decimal difflib dis distutils doctest email encodings ensurepip enum errno faulthandler fcntl filecmp fileinput fnmatch fractions ftplib functools gc genericpath getopt getpass gettext glob graphlib grp gzip hashlib heapq hmac html http idlelib imaplib imghdr imp importlib inspect io ipaddress itertools json keyword lib2to3 linecache locale logging lzma mailbox mailcap marshal math mimetypes mmap modulefinder msilib msvcrt multiprocessing netrc nis nntplib nt ntpath nturl2path numbers opcode operator optparse os ossaudiodev pathlib pdb pickle pickletools pipes pkgutil platform plistlib poplib posix posixpath pprint profile pstats pty pwd py_compile pyclbr pydoc pydoc_data pyexpat queue quopri random re readline reprlib resource rlcompleter runpy sched secrets select selectors shelve shlex shutil signal site smtpd smtplib sndhdr socket socketserver spwd sqlite3 sre_compile sre_constants sre_parse ssl stat statistics string stringprep struct subprocess sunau symtable sys sysconfig syslog tabnanny tarfile telnetlib tempfile termios textwrap this threading time timeit tkinter token tokenize tomllib trace traceback tracemalloc tty turtle turtledemo types typing unicodedata unittest urllib uu uuid venv warnings wave weakref webbrowser winreg winsound wsgiref xdrlib xml xmlrpc zipapp zipfile zipimport zlib zoneinfo '

function Test-GuardStdlibName([string]$leaf) {
  $stem = ($leaf -replace '(?i)\.py[wc]?$', '').ToLowerInvariant()
  return $script:GStdlib.Contains(' ' + $stem + ' ')
}

# Words that run ANOTHER command from their arguments.
$script:GRunnerWords = @('xargs', 'sudo', 'env', 'nohup', 'exec', 'builtin', 'command', 'start-process', 'saps', 'find',
                         'forfiles', 'parallel', 'timeout', 'watch', 'nice', 'runas', 'start', 'call', 'wsl')
# RG6-P1-1 #1: read verbs git may run anywhere. Every other verb is tree-writing until shown not to be.
$script:GGitRead = @('status', 'log', 'diff', 'show', 'rev-parse', 'ls-files', 'ls-tree', 'blame', 'grep', 'fetch', 'add',
                     'commit', 'describe', 'shortlog', 'cat-file', 'merge-base', 'version', 'help', 'whatchanged',
                     'count-objects', 'reflog', 'branch', 'name-rev', 'show-ref', 'for-each-ref', 'check-ignore')

# Every git command a seat could mean (porcelain + the plumbing the fleet uses). Anything else is an alias.
$script:GGitKnown = @('add', 'am', 'apply', 'archive', 'bisect', 'blame', 'branch', 'bundle', 'cat-file', 'check-ignore', 'checkout',
                      'checkout-index', 'cherry', 'cherry-pick', 'clean', 'clone', 'commit', 'config', 'count-objects', 'describe',
                      'diff', 'diff-tree', 'fetch', 'for-each-ref', 'format-patch', 'fsck', 'gc', 'grep', 'help', 'init', 'log',
                      'ls-files', 'ls-remote', 'ls-tree', 'merge', 'merge-base', 'mv', 'name-rev', 'notes', 'pull', 'push',
                      'range-diff', 'read-tree', 'rebase', 'reflog', 'remote', 'reset', 'restore', 'rev-list', 'rev-parse',
                      'revert', 'rm', 'shortlog', 'show', 'show-ref', 'sparse-checkout', 'stash', 'status', 'submodule',
                      'switch', 'tag', 'update-index', 'version', 'whatchanged', 'worktree', 'lfs')
function Test-GuardGit($rest, $bases, [bool]$inRepoX) {
  # Rule (b) on the parsed words after `git`: the verb is the first word that is not a global
  # option or an option's value, so `git "checkout"`, `git c''heckout`, PowerShell `check`out` and
  # `-c alias.co=checkout co` all read as what git runs.
  $i = 0; $verb = $null; $moved = $false
  while ($i -lt $rest.Count) {
    $t = [string]$rest[$i]
    if ($t -in @('(', ')', '{', '}', '<', '>')) { $i++; continue }
    if ($t -ceq '-C') { $moved = $true; $i += 2; continue }
    if ($t -ceq '-c') {
      $v = if (($i + 1) -lt $rest.Count) { ([string]$rest[$i + 1]).ToLowerInvariant() } else { '' }
      if ($v -notmatch '^(color|user|advice|log|format|i18n|column|pager\.log)\.') {
        Deny "loops may not pass git a -c setting outside color/user/advice/log/format ('$v'): alias, core, include and filter settings change what git runs."
      }
      $i += 2; continue
    }
    if ($t -match '^(?i)--attr-source$') { $i += 2; continue }      # takes a value (RG7 G15: `--attr-source status bisect`)
    if ($t -match '^(?i)--(git-dir|work-tree|namespace|config-env|exec-path|super-prefix)(=|$)') {
      if ($t -match '^(?i)--config-env') { Deny "loops may not pass git --config-env." }
      $moved = $true
      if ($t -notmatch '=') { $i += 2 } else { $i++ }
      continue
    }
    if ($t.StartsWith('-')) { $i++; continue }
    $verb = $t.ToLowerInvariant(); $i++; break
  }
  if (-not $verb) { return }
  $after = @(); for ($m = $i; $m -lt $rest.Count; $m++) { $after += [string]$rest[$m] }
  # Options that make git run a program, whatever the verb (RG7 G14), and config writes that
  # outlive the call: a global/system fsmonitor or hooksPath runs on every later `git status`.
  # RG8-P1-1 (ultron 2026-11-21): git's option parser accepts any unambiguous ABBREVIATION of a
  # long option (`--upload-pa`, `--glo`), so the program-running options are matched as prefixes.
  foreach ($a in $after) {
    if ($a -notmatch '^--[A-Za-z]') { continue }
    $on = (($a -split '=', 2)[0]).ToLowerInvariant()
    if ($on.Length -lt 4) { continue }
    # The scope flags matter only outside `config`, which has its own read/write rule below
    # (so `git config --global --get user.name` stays allowed: r8 G38).
    $badList = @('--upload-pack', '--receive-pack', '--exec', '--exec-path', '--config-env', '--open-files-in-pager', '--ext-diff',
                 '--output', '--textconv')
    if ($verb -ne 'config') { $badList += @('--global', '--system', '--file', '--local', '--worktree') }
    foreach ($bad in $badList) {
      if ($bad.StartsWith($on)) { Deny "loops may not pass git an option that runs a program ('$a')." }
    }
  }
  if ($verb -eq 'grep' -and @($after | Where-Object { $_ -cmatch '^-O' }).Count) { Deny "loops may not run git grep -O (it opens results in a program)." }
  # RG8-P1-1 (c): `-u` is the short --upload-pack for these verbs (r8b F10).
  if ($verb -in @('fetch', 'clone', 'ls-remote', 'pull', 'archive') -and @($after | Where-Object { $_ -cmatch '^-u' }).Count) {
    Deny "loops may not pass git -u (the short form of --upload-pack)."
  }
  # r8b F1: a verb git doesn't ship is an ALIAS, and an alias can run a program (`!cmd`). Only
  # known git commands pass, so a planted alias never runs from a seat.
  if ($script:GGitKnown -notcontains $verb) { Deny "loops may not run an unknown git command ('$verb'); it may be an alias." }
  # RG8-P1-1: ANY git config write is refused, in any scope. `cd <repo> && git config core.fsmonitor
  # '<cmd>' --` passed the old pathspec rule, and the auto-commit hook's next `git status` ran it as
  # Kenneth. Only explicit reads pass: --get/--get-all/--get-regexp/--list/-l, or `get`/`list`.
  if ($verb -eq 'config') {
    $firstNon = $null
    foreach ($a in $after) { if (-not $a.StartsWith('-') -and $a -notin @('(', ')', '{', '}', '<', '>')) { $firstNon = $a.ToLowerInvariant(); break } }
    $isGet = ($firstNon -in @('get', 'list')) -or @($after | Where-Object { $_ -match '^(?i)--(get|get-all|get-regexp|list)$|^-l$' }).Count
    $isWr = ($firstNon -in @('set', 'unset', 'rename-section', 'remove-section', 'edit')) -or
            @($after | Where-Object { $_ -match '^(?i)--(add|replace-all|unset|unset-all|rename-section|remove-section|edit)$|^-e$' }).Count
    if ((-not $isGet) -or $isWr) { Deny "loops may not write git config, in any scope; read it with --get or --list." }
    return
  }
  $plain = @($after | Where-Object { $_ -notin @('(', ')', '{', '}', '<', '>') })
  $nonopt = @($plain | Where-Object { -not $_.StartsWith('-') })
  $isRead = $script:GGitRead -contains $verb
  if (-not $isRead) {
    $sub = if ($nonopt.Count) { $nonopt[0].ToLowerInvariant() } else { '' }
    if (($verb -eq 'config' -and ($plain -match '^(?i)--(get|get-all|get-regexp|list)$|^-l$')) -or
        ($verb -eq 'remote' -and ($sub -eq '' -or $sub -in @('show', 'get-url'))) -or
        ($verb -eq 'stash' -and $sub -in @('list', 'show')) -or
        ($verb -eq 'tag' -and $nonopt.Count -eq 0) -or
        ($verb -eq 'worktree' -and $sub -eq 'list')) { $isRead = $true }
  }
  if ($isRead) { return }
  if (-not $inRepoX -and -not $moved) { return }
  if ($moved) { Deny "loops may not run tree-writing git ('$verb') with -C, --git-dir or --work-tree." }
  if ($plain -notcontains '--') { Deny "loops may not run tree-writing git ('$verb') in this repo without an explicit '--' pathspec." }
  foreach ($a in $plain) {
    if ($a -eq '--' -or $a.StartsWith('-')) { continue }
    $a2 = ($a -replace '\\', '/').ToLowerInvariant()
    if ($a2 -match '^(\./)?\.?/?$' -or $a2.StartsWith(':') -or $a2 -match '[*?\[]') {
      Deny "loops may not restore or rewrite fenced paths with git ('$a')."
    }
    foreach ($b in $bases) {
      $ps = ConvertTo-GuardSegs $a $b
      if (-not $ps) { continue }
      foreach ($fz in ($script:GFences + $script:GWFences)) {
        if ((Get-GuardReach $ps $fz) -ge 1) { Deny "loops may not restore or rewrite fenced paths with git ('$a')." }
      }
    }
  }
}

function Test-GuardSegments($items, $bases, [string]$baseJ, [bool]$inRepoX, [int]$depth, $state, [string]$shell, [bool]$real) {
  # Rules (a), (b) and (c) over the segments of one command line, read under one shell's quoting.
  # $real: this is the tool's own shell (bash-only expansion syntax is judged there). Inner command
  # lines (bash -c "...", powershell -Command "...", eval, <<<) are checked under BOTH shells.
  if ($depth -gt 4) { Deny "loops may not nest inner command lines this deep; the guard can't check them." }
  foreach ($it in $items) {
    $seg = [string]$it.Text
    $toks = @($it.Toks); $data = @($it.Data); $codes = @($it.Code); $viol = @($it.Viol)
    if ($real -and $shell -eq 'bash' -and $viol.Count -gt 0 -and $inRepoX) {
      Deny "loops may not use bash syntax the guard can't place ($($viol[0]))."
    }
    if ($codes.Count -eq 0 -and $viol.Count -eq 0 -and $seg.Trim() -and (Test-FleetRunForm $seg.Trim() $baseJ)) { continue }
    $words = Get-GuardWords $toks          # NOT @(...): the function returns ,$array (one object)
    # Each token's basename, lower case, .exe cut. Prose ('' here) is a quoted string holding
    # whitespace, unless it is itself a path ("C:/Program Files/Git/cmd/git.exe").
    $bare = New-Object System.Collections.Generic.List[string]
    for ($k = 0; $k -lt $toks.Count; $k++) {
      $t = [string]$toks[$k]
      $leaf = ($t -split '[\\/]')[-1]
      if ($data[$k] -and -not ($t -match '[\\/]' -and $leaf -notmatch '\s')) { $bare.Add(''); continue }
      $bare.Add(($leaf -replace '(?i)\.exe$', '').ToLowerInvariant())
    }
    # RG6-P1-1 #2: a write verb ANYWHERE among the unquoted words makes this a write segment
    # (eval cp, stdbuf cp, setsid cp, `case x in *) cp`, PowerShell `$x = Copy-Item`).
    $writeSeg = $false
    foreach ($b in $bare) { if ($b -and ($script:GWriteVerbs -contains $b)) { $writeSeg = $true; break } }
    if ($seg -match '(?i)\[(system\.)?io\.\w+\]::\s*(copy|move|delete|replace|create\w*|write\w*|append\w*|open\w*|set\w*)') { $writeSeg = $true }
    if ($seg -match '(?i)\bgit\b.*\s(mv|rm|clean)(\s|$)') { $writeSeg = $true }
    if (($bare -contains 'find') -and ($bare -contains '-delete')) { $writeSeg = $true }
    # RG6-P1-1 #4, any repo: drive mapping, encoded commands, CDPATH, device paths.
    if ($seg -cmatch 'CDPATH') { Deny "loops may not set or use CDPATH (it moves every relative cd)." }
    # RG7 G11/G12/G13/G18: git reads programs and config from the environment (GIT_CONFIG_COUNT +
    # core.fsmonitor, GIT_EDITOR, GIT_EXTERNAL_DIFF, ...). Setting or naming any of them is refused.
    # RG8-P1-1: read on a copy with quotes, backticks and carets removed, so `"GIT_ED""ITOR"` and
    # PowerShell `GIT_ED`ITOR` are seen. Every GIT_* name is refused except GIT_TERMINAL_PROMPT.
    $sqSeg = $seg -replace '[`"''^]', ''
    if ($sqSeg -match '(?i)\bGIT_(?!TERMINAL_PROMPT\b)[A-Z0-9_]+') {
      Deny "loops may not set or name git's environment variables (GIT_CONFIG_*, GIT_EDITOR, GIT_ALLOW_PROTOCOL, ...)."
    }
    if ($sqSeg -match '(?i)(^|[\s;:$(])(LESSOPEN|LESSCLOSE|PAGER|MANPAGER|EDITOR|VISUAL|BROWSER|HOME|XDG_CONFIG_HOME)\s*=|env:(LESSOPEN|LESSCLOSE|PAGER|MANPAGER|EDITOR|VISUAL|BROWSER|HOME|XDG_CONFIG_HOME)\b') {
      Deny "loops may not set a pager, editor, browser or config-home variable (git and less run or read them)."
    }
    if (($bare -contains 'rg') -and @($toks | Where-Object { ([string]$_) -match '^(?i)--pre(=|$)' }).Count) { Deny "loops may not run rg --pre (it runs a program per file)." }
    if ($sqSeg -match '(?i)\b(ext|fd)::') { Deny "loops may not use git's ext:: or fd:: transports (they run a command)." }
    for ($k = 0; $k -lt $bare.Count; $k++) {
      $b = $bare[$k]
      if (-not $b) { continue }
      if ($b -in @('subst', 'mountvol', 'new-psdrive', 'ndr', 'mount')) { Deny "loops may not map a drive or volume ('$b'): a mapped path steps around every fence." }
      if ($b -eq 'net' -and ($k + 1) -lt $bare.Count -and $bare[$k + 1] -eq 'use') { Deny "loops may not map a network drive (net use)." }
      if ($b -in @('powershell', 'pwsh')) {
        for ($m = $k + 1; $m -lt $bare.Count; $m++) {
          if ($bare[$m] -match '^-(e|ec|en\w*)$') { Deny "loops may not pass PowerShell an encoded command (-EncodedCommand): the guard can't read it." }
        }
      }
    }
    foreach ($t in $toks) {
      if (([string]$t) -notmatch '\s' -and ([string]$t) -match '^(\\\\|//)') { Deny "loops may not use a UNC or device path ('$t'): it steps around every fence." }
    }
    # pip into the send lane's interpreters (a .pth in their site-packages runs at startup).
    $pip = $false
    for ($k = 0; $k -lt $bare.Count; $k++) {
      if ($bare[$k] -in @('pip', 'pip3') -or (($bare[$k] -eq '-m' -or $bare[$k] -eq 'uv') -and ($k + 1) -lt $bare.Count -and $bare[$k + 1] -eq 'pip')) { $pip = $true }
    }
    if ($pip -and (($bare -contains 'install') -or ($bare -contains 'uninstall')) -and
        (($bare -contains 'py') -or ($bare -contains '--system') -or ($seg -match '(?i)browser-use-agent[\\/]+\.venv|appdata[\\/]+local[\\/]+python'))) {
      Deny "loops may not install packages into the send-lane interpreters (the py launcher installs, the browser-use venv, --system)."
    }
    if ($inRepoX) {
      $ex = Get-GuardExtract $toks $bare
      if ($ex) { Deny "loops may not extract an archive or apply a patch in this repo ('$ex'): it rewrites files without naming them." }
    }
    # git, wherever it appears (xargs git, "git", a full path to git.exe).
    for ($k = 0; $k -lt $toks.Count; $k++) {
      if (([string]$toks[$k]) -match '(?i)(^|[\\/])git(\.exe)?$') {
        $rest = @(); for ($m = $k + 1; $m -lt $toks.Count; $m++) { $rest += [string]$toks[$m] }
        Test-GuardGit $rest $bases $inRepoX
      }
    }
    # A cd (in command position) moves the base every later relative token is read against.
    $cdAt = -1
    for ($k = 0; $k -lt $bare.Count; $k++) {
      if ($bare[$k] -and ($script:GCdVerbs -contains $bare[$k]) -and ($words -contains $bare[$k])) { $cdAt = $k; break }
    }
    if ($cdAt -ge 0) {
      $tgt = $null
      for ($k = $cdAt + 1; $k -lt $toks.Count; $k++) {
        $t = [string]$toks[$k]
        if ($t -in @('(', '{')) { Deny "loops may not cd to a computed path (a subexpression)." }
        if ($t -match '^-' -or $t -in @(')', '}', '<', '>')) { continue }
        $tgt = $t; break
      }
      if (-not $tgt) { $tgt = '~' }
      if ($tgt -match '`|\$\(') { Deny "loops may not cd to a computed path ('$tgt')." }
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
    # RG7-P1-2 (a): the sender's gate dirs may be named only by a RUN or READ command (or a cd).
    # Set-Content, tee, sed w, mkdir, `>|`, `git log --output` all wrote there in regate 7.
    $cmdWord = $null
    foreach ($w in $words) {
      if (($script:GPrefixWords -notcontains $w) -and ($script:GLeadWords -notcontains $w)) { $cmdWord = ($w -split '[\\/]')[-1]; break }
    }
    $runRead = [bool]$cmdWord -and (($script:GRunRead -contains $cmdWord) -or ($script:GCdVerbs -contains $cmdWord))
    # RG8-P2-3: an interpreter counts as RUN only when it runs a file, never inline code
    # (`py -c"..."`, `python -Ic ...`, `node -e`, a positional PowerShell command string).
    if ($runRead -and $cmdWord -in @('py', 'python', 'python3') -and @($toks | Where-Object { ([string]$_) -cmatch '^-[A-Za-z]*c' }).Count) { $runRead = $false }
    if ($runRead -and $cmdWord -eq 'node' -and @($toks | Where-Object { ([string]$_) -match '^(?i)(-e|-p|--eval|--print)' }).Count) { $runRead = $false }
    if ($runRead -and $cmdWord -in @('powershell', 'pwsh') -and -not @($toks | Where-Object { ([string]$_) -match '^(?i)-f(i(le?)?)?$' }).Count) { $runRead = $false }
    if ($runRead -and $cmdWord -eq 'git') {
      $gv = $null; $seenGit = $false
      foreach ($t in $toks) {
        $tt = [string]$t
        if (-not $seenGit) { if ($tt -match '(?i)(^|[\\/])git(\.exe)?$') { $seenGit = $true }; continue }
        if ($tt.StartsWith('-') -or $tt -in @('(', ')', '{', '}', '<', '>')) { continue }
        $gv = $tt.ToLowerInvariant(); break
      }
      $runRead = [bool]$gv -and ($script:GGitRead -contains $gv) -and -not (@($toks | Where-Object { ([string]$_) -match '^(?i)--output' }).Count)
    }
    if (-not $runRead) {
      foreach ($t in (Get-GuardTokens $seg)) {
        if ((ConvertTo-GuardRel $t) -match $script:GGateRe) { Deny "loops may name the send lane's gate code only to run or read it ('$t')." }
      }
    }
    # (a) by PLACE: the segment's own words (a quoted path stays one path), split on = and , ;
    # plus every redirect target (`> x`, `>> x`, `2> x`), which is a write wherever it appears.
    $ptoks = New-Object System.Collections.Generic.List[string]
    $rtargets = New-Object System.Collections.Generic.List[string]
    for ($k = 0; $k -lt $toks.Count; $k++) {
      $t = [string]$toks[$k]
      if ($t -in @('(', ')', '{', '}', '<', '>')) {
        if ($t -eq '>') {
          $m = $k + 1
          while ($m -lt $toks.Count -and ([string]$toks[$m]) -eq '>') { $m++ }
          if ($m -lt $toks.Count) { $rtargets.Add([string]$toks[$m]) }
        }
        continue
      }
      if ($data[$k] -and -not ($t -match '[\\/]')) { continue }
      foreach ($u in ($t -split '[=,]')) {
        $u = $u -replace '^-{1,2}[A-Za-z][\w-]*:', ''
        if (-not $u) { continue }
        $ptoks.Add($u)
        if ($u.Contains('\')) { $ptoks.Add($u.Replace('\', '')) }
      }
    }
    foreach ($pass in @('words', 'redirects')) {
      $list = if ($pass -eq 'words') { $ptoks } else { $rtargets }
      $isWrite = ($pass -eq 'redirects') -or $writeSeg
      foreach ($t in $list) {
        if ($isWrite -and ((ConvertTo-GuardRel $t) -match '(^|/)__pycache__(/|$)')) { Deny "loops may not write into a __pycache__ ('$t'): cached bytecode runs instead of the source a pin hashed." }
        if ($state.LostBase -and $t.Contains('..')) { Deny "loops may not use a '..' path after a cd the guard can't place ('$t')." }
        $place = $isWrite -or ($t -match '[*?\[]') -or $t.Contains('..') -or ($bases.Count -gt 1) -or
                 ($baseJ -ne $script:GRepoJ) -or ($t -match '^(?i)([a-z]:|[\\/]|~|\$home|\$env:|%userprofile%)')
        if (-not $place) { continue }
        foreach ($b in $bases) {
          $ps = ConvertTo-GuardSegs $t $b
          if (-not $ps) { continue }
          foreach ($fz in $script:GFences) {
            $r = Get-GuardReach $ps $fz
            if ($r -eq 2) { Deny "loops may not name a fenced directory from the shell ('$t')." }
            if ($r -eq 1 -and $isWrite) { Deny "loops may not copy, move, delete, link or extract onto a directory that holds fenced code ('$t')." }
          }
          if (-not $runRead) {
            foreach ($gz in $script:GGateFences) {
              if ((Get-GuardReach $ps $gz) -eq 2) { Deny "loops may name the send lane's gate code only to run or read it ('$t')." }
            }
          }
          if ($isWrite) {
            foreach ($fz in $script:GWFences) {
              if ((Get-GuardReach $ps $fz) -ge 1) { Deny "loops may not write into code the send lane runs, or onto a folder above it ('$t')." }
            }
          }
        }
      }
    }
    foreach ($c in $codes) {
      foreach ($sh in @('bash', 'ps')) { Test-GuardSegments (Split-GuardCommand $c $sh) $bases $baseJ $inRepoX ($depth + 1) $state $sh $true }
    }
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
      # Check under the tool's own shell first, then under the other one (RG6-P1-1 #3): text that
      # one quoting model reads as a quoted string and the other as commands is checked as
      # commands either way. Each pass tracks its own cd bases.
      $ownSh = if ($tool -eq 'PowerShell') { 'ps' } else { 'bash' }
      foreach ($sh in @($ownSh, $(if ($ownSh -eq 'bash') { 'ps' } else { 'bash' }))) {
        $bases = New-Object System.Collections.Generic.List[string]
        $bases.Add($baseJ)
        $gstate = @{ LostBase = $false }
        Test-GuardSegments (Split-GuardCommand $cmd $sh) $bases $baseJ ([bool]$inRepo) 0 $gstate $sh ($sh -eq $ownSh)
      }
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
    # RG6-P1-1 #6 + RG6-P1-2 #4 (ultron 2026-11-20):
    #   * any drive but C: (subst X: <repo>\bin, a mapped drive) steps around the anchored match;
    #   * jarvis-voice/jarvis_voice is code end to end (the bus engine imports its siblings);
    #   * bin/agents: only top-level data files stay writable (a bin/agents/fleet/ package dir or a
    #     .pyd would shadow fleet.py the way any planted module would);
    #   * the six gate dirs the sender imports, and os/career/connect: no package __init__.py, no
    #     .pyd/.pth/.pyc, no stdlib-named module (each runs INSTEAD of the pinned file);
    #   * the browser-use venv and the per-user Python installs: a .pth in site-packages runs at
    #     startup, even under -I; the repo's .git: hooks and config run code on the next git call.
    if ($f -match '^[a-z]:' -and -not $f.StartsWith('c:')) { Deny "loops may not write to a drive other than C: ('$p2')." }
    if ($f -match ('^' + $rw + '/jarvis-voice/jarvis_voice/') -or
        ($f -match ('^' + $rw + '/bin/agents/') -and $f -notmatch ('^' + $rw + '/bin/agents/[^/]+\.(json|jsonl|md|txt|log|csv)$')) -or
        $f -match ('^' + $rw + '/\.git/') -or
        $f -match ('^' + $hw + '/(browser-use-agent/\.venv|appdata/local/python|appdata/roaming/uv/python)/') -or
        $f -match ('^' + $hw + '/(\.gitconfig$|\.config/git/)') -or $f -match '/\.git/(config|hooks/)') {
      Deny "write to '$p2' is not permitted in the loop (code a launcher or the send lane runs)."
    }
    if ($f -match ('^' + $rw + '/(bin/outbound|bin/slop|bin/career|bin/network|os/career/outreach|os/career/connect|os/forge/st-autosend)/(.+/)?(?<leaf>[^/]+)$')) {
      $leaf = $Matches['leaf']
      if ($leaf -eq '__init__.py' -or $leaf -match '\.(pyd|pth|pyc)$' -or ($leaf -match '\.pyw?$' -and (Test-GuardStdlibName $leaf)) -or
          $f -match ('^' + $rw + '/(bin/outbound|bin/slop|bin/career|bin/network|os/career/outreach|os/career/connect)/[^/]+/.+\.py[dw]?$')) {
        Deny "write to '$p2' is not permitted in the loop: a package dir, extension or stdlib-named module there runs instead of the pinned gate."
      }
    }
  }
  $blob = (@($in.tool_input.content, $in.tool_input.new_string, $in.tool_input.new_source) +
           @($in.tool_input.edits | ForEach-Object { $_.new_string })) -join "`n"
  if ($blob -match 'autosend-pin|ST_AUTO') { Deny "content carries the S&T audit pin or the arm variable." }
}

exit 0
