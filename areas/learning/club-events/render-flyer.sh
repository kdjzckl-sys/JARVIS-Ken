#!/usr/bin/env bash
# Re-export the navy flyer. Run from areas/learning/club-events.
# Recipe notes (do not re-derive — see state.md 2026-09-06):
#   · --headless=new only; plain --headless hangs on the profile lock.
#   · cygpath -m for the file:/// URL, cygpath -w for the output path.
#   · The PNG needs body padding stripped (the 10mm screen mat overflows the
#     794px window and clips the right edge). The PDF does not — the @media
#     print block in the HTML already zeroes it and pins A4.
set -e
CH="/c/Program Files/Google/Chrome/Application/chrome.exe"
[ -x "$CH" ] || CH="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

sed 's/^  padding: 10mm;$/  padding: 0;/' journey-flyer.html > "$TMP/shot.html"

echo "· PNG 1588x2246"
"$CH" --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
  --force-device-scale-factor=2 --window-size=794,1123 \
  --screenshot="$(cygpath -w "$PWD/journey-flyer.png")" \
  "file:///$(cygpath -m "$TMP/shot.html")" >/dev/null 2>&1

echo "· PDF A4 single page"
"$CH" --headless=new --disable-gpu --no-sandbox --no-pdf-header-footer \
  --print-to-pdf="$(cygpath -w "$PWD/The-Journey-Flyer-Navy.pdf")" \
  "file:///$(cygpath -m "$PWD/journey-flyer.html")" >/dev/null 2>&1

python -c "
import re,struct
d=open('journey-flyer.png','rb').read(33); print('  png ', *struct.unpack('>II',d[16:24]))
s=open('The-Journey-Flyer-Navy.pdf','rb').read().decode('latin1')
print('  pdf  pages:',len(re.findall(r'/Type\s*/Page[^s]',s)),
      'raster:',len(re.findall(r'/Subtype\s*/Image',s)),
      'box:',(re.findall(r'/MediaBox\s*\[[^\]]*\]',s) or [''])[0])"

echo "· shipping copies -> Downloads/"
cp journey-flyer.png            /c/Users/lionelke/Downloads/the-journey-flyer-a4.png
cp The-Journey-Flyer-Navy.pdf   /c/Users/lionelke/Downloads/The-Journey-Flyer-Navy.pdf
echo "done."
