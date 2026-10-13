import csv, os, sys, json
D = 'C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1010-r3'
COLS = 'company,industry,hq_city,hq_state,revenue_band,headcount,decision_maker_name,title,phone,phone_confidence,linkedin_url,twitter,instagram,referral_intro_path,referral_mutuals,email_pattern,email_confidence,sms_consent,signal,signal_source,fit,signal_score,reachability,notes,signal_date'.split(',')
rows = []
for f in ['w1-carry.csv', 'w1.csv', 'w2.csv', 'w3.csv', 'w4.csv', 'w5.csv']:
    p = os.path.join(D, f)
    if not os.path.exists(p):
        print('MISSING', f); continue
    rd = csv.DictReader(open(p, encoding='utf-8-sig'))
    if rd.fieldnames != COLS:
        print('HEADER MISMATCH', f, rd.fieldnames)
    for r in rd:
        r['_src'] = f
        rows.append(r)
mode = sys.argv[1] if len(sys.argv) > 1 else 'show'
if mode == 'show':
    for i, r in enumerate(rows, 1):
        nonascii = [c for c in ''.join(r.get(k) or '' for k in COLS) if ord(c) > 127]
        print(f"{i}. [{r['_src']}] {r['company']} | {r['hq_city']}, {r['hq_state']} | {r['industry'][:60]} | hc {r['headcount'][:50]}")
        print(f"   DM {r['decision_maker_name']} ({r['title'][:50]}) | {r['phone']} {r['phone_confidence']} | LI {r['linkedin_url'] or '-'} | email {r['email_pattern'] or '-'} {r['email_confidence']}")
        print(f"   f/s/r {r['fit']}/{r['signal_score']}/{r['reachability']} | date {r['signal_date']} | SIG {r['signal'][:230]}")
        n = r['notes']; fi = n.find('FIT:')
        print(f"   {n[fi:fi+200] if fi >= 0 else 'NO FIT LINE'} | nonascii={len(nonascii)}")
elif mode == 'write':
    order = json.loads(sys.argv[2])  # list of company names in final rank order
    out = sys.argv[3]
    by = {r['company']: r for r in rows}
    with open(out, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh, quoting=csv.QUOTE_ALL, lineterminator='\n')
        w.writerow(COLS)
        for c in order:
            r = by[c]
            vals = []
            for k in COLS:
                v = (r.get(k) or '').replace('\u2014', '-').replace('\u2013', '-').replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"').replace('\r', ' ').replace('\n', ' ')
                vals.append(v)
            w.writerow(vals)
    print('wrote', len(order), 'rows to', out)
