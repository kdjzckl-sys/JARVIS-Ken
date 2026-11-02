import csv
R = 'C:/Users/lionelke/Downloads/JARVIS/'
OUT = R + 'JARVIS/wiki/raw/agents/bmw/2026-11-02-njny-real-estate.csv'
HEADER = ['company', 'industry', 'hq_city', 'hq_state', 'revenue_band', 'headcount', 'decision_maker_name', 'title',
          'phone', 'phone_confidence', 'linkedin_url', 'twitter', 'instagram', 'referral_intro_path', 'referral_mutuals',
          'email', 'email_pattern', 'email_confidence', 'sms_consent', 'signal', 'signal_source', 'fit', 'signal_score',
          'reachability', 'notes', 'signal_date']
# Rank order after the merge gate. Cut at merge: Stephen Joseph Properties (DM seat unresolved, DOS broker of
# record uncorroborated, no firm site) and Tungsten Property (single-source DM, multi-state SF/LA offices).
ORDER = ['Edna Mashaal Realty LLC', 'NextStopNY (NEXT STOP NY)', 'Silversons Realty LLC', 'Homes By Mara Realty',
         'The Bouklis Group Inc', 'Station Cities', 'John Savoretti Realty', 'S.I. Premiere Properties']
EMAIL_CONF = {
    'John Savoretti Realty': ('verified', 'Owner-named address published on the firm site contact page.'),
    'Homes By Mara Realty': ('verified', 'Address published (obfuscated) on homesbymara.com.'),
    'NextStopNY (NEXT STOP NY)': ('verified', 'GENERIC firm inbox, not the DM personal address.'),
    'Silversons Realty LLC': ('verified', ''),
}
rows = {}
for w in ('w1', 'w2'):
    for r in csv.DictReader(open(R + 'runtime/bmw-nightly/re-1102-' + w + '.csv', encoding='utf-8-sig')):
        rows[r['company'].strip()] = r
out = []
for name in ORDER:
    r = rows[name]
    if name in EMAIL_CONF:
        conf, extra = EMAIL_CONF[name]
        r['email_confidence'] = conf
        if extra:
            r['notes'] = (r['notes'] + ' Email: ' + extra).strip()
    if name == 'Station Cities':
        r['notes'] = 'single-source DM. ' + r['notes']
    if name == 'NextStopNY (NEXT STOP NY)':
        r['notes'] = 'SOFT signal (founder volume profile + agent recruiting, not an ops hire). ' + r['notes']
    assert r['hq_state'] == 'NY' and r['decision_maker_name'] and r['phone'], name
    out.append({k: (r.get(k) or '').strip() for k in HEADER})
with open(OUT, 'w', encoding='utf-8', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=HEADER, quoting=csv.QUOTE_MINIMAL)
    wr.writeheader()
    wr.writerows(out)
print('wrote', len(out), 'rows ->', OUT)
for r in csv.DictReader(open(OUT, encoding='utf-8')):
    print(' |', r['company'], '|', r['decision_maker_name'], '|', r['phone'], r['phone_confidence'], '|', r['email'] or '-', '|', r['signal_date'] or 'name-only')
