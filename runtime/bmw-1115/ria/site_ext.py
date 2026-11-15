import re, sys, html, glob, os
# usage: python -I site_ext.py <file.html> ...
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
PH = re.compile(r'(?:\+?1[\s\.-]?)?\(?\b\d{3}\)?[\s\.-]\d{3}[\s\.-]\d{4}\b')
TTL = re.compile(r'(Chief Executive|CEO|President|Chief Operating|COO|Managing Partner|Managing Director|Founder|Chairman|Chief Financial|CFO|Chief Technology|Chief Investment)', re.I)
for fn in sys.argv[1:]:
    t = open(fn, encoding='utf-8', errors='replace').read()
    tel = sorted(set(re.findall(r'tel:([+\d\-\.\(\) %20]+)', t)))
    txt = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', t, flags=re.S | re.I)
    links = re.findall(r'href="([^"]*(?:team|leadership|people|about|contact|careers|news)[^"]*)"', txt, re.I)
    txt = html.unescape(re.sub(r'<[^>]+>', chr(10), txt))
    lines = [re.sub(r'\s+', ' ', x).strip() for x in txt.split(chr(10))]
    lines = [x for x in lines if x]
    ph = sorted(set(PH.findall(' '.join(lines))))[:6]
    print('##', os.path.basename(fn), 'tel:', tel[:4], 'ph:', ph)
    print('   links:', sorted(set(links))[:8])
    n = 0
    for i, x in enumerate(lines):
        if TTL.search(x) and len(x) < 80 and n < 6:
            print('   T:', (lines[i - 1][:40] if i else ''), '|', x)
            n += 1
