import sys, re, urllib.request
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
B='https://advisor.ml.com'
for st in sys.argv[1].split(','):
    try:
        r=urllib.request.urlopen(urllib.request.Request(f'{B}/sites/{st}',headers={'User-Agent':UA}),timeout=30).read().decode('utf-8','ignore')
    except Exception as e:
        print(st,'ERR',e); continue
    import urllib.parse
    t=urllib.parse.unquote(r)
    hrefs=set(re.findall(r'href="(?:https://advisor\.ml\.com)?(/sites/'+st+r'/[^"/#?]+)/?"',r))
    slugs=set(re.findall(r'"slug":"(sites/'+st+r'/[^"/#?]+)"',t))
    print(st,'len',len(r),'hrefs',len(hrefs),'slugs',len(slugs), sorted(hrefs|set('/'+s for s in slugs))[:8])
