import sys, json, time, urllib.request
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
UA = 'AuctusResearch research@auctussystemsops.com'
for crd in sys.argv[1:]:
    u = 'https://api.adviserinfo.sec.gov/search/firm/%s?hl=true&nrows=12&query=%s&r=25&sortField=Relevance&wt=json' % (crd, crd)
    try:
        d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=20).read())
        s = json.loads(d['hits']['hits'][0]['_source']['iacontent'])
        b = s['basicInformation']
        print(crd, b.get('firmName'), b.get('iaScope'), 'ok')
    except Exception as e:
        print(crd, 'ERR', str(e)[:60])
    time.sleep(0.4)
