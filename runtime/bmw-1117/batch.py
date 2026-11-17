import json
rows=json.load(open('ny_multi.json'))
skip={'WONICA REALTORS  APPRAISERS','ALTUS GROUP','METRO APPRAISAL SERVICES','ANDREW STYPE REALTY'}
# merge Rogers variants
c=[r for r in rows if r[9] and not r[8] and r[1] not in skip]
seen=set();out=[]
for r in c:
    key=r[1].replace('ROGERS  TAYLOR','ROGERS AND TAYLOR')
    if key in seen:
        for o in out:
            if o['firm']==key: o['licensees']+=r[7]
        continue
    seen.add(key); out.append({'firm':key,'addr':f"{r[4]}, {r[5]}, NY {r[2]}",'county':r[3],'licensee_count':r[0],'license_mix':r[6],'licensees':r[7],'licensed_since':r[10]})
print(len(out))
n=4
for i in range(n):
    b=out[i::n]
    json.dump(b,open(f'batch{i+1}.json','w'),indent=1)
    print(i+1,[x['firm'] for x in b])
