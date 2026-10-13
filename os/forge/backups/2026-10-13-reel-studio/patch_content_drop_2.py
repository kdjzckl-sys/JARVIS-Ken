"""Second patch (ANVIL, 2026-10-13): run the hard check with ErrorActionPreference=Continue.

PS 5.1 trap: under $ErrorActionPreference="Stop", ANY stderr line from a native exe that is
redirected (2>$null) becomes a terminating NativeCommandError, so a harmless warning would
zero the Auctus count. The exit code and the JSON decide; stderr does not.
Run: py -I -B os/forge/backups/2026-10-13-reel-studio/patch_content_drop_2.py [--apply]
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
GATE = os.path.join(ROOT, "bin", "loops", "gates", "content-drop.ps1")
BOM = b"\xef\xbb\xbf"
CR = "\r\n"
OLD = "  try { $hcOut = & py -I -B $hc --hard @($auctusCands) 2>$null; $hcExit = $LASTEXITCODE } catch { $hcExit = 99 }" + CR
NEW = ("  $prevEap = $ErrorActionPreference; $ErrorActionPreference = 'Continue'   # PS 5.1: redirected stderr under Stop throws" + CR +
       "  try { $hcOut = & py -I -B $hc --hard @($auctusCands) 2>$null; $hcExit = $LASTEXITCODE } catch { $hcExit = 99 } finally { $ErrorActionPreference = $prevEap }" + CR)


def main():
    raw = open(GATE, "rb").read()
    if not raw.startswith(BOM):
        sys.exit("expected a BOM; refusing")
    text = raw[3:].decode("utf-8")
    if text.count(OLD) != 1:
        sys.exit("anchor found %d times; refusing" % text.count(OLD))
    out = BOM + text.replace(OLD, NEW).encode("utf-8")
    print("content-drop.ps1: %d -> %d bytes" % (len(raw), len(out)))
    if "--apply" in sys.argv:
        tmp = GATE + ".tmp-anvil"
        with open(tmp, "wb") as f:
            f.write(out)
        os.replace(tmp, GATE)
        print("applied")
    return 0


if __name__ == "__main__":
    sys.exit(main())
