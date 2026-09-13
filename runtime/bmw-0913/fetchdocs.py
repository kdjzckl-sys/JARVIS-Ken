import urllib.request, json, time, os, re, xml.etree.ElementTree as ET
UA={'User-Agent':'Auctus Systems Research kenneth.lionel73@gmail.com'}
OUT=r'C:\Users\lionelke\Downloads\JARVIS\runtime\bmw-0913'
njny=json.load(open(os.path.join(OUT,'njny.json')))
res={}
if os.path.exists(os.path.join(OUT,'docs.json')):
    res=json.load(open(os.path.join(OUT,'docs.json')))
def get(url,tries=4):
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=40).read()
        except Exception:
            time.sleep(1.0*(i+1))
    return None
def txt(el,path):
    x=el.find(path)
    return (x.text or '').strip() if x is not None and x.text else ''
n=0
for adsh,v in njny.items():
    if adsh in res: continue
    cik=v['ciks'][0].lstrip('0')
    a=adsh.replace('-','')
    url=f'https://www.sec.gov/Archives/edgar/data/{cik}/{a}/primary_doc.xml'
    b=get(url)
    n+=1
    if not b:
        res[adsh]={'err':1}; continue
    try:
        root=ET.fromstring(b)
    except Exception:
        res[adsh]={'err':2}; continue
    pi=root.find('primaryIssuer')
    d={}
    if pi is not None:
        d['name']=txt(pi,'entityName')
        ad=pi.find('issuerAddress')
        if ad is not None:
            d['city']=txt(ad,'city'); d['state']=txt(ad,'stateOrCountry'); d['street']=txt(ad,'street1'); d['zip']=txt(ad,'zipCode')
        d['phone']=txt(pi,'issuerPhoneNumber')
        d['yoi']=txt(pi,'yearOfInc/value') or txt(pi,'yearOfInc/yearOfIncorporation')
        d['entType']=txt(pi,'entityType')
    ii=root.find('offeringData/industryGroup')
    if ii is not None:
        d['industry']=txt(ii,'industryGroupType')
        d['sub']=txt(ii,'investmentFundInfo/investmentFundType')
    od=root.find('offeringData')
    if od is not None:
        d['sold']=txt(od,'offeringSalesAmounts/totalAmountSold')
        d['offered']=txt(od,'offeringSalesAmounts/totalOfferingAmount')
        d['remain']=txt(od,'offeringSalesAmounts/totalRemaining')
        d['rev']=txt(od,'issuerSize/revenueRange') or txt(od,'issuerSize/aggregateNetAssetValueRange')
        d['dateFirstSale']=txt(od,'typeOfFiling/dateOfFirstSale/value') or txt(od,'dateOfFirstSale/value')
    rp=[]
    for p in root.findall('.//relatedPersonsList/relatedPersonInfo'):
        nm=p.find('relatedPersonName')
        fn=txt(nm,'firstName'); ln=txt(nm,'lastName'); mn=txt(nm,'middleName')
        rel=[x.text for x in p.findall('relatedPersonRelationshipList/relationship') if x.text]
        rp.append({'n':' '.join(x for x in [fn,mn,ln] if x),'r':rel})
    d['people']=rp
    d['fdate']=v['date']
    res[adsh]=d
    if n%250==0:
        json.dump(res,open(os.path.join(OUT,'docs.json'),'w'))
        print(n,len(res),flush=True)
    time.sleep(0.09)
json.dump(res,open(os.path.join(OUT,'docs.json'),'w'))
print('DONE',len(res))
