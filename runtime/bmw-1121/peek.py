"""Usage: python peek.py URL [keyword ...]  -- fetch a page, print visible text around keywords + same-site links."""
import re, html, sys, urllib.request
url = sys.argv[1]; keys = sys.argv[2:]
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    t = urllib.request.urlopen(req, timeout=25).read().decode('utf-8', 'ignore')
except Exception as e:
    print('ERR', e); sys.exit(0)
people = re.findall(r'"@type":"Person","name":"([^"]+)"(?:,"jobTitle":"([^"]+)")?', t)
if people:
    print('PERSONS', people)
s = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', t, flags=re.S)
s = html.unescape(re.sub(r'<[^>]+>', ' ', s)); s = re.sub(r'\s+', ' ', s)
print('PHONES', sorted(set(re.findall(r'\(?\d{3}\)?[-. ]\d{3}[-. ]\d{4}', s))))
if not keys:
    print(s[:2500])
for k in keys:
    for i, x in enumerate(re.finditer(k, s, flags=re.I)):
        print('..', s[max(0, x.start() - 120):x.start() + 160])
        if i >= 2:
            break
dom = re.sub(r'^https?://(www\.)?', '', url).split('/')[0]
links = sorted(set(re.findall(r'href="(https?://(?:www\.)?' + re.escape(dom) + r'/[^"#?]*)"', t)))
print('LINKS', links[:40])
