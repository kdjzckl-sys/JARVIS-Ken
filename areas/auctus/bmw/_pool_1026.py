import csv,io,json,re,sys,collections,requests
sys.path.insert(0,'C:/Users/lionelke/Downloads/JARVIS/areas/auctus/bmw')
import _dedupe_1012 as dd
OUT='C:/Users/lionelke/Downloads/JARVIS/areas/auctus/bmw/_pool_1026.json'
r=requests.get('https://data.ny.gov/resource/yg7h-zjbf.csv',params={'$limit':300000},timeout=300)
rows=list(csv.DictReader(io.StringIO(r.text)))
print('dos rows',len(rows))
B=chr(92)+'b'
FR_WORDS=['coldwell','keller','kw','re/?max','century 21','compass','elliman','howard hanna','berkshire hathaway','era','better homes','sotheby','exp','realty one','weichert','exit','redfin','corcoran','halstead','brown harris','engel','fathom','lpt realty','real broker','epique','christie','houlihan','signature premier','nest seekers','serhant','bond new york','citi habitats','homesmart','united real estate','nexthome','realty executives','samson','rutenberg','fillmore','hunt real estate','nothnagle','real brokerage','william raveis','daniel gale','vylla','onekey','town residential','warburg','mortgage','insurance','title','la rosa','jpar','premier sotheby','connexions']
FR=re.compile('|'.join(B+w+B for w in FR_WORDS),re.I)
g=collections.defaultdict(list)
for x in rows:
    if (x.get('business_state') or '').upper()!='NY': continue
    g[x['business_name'].strip().upper()].append(x)
EXCL={'APARTMENT FINDERS','VIP REALTY INC','AMERICAS GROUP REALTY','OLIVER BROTHERS REALTORS','RODEO REALTY','COMMERCIAL REALTY PARTNERS','LEGENDARY REALTY LLC'}
def region(z):
    p=int(z[:3]) if z[:3].isdigit() else 0
    if 140<=p<=149: return 'WNY'
    if 120<=p<=139: return 'CNY_CAP'
    if p in (103,110,111,112,113,114,115,116,117,118,119): return 'LI_BORO'
    if 105<=p<=109: return 'HV'
    if 100<=p<=104: return 'NYC_CORE'
    return 'OTHER'
pool=collections.defaultdict(list); stats=collections.Counter()
for name,xs in g.items():
    n=len(xs)
    if not (8<=n<=60): continue
    stats['in_band']+=1
    if FR.search(name) or name in EXCL: stats['franchise_or_excluded']+=1; continue
    if dd.check(name): stats['corpus_dupe']+=1; continue
    city=collections.Counter((x['business_city'].title(),(x['business_zip'] or '')[:5]) for x in xs).most_common(1)[0][0]
    brokers=sorted({x['license_holder_name'].title() for x in xs if 'BROKER' in x['license_type'].upper() and 'ASSOC' not in x['license_type'].upper()})
    addr=collections.Counter(x['business_address_1'].title() for x in xs).most_common(1)[0][0]
    offices=len({x['business_address_1'].upper() for x in xs})
    pool[region(city[1])].append({'name':name,'n':n,'city':city[0],'zip':city[1],'addr':addr,'offices':offices,'broker_of_record':brokers[:3]})
    stats['net_new']+=1
print(dict(stats))
for k,v in pool.items():
    v.sort(key=lambda c:-c['n']); print(k,len(v))
json.dump(pool,open(OUT,'w'),indent=0)
