import json, os, re, glob, csv
OUT = os.path.dirname(os.path.abspath(__file__))
R = 'C:/Users/lionelke/Downloads/JARVIS'
SUF = r'\b(inc|incorporated|llc|l\.l\.c|corp|corporation|co|company|ltd|limited|lp|l\.p|llp|pllc|pc|p\.c|holdings?|group|the|plc|na|usa|us)\b'


def stem(s):
    s = s.lower(); s = re.sub(r'\(.*?\)', '', s); s = s.replace('&', ' and ')
    s = re.sub(r'[^a-z0-9 ]', ' ', s); s = re.sub(SUF, ' ', s); s = re.sub(r'\s+', ' ', s).strip()
    return s


corp = set(); n = 0
for f in glob.glob(os.path.join(R, 'JARVIS', 'wiki', 'raw', 'agents', 'bmw', '*.csv')):
    n += 1
    try:
        for row in csv.DictReader(open(f, encoding='utf-8', errors='ignore')):
            c = (row.get('company') or '').strip()
            if c:
                corp.add(stem(c))
                for m in re.findall(r'\(([^)]*)\)', c):
                    corp.add(stem(m.replace('legal entity:', '').replace('dba', '')))
    except Exception as e:
        print('csverr', f, e)
dj = json.load(open(os.path.join(R, 'areas', 'auctus', 'lambo', 'deals.json'), encoding='utf-8'))
deals = dj if isinstance(dj, list) else dj.get('deals', dj)
if isinstance(deals, dict):
    deals = list(deals.values())
for d in deals:
    c = (d.get('company') or d.get('name') or '') if isinstance(d, dict) else ''
    if c:
        corp.add(stem(c))
corp.discard('')
json.dump(sorted(corp), open(os.path.join(OUT, 'corpus_stems.json'), 'w'))
print('csvs', n, 'stems', len(corp))
