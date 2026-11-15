import csv
paths = ['C:/Users/lionelke/Downloads/JARVIS/JARVIS/wiki/raw/agents/bmw/2026-11-15-pe-vc-niches.csv',
         'C:/Users/lionelke/Downloads/JARVIS/os/auctus/2026-11-15-pe-vc-niches/2026-11-15-pe-vc-niches.csv']

def add(r, text):
    r['notes'] = (r['notes'] + ' | ' + text).strip(' |')

changes = []
for p in paths:
    rows = list(csv.DictReader(open(p, encoding='utf-8-sig')))
    cols = list(rows[0].keys())
    for r in rows:
        c = r['company'].upper()
        if c.startswith('COMPOSITION WEALTH'):
            add(r, 'FIX 11-15: flag that Nate Angelo is Head of Wealth Management and Bruce Milam is CEO NOT supported: composition.com/about/our-team and ADV Sched A both print Angelo as Chief Executive Officer (CEO since 10/2025; Head of Wealth Management was his 03/2025 title). Milam appears in no ADV or page. DM unchanged.')
        elif c.startswith('CITRIN COOPERMAN WEALTH'):
            add(r, 'FIX 11-15 UNRESOLVED: Michael Dooley is Partner and Chief Compliance Officer (citrincooperman.com/Specialists/Michael-Dooley), the WRONG buyer; kept only as the ADV-listed contact so the row keeps a named human. No page or ADV (CRD 317528) names the wealth unit CEO/President. Candidate, unconfirmed: Matthew Segreto, Managing Partner, Citrin Cooperman Advisors LLC. Needs a manual pull (ADV Part 2 or call 212-697-1000). sponsor_captive, rank last.')
        elif c.startswith('COASTAL BRIDGE'):
            old = r['decision_maker_name'] + ' / ' + r['title']
            r['decision_maker_name'] = 'James A. Betzig, CIMA'
            r['title'] = 'Partner, Chief Executive Officer'
            add(r, 'FIX 11-15: DM was ' + old + '; Dupont is on ADV Sched A (President 01/2025) and Hartford Business press but NOT on the firm team page, so demoted to note. Betzig confirmed at coastalbridgeadvisors.com/our-team and ADV Sched A (CEO 01/2025). Firm domain is coastalbridgeadvisors.com (coastalbridge.com is an unrelated Louisiana firm). Third-party press also names Jeff Fuhrman as President, unconfirmed.')
        elif c.startswith('SEIA'):
            r['decision_maker_name'] = 'Brian D. Holmes'
            add(r, 'FIX 11-15: Matthew Matrisian, President (seia.com/about-us; ADV Sched A President 04/2025) is real: second contact. Holmes kept as primary (CEO, signs the ADV).')
        elif c.startswith('BAKERAVENUE'):
            old = r['title']
            r['title'] = 'Chief Executive Officer & Partner'
            add(r, 'FIX 11-15: title was ' + old + '; bakerave.com/about prints Chief Executive Officer & Partner, the ADV President & CEO / Partner line is dated 07/2019 and stale. Domain check: bakeravenue.com 301-redirects to www.bakerave.com, and the ADV lists WWW.BAKERAVE.COM, so the first-party domain is bakerave.com. No email is in this row.')
        elif c.startswith('PARALLEL ADVISORS'):
            r['decision_maker_name'] = 'C.J. Rendic'
            add(r, 'FIX 11-15: one person. ADV legal name Jerry Eilert Rendic (CEO since 12/2022); the firm release prints C.J. Rendic, CEO. Name tie rests on ADV + release + third-party profiles; paralleladvisors.com has no team page.')
        elif c.startswith('DOUGLAS C. LANE'):
            r['title'] = 'Managing Partner'
            add(r, 'FIX 11-15: title was truncated Managing [Partner/Director]; ADV (CRD 282563) wraps MANAGING / PARTNER since 01/2016 and dclainc.com/team/ned-dewees-cfa-cic/ agrees (Managing Director 2013, Managing Partner 2016).')
        elif c.startswith('RSW INVESTMENTS'):
            old = r['phone']
            r['phone'] = '(908) 608-9600'
            r['phone_source_url'] = 'https://www.rswinvestments.com/'
            add(r, 'FIX 11-15: phone was ' + old + ' (ADV Item 1.F(3), CRD 302023); the firm homepage shows (908) 608-9600 in visible text and structured data, kept as the current published main line. ADV filing date unconfirmed so the ADV number may be stale.')
        elif c.startswith('APELLA'):
            add(r, 'FIX 11-15: phone kept 860.785.2260 (ADV Item 1.F(3)); bosch sidecar 860-781-6558 is the marketing-director media line from the Business Wire release, not on the firm contact page. Homepage also shows an unlabeled 1-800-386-3004, not adopted.')
        elif c.startswith('TECTONIC'):
            add(r, 'FIX 11-15: phone kept 800.829.6531 (tectonicengineering.com contact-us and homepage); sidecar (845) 534-5959 not found on any first-party page checked.')
    with open(p, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(rows)
print('done', len(rows))
