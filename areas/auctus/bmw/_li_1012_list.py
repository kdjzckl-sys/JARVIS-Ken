import json, sys
d = json.load(open('C:/Users/lionelke/Downloads/JARVIS/areas/auctus/bmw/_pool_1012.json'))
x = d['LI_BORO']
lo = int(sys.argv[1]) if len(sys.argv) > 1 else 8
hi = int(sys.argv[2]) if len(sys.argv) > 2 else 60
skipc = {'new hyde park', 'garden city park'}
rows = [r for r in x if lo <= r['n'] <= hi and r['city'].lower() not in skipc]
rows.sort(key=lambda r: -r['n'])
for r in rows:
    print(r['n'], '|', r['name'], '|', r['city'], '|', r['addr'], '|', r.get('offices'), '|', '; '.join(r.get('broker_of_record') or []))
print(len(rows))
