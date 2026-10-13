import re, sys, glob, os, html
D = 'C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1010-r3/raw/w4'
seen = set()
for f in sorted(glob.glob(os.path.join(D, 'esd_*.html')), key=lambda x: int(re.findall(r'_(\d+)\.html', x)[0])):
    t = open(f, encoding='utf-8', errors='ignore').read()
    for m in re.finditer(r'href="(/esd-media-center/press-releases/[^"]+)"[^>]*>(.*?)</a>', t, re.S):
        u, h = m.group(1), re.sub(r'<[^>]+>', '', m.group(2)).strip()
        h = html.unescape(' '.join(h.split()))
        if not h or u in seen:
            continue
        seen.add(u)
        # find a date after the link
        rest = t[m.end():m.end() + 600]
        d = re.search(r'(January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, 20\d\d', rest)
        print((d.group(0) if d else '?') + ' | ' + h + ' | ' + u)
