# os-wheel.ps1 -- the OS wheel. Opens with every PowerShell window (profile hook).
# Reads os/<id>/os.json live, so the wheel never drifts from the manifests.
# Class C: no model, no network, read-only.
#
#   up/down, k/j, w/s   spin the wheel
#   1-6                 jump to an OS (6 = JARVIS, the kernel)
#   enter               open that OS's console (torque / prism / outcry / anvil / ballast),
#                       or a Codex session at the repo root for JARVIS.
#                       ANVIL spins a second wheel first (venture-wheel.ps1); esc there comes back here
#   esc, q, space       close the wheel and drop to the prompt
#
# Kept ASCII-only on purpose: PS 5.1 reads a BOM-less .ps1 as ANSI, so glyphs are built from [char] codes.

param(
    [string]$Root = (Split-Path (Split-Path $PSScriptRoot -Parent) -Parent),
    [switch]$Static   # print the focused card once and exit (no key loop)
)

$ErrorActionPreference = 'Stop'

$ORDER = @('auctus', 'altego', 'career', 'forge', 'self', 'kernel')

$E    = [char]27
$H    = [char]0x2500; $V = [char]0x2502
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

# ---- load manifests -------------------------------------------------------
$oses = foreach ($id in $ORDER) {
    $p = if ($id -eq 'kernel') { Join-Path $Root 'os\kernel.json' } else { Join-Path $Root "os\$id\os.json" }
    if (-not (Test-Path $p)) { continue }
    $j = Get-Content $p -Raw | ConvertFrom-Json
    $cos = [string]$j.chief_of_staff
    if ($j.PSObject.Properties.Name -contains 'chief_of_staff_acting' -and $j.chief_of_staff_acting) { $cos = "$cos*" }
    # the kernel manifest has no identity block -- JARVIS gets fixed defaults
    $ident = if ($j.identity) { $j.identity } else {
        [pscustomobject]@{ codename = 'JARVIS'; tagline = 'Close the background tabs.'; accent = '#c9ced6' } }
    $front = $ident.codename.ToLower()
    [pscustomobject]@{
        Id       = $id
        Code     = [string]$ident.codename
        Tagline  = [string]$ident.tagline
        Accent   = [string]$ident.accent
        Mission  = [string]$j.mission
        Metric   = [string]$j.north_star.metric
        Target   = [string]$j.north_star.target
        Current  = [string]$j.north_star.current
        CoS      = $cos
        Front    = $front
        Moves    = @($j.commands | Where-Object { $_ -ne $front } | Select-Object -First 7)
    }
}
if (-not $oses) { Write-Host "os-wheel: no manifests under $Root\os" ; return }
$N = @($oses).Count

# ---- render ---------------------------------------------------------------
function Render([int]$sel) {
    $cw = 96; try { $cw = [Console]::WindowWidth - 2 } catch {}
    $W = [Math]::Max(60, [Math]::Min($cw, 96))
    $inner = $W - 4
    $out = New-Object System.Collections.Generic.List[string]

    $hint = "$([char]0x2191)$([char]0x2193) spin  1-$N jump  enter open  esc close"
    $title = "${BOLD}${WHITE}J A R V I S${RST}  ${GREY}$MID  OS wheel${RST}"
    $pad = $W - 22 - $hint.Length
    $out.Add(''); $out.Add("  $title" + (' ' * [Math]::Max(2, $pad)) + "${FAINT}$hint${RST}"); $out.Add('')

    # far/near neighbours above, focused card, near/far below -- circular
    foreach ($off in -2, -1) {
        $o = $oses[(($sel + $off) % $N + $N) % $N]
        $f = if ($off -eq -2) { 0.38 } else { 0.62 }
        $ind = if ($off -eq -2) { 10 } else { 5 }
        $c = Rgb (Dim $o.Accent $f); $t = Rgb (Dim '#c8ccd2' $f)
        $out.Add((' ' * $ind) + "$c$($o.Code.PadRight(9))$RST $t$(Clip $o.Tagline ($W - $ind - 12))$RST")
    }
    $out.Add('')

    $o = $oses[$sel]; $A = Rgb $o.Accent
    $row = { param($txt, $vis) "  $A$V$RST " + $txt + (' ' * [Math]::Max(0, $inner - $vis)) + " $A$V$RST" }
    $out.Add("  $A$TL" + ([string]$H * ($W - 2)) + "$TR$RST")
    $head = "$PTR $($o.Code)"; $sub = "  $($o.Id)"; $cosTxt = "CoS $($o.CoS)"
    $gap = $inner - $head.Length - $sub.Length - $cosTxt.Length
    $out.Add((& $row ("$A$BOLD$head$RST$GREY$sub$RST" + (' ' * [Math]::Max(1, $gap)) + "$GREY$cosTxt$RST") ($head.Length + $sub.Length + [Math]::Max(1, $gap) + $cosTxt.Length)))
    $out.Add((& $row "$WHITE$($o.Tagline)$RST" $o.Tagline.Length))
    $out.Add((& $row '' 0))
    $lbl = 'mission   '
    foreach ($l in (Wrap $o.Mission ($inner - $lbl.Length))) { $out.Add((& $row "$GREY$lbl$RST$WHITE$l$RST" ($lbl.Length + $l.Length))); $lbl = ' ' * 10 }
    $lbl = 'goal      '
    $ns = if ($o.Target) { "$($o.Metric) $ARR $($o.Target)" } else { $o.Metric }
    foreach ($l in (Wrap $ns ($inner - $lbl.Length))) { $out.Add((& $row "$GREY$lbl$RST$A$l$RST" ($lbl.Length + $l.Length))); $lbl = ' ' * 10 }
    if ($o.Current) {
        $lbl = 'now       '
        foreach ($l in (Wrap $o.Current ($inner - $lbl.Length))) { $out.Add((& $row "$GREY$lbl$RST$WHITE$l$RST" ($lbl.Length + $l.Length))); $lbl = ' ' * 10 }
    }
    $out.Add((& $row '' 0))
    $lbl = 'moves     '
    $mv = ($o.Moves | ForEach-Object { "/$_" }) -join '  '
    foreach ($l in (Wrap $mv ($inner - $lbl.Length))) { $out.Add((& $row "$GREY$lbl$RST$WHITE$l$RST" ($lbl.Length + $l.Length))); $lbl = ' ' * 10 }
    $open = "enter $ARR $($o.Front)"
    $out.Add((& $row ((' ' * ($inner - $open.Length)) + "$FAINT$open$RST") $inner))
    $out.Add("  $A$BL" + ([string]$H * ($W - 2)) + "$BR$RST")
    $out.Add('')

    foreach ($off in 1, 2) {
        $o2 = $oses[($sel + $off) % $N]
        $f = if ($off -eq 2) { 0.38 } else { 0.62 }
        $ind = if ($off -eq 2) { 10 } else { 5 }
        $c = Rgb (Dim $o2.Accent $f); $t = Rgb (Dim '#c8ccd2' $f)
        $out.Add((' ' * $ind) + "$c$($o2.Code.PadRight(9))$RST $t$(Clip $o2.Tagline ($W - $ind - 12))$RST")
    }
    $out.Add('')
    $dots = for ($i = 0; $i -lt $N; $i++) { if ($i -eq $sel) { "$(Rgb $oses[$i].Accent)$DOT$RST" } else { "$FAINT$ODOT$RST" } }
    $out.Add('  ' + ($dots -join ' ') + "   ${FAINT}* = acting chief of staff$RST")
    $out
}

if ($Static -or [Console]::IsInputRedirected -or [Console]::IsOutputRedirected) {
    (Render 0) | ForEach-Object { Write-Host $_ }
    return
}

$sel = 0
try { $sel = [Math]::Max(0, [array]::IndexOf($ORDER, (Get-Content (Join-Path $env:LOCALAPPDATA 'jarvis-os-wheel.last') -ErrorAction Stop).Trim())) } catch {}
# A console exits 10 when its own wheel was backed out of (anvil's venture wheel, esc):
# that means "take me back to the OS wheel", so the wheel spins again.
$BACK = 10
while ($true) {
    $launch = $null
    $prevCursor = [Console]::CursorVisible
    [Console]::Write("$E[?1049h$E[?25l")   # alt screen, hide cursor
    try {
        while ($true) {
            $frame = (Render $sel) -join "$E[K`n"
            [Console]::Write("$E[H$frame$E[K$E[J")
            $k = [Console]::ReadKey($true)
            switch ($k.Key) {
                { $_ -in 'UpArrow', 'K', 'W', 'LeftArrow', 'PageUp' }    { $sel = ($sel - 1 + $N) % $N; continue }
                { $_ -in 'DownArrow', 'J', 'S', 'RightArrow', 'PageDown', 'Tab' } { $sel = ($sel + 1) % $N; continue }
                'Enter' { $launch = $oses[$sel].Front; break }
                { $_ -in 'Escape', 'Q', 'Spacebar' } { break }
                default {
                    $d = [int][char]$k.KeyChar - 48
                    if ($d -ge 1 -and $d -le $N) { $sel = $d - 1 }
                }
            }
            if ($k.Key -in 'Enter', 'Escape', 'Q', 'Spacebar') { break }
        }
    } finally {
        [Console]::Write("$E[?25h$E[?1049l")   # restore screen + cursor
        [Console]::CursorVisible = $prevCursor
        try { Set-Content (Join-Path $env:LOCALAPPDATA 'jarvis-os-wheel.last') $oses[$sel].Id -ErrorAction Stop } catch {}
    }

    if (-not $launch) { break }
    $o = $oses[$sel]
    $goal = if ($o.Target) { "$($o.Metric) $ARR $($o.Target)" } else { $o.Metric }
    Write-Host "$(Rgb $o.Accent)$PTR $($o.Code)$RST $GREY$MID $goal$RST"
    if ($launch -eq 'jarvis') {
        # The kernel is the general JARVIS session at the repo root.
        Push-Location $Root
        try { & codex --sandbox workspace-write --ask-for-approval on-request }
        finally { Pop-Location }
        break
    }
    & $launch
    if ($LASTEXITCODE -ne $BACK) { break }
}
