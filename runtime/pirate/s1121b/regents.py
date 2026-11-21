import re, html, io, sys
t = io.open(sys.argv[1], encoding='utf-8', errors='ignore').read()
t = re.sub(r'(?s)<(script|style).*?</\1>', '', t)
t = re.sub(r'<' + '[' + '^' + '>]+>', ' ', t)
t = html.unescape(re.sub(r'\s+', ' ', t))
k = t.find(sys.argv[2])
print(t[max(0, k - 300):k + int(sys.argv[3])])
