import sys, re, urllib.request, concurrent.futures as cf
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
B='https://advisor.ml.com'
def get(u):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=30).read().decode('utf-8','ignore')
    except Exception as e: return 'ERR '+str(e)[:80]
st=sys.argv[1]; seeds=sys.argv[2].split(',')
offices=set(); frontier=[f'{B}/sites/{st}/{s}' for s in seeds]+[f'{B}/sites/{st}']
done=set()
for rnd in range(3):
    frontier=[u for u in frontier if u not in done]
    if not frontier: break
    with cf.ThreadPoolExecutor(6) as ex: raws=list(ex.map(get,frontier))
    nxt=[]
    for u,r in zip(frontier,raws):
        done.add(u)
        if r.startswith('ERR'): print('ERR',u,r[:50]); continue
        offices.add(u.split(B)[1])
        for m in re.finditer(r'href="(?:https://advisor\.ml\.com)?(/sites/'+st+r'/[^"/#?]+)/?"',r):
            p=m.group(1)
            if p not in offices and B+p not in done: nxt.append(B+p)
    frontier=list(set(nxt))
    print('round',rnd,'offices',len(offices),'next',len(frontier))
print(','.join(sorted(o.replace('/sites/','') for o in offices if o.count('/')==3)))
