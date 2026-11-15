import csv, shutil, collections
B = 'C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1115/'
S = '2026-11-15-pe-vc-niches'
WIKI = 'C:/Users/lionelke/Downloads/JARVIS/JARVIS/wiki/raw/agents/bmw/' + S + '.csv'
NICHE = 'C:/Users/lionelke/Downloads/JARVIS/os/auctus/' + S + '/'
rows = list(csv.DictReader(open(B + 'shipped_all.csv', encoding='utf-8-sig')))
cols = list(rows[0].keys())
# fit / signal / reachability scores: simple deterministic rubric, all main-line so reach = 2
for r in rows:
    cap = r['sponsor_captive'] == 'true'
    r['fit'] = '3' if cap else '4'
    r['signal_score'] = '3' if r['signal'] else '1'
    r['reachability'] = '2'
    r['signal_date'] = ''
    r['sms_consent'] = ''
    if cap:
        r['notes'] += ' | sponsor_captive: Ode/DeployCo sponsor, ranked below equals'
    r['notes'] += ' | phone is the firm main line, not a direct dial; email not found (bosch)'
with open(WIKI, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, cols); w.writeheader(); [w.writerow(r) for r in rows]
shutil.copy(WIKI, NICHE + S + '.csv')
shutil.copy(B + 'wc_ria/leads_a.csv', NICHE + 'wc-ria-batch-a-candidates.csv')
shutil.copy(B + 'wc_ria/leads_b.csv', NICHE + 'wc-ria-batch-b-candidates.csv')
shutil.copy(B + 'ae2/leads.csv', NICHE + 'ae-westcoast-six-candidates.csv')
shutil.copy(B + 'reverify.csv', NICHE + 'reverify-main-lines.csv')
print(len(rows), collections.Counter((r['niche'], r['hq_state'] in ('NY', 'NJ', 'CT')) for r in rows))
print(collections.Counter(r['hq_state'] for r in rows))
print(sum(r['sponsor_captive'] == 'true' for r in rows))
print(sum(1 for r in rows if not r['decision_maker_name'] or not r['phone']))
