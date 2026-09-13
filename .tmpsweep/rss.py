import re,html,sys
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
for m in re.finditer(r'<item><title>(.*?)</title><link>(.*?)</link>',t,re.S):
    print(html.unescape(re.sub('<[^>]+>','',m.group(1)))[:80],'||',html.unescape(m.group(2))[:120])
