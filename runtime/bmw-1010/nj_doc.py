"""Fetch an SEC doc (needs SEC UA) and print plain text slice. Usage: python nj_doc.py <url> [maxchars]"""
import sys, re, html, urllib.request
UA = {'User-Agent': 'Auctus Systems Research kenneth.lionel73@gmail.com'}
url = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
    t = r.read().decode('utf-8', 'replace')
t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
t = re.sub(r'\s+', ' ', t)
i = t.find('Item 5.02')
print(t[max(0, i - 200): i + n] if i >= 0 else t[:n])
