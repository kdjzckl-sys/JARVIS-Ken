import json, sys, urllib.request, time
UA = {'User-Agent': 'Auctus Systems Research kenneth.lionel73@gmail.com'}
for cik in sys.argv[1:]:
    u = f'https://data.sec.gov/submissions/CIK{int(cik):010d}.json'
    try:
        j = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read())
    except Exception as e:
        print(cik, 'ERR', e); continue
    a = j.get('addresses', {})
    rf = j.get('filings', {}).get('recent', {})
    forms = list(zip(rf.get('form', []), rf.get('filingDate', []), rf.get('accessionNumber', [])))[:8]
    print(cik, j.get('name'), '| sic', j.get('sicDescription'), '| web', j.get('website'), '| former', j.get('formerNames'),
          '| biz', a.get('business'), '| mail', a.get('mailing'), '| filings', forms)
    time.sleep(0.2)
