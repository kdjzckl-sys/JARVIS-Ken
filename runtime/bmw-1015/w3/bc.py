"""Usage: python bc.py "Firm name" ["Firm 2" ...]
FINRA BrokerCheck firm lookup: CRD, main office, business phone, registration status."""
import sys, json, urllib.request, urllib.parse
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126 Safari/537.36'}


def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25) as r:
        return json.loads(r.read().decode('utf-8', 'replace'))


for name in sys.argv[1:]:
    q = urllib.parse.quote(name)
    try:
        j = get(f'https://api.brokercheck.finra.org/search/firm?query={q}&filter=active=true&hl=true&nrows=5&start=0&r=25&sort=score+desc&wt=json')
    except Exception as e:
        print('ERR', name, e); continue
    hits = j.get('hits', {}).get('hits', [])
    print(f'### {name}: {len(hits)} hits')
    for h in hits[:4]:
        s = h.get('_source', {})
        crd = s.get('firm_source_id')
        print('  ', s.get('firm_name'), '| CRD', crd, '| scope', s.get('firm_scope'), '| bc', s.get('firm_bc_scope'), '| ia', s.get('firm_ia_scope'))
        try:
            d = get(f'https://api.brokercheck.finra.org/search/firm/{crd}?hl=true&nrows=12&r=25&sort=score+desc&wt=json')
            c = json.loads(d['hits']['hits'][0]['_source']['content'])
            fa = c.get('firmAddressDetails', {})
            oa = fa.get('officeAddress', {})
            print('     office:', oa.get('street1'), oa.get('city'), oa.get('state'), '| phone:', fa.get('businessPhoneNumber'))
            bi = c.get('basicInformation', {})
            print('     status:', bi.get('bcScope'), bi.get('iaScope'), '| type:', bi.get('firmType'), '| formed:', bi.get('formedDate'))
        except Exception as e:
            print('     detail ERR', e)
