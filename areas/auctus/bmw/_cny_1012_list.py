import json
d = json.load(open('C:/Users/lionelke/Downloads/JARVIS/areas/auctus/bmw/_pool_1012.json', encoding='utf-8'))
rows = d['CNY_CAP']
print(len(rows))
for r in rows:
    print('%3d | %-48s | %-18s | %s | off=%s | %s' % (r.get('n', 0), r.get('name', '')[:48], r.get('city', '')[:18], r.get('addr', '')[:30], r.get('offices'), '; '.join(r.get('broker_of_record') or [])[:60]))
