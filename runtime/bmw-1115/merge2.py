import csv, shutil
B = 'C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1115/'
W = B + 'wc_ria/'
exec(open(B + 'merge1.py').read().split("held = rd(")[0])  # reuse OUT_COLS, rd, conv

tri = rd(B + 'shipped_tri.csv')
a = rd(W + 'leads_a.csv'); b = rd(W + 'leads_b.csv')
names_a = {x['company'].split(' (')[0].strip().upper()[:12] for x in a}
wc_ship, wc_held, wc_cut = [], [], []
seen = set()
def key(x): return x['company'].split(' (')[0].strip().upper()[:10]
for x in a + b:
    k = key(x)
    if k in seen:
        continue
    seen.add(k)
    if x['gate_status'] == 'shipped':
        d = conv(x, 'RIA'); d['phone_confidence'] = x['phone_confidence'] or 'main-line'
        wc_ship.append(d)
    elif x['gate_status'] == 'held':
        wc_held.append(x)
    else:
        wc_cut.append(x)
# Martel is the Summitry platform duplicate: fold into cut
wc_cut += [x for x in wc_held if x['company'].upper().startswith('MARTEL')]
wc_held = [x for x in wc_held if not x['company'].upper().startswith('MARTEL')]

allship = tri + wc_ship
# order: Tri-State primary first, captive last within tier
allship.sort(key=lambda d: (d['market_tier'] != 'Tri-State', d['sponsor_captive'] == 'true'))
for fn in (B + 'shipped_all.csv',):
    w = csv.DictWriter(open(fn, 'w', newline='', encoding='utf-8'), OUT_COLS)
    w.writeheader(); [w.writerow(s) for s in allship]
print('tri', len(tri), 'wc ship', len(wc_ship), 'wc held', len(wc_held), 'wc cut', len(wc_cut))
print('captive', [s['company'] for s in allship if s['sponsor_captive'] == 'true'])
print('wc held', [x['company'][:30] for x in wc_held]); print('wc ship', [s['company'][:30] for s in wc_ship])
