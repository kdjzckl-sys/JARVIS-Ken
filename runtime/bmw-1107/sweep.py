import urllib.request, json, time, datetime, os, sys
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
UA={'User-Agent':'Auctus Systems Research kenneth.lionel73@gmail.com'}
OUT=os.path.dirname(os.path.abspath(__file__))
def get(url, tries=5):
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45).read()
        except Exception:
            time.sleep(1.5*(i+1))
    return None
start=datetime.date(2026,10,16); end=datetime.date(2026,11,6)
hits={}
for form in ('D','D/A'):
    d=start
    while d<=end:
        d2=min(d+datetime.timedelta(days=4), end)
        frm=0
        while True:
            url=f'https://efts.sec.gov/LATEST/search-index?q=%22%22&forms={form}&startdt={d}&enddt={d2}&from={frm}'
            b=get(url)
            if not b: print('FAIL',url,flush=True); break
            try: j=json.loads(b)
            except Exception: break
            hh=j.get('hits',{}).get('hits',[]); tot=j.get('hits',{}).get('total',{}).get('value',0)
            for h in hh:
                s=h['_source']; adsh=h['_id'].split(':')[0]
                hits[adsh]={'name':(s.get('display_names') or [''])[0],'ciks':s.get('ciks'),'states':s.get('biz_states'),'date':s.get('file_date'),'form':s.get('form') or form}
            frm+=len(hh)
            if not hh or frm>=tot or frm>=9900: break
            time.sleep(0.12)
        print(form, d, d2, len(hits), flush=True)
        d=d2+datetime.timedelta(days=1)
json.dump(hits, open(os.path.join(OUT,'alld.json'),'w'))
njny={k:v for k,v in hits.items() if v['states'] and any(s in ('NJ','NY') for s in v['states'])}
print('TOTAL',len(hits),'NJNY',len(njny),flush=True)
json.dump(njny, open(os.path.join(OUT,'njny.json'),'w'))
def txt(el,path):
    if el is None: return ''
    x=el.find(path)
    return (x.text or '').strip() if x is not None and x.text else ''
def fetch(item):
    adsh,v=item
    cik=v['ciks'][0].lstrip('0'); a=adsh.replace('-','')
    b=get(f'https://www.sec.gov/Archives/edgar/data/{cik}/{a}/primary_doc.xml')
    time.sleep(0.15)
    if not b: return adsh,{'err':1,'name':v['name']}
    try: root=ET.fromstring(b)
    except Exception: return adsh,{'err':2,'name':v['name']}
    pi=root.find('primaryIssuer'); d={'cik':cik,'form':v['form']}
    d['name']=txt(pi,'entityName'); ad=pi.find('issuerAddress') if pi is not None else None
    d['city']=txt(ad,'city'); d['state']=txt(ad,'stateOrCountry'); d['street']=txt(ad,'street1'); d['zip']=txt(ad,'zipCode')
    d['phone']=txt(pi,'issuerPhoneNumber'); d['entType']=txt(pi,'entityType')
    d['yoi']=txt(pi,'yearOfInc/value')
    od=root.find('offeringData')
    d['industry']=txt(od,'industryGroup/industryGroupType'); d['fundType']=txt(od,'industryGroup/investmentFundInfo/investmentFundType')
    d['sold']=txt(od,'offeringSalesAmounts/totalAmountSold'); d['offered']=txt(od,'offeringSalesAmounts/totalOfferingAmount'); d['remain']=txt(od,'offeringSalesAmounts/totalRemaining')
    d['rev']=txt(od,'issuerSize/revenueRange') or txt(od,'issuerSize/aggregateNetAssetValueRange')
    d['dateFirstSale']=txt(od,'typeOfFiling/dateOfFirstSale/value')
    d['ninv']=txt(od,'investors/totalNumberAlreadyInvested')
    d['sig']=[ (txt(s,'nameOfSigner'), txt(s,'signatureTitle')) for s in root.findall('.//signatureBlock/signature')]
    rp=[]
    for p in root.findall('.//relatedPersonsList/relatedPersonInfo'):
        nm=p.find('relatedPersonName')
        rp.append({'n':' '.join(x for x in [txt(nm,'firstName'),txt(nm,'middleName'),txt(nm,'lastName')] if x),
                   'r':[x.text for x in p.findall('relatedPersonRelationshipList/relationship') if x.text],
                   'c':txt(p,'relationshipClarification')})
    d['people']=rp; d['fdate']=v['date']
    return adsh,d
res={}
with ThreadPoolExecutor(6) as ex:
    for i,(k,d) in enumerate(ex.map(fetch, njny.items())):
        res[k]=d
        if i%200==0: print('docs',i,flush=True)
json.dump(res, open(os.path.join(OUT,'docs.json'),'w'))
print('DONE',len(res),'errs',sum(1 for v in res.values() if v.get('err')))
