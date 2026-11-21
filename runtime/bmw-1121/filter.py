import json, os, re, glob, csv, collections
OUT=os.path.dirname(os.path.abspath(__file__))
R='C:/Users/lionelke/Downloads/JARVIS'
docs=json.load(open(os.path.join(OUT,'docs.json')))
print(collections.Counter(v.get('form') for v in docs.values()))
SUF=r'\b(inc|incorporated|llc|l\.l\.c|corp|corporation|co|company|ltd|limited|lp|l\.p|llp|pllc|pc|p\.c|holdings?|group|the|plc|na|usa|us)\b'
def stem(s):
    s=s.lower(); s=re.sub(r'\(.*?\)','',s); s=s.replace('&',' and ')
    s=re.sub(r'[^a-z0-9 ]',' ',s); s=re.sub(SUF,' ',s); s=re.sub(r'\s+',' ',s).strip()
    return s
corp=set(); exact=set()
for f in glob.glob(os.path.join(R,'JARVIS','wiki','raw','agents','bmw','*.csv')):
    try:
        for row in csv.DictReader(open(f,encoding='utf-8',errors='ignore')):
            c=(row.get('company') or '').strip()
            if c:
                exact.add(c.lower()); corp.add(stem(c))
                for m in re.findall(r'\(([^)]*)\)',c):
                    corp.add(stem(m.replace('legal entity:','').replace('dba','')))
    except Exception as e: print('csverr',f,e)
dj=json.load(open(os.path.join(R,'areas','auctus','lambo','deals.json'),encoding='utf-8'))
deals=dj if isinstance(dj,list) else dj.get('deals',dj)
if isinstance(deals,dict): deals=list(deals.values())
for d in deals:
    c=(d.get('company') or d.get('name') or '') if isinstance(d,dict) else ''
    if c: exact.add(c.lower()); corp.add(stem(c))
corp.discard('')
print('corpus stems',len(corp))
json.dump(sorted(corp),open(os.path.join(OUT,'corpus_stems.json'),'w'))
FUNDRX=re.compile(r'\b(topco|parent|holdco|intermediate|midco|bidco|musical|movie|broadway|film|fund|feeder|master|spv|series [a-z0-9]+ of|investors|co-invest|coinvest|opportunit|offshore|aggregator|portfolio|reit|trust|vehicle|capital partners|equity partners|credit|lending|notes|income|dst|lp|l\.p\.?)\b',re.I)
SKIPIND={'REITS and Finance','Commercial Banking','Investing','Investment Banking','Insurance','Other Banking and Financial Services','Residential','Commercial','Other Real Estate','Oil and Gas','Coal Mining','Electric Utilities','Other Energy','Pooled Investment Fund'}
keep=[]; cnt=collections.Counter()
for k,v in docs.items():
    if v.get('err'): cnt['err']+=1; continue
    if v.get('state') not in ('NJ','NY'): cnt['addr_not_njny']+=1; continue
    ind=v.get('industry','')
    if ind in SKIPIND: cnt['skipind']+=1; continue
    if FUNDRX.search(v.get('name','')): cnt['fundname']+=1; continue
    s=stem(v['name'])
    if v['name'].lower() in exact or s in corp: cnt['dupe']+=1; continue
    keep.append((k,v))
print(cnt)
print('KEEP',len(keep))
print(collections.Counter(v['industry'] for k,v in keep).most_common())
json.dump(dict(keep),open(os.path.join(OUT,'keep.json'),'w'))
