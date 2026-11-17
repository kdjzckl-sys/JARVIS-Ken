import json,collections,re
d=json.load(open('nydos.json'))
down={'NEW YORK','KINGS','QUEENS','BRONX','RICHMOND','NASSAU','SUFFOLK','WESTCHESTER','ROCKLAND','ORANGE','PUTNAM','DUTCHESS'}
def norm(s): return re.sub(r'[^A-Z0-9 ]','',(s or '').upper()).replace(' INC','').replace(' LLC','').replace(' LTD','').replace(' CORP','').strip()
g=collections.defaultdict(list)
for r in d:
    if r.get('st')!='NY': continue
    k=(norm(r.get('prin_bus_name')), (r.get('zip_code') or '')[:5])
    g[k].append(r)
nat=re.compile(r'CBRE|CUSHMAN|JLL|JONES LANG|COLLIERS|CHASE|JPMORGAN|BBG|BOWERY|NEWMARK|INTEGRA|CLEAR CAPITAL|WELLS|BANK|NATIONAL|KROLL|MARSHALL|DUFF|NEWMARK|LANDMARK DIVIDEND|VALBRIDGE|COSTAR|NEWGEN|ACCURATE GROUP|SOLIDIFI|AMC|MORTGAGE|COUNTY OF|CITY OF|STATE OF|DEPARTMENT|ASSESS|FEDERAL|CREDIT UNION|SAVINGS|NOVOGRADAC|DELOITTE|KPMG|ERNST|PWC|PRICEWATERHOUSE|AVISON|COLLIER|STOUT|HOULIHAN|KEYBANK|CITIBANK|TD BANK|M&T|SANTANDER|CAPITAL ONE|FANNIE|FREDDIE|HUD')
rows=[]
for (n,z),rs in g.items():
    if len(rs)<2: continue
    c=rs[0].get('county','')
    names=sorted(set(x['applicant_name'] for x in rs))
    if len(names)<2: continue
    lt=collections.Counter('CG' if 'GENERAL' in x['license_type'] else ('CR' if 'RESIDENTIAL' in x['license_type'] else ('AS' if 'ASSIST' in x['license_type'] else 'LIC')) for x in rs)
    rows.append((len(names),n,z,c,rs[0]['prin_bus_addr1'],rs[0]['business_city'],dict(lt),names,bool(nat.search(n)), c in down, min(x['org_date'][:4] for x in rs)))
rows.sort(key=lambda r:-r[0])
json.dump(rows,open('ny_multi.json','w'))
print('multi-licensee NY firms:',len(rows),' downstate:',sum(r[9] for r in rows),' nat-flag:',sum(r[8] for r in rows))
for r in rows:
    if r[8]: continue
    print(r[0],'|',r[1],'|',r[5],r[3],r[2],'|',r[6],'| since',r[10],'|',', '.join(r[7][:4]))
