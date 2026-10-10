"""EDGAR Form D lookup. Usage: python nj_formd.py "Company Name" ["Company 2" ...]
Prints each Form D hit (entity, filed date, address, phone, related persons) from efts full-text search."""
import sys, json, re, time, urllib.request, urllib.parse
UA = {'User-Agent': 'Auctus Systems Research kenneth.lionel73@gmail.com'}
def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode('utf-8', 'replace')
def tag(x, t):
    m = re.search(r'<' + t + r'>(.*?)</' + t + r'>', x, re.S)
    return m.group(1).strip() if m else ''
for name in sys.argv[1:]:
    q = urllib.parse.quote('"' + name + '"')
    try:
        js = json.loads(get(f'https://efts.sec.gov/LATEST/search-index?q={q}&forms=D'))
    except Exception as e:
        print('ERR', name, e); continue
    hits = js.get('hits', {}).get('hits', [])
    print(f'### {name}: {len(hits)} Form D hits')
    seen = set()
    for h in hits[:4]:
        s = h['_source']; adsh = h['_id'].split(':')[0]
        cik = s.get('ciks', [''])[0]
        key = (cik, adsh)
        if key in seen: continue
        seen.add(key)
        print('  ', s.get('display_names'), s.get('file_date'), s.get('biz_locations'), adsh)
        try:
            folder = adsh.replace('-', '')
            x = get(f'https://www.sec.gov/Archives/edgar/data/{int(cik)}/{folder}/primary_doc.xml')
            print('     phone:', tag(x, 'issuerPhoneNumber'), '| addr:', tag(x, 'street1'), tag(x, 'city'), tag(x, 'stateOrCountry'))
            print('     industry:', tag(x, 'industryGroupType'), '| revenue:', tag(x, 'revenueRange'), '| offering:', tag(x, 'totalOfferingAmount'), 'sold:', tag(x, 'totalAmountSold'), '| first sale:', tag(x, 'dateOfFirstSale') or tag(x, 'value'))
            for rp in re.findall(r'<relatedPersonInfo>(.*?)</relatedPersonInfo>', x, re.S):
                rels = ','.join(re.findall(r'<relationship>(.*?)</relationship>', rp))
                print('     person:', tag(rp, 'firstName'), tag(rp, 'lastName'), '|', rels, '|', tag(rp, 'relationshipClarification'))
        except Exception as e:
            print('     doc err', e)
        time.sleep(0.3)
