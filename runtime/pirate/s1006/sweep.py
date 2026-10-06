import sys,re,html,json,gzip,urllib.request,urllib.parse,concurrent.futures as cf,ssl,os,time
import sys; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
ctx=ssl.create_default_context()
OUT=sys.argv[1]; doms=sys.argv[2:]
PAT=re.compile(r'(people|team|bio|professional|leadership|person|profile|staff|member|who-we-are|our-firm|executive|partner|advisor|employee|directory)',re.I)
def get(u,t=20):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA,"Accept":"*/*"}),timeout=t,context=ctx)
        b=r.read(4_000_000)
        if u.endswith('.gz') or b[:2]==b'\x1f\x8b':
            try:b=gzip.decompress(b)
            except Exception:pass
        return r.status,b.decode('utf-8','ignore')
    except urllib.error.HTTPError as e: return e.code,''
    except Exception as e: return -1,''
def locs(x): return [html.unescape(l.strip()) for l in re.findall(r'<loc>\s*(.*?)\s*</loc>',x,re.S)]
def text(h):
    h=re.sub(r'<script.*?</script>',' ',h,flags=re.S|re.I);h=re.sub(r'<style.*?</style>',' ',h,flags=re.S|re.I)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h)))
def sweep(d):
    st=0
    if "@" in d: d,st=d.split("@");st=int(st)
    rep={"dom":d,"start":st}
    base=None;seeds=[]
    for b in ("https://www."+d,"https://"+d):
        s,x=get(b+"/robots.txt",12)
        if s==200:
            seeds+= [l.split(':',1)[1].strip() for l in x.splitlines() if l.lower().startswith('sitemap:')]
        for p in ("/sitemap.xml","/sitemap_index.xml","/wp-sitemap.xml"):
            s,x=get(b+p,15)
            if s==200 and '<loc>' in x: seeds.append(b+p)
        if seeds: base=b;break
    seeds=list(dict.fromkeys(seeds))
    if not seeds: rep["err"]="no sitemap";return rep,[]
    urls=[];seen=set();q=[(u,0) for u in seeds]
    while q and len(seen)<60:
        u,dep=q.pop(0)
        if u in seen: continue
        seen.add(u);s,x=get(u)
        if s!=200: continue
        L=locs(x)
        if '<sitemapindex' in x or (L and all(re.search(r'\.xml(\.gz)?($|\?)',l) for l in L[:5])):
            subs=L
            pref=[l for l in subs if PAT.search(l)]
            if pref and len(subs)>8: subs=pref+[l for l in subs if re.search(r'page|post',l,re.I) and l not in pref][:3]
            q+= [(l,dep+1) for l in subs[:40]]
        else: urls+=L
    urls=list(dict.fromkeys(urls))
    bio=[u for u in urls if PAT.search(urllib.parse.urlparse(u).path)]
    rep["sitemap_urls"]=len(urls);rep["bio_urls"]=len(bio)
    bio=bio[st:st+2200]
    hits=[];edu=0;ok=0
    def f(u):
        s,x=get(u,20)
        if s!=200:return u,None
        return u,text(x)
    with cf.ThreadPoolExecutor(16) as ex:
        for u,t in ex.map(f,bio):
            if t is None:continue
            ok+=1
            tl=t.lower()
            if 'universit' in tl or 'b.a.' in tl or 'b.s.' in tl or 'mba' in tl: edu+=1
            i=tl.find('seton hall')
            while i>=0:
                hits.append({"url":u,"ctx":t[max(0,i-700):i+250]})
                i=tl.find('seton hall',i+400)
    rep["fetched"]=ok;rep["edu"]=edu;rep["hits"]=len(hits)
    return rep,hits
allh=[]
with cf.ThreadPoolExecutor(8) as ex:
    for rep,h in ex.map(sweep,doms):
        print(json.dumps(rep),flush=True);allh+=h
        json.dump(allh,open(OUT,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(allh,open(OUT,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print("TOTAL HITS",len(allh))
