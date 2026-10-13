# Fetches each existing course page and compares the page's <title>/og:title with the
# catalog title, to catch soft-404s and ids that now serve a different course. Class C.
import json, re, html, urllib.request, urllib.error, concurrent.futures as cf

old = json.loads(open('C:/Users/lionelke/Downloads/Alt.-Ego-/server/data/external-courses.json', encoding='utf-8').read())['courses']
STOP = {'the', 'of', 'and', 'to', 'a', 'in', 'for', 'with', 'introduction', 'intro', 'course', 'certification', 'basics'}

def page(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126 Safari/537.36',
                                               'Accept-Language': 'en-US,en;q=0.9'})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read(400000).decode('utf-8', 'ignore')
            return r.status, r.geturl(), body
    except urllib.error.HTTPError as e:
        return e.code, url, ''
    except Exception:
        return 'ERR', url, ''

def titles(body):
    t = re.findall(r'<title[^>]*>(.*?)</title>', body, re.S | re.I)
    og = re.findall(r'property=["\']og:title["\']\s+content=["\']([^"\']+)', body, re.I)
    return html.unescape(' | '.join([x.strip() for x in t[:1] + og[:1]]))[:120]

def words(s):
    return {w for w in re.findall(r'[a-z0-9]+', s.lower()) if w not in STOP and len(w) > 2}

with cf.ThreadPoolExecutor(10) as ex:
    res = list(ex.map(lambda c: page(c['url']), old))
for c, (code, final, body) in zip(old, res):
    t = titles(body)
    want = words(re.sub(r'^[A-Z]+\d+[A-Z]?:\s*', '', c['title']))
    hit = len(want & words(t + ' ' + body[:60000])) / max(1, len(want))
    nf = bool(re.search(r'page not found|404|no longer available|doesn.t exist', t, re.I))
    print(f"{c['id']:22} {str(code):4} hit={hit:.2f} {'NOTFOUND ' if nf else ''}| {t}")
