"""Fetch every AEC Advisors /team/<slug> page linked from raw/aec_people.html and print name | title line."""
import re, sys, urllib.request, html as H
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126 Safari/537.36'}
s = open('raw/aec_people.html', encoding='utf-8', errors='replace').read()
slugs = sorted(set(re.findall(r'href="(/team/[a-z0-9-]+)/?"', s)))
for sl in slugs:
    try:
        r = urllib.request.urlopen(urllib.request.Request('https://www.aecadvisors.com' + sl, headers=UA), timeout=25).read().decode('utf-8', 'replace')
    except Exception as e:
        print(sl, 'ERR'); continue
    r = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r)
    lines = [l.strip() for l in H.unescape(re.sub('<[^>]+>', '\n', r)).split('\n') if l.strip()]
    t = ' | '.join(lines)
    m = re.search(r'(Managing Director|Managing Partner|Partner|Principal|President|Chief [A-Za-z ]+Officer|Director[A-Za-z ,&]*|Vice President|Associate|Analyst|Senior Associate|Controller|Office Manager|Operations[A-Za-z ]*|Manager[A-Za-z ,]*|Executive Assistant|CEO|COO|CFO)', t)
    tm = re.search(r'<title>(.*?)</title>', r)
    i = t.find(m.group(1)) if m else -1
    print(sl, '|', (t[max(0, i - 60): i + 60] if i >= 0 else '??'))
