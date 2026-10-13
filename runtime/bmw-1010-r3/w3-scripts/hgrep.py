"""Strip HTML from a saved file and print windows around a keyword (case-insensitive regex).
Usage: python -I hgrep.py <file> <regex> [window] [max]
Use regex 'LINKS' to dump all hrefs; 'TEXT' to dump the stripped text (first 20000 chars or [window] chars)."""
import sys, re, html
f, kw = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 400
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 6
raw = open(f, encoding='utf-8', errors='replace').read()
if kw == 'LINKS':
    seen = set()
    for m in re.finditer(r'href=["\']([^"\']+)["\']', raw, re.I):
        u = html.unescape(m.group(1))
        if u not in seen:
            seen.add(u)
            print(u.encode('ascii', 'replace').decode())
    sys.exit(0)
t = re.sub(r'(?is)<script.*?</script>|<style.*?</style>', ' ', raw)
t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
t = re.sub(r'\s+', ' ', t)
if kw == 'TEXT':
    print(t[:w if w > 400 else 20000].encode('ascii', 'replace').decode())
    sys.exit(0)
n = 0
for m in re.finditer(kw, t, re.I):
    print('...', t[max(0, m.start() - w): m.end() + w].encode('ascii', 'replace').decode(), '...\n')
    n += 1
    if n >= mx:
        break
print('hits', n, 'len', len(t))
