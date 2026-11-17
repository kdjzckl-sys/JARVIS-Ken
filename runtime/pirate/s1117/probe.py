import sys, urllib.request, concurrent.futures as cf
# Probe guessed Merrill office slugs under /sites/<st>/ (robots-allowed). Prints the slugs that return a Merrill page.
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
st = sys.argv[1]
cities = sys.argv[2].split(',')


def ok(c):
    for slug in (c + '-' + st, c + st, c):
        try:
            r = urllib.request.urlopen(urllib.request.Request('https://advisor.ml.com/sites/' + st + '/' + slug, headers={'User-Agent': UA}), timeout=20)
            if r.status == 200 and 'Merrill' in r.read(6000).decode('utf-8', 'ignore'):
                return slug
        except Exception:
            pass
    return None


with cf.ThreadPoolExecutor(8) as ex:
    print(','.join(s for s in ex.map(ok, cities) if s))
