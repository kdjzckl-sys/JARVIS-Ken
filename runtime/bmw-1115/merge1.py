import csv, sys
B = 'C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1115/'
OUT_COLS = "company,industry,hq_city,hq_state,revenue_band,headcount,decision_maker_name,title,phone,phone_confidence,linkedin_url,twitter,instagram,referral_intro_path,referral_mutuals,email_pattern,email_confidence,sms_consent,signal,signal_source,fit,signal_score,reachability,notes,market_tier,niche,backer,backer_source_url,platform_or_addon,sponsor_captive,problems,ask_first,gate_status,phone_source_url,signal_date".split(',')

def rd(p):
    return list(csv.DictReader(open(p, encoding='utf-8-sig')))

def conv(x, niche, rv=None):
    d = {c: '' for c in OUT_COLS}
    rev = x.get('raum') or x.get('revenue_band', '')
    notes = (x.get('notes', '') + ' | dm_sources: ' + x.get('dm_sources', '')).strip()
    if rv:
        notes += ' | phone re-verified on ' + rv['first_party_url'] + '; DM: ' + rv['dm_confirmed_source']
    d.update(company=x['company'], industry='PE/VC-backed ' + niche, hq_city=x['hq_city'], hq_state=x['hq_state'],
             revenue_band=rev, headcount=x.get('headcount', ''), decision_maker_name=x['decision_maker_name'],
             title=x['title'], phone=(rv['phone'] if rv else x['phone']), phone_confidence='main-line',
             email_confidence='none', signal=x['signal'], signal_source=x['signal_source'], notes=notes,
             market_tier=x['market_tier'], niche=niche, backer=x['backer'], backer_source_url=x['backer_source_url'],
             platform_or_addon=x['platform_or_addon'], sponsor_captive=x['sponsor_captive'] or 'false',
             problems=x['problems'], ask_first=x['ask_first'], gate_status='shipped',
             phone_source_url=(rv['first_party_url'] if rv else x.get('phone_source_url', '')))
    return d

held = rd('C:/Users/lionelke/Downloads/JARVIS/os/auctus/2026-11-15-pe-vc-niches/2026-11-15-pe-vc-niches-held-main-line.csv')
rv = {r['company'].strip().upper(): {k.split('(')[0]: v for k, v in r.items()} for r in rd(B + 'reverify.csv')}
src = {}
for n, k in (('ria', 'RIA'), ('ae', 'A/E')):
    for x in rd(B + n + '/leads.csv'):
        src[x['company'].strip().upper()] = (x, k)
shipped, kept = [], []
for h in held:
    key = h['company'].strip().upper()
    r = rv.get(key)
    if r is None:
        print('NO REVERIFY ROW', key); continue
    x, k = src[key]
    if r['final_status'] == 'ship_main_line':
        shipped.append(conv(x, k, r))
    else:
        kept.append((key, r['reason']))
w = csv.DictWriter(open(B + 'shipped_tri.csv', 'w', newline='', encoding='utf-8'), OUT_COLS)
w.writeheader(); [w.writerow(s) for s in shipped]
print('shipped', len(shipped)); print(kept)
