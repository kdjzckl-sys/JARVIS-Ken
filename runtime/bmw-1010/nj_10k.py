"""Latest 10-K / 10-Q cover facts. Usage: python nj_10k.py <CIK>
Prints filing list (recent 10-K/10-Q/8-K) and grep of employees + phone lines from latest 10-K."""
import sys, json, re, urllib.request, html
UA = {'User-Agent': 'Auctus Systems Research kenneth.lionel73@gmail.com'}
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read().decode('utf-8', 'replace')
cik = sys.argv[1].lstrip('0')
sub = json.loads(get(f'https://data.sec.gov/submissions/CIK{int(cik):010d}.json'))
print(sub.get('name'), '| phone:', sub.get('phone'), '| addr:', sub.get('addresses', {}).get('business'))
rec = sub['filings']['recent']
rows = list(zip(rec['form'], rec['filingDate'], rec['accessionNumber'], rec['primaryDocument'], rec.get('items', [''] * len(rec['form']))))
for f, d, a, p, it in rows[:25]:
    if f in ('10-K', '10-Q', '8-K', 'D', 'S-1', '424B4'):
        print('  ', f, d, a, p, it)
k = next((r for r in rows if r[0] == '10-K'), None)
if k:
    url = f'https://www.sec.gov/Archives/edgar/data/{cik}/{k[2].replace("-", "")}/{k[3]}'
    t = html.unescape(re.sub(r'<[^>]+>', ' ', get(url)))
    t = re.sub(r'\s+', ' ', t)
    print('10-K', url)
    for m in re.finditer(r'.{0,220}(full-time employees|employees, of whom|total of \d+ employees|we had \d+ employees|we employed).{0,220}', t, re.I):
        print('  EMP:', m.group(0))
        break
    for m in re.finditer(r'.{0,120}Chief Operating Officer.{0,120}', t):
        print('  COO:', m.group(0)); break
