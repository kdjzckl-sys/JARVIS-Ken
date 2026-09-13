import urllib.request, urllib.error, json, time, datetime, re, os, sys

UA={'User-Agent':'Auctus Systems Research kenneth.lionel73@gmail.com'}
OUT=r'C:\Users\lionelke\Downloads\JARVIS\runtime\bmw-0913'

def get(url, tries=5):
    for i in range(tries):
        try:
            r=urllib.request.Request(url, headers=UA)
            return urllib.request.urlopen(r, timeout=45).read()
        except Exception as e:
            time.sleep(1.5*(i+1))
    return None

start=datetime.date(2026,1,1); end=datetime.date(2026,5,31)
hits={}
d=start
while d<=end:
    d2=min(d+datetime.timedelta(days=9), end)
    frm=0
    while True:
        url=f'https://efts.sec.gov/LATEST/search-index?q=%22%22&forms=D&startdt={d}&enddt={d2}&from={frm}'
        b=get(url)
        if not b: break
        try: j=json.loads(b)
        except: break
        hh=j.get('hits',{}).get('hits',[])
        tot=j.get('hits',{}).get('total',{}).get('value',0)
        for h in hh:
            s=h['_source']
            adsh=h['_id'].split(':')[0]
            hits[adsh]={'name':(s.get('display_names') or [''])[0],'ciks':s.get('ciks'),'states':s.get('biz_states'),'date':s.get('file_date')}
        frm+=len(hh)
        if not hh or frm>=tot or frm>=9900: break
        time.sleep(0.12)
    print(d, d2, len(hits), flush=True)
    d=d2+datetime.timedelta(days=1)

json.dump(hits, open(os.path.join(OUT,'alld.json'),'w'), indent=0)
print('TOTAL', len(hits))
njny={k:v for k,v in hits.items() if v['states'] and any(s in ('NJ','NY') for s in v['states'])}
print('NJNY', len(njny))
json.dump(njny, open(os.path.join(OUT,'njny.json'),'w'), indent=0)
