"""Strip HTML from a saved file and print windows around a keyword. Usage: python nj_grep.py <file> <keyword> [window] [max]"""
import sys, re, html
f, kw = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 400
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 6
t = open(f, encoding='utf-8', errors='replace').read()
t = re.sub(r'(?is)<script.*?</script>|<style.*?</style>', ' ', t)
t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
t = re.sub(r'\s+', ' ', t)
n = 0
for m in re.finditer(re.escape(kw), t, re.I):
    print('...', t[max(0, m.start() - w): m.end() + w].encode('ascii', 'replace').decode(), '...\n')
    n += 1
    if n >= mx: break
print('hits', n, 'len', len(t))
