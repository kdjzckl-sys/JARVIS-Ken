import sys,re,html,subprocess,urllib.parse,time,os,json,base64
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
SKIP=('yahoo.com','bing.com','duckduckgo','google.','here.com','uservoice','microsoft.com')
CACHE='cache.json'
cache=json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def curl(*a):
    return subprocess.run(["curl","-sL","--max-time","35","-A",UA]+list(a),capture_output=True,text=True,encoding='utf-8',errors='replace').stdout
def ddg(q):
    for i in range(6):
        d=curl("-X","POST","--data-urlencode","q=%s"%q,"https://lite.duckduckgo.com/lite/")
        if len(d)>18000:
            out=[];seen=set()
            for m in re.finditer(r'<a[^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>', d, re.S):
                u=html.unescape(m.group(1)); t=re.sub('<[^>]+>','',m.group(2)).strip()
                dom=u.split('/')[2]
                if any(s in dom for s in SKIP) or u in seen or not t: continue
                seen.add(u); out.append((t,u))
            if out: return out
        time.sleep(25+i*20)
    return []
def bing(q):
    d=curl("https://www.bing.com/search?q=%s&count=30"%urllib.parse.quote(q))
    out=[];seen=set()
    for m in re.finditer(r'<h2[^>]*>\s*<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', d, re.S):
        u=html.unescape(m.group(1))
        mm=re.search(r'[?&]u=a1([^&"]+)',u)
        if mm:
            s=mm.group(1)+'='*(-len(mm.group(1))%4)
            try: u=base64.urlsafe_b64decode(s).decode('utf-8','replace')
            except Exception: pass
        t=re.sub('<[^>]+>','',m.group(2)).strip()
        if '://' not in u: continue
        dom=u.split('/')[2]
        if any(s in dom for s in SKIP) or u in seen: continue
        seen.add(u); out.append((html.unescape(t),u))
    return out
for q in sys.argv[1:]:
    if q in cache: r=cache[q]; src='cache'
    else:
        r=ddg(q); src='ddg'
        if not r: r=bing(q); src='bing'
        cache[q]=r; json.dump(cache,open(CACHE,'w'))
    print("=== [%s] %s"%(src,q))
    for t,u in r[:20]: print("   ",t[:70],"|",u[:130])
