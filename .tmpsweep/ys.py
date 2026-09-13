import re,html,sys,urllib.parse,subprocess,os
p=sys.argv[1]
t=open(p,encoding='utf-8',errors='replace').read()
out=[]
for m in re.finditer(r'RU=([^/]+)/RK=',t):
    u=urllib.parse.unquote(m.group(1))
    if u not in out: out.append(u)
# titles
titles=[html.unescape(re.sub('<[^>]+>','',x)) for x in re.findall(r'<h3 class="title[^"]*">(.*?)</h3>',t,re.S)]
for i,u in enumerate(out):
    ti=titles[i] if i<len(titles) else ''
    print(ti[:85],'||',u[:130])
