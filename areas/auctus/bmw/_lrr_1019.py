import json,re
d=json.load(open('C:/Users/lionelke/Downloads/JARVIS/areas/auctus/bmw/_pool_1019.json',encoding='utf-8'))
LRR={'Albany','Amsterdam','Auburn','Binghamton','Buffalo','Cheektowaga','Elmira','Gloversville','Jamestown','Niagara Falls','Rome','Schenectady','Syracuse','Troy','Utica','Watertown','Spring Valley','Middletown','Newburgh','Kingston','Poughkeepsie','Yonkers','Mount Vernon','New Rochelle'}
NAT=re.compile(r'CBRE|CUSHMAN|JLL|NEWMARK|MARCUS|COLLIERS|KW |PYRAMID|HUNT|NOTHNAGLE|HOWARD|RE/MAX|REMAX',re.I)
out=[]
for k,v in d.items():
  for r in v:
    if r['city'] in LRR and not NAT.search(r['name']): out.append(r)
out.sort(key=lambda r:(r['city'],-r['n']))
for r in out: print('%-14s %3d | %-45s | %s | off=%s | %s'%(r['city'],r['n'],r['name'][:45],r['addr'][:28],r['offices'],'; '.join(r['broker_of_record'])[:50]))
print(len(out))
