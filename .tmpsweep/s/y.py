import sys,re,html,subprocess,urllib.parse,time
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
SKIP=('yahoo.com','bing.com','duckduckgo','google.','here.com','uservoice')
def go(q):
    url="https://search.yahoo.com/search?p=%s"%urllib.parse.quote(q)
    d=subprocess.run(["curl","-sL","--max-time","30","-A",UA,url],capture_output=True,text=True,encoding='utf-8',errors='replace').stdout
    out=[];seen=set()
    for m in re.finditer(r'RU=([^/]+)/RK=',d):
        u=urllib.parse.unquote(m.group(1))
        if '://' not in u: continue
        dom=u.split('/')[2]
        if any(s in dom for s in SKIP) or u in seen: continue
        seen.add(u); out.append(u)
    return out,len(d)
for q in sys.argv[1:]:
    r,n=go(q)
    print("=== [%d] %s"%(n,q))
    for u in r: print("   ",u[:150])
    time.sleep(3)
