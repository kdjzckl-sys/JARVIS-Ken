import csv, glob, json, os
os.chdir('C:/Users/lionelke/Downloads/JARVIS')
names = set()
for f in glob.glob('JARVIS/wiki/raw/agents/bmw/*.csv'):
    try:
        with open(f, encoding='utf-8-sig', errors='replace') as fh:
            for r in csv.DictReader(fh):
                c = (r.get('company') or '').strip()
                if c:
                    names.add(c)
    except Exception as e:
        print('ERR', f, e)
d = json.load(open('areas/auctus/lambo/deals.json', encoding='utf-8-sig'))
deals = d if isinstance(d, list) else d.get('deals', d)
if isinstance(deals, dict):
    deals = list(deals.values())
for x in deals:
    if isinstance(x, dict):
        c = (x.get('company') or x.get('title') or x.get('name') or '').strip()
        if c:
            names.add(c)
NL = chr(10)
with open('runtime/bmw-1014-r1/corpus-companies.txt', 'w', encoding='utf-8') as out:
    out.write(NL.join(sorted(names, key=str.lower)))
print(len(names))
