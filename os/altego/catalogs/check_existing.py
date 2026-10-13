# Re-checks every URL in the existing 54-course catalog and proposes a replacement
# from bugatti's verified research rows (same platform + similar title). Class C.
import csv, json, urllib.request, urllib.error, concurrent.futures as cf, difflib, os

HERE = os.path.dirname(os.path.abspath(__file__))
old = json.loads(open('C:/Users/lionelke/Downloads/Alt.-Ego-/server/data/external-courses.json', encoding='utf-8').read())['courses']
res = list(csv.DictReader(open(os.path.join(HERE, 'courses-research.csv'), encoding='utf-8')))

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126 Safari/537.36'})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.geturl()
    except urllib.error.HTTPError as e:
        return e.code, url
    except Exception as e:
        return 'ERR', url

with cf.ThreadPoolExecutor(10) as ex:
    st = list(ex.map(lambda c: fetch(c['url']), old))

out = []
for c, (code, final) in zip(old, st):
    same = [r for r in res if r['platform'] == c['platform']]
    best = max(same, key=lambda r: difflib.SequenceMatcher(None, r['title'].lower(), c['title'].lower()).ratio(), default=None)
    score = difflib.SequenceMatcher(None, best['title'].lower(), c['title'].lower()).ratio() if best else 0
    redirected = final.rstrip('/') != c['url'].rstrip('/')
    out.append({'id': c['id'], 'title': c['title'], 'url': c['url'], 'status': code, 'final': final if redirected else '',
                'match_id': best['id'] if best else '', 'match_title': best['title'] if best else '',
                'match_url': best['url'] if best else '', 'match_score': round(score, 2)})
with open(os.path.join(HERE, 'existing-check.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
for o in out:
    flag = 'OK ' if o['status'] == 200 and not o['final'] else 'BAD'
    print(flag, o['id'], o['status'], (o['final'] or '')[:70], '| match', o['match_score'], o['match_title'][:50])
