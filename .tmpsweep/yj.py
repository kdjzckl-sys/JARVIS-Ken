import re,sys
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
u=re.findall(r'href="(https?://[^"]+)"',t)
bad=('yahoo.co.jp','yimg','yahoo.com','lycorp','lycbiz','yahoo-net','zillow','redfin','remax.com','century21','coldwellbanker','weichert','realtor.com','homes.com','trulia','apartments.com','rent.com','zumper','yelp.com','thumbtack','bbb.org','facebook','linkedin','indeed','wikipedia','google','mapquest','manta.com','buzzfile','dnb.com')
seen=[]
for x in u:
    d=x.split('/')[2]
    if any(b in x for b in bad): continue
    if d in seen: continue
    seen.append(d); print(x[:130])
