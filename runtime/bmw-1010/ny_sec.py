"""NY-slice SEC helper (scratch). Usage:
  python ny_sec.py adv "Firm Name"        -> IAPD firm search: CRD, name, address, phone if present
  python ny_sec.py advcrd 123456          -> IAPD firm detail JSON (trimmed)
  python ny_sec.py formd "Entity Name"    -> EDGAR FTS Form D hits (name, cik, state, date, adsh)
  python ny_sec.py formdxml CIK ADSH      -> fetch primary_doc.xml: issuer address/phone, relatedPersons
"""
import json, sys, time, urllib.request, urllib.parse, re
UA = {'User-Agent': 'Auctus Systems Research kenneth.lionel73@gmail.com'}

def get(url, tries=4):
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
        except Exception as e:
            err = e
            time.sleep(1.5 * (i + 1))
    print('FAIL', url, err)
    return None

def adv(q):
    url = 'https://api.adviserinfo.sec.gov/search/firm?query=' + urllib.parse.quote(q) + '&hl=true&nrows=12&start=0&r=25&sort=score+desc&wt=json'
    b = get(url)
    if not b:
        return
    j = json.loads(b)
    for h in j.get('hits', {}).get('hits', []):
        s = h.get('_source', {})
        print(s.get('firm_source_id'), '|', s.get('firm_name'), '|', s.get('firm_other_names'), '|', s.get('firm_ia_address_details') or s.get('firm_address_details'), '|', s.get('firm_scope'), s.get('firm_ia_scope'))

def advcrd(crd):
    b = get('https://api.adviserinfo.sec.gov/search/firm/' + str(crd) + '?wt=json')
    if not b:
        return
    j = json.loads(b)
    for h in j.get('hits', {}).get('hits', []):
        s = h.get('_source', {})
        c = s.get('iacontent')
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                pass
        txt = json.dumps(c)
        print(txt[:3000])
        for m in re.finditer(r'"[a-zA-Z]*[Pp]hone[a-zA-Z]*"\s*:\s*"[^"]*"', txt):
            print('PHONE', m.group(0))

def formd(name):
    url = 'https://efts.sec.gov/LATEST/search-index?q=' + urllib.parse.quote('"' + name + '"') + '&forms=D,D/A'
    b = get(url)
    if not b:
        return
    j = json.loads(b)
    for h in j.get('hits', {}).get('hits', [])[:15]:
        s = h['_source']
        print(h['_id'].split(':')[0], '|', s.get('display_names'), '|', s.get('biz_states'), '|', s.get('biz_locations'), '|', s.get('file_date'), '|', s.get('form'))

def formdxml(cik, adsh):
    a = adsh.replace('-', '')
    b = get('https://www.sec.gov/Archives/edgar/data/%s/%s/primary_doc.xml' % (int(cik), a))
    if not b:
        return
    t = b.decode('utf-8', 'replace')
    for tag in ('entityName', 'street1', 'street2', 'city', 'stateOrCountry', 'zipCode', 'issuerPhoneNumber', 'industryGroupType', 'revenueRange', 'totalOfferingAmount', 'totalAmountSold', 'dateOfFirstSale', 'signatureDate', 'nameOfSigner', 'signatureTitle'):
        for m in re.finditer('<' + tag + '>(.*?)</' + tag + '>', t, re.S):
            print(tag, '=', m.group(1).strip())
    for m in re.finditer(r'<relatedPersonInfo>(.*?)</relatedPersonInfo>', t, re.S):
        blk = m.group(1)
        fn = re.search(r'<firstName>(.*?)</firstName>', blk)
        ln = re.search(r'<lastName>(.*?)</lastName>', blk)
        rel = re.findall(r'<relationship>(.*?)</relationship>', blk)
        clar = re.search(r'<relationshipClarification>(.*?)</relationshipClarification>', blk)
        print('PERSON', fn and fn.group(1), ln and ln.group(1), rel, clar and clar.group(1))

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'adv':
        adv(sys.argv[2])
    elif cmd == 'advcrd':
        advcrd(sys.argv[2])
    elif cmd == 'formd':
        formd(sys.argv[2])
    elif cmd == 'formdxml':
        formdxml(sys.argv[2], sys.argv[3])
