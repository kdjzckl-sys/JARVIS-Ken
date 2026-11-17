import json,re,sys,urllib.request,urllib.parse,concurrent.futures as cf
sys.path.insert(0,'.')
P=open('../../../areas/network/alumni/pipeline.md',encoding='utf-8').read().lower()
U=open('../../../areas/network/alumni/unverified.md',encoding='utf-8').read().lower()
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
exec(open('crawl2.py').read().split('seen=set()')[0].replace("st=sys.argv[1]; seeds=sys.argv[2].split(','); OUT=sys.argv[3]; CAP=int(sys.argv[4])",""))
allhits=[]; seenurls=set()
for f,st in (('ny2.json','ny'),('nj2.json','nj')):
    d=json.load(open(f,encoding='utf-8'))
    for h in d['hits']: h['st']=st; allhits.append(h); seenurls.add(h['url'])
# follow JSON slugs on team pages
extra=set()
for h in allhits:
    if not h['name'] or 'team' in (h['titles'] and ' '.join(h['titles']).lower()) or 'Group' in str(h['titles']):
        raw=urllib.parse.unquote(get(h['url']))
        for s in re.findall(r'"slug":"(sites/'+h['st']+r'/[^"]+)"',raw): extra.add(('https://advisor.ml.com/'+s,h['st']))
extra=[e for e in extra if e[0] not in seenurls]
print('extra member slugs',len(extra))
with cf.ThreadPoolExecutor(8) as ex:
    for (u,st),raw in zip(extra,ex.map(lambda e:get(e[0]),extra)):
        if raw.startswith('ERR'): continue
        r=parse(u,raw)
        if r: r['st']=st; r['extra']=1; allhits.append(r)
byname={}
for h in allhits:
    if h['name']: byname.setdefault(h['name'],h)
for n,h in sorted(byname.items()):
    full=n.lower(); parts=full.split()
    tag='P' if full in P else ('U' if full in U else ('u?' if parts[-1] in U and parts[0] in U else 'NEW'))
    if tag=='P': continue
    edu=[(e.get('school','')[:25],e.get('degree','')[:12],e.get('endDate','')[:4]) for e in h['edu']]
    shu=[e for e in edu if 'seton' in e[0].lower()]
    print(f"[{tag}] {n} | {h['job']} | {h['titles'][:3]} | {h['addr']} | SHU:{shu} | {h['url']}")
    if not shu: print('    snip:',h['snips'][0][:260])
print('unnamed pages:',[h['url'] for h in allhits if not h['name']])
json.dump(allhits,open('all.json','w',encoding='utf-8'),indent=1)
