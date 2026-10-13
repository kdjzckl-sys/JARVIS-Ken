"""One-off patch (ANVIL, 2026-10-13): content-drop.ps1 enforces goals/auctus-content.md
HARD CONSTRAINTS 1 and 2 on the daily count.

The goal has said since 2026-08-25 that "a reel that breaks any of them does not count
toward the daily gate", and the gate never checked: it counted every rendered queue entry.
So the loop could meet its bar with reels carrying invented $/hour figures and the shared
`//workflow` keyword, and it did, every day. This makes the gate do what the goal says,
for Auctus only (the constraints are Auctus's), using the Reel Studio's one implementation
(os/forge/reel-studio/gates.py --hard). The BACKLOG count is unchanged on purpose: it still
counts every posting-ready reel, so the hold stays engaged and volume cannot go up.

UTF-8 BOM + CRLF kept, exact-match-once anchors, ASCII-only new text, staged then written.
Run: py -I -B os/forge/backups/2026-10-13-reel-studio/patch_content_drop.py [--apply]
"""
import os
import shutil
import sys

BS = chr(92)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
GATE = os.path.join(ROOT, "bin", "loops", "gates", "content-drop.ps1")
BOM = b"\xef\xbb\xbf"
CR = "\r\n"

EDITS = [
    ("# ASCII-only (PS 5.1 / ANSI)." + CR,
     "#" + CR +
     "# HARD CONSTRAINTS 1 + 2 (2026-10-13, ANVIL, Reel Studio). goals/auctus-content.md says" + CR +
     "# a reel that breaks a hard constraint does not count toward the daily gate. Until now" + CR +
     "# this gate counted every rendered entry, so invented $/hour figures (157 live Auctus" + CR +
     "# reels) and the shared //workflow keyword (125 of 305 captions) met the bar daily. An" + CR +
     "# Auctus reel in the window now counts only when os/forge/reel-studio/gates.py --hard" + CR +
     "# says it is clean: (1) no $/%/time figure without stat.source or an illustrative label," + CR +
     "# (2) a //keyword in the caption that no other reel, packet or posted row uses. One" + CR +
     "# implementation, shared with the studio's own gates. Fails CLOSED: if the check cannot" + CR +
     "# run, the window's Auctus reels count 0. The BACKLOG count is deliberately unchanged" + CR +
     "# (every posting-ready reel), so the hold stays engaged and volume cannot rise." + CR +
     "# ASCII-only (PS 5.1 / ANSI)." + CR),
    ("$count   = 0" + CR,
     "$count   = 0" + CR + "$auctusCands = New-Object System.Collections.ArrayList   # in-window Auctus reels, counted after the hard check" + CR),
    ("    if ($created -ge $cutoff) { $count++ }" + CR,
     "    if ($created -ge $cutoff) { if ($b -eq 'auctus') { [void]$auctusCands.Add($_.Name) } else { $count++ } }" + CR),
    ("    $Brand, $backlog, $cap, $count, $Min)" + CR,
     "    $Brand, $backlog, $cap, ($count + $auctusCands.Count), $Min)" + CR),
    ("$verdict = if ($count -ge $Min) { \"OK\" } else { \"SHORT\" }" + CR,
     "$hardNote = \"\"" + CR +
     "if ($auctusCands.Count -gt 0) {" + CR +
     "  $hc = Join-Path $RepoRoot 'os" + BS + "forge" + BS + "reel-studio" + BS + "gates.py'" + CR +
     "  $hcOut = $null; $hcExit = 99" + CR +
     "  try { $hcOut = & py -I -B $hc --hard @($auctusCands) 2>$null; $hcExit = $LASTEXITCODE } catch { $hcExit = 99 }" + CR +
     "  $v = $null" + CR +
     "  if ($hcExit -eq 0 -and $hcOut) { try { $v = ($hcOut | Out-String) | ConvertFrom-Json } catch { $v = $null } }" + CR +
     "  if ($v) {" + CR +
     "    $dirty = 0" + CR +
     "    foreach ($rid in $auctusCands) { $r = $v.$rid; if ($r -and $r.clean) { $count++ } else { $dirty++ } }" + CR +
     "    if ($dirty -gt 0) { $hardNote = \" ($dirty in-window auctus reel(s) break HARD CONSTRAINT 1 or 2 and do not count)\" }" + CR +
     "  } else {" + CR +
     "    $hardNote = \" (hard-constraint check could not run, exit $hcExit; in-window auctus reels count 0, fail closed)\"" + CR +
     "  }" + CR +
     "}" + CR +
     "$verdict = if ($count -ge $Min) { \"OK\" } else { \"SHORT\" }" + CR),
    ("Write-Output (\"content-drop[{0}]: {1} reels (<= {2}d) / min {3} [{4}]\" -f $Brand, $count, $WindowDays, $Min, $verdict)" + CR,
     "Write-Output ((\"content-drop[{0}]: {1} reels (<= {2}d) / min {3} [{4}]\" -f $Brand, $count, $WindowDays, $Min, $verdict) + $hardNote)" + CR),
]


def main():
    raw = open(GATE, "rb").read()
    if not raw.startswith(BOM):
        sys.exit("expected a UTF-8 BOM; refusing")
    text = raw[len(BOM):].decode("utf-8")
    for old, new in EDITS:
        n = text.count(old)
        if n != 1:
            sys.exit("anchor found %d times (need 1): %r" % (n, old[:70]))
        if not all(ord(c) < 128 for c in new):
            sys.exit("new text not ASCII: %r" % new[:70])
        text = text.replace(old, new)
    out = BOM + text.encode("utf-8")
    print("content-drop.ps1: %d -> %d bytes, %d edits" % (len(raw), len(out), len(EDITS)))
    if "--apply" not in sys.argv:
        print("dry run; pass --apply to write")
        return 0
    shutil.copy2(GATE, os.path.join(HERE, "content-drop.ps1.orig"))
    tmp = GATE + ".tmp-anvil"
    with open(tmp, "wb") as f:
        f.write(out)
    os.replace(tmp, GATE)
    print("applied; original in %s" % os.path.relpath(HERE, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
