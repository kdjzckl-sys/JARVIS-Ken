#!/usr/bin/env bash
# Re-export the Nasdaq save-the-date. Run from areas/unity/nasdaq.
# Recipe is journey-flyer's, unchanged — see club-events/render-flyer.sh:
#   --headless=new only (plain --headless hangs on the profile lock);
#   cygpath -m for the file:/// URL, cygpath -w for the output path;
#   the PNG needs body padding stripped (the 10mm screen mat overflows the
#   794px window and clips the right edge). The PDF does not.
# Regenerate nasdaq-flyer.html from _flyer.tpl.html + _fonts.css + _logo.svg.html
# first if you edited the template; never hand-edit nasdaq-flyer.html.
set -e
CH="/c/Program Files/Google/Chrome/Application/chrome.exe"
[ -x "$CH" ] || CH="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

sed 's/^  padding: 10mm;$/  padding: 0;/' nasdaq-flyer.html > "$TMP/shot.html"

echo "- PNG 1588x2246"
"$CH" --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
  --force-device-scale-factor=2 --window-size=794,1123 \
  --screenshot="$(cygpath -w "$PWD/nasdaq-flyer.png")" \
  "file:///$(cygpath -m "$TMP/shot.html")" >/dev/null 2>&1

echo "- PDF A4 single page"
"$CH" --headless=new --disable-gpu --no-sandbox --no-pdf-header-footer \
  --print-to-pdf="$(cygpath -w "$PWD/Unity-Trendsetters-x-Nasdaq-Save-the-Date.pdf")" \
  "file:///$(cygpath -m "$PWD/nasdaq-flyer.html")" >/dev/null 2>&1

python -c "
import re,struct
d=open('nasdaq-flyer.png','rb').read(33); print('  png ', *struct.unpack('>II',d[16:24]))
s=open('Unity-Trendsetters-x-Nasdaq-Save-the-Date.pdf','rb').read().decode('latin1')
print('  pdf  pages:',len(re.findall(r'/Type\s*/Page[^s]',s)),
      'raster:',len(re.findall(r'/Subtype\s*/Image',s)),
      'box:',(re.findall(r'/MediaBox\s*\[[^\]]*\]',s) or [''])[0])"

echo "- shipping copies -> Downloads/"
cp nasdaq-flyer.png /c/Users/lionelke/Downloads/unity-nasdaq-save-the-date-a4.png
cp Unity-Trendsetters-x-Nasdaq-Save-the-Date.pdf /c/Users/lionelke/Downloads/
echo "done."
