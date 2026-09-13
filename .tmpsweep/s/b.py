import sys,re,html,subprocess,urllib.parse,base64,time
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
def dec(u):
    m=re.search(r'[?&]u=a1([^&"]+)',u)
    if not m: return u
    s=m.group(1)+'='*(-len(m.group(1))%4)
    try: return base64.urlsafe_b64decode(s).decode('utf-8','replace')
    except Exception: return u
def go(q,first=1):
    url="https://www.bing.com/search?q=%s&mkt=en-US&cc=US&setmkt=en-us&setlang=en-us&count=30&first=%d"%(urllib.parse.quote(q),first)
    d=subprocess.run(["curl","-sL","--max-time","35","-A",UA,url],capture_output=True,text=True,encoding='utf-8',errors='replace').stdout
    out=[];seen=set()
    for m in re.finditer(r'<h2[^>]*>\s*<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>',d,re.S):
        u=dec(html.unescape(m.group(1))); t=re.sub('<[^>]+>','',m.group(2))
        if '://' not in u or u in seen: continue
        seen.add(u); out.append((html.unescape(t),u))
    return out
for q in sys.argv[1:]:
    print("=== "+q)
    r=go(q)
    if len(r)<3: r=go(q)
    for t,u in r[:20]: print("   ",t[:72],"|",u[:125])
    time.sleep(2)
