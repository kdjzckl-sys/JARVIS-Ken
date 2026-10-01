import csv,json,glob,re,sys,os
def norm(s):
    s=s.lower(); s=re.sub(r'\(.*?\)','',s); s=re.sub(r'[^a-z0-9 &]',' ',s)
    s=re.sub(r'\b(llp|llc|pc|p c|cpas?|cpa|and|co|company|associates|assoc|group|the|l l p|pllc|&)\b',' ',s)
    return ' '.join(s.split())
names=set()
for f in glob.glob('JARVIS/wiki/raw/agents/bmw/*.csv'):
    if '2026-09-30-njny-accounting' in f: continue
    try:
        for r in csv.DictReader(open(f,encoding='utf-8-sig',errors='ignore')):
            n=r.get('company') or ''
            if n: names.add(norm(n))
    except Exception as e: pass
d=json.load(open('areas/auctus/lambo/deals.json',encoding='utf-8-sig'))
items=d['deals']
for x in items:
    if isinstance(x,dict):
        for k in ('company','title','name'):
            if x.get(k): names.add(norm(str(x[k])))
for q in sys.argv[1:]:
    n=norm(q); hits=[m for m in names if n and (n==m or (len(n)>3 and (n in m or m in n)))]
    print(q,'->','DUPE '+str(hits[:3]) if hits else 'clear')
