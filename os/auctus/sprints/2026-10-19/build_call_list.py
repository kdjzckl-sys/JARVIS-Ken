"""Build os/auctus/sprints/2026-10-19/call-list.csv. Verified phones only.
RE: dyno-verified (deals.json channels.phone_verified True) or bosch sidecar 'verified'.
Finance: only rows a dyno verify pass marked verified/corrected with an official URL (verify/finance-result-*.json).
"""
import csv, json, re, sys, os, glob
S = sys.argv[1]
ROOT = 'C:/Users/lionelke/Downloads/JARVIS'
OUT = ROOT + '/os/auctus/sprints/2026-10-19'
coh = json.load(open(ROOT + '/areas/auctus/dyno/2026-10-17-cohort-next-week.json', encoding='utf-8-sig'))
hid = set()
for h in coh.get('held_outcry_collision', []):
    hid.add(h if isinstance(h, str) else (h.get('lead_id') or h.get('id')))
EXCLUDE = {
    'hudson-digs-realty-llc': 'phone conflict: deals.json 703 number vs dyno-verified 201-749-2056 (TORQUE memory 10-03)',
}
r = list(csv.DictReader(open(S + '/all.csv', encoding='utf-8')))
byid = {x['id']: x for x in r}

def clean(s):
    return re.sub(r'[\u00a0\u00c2\ufffd]+', ' ', s or '').strip()

def reason(x):
    w = clean(x['why'])
    parts = [p.strip() for p in w.split('|')]
    sig = [p for p in parts if p.startswith('signal:')]
    tc = x['touch_class']
    lead = {'warm_handoff': 'Warm hand-off never closed', 'dialed_no_dm': 'Dialed before, never reached the DM',
            'contacted_no_call_logged': 'Contacted ' + (x['last_touch'] or '') + ' (email/route wave), never called',
            'callback_asked': 'Asked for a call back', 'fresh': 'Fresh, never touched'}.get(tc, tc)
    extra = sig[0][7:].strip() if sig else ''
    if tc in ('warm_handoff', 'callback_asked') and len(parts) > 1:
        extra = re.sub(r'^(warm hand-off never closed|asked to call back)\s*:?\s*', '', parts[1], flags=re.I).lstrip(' ,')
    ver = [p for p in parts if p.startswith('verify:')]
    if ver:
        extra = (extra + ' | ' if extra else '') + ver[0]
    s = lead + ('. ' + extra if extra else '')
    return s[:200]

V = {'direct (dyno-verified)', 'direct'}
REI = {'real estate brokerage', 'property management'}
rows, seen_dm, dropped = [], set(), []
for x in r:
    if x['industry'] not in REI or x['phone_status'] not in V or x['id'] in hid:
        continue
    if x['id'] in EXCLUDE:
        dropped.append((x['company'], EXCLUDE[x['id']])); continue
    c = clean(x['contact'])
    if not c or c.lower().startswith(('(no dm', 'owner')) or len(c.split()) < 2:
        dropped.append((x['company'], 'no full DM name')); continue
    if x['market'] != 'Tri-State':
        dropped.append((x['company'], 'outside Tri-State')); continue
    key = c.lower()
    if key in seen_dm:
        dropped.append((x['company'], 'same DM already listed')); continue
    seen_dm.add(key)
    rows.append({'vertical': 'real estate', 'company': clean(x['company']), 'contact': c, 'role': clean(x['role']),
                 'phone': x['phone'], 'phone_status': x['phone_status'], 'phone_source': x['phone_source'],
                 'touch': x['touch_class'], 'last_touch': x['last_touch'], 'reason': reason(x),
                 'email': x['email'], 'email_status': x['email_status'], 'rank_score': int(x['rank_score']), 'id': x['id']})
RE_N = int(sys.argv[2]) if len(sys.argv) > 2 else 22
rows = rows[:RE_N]

NOT_HIGH_FINANCE = {'alma-bank': 'community bank', 'municipal-credit-union-mcu': 'credit union',
                    'smolin-lupin-co': 'CPA firm', 'rrbb-rosenberg-rich-baker-berman': 'CPA firm',
                    'botwinick-company-llc': 'CPA firm'}
fin = []
for fp in sorted(glob.glob(OUT + '/verify/finance-result-*.json')):
    try:
        res = json.load(open(fp, encoding='utf-8-sig'))
    except Exception as e:
        print('skip', fp, e); continue
    for v in res:
        if v.get('verdict') not in ('verified', 'corrected') or not v.get('phone_url') or v.get('contact_ok') is False:
            continue
        x = byid.get(v['id'])
        if not x or x['id'] in hid:
            continue
        if x['id'] in NOT_HIGH_FINANCE:
            dropped.append((x['company'], 'verified, but not high finance (' + NOT_HIGH_FINANCE[x['id']] + ')')); continue
        x = dict(x)
        if v.get('note'):
            x['why'] = x['why'] + ' | verify: ' + clean(v['note'])[:120]
        fin.append({'vertical': 'high finance', 'company': clean(x['company']), 'contact': clean(x['contact']), 'role': clean(x['role']),
                    'phone': v['phone'], 'phone_status': 'verified ' + (v.get('line_type') or '') + ' (dyno 10-19: ' + v['phone_url'][:80] + ')',
                    'phone_source': 'dyno verify 2026-10-19', 'touch': x['touch_class'], 'last_touch': x['last_touch'],
                    'reason': reason(x), 'email': x['email'], 'email_status': x['email_status'], 'rank_score': int(x['rank_score']), 'id': x['id']})

# Interleave: warm first, then alternate RE / finance by score.
allr = rows + fin
warm = [x for x in allr if x['touch'] in ('warm_handoff', 'callback_asked')]
rest = [x for x in allr if x not in warm]
rest.sort(key=lambda x: -x['rank_score'])
re_q = [x for x in rest if x['vertical'] == 'real estate']
fi_q = [x for x in rest if x['vertical'] == 'high finance']
order = sorted(warm, key=lambda x: -x['rank_score'])
while re_q or fi_q:
    if re_q: order.append(re_q.pop(0))
    if fi_q: order.append(fi_q.pop(0))
cols = ['order', 'vertical', 'company', 'contact', 'role', 'phone', 'phone_status', 'touch', 'last_touch', 'reason', 'email', 'email_status', 'id']
with open(OUT + '/call-list.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=cols, extrasaction='ignore')
    w.writeheader()
    for i, x in enumerate(order, 1):
        x['order'] = i
        w.writerow(x)
print('RE', len(rows), 'FIN', len(fin), 'total', len(order))
print('dropped', dropped)
