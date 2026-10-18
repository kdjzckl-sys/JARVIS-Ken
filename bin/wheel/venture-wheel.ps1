# venture-wheel.ps1 -- the venture wheel. The second wheel: opens when you enter ANVIL.
# Reads os/forge/ventures/registry.json live, so the wheel never drifts from the registry.
# Class C: no model, no network, read-only (the only write is the last-pick file).
#
#   up/down, k/j, w/s   spin the wheel
#   1-9                 jump to a card
#   enter               work on it: a forge venture opens ANVIL on it; a venture another OS
#                       owns opens THAT OS's console (prism / torque) -- ownership holds.
#                       The NORMAL SESSION card (last; one up from ANVIL) opens plain `claude`
#                       at the repo root: no agent, no walls -- same as JARVIS on the OS wheel
#   g                   pitch it to the Pitch Council (/greenlight <id>)
#   n                   new idea -> intake, then the council
#   esc, q, backspace   back to the OS wheel
#
# Normally run by `anvil` (bin/agents/fleet.py) with -Out: the pick is written there as JSON
# and fleet.py opens the session. Run alone, it launches the pick itself.
# Kept ASCII-only on purpose: PS 5.1 reads a BOM-less .ps1 as ANSI, so glyphs are built from [char] codes.

param(
    [string]$Root = (Split-Path (Split-Path $PSScriptRoot -Parent) -Parent),
    [string]$Out,      # write the pick here as JSON instead of launching it
    [int]$Select = -1, # start on this card (default: the last pick)
    [switch]$Static    # print the focused card once and exit (no key loop)
)

$ErrorActionPreference = 'Stop'

$E    = [char]27
$H    = [char]0x2500; $VL = [char]0x2502   # not $V: PS names are case-blind and $v is a venture
$TL   = [char]0x256D; $TR = [char]0x256E; $BL = [char]0x2570; $BR = [char]0x256F
$DOT  = [char]0x25CF; $ODOT = [char]0x25CB
$ARR  = [char]0x2192; $MID = [char]0x00B7; $PTR = [char]0x25B8

function Rgb([string]$hex, [switch]$Bg) {
    $h = $hex.TrimStart('#')
    $r = [Convert]::ToInt32($h.Substring(0, 2), 16)
    $g = [Convert]::ToInt32($h.Substring(2, 2), 16)
    $b = [Convert]::ToInt32($h.Substring(4, 2), 16)
    if ($Bg) { "$E[48;2;$r;$g;${b}m" } else { "$E[38;2;$r;$g;${b}m" }
}
function Dim([string]$hex, [double]$f) {
    $h = $hex.TrimStart('#')
    $c = 0..2 | ForEach-Object { [int]([Convert]::ToInt32($h.Substring($_ * 2, 2), 16) * $f) }
    '#{0:x2}{1:x2}{2:x2}' -f $c[0], $c[1], $c[2]
}
$RST = "$E[0m"; $BOLD = "$E[1m"; $GREY = Rgb '#8a8f98'; $FAINT = Rgb '#4a4e55'; $WHITE = Rgb '#e8eaed'
$GREEN = Rgb '#3ddc84'; $RED = Rgb '#ff5c5c'; $AMBER = Rgb '#ffb347'

function Wrap([string]$text, [int]$width) {
    $lines = @(); $line = ''
    foreach ($w in ($text -split '\s+')) {
        if (-not $w) { continue }
        if (($line.Length + $w.Length + 1) -gt $width -and $line) { $lines += $line; $line = $w }
        elseif ($line) { $line += " $w" } else { $line = $w }
    }
    if ($line) { $lines += $line }
    , $lines
}
function Clip([string]$s, [int]$n) { if ($s.Length -le $n) { $s } else { $s.Substring(0, [Math]::Max(0, $n - 3)) + '...' } }

# ---- load the registry + the owner OSes' identities ------------------------
$regPath = Join-Path $Root 'os\forge\ventures\registry.json'
if (-not (Test-Path $regPath)) { Write-Host "venture-wheel: no registry at $regPath"; exit 2 }
$reg = Get-Content $regPath -Raw -Encoding UTF8 | ConvertFrom-Json

$osInfo = @{}
foreach ($id in 'auctus', 'altego', 'career', 'forge', 'self') {
    $p = Join-Path $Root "os\$id\os.json"
    if (-not (Test-Path $p)) { continue }
    $ident = (Get-Content $p -Raw | ConvertFrom-Json).identity
    if ($ident) { $osInfo[$id] = [pscustomobject]@{ Code = [string]$ident.codename; Accent = [string]$ident.accent } }
}
$forge = if ($osInfo['forge']) { $osInfo['forge'] } else { [pscustomobject]@{ Code = 'ANVIL'; Accent = '#ff6a3d' } }
$today = (Get-Date).Date

$cards = New-Object System.Collections.Generic.List[object]
$cards.Add([pscustomobject]@{ Kind = 'plain'; Id = ''; Name = $forge.Code; Line = 'The forge itself. No venture -- the gate, the fleet, the platform.'
                               Accent = $forge.Accent; Console = $forge.Code.ToLower(); V = $null })
foreach ($v in @($reg.ventures)) {
    $o = $osInfo[[string]$v.owner]
    $acc = if ($o) { $o.Accent } else { '#c9ced6' }
    $con = if ($o) { $o.Code.ToLower() } else { $forge.Code.ToLower() }
    $cards.Add([pscustomobject]@{ Kind = 'venture'; Id = [string]$v.id; Name = [string]$v.name; Line = [string]$v.one_liner
                                   Accent = $acc; Console = $con; V = $v })
}
$cards.Add([pscustomobject]@{ Kind = 'new'; Id = 'new'; Name = '+ NEW IDEA'; Line = 'Pitch something new. Intake, prototype, then the council votes.'
                               Accent = '#c9ced6'; Console = $forge.Code.ToLower(); V = $null })
$cards.Add([pscustomobject]@{ Kind = 'session'; Id = 'session'; Name = 'NORMAL SESSION'; Line = 'Plain Claude Code at the repo root. No agent, no walls, no venture.'
                               Accent = '#c9ced6'; Console = 'claude'; V = $null })
$N = $cards.Count
$NEW = [array]::IndexOf(@($cards | ForEach-Object { $_.Kind }), 'new')

# ---- render -----------------------------------------------------------------
function KillLine($kc) {
    if (-not $kc -or -not $kc.date) { return @{ Txt = 'none on file'; Col = $GREY } }
    $d = [datetime]::ParseExact([string]$kc.date, 'yyyy-MM-dd', $null)
    $days = [int]($d - $today).TotalDays
    if ($days -lt 0) { return @{ Txt = "$($kc.date)  OVERDUE $(-$days)d  $($kc.condition)"; Col = $RED } }
    $col = if ($days -le 14) { $AMBER } else { $WHITE }
    @{ Txt = "$($kc.date)  in ${days}d  $($kc.condition)"; Col = $col }
}
function CouncilLine($c) {
    if (-not $c) { return @{ Txt = "not judged yet $MID g to pitch it"; Col = $GREY } }
    $col = switch ([string]$c.verdict) { 'GREENLIGHT' { $GREEN } 'KILL' { $RED } default { $GREY } }
    @{ Txt = "$($c.verdict) $($c.tally)  ($($c.date))"; Col = $col }
}

function Render([int]$sel) {
    $cw = 96; try { $cw = [Console]::WindowWidth - 2 } catch {}
    $W = [Math]::Max(60, [Math]::Min($cw, 96))
    $inner = $W - 4
    $out = New-Object System.Collections.Generic.List[string]

    $FA = Rgb $forge.Accent
    $hint = "$([char]0x2191)$([char]0x2193) spin  enter work  g council  n new  esc back"
    $title = "$FA${BOLD}$($forge.Code)$RST  ${GREY}$MID  venture wheel${RST}"
    $pad = $W - 4 - $forge.Code.Length - 17 - $hint.Length
    $out.Add(''); $out.Add("  $title" + (' ' * [Math]::Max(2, $pad)) + "${FAINT}$hint${RST}"); $out.Add('')

    foreach ($off in -2, -1) {
        $c = $cards[(($sel + $off) % $N + $N) % $N]
        $f = if ($off -eq -2) { 0.38 } else { 0.62 }
        $ind = if ($off -eq -2) { 10 } else { 5 }
        $a = Rgb (Dim $c.Accent $f); $t = Rgb (Dim '#c8ccd2' $f)
        $out.Add((' ' * $ind) + "$a$((Clip $c.Name 22).PadRight(22))$RST $t$(Clip $c.Line ($W - $ind - 25))$RST")
    }
    $out.Add('')

    $c = $cards[$sel]; $A = Rgb $c.Accent
    $row = { param($txt, $vis) "  $A$VL$RST " + $txt + (' ' * [Math]::Max(0, $inner - $vis)) + " $A$VL$RST" }
    $field = {
        param($label, $text, $col)
        $lbl = $label.PadRight(10)
        foreach ($l in (Wrap $text ($inner - 10))) { $out.Add((& $row "$GREY$lbl$RST$col$l$RST" (10 + $l.Length))); $lbl = ' ' * 10 }
    }
    $out.Add("  $A$TL" + ([string]$H * ($W - 2)) + "$TR$RST")
    $head = "$PTR $($c.Name)"
    $right = switch ($c.Kind) {
        'venture' { "$($c.V.owner) $MID $($c.Console.ToUpper())" }
        'plain'   { 'forge' }
        'session' { 'kernel' }
        default   { 'the Pitch Council' }
    }
    $gap = $inner - $head.Length - $right.Length
    $out.Add((& $row ("$A$BOLD$head$RST" + (' ' * [Math]::Max(1, $gap)) + "$GREY$right$RST") ($head.Length + [Math]::Max(1, $gap) + $right.Length)))
    foreach ($l in (Wrap $c.Line $inner)) { $out.Add((& $row "$WHITE$l$RST" $l.Length)) }
    $out.Add((& $row '' 0))

    if ($c.Kind -eq 'venture') {
        $v = $c.V
        & $field 'stage' ([string]$v.stage) $A
        if ($v.status) { & $field 'now' "$($v.status.fact)  ($($v.status.date))" $WHITE }
        $k = KillLine $v.kill_check; & $field 'kill' $k.Txt $k.Col
        $cl = CouncilLine $v.council; & $field 'council' $cl.Txt $cl.Col
        if ($v.home) { & $field 'home' ((@($v.home) | Select-Object -First 2) -join '  ') $FAINT }
        $open = if ($v.owner -eq 'forge') { "enter $ARR anvil on $($c.Id)   g $ARR council" }
                else { "enter $ARR $($c.Console) (owner)   g $ARR council" }
    } elseif ($c.Kind -eq 'plain') {
        $live = @($reg.ventures).Count
        $judged = @($reg.ventures | Where-Object { $_.council }).Count
        $overdue = @($reg.ventures | Where-Object { $_.kill_check -and $_.kill_check.date -and
            [datetime]::ParseExact([string]$_.kill_check.date, 'yyyy-MM-dd', $null) -lt $today }).Count
        & $field 'ventures' "$live on the wheel $MID $judged judged by the council" $WHITE
        $oc = if ($overdue) { $RED } else { $GREY }
        & $field 'overdue' "$overdue kill check(s) past their date" $oc
        $open = "enter $ARR anvil"
    } elseif ($c.Kind -eq 'session') {
        & $field 'runs' 'claude  (cwd = repo root)' $WHITE
        & $field 'scope' 'Full CLAUDE.md, every agent and tool. Forge walls do not apply.' $GREY
        $open = "enter $ARR claude"
    } else {
        & $field 'flow' "your words $ARR PITCH.md $ARR stark prototype $ARR fact pack $ARR 7 seats vote" $WHITE
        & $field 'rule' 'GREENLIGHT needs 4 of 7. Anything less is a KILL: park it.' $WHITE
        $open = "enter $ARR /greenlight new"
    }
    $out.Add((& $row ((' ' * [Math]::Max(0, $inner - $open.Length)) + "$FAINT$open$RST") $inner))
    $out.Add("  $A$BL" + ([string]$H * ($W - 2)) + "$BR$RST")
    $out.Add('')

    foreach ($off in 1, 2) {
        $c2 = $cards[($sel + $off) % $N]
        $f = if ($off -eq 2) { 0.38 } else { 0.62 }
        $ind = if ($off -eq 2) { 10 } else { 5 }
        $a = Rgb (Dim $c2.Accent $f); $t = Rgb (Dim '#c8ccd2' $f)
        $out.Add((' ' * $ind) + "$a$((Clip $c2.Name 22).PadRight(22))$RST $t$(Clip $c2.Line ($W - $ind - 25))$RST")
    }
    $out.Add('')
    $dots = for ($i = 0; $i -lt $N; $i++) { if ($i -eq $sel) { "$(Rgb $cards[$i].Accent)$DOT$RST" } else { "$FAINT$ODOT$RST" } }
    $out.Add('  ' + ($dots -join ' ') + "   ${FAINT}accent = owner OS$RST")
    $out
}

$lastFile = Join-Path $env:LOCALAPPDATA 'jarvis-venture-wheel.last'
$sel = 0
if ($Select -ge 0) { $sel = [Math]::Min($Select, $N - 1) }
else {
    try {
        $last = (Get-Content $lastFile -ErrorAction Stop).Trim()
        for ($i = 0; $i -lt $N; $i++) { if ($cards[$i].Id -eq $last) { $sel = $i } }
    } catch {}
}

if ($Static -or [Console]::IsInputRedirected -or [Console]::IsOutputRedirected) {
    (Render $sel) | ForEach-Object { Write-Host $_ }
    return
}

$action = 'back'
$prevCursor = [Console]::CursorVisible
[Console]::Write("$E[?1049h$E[?25l")   # alt screen, hide cursor
try {
    while ($true) {
        $frame = (Render $sel) -join "$E[K`n"
        [Console]::Write("$E[H$frame$E[K$E[J")
        $k = [Console]::ReadKey($true)
        $done = $false
        switch ($k.Key) {
            { $_ -in 'UpArrow', 'K', 'W', 'LeftArrow', 'PageUp' }    { $sel = ($sel - 1 + $N) % $N }
            { $_ -in 'DownArrow', 'J', 'S', 'RightArrow', 'PageDown', 'Tab' } { $sel = ($sel + 1) % $N }
            'Enter' {
                $action = switch ($cards[$sel].Kind) { 'venture' { 'open' } 'plain' { 'plain' } 'session' { 'session' } default { 'new' } }
                $done = $true
            }
            'G' { if ($cards[$sel].Kind -eq 'venture') { $action = 'greenlight'; $done = $true } }
            'N' { $action = 'new'; $sel = $NEW; $done = $true }
            { $_ -in 'Escape', 'Q', 'Backspace' } { $action = 'back'; $done = $true }
            default {
                $d = [int][char]$k.KeyChar - 48
                if ($d -ge 1 -and $d -le [Math]::Min(9, $N)) { $sel = $d - 1 }
            }
        }
        if ($done) { break }
    }
} finally {
    [Console]::Write("$E[?25h$E[?1049l")   # restore screen + cursor
    [Console]::CursorVisible = $prevCursor
    try { Set-Content $lastFile $cards[$sel].Id -ErrorAction Stop } catch {}
}

$c = $cards[$sel]
$pick = [ordered]@{ action = $action; id = $c.Id; console = $c.Console }
if ($Out) {
    # BOM-less UTF-8 so Python reads it without utf-8-sig games
    [IO.File]::WriteAllText($Out, ($pick | ConvertTo-Json -Compress), (New-Object Text.UTF8Encoding $false))
    return
}
if ($action -eq 'back') { return }
Write-Host "$(Rgb $c.Accent)$PTR $($c.Name)$RST $GREY$MID $action$RST"
switch ($action) {
    'plain'      { & anvil --plain }
    'session'    { Push-Location $Root; try { & claude } finally { Pop-Location } }
    'new'        { & anvil --venture new }
    'greenlight' { & anvil --venture $c.Id --greenlight }
    default      { & anvil --venture $c.Id }
}
