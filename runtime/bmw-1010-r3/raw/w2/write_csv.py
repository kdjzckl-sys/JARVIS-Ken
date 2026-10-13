import csv
OUT = 'C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1010-r3/w2.csv'
H = ['company', 'industry', 'hq_city', 'hq_state', 'revenue_band', 'headcount', 'decision_maker_name', 'title', 'phone',
     'phone_confidence', 'linkedin_url', 'twitter', 'instagram', 'referral_intro_path', 'referral_mutuals', 'email_pattern',
     'email_confidence', 'sms_consent', 'signal', 'signal_source', 'fit', 'signal_score', 'reachability', 'notes', 'signal_date']
rows = [{
    'company': 'The Halal Shack (Halal Shack Holdings, LLC)',
    'industry': 'Fast-casual restaurant brand - multi-site campus foodservice (57 university locations in 21 states + DC; sister brands Jamal\'s Chicken, Baba\'s Pizza)',
    'hq_city': 'Ballston Lake (Albany area)',
    'hq_state': 'NY',
    'revenue_band': 'undisclosed (Form D: Decline to Disclose)',
    'headcount': '51-100 (Prospeo company profile prospeo.io/c/the-halal-shack, accessed 2026-10-13; soft third-party estimate)',
    'decision_maker_name': 'Jamal Rasoully',
    'title': 'Founder & CEO (Form D: Executive Officer and Director, Halal Shack Holdings, LLC)',
    'phone': '518-779-2829',
    'phone_confidence': 'main-line',
    'linkedin_url': '',
    'twitter': '',
    'instagram': '',
    'referral_intro_path': '',
    'referral_mutuals': '',
    'email_pattern': '',
    'email_confidence': '',
    'sms_consent': 'no',
    'signal': 'Halal Shack Holdings, LLC (holdco incorporated 2026) filed a Form D on 2026-08-21 reporting an $18,000,000 equity offering fully sold ($18.0M of $18.0M, 3 investors, first sale 2026-08-10); Hauser Private Equity principals Mark Hauser (Chairman, signer) and Jay Sprague joined founder Jamal Rasoully on the board - a PE growth investment into a 57-location campus chain.',
    'signal_source': 'SEC Form D, CIK 2150222, accession 0002150222-26-000001 (https://www.sec.gov/Archives/edgar/data/2150222/000215022226000001/); amount and Aug 2026 timing corroborated by https://www.vcbacked.co/company/the-halal-shack',
    'fit': '4',
    'signal_score': '4',
    'reachability': '2',
    'notes': ('FIT: fresh $18M of PE money to scale a 57-unit, 21-state campus brand plus two sister concepts, run from a small Capital Region HQ - brand-standards, training, halal-supply compliance, catering and new-site rollout across licensee kitchens is exactly the manual ops load an AI ops layer absorbs, and the new sponsor will be asking for unit-level reporting. '
              'DM corroboration (3 sources): (1) the Form D related-persons list names Jamal Rasoully Executive Officer and Director; (2) Impossible Foods / Business Wire release 2020-03-02 quotes "Jamal Rasoully, Founder & CEO of The Halal Shack" (https://www.businesswire.com/news/home/20200302005183/en/Impossible-Foods-Partners-Halal-Shack-Serve-Halal, also QSR Magazine); (3) Food Service Director interview 2020-07-24 names him founder (https://www.foodservicedirector.com/colleges-universities/stories-from-the-front-lines-the-halal-shack-founder-pushes-ahead-with-new-college-and-university-locations). CB Insights also lists him as current CEO. '
              'Phone source: first-party privacy policy https://thehalalshack.com/legal/privacy-policy section 23: "The Halal Shack Inc Privacy Officer 94 Hubbs Rd, Ballston Lake NY 12019 ... Telephone: 518-779-2829" - the only phone the company publishes; it may ring the privacy officer rather than a front desk. Generic inbox info@thehalalshack.com on the same page (noted only, columns left blank). No DM email seen. '
              'SPONSOR TRAP: the Form D address (445 Park Ave, NY 10022) and phone 212-430-8400 belong to Hauser Private Equity, the same sponsor-address trap as Royal Oak Recycling - do NOT dial or ship those. Operating HQ is NY either way (privacy-policy address Ballston Lake NY; CB Insights and VCBacked say Albany NY; the brand started at SUNY Albany). '
              'LinkedIn: searched site:linkedin.com "Jamal Rasoully" and name+company+location; no personal profile surfaced; column blank, gap noted. Company Instagram exists (instagram.com/thehalalshack) but is not the DM\'s handle. '
              'Caveats: headcount is soft (Prospeo shows a 51-100 range but only 8 indexed staff); many campus units appear to run inside university dining programs (e.g. a University of South Carolina dining-services page), so corporate staff is the licensing/ops/training team, not every store worker; site footer still says 2024. No in-house software team seen. '
              'Alternate DMs (Prospeo only, single-source, unverified): Tommy Ballerini (Director, Operations + Strategic Business), Elena Ford (Director of Operations and Training), Toufik Chouiakh (Director of Operations). '
              'Dedupe: "The Halal Shack", "Halal Shack Holdings", "Jamal\'s Chicken", "Baba\'s Pizza Co" all CLEAR. Sponsor Hauser PE also backs Royal Oak Recycling (prior pass), a different company.'),
    'signal_date': '2026-08-21',
}]
for r in rows:
    for k, v in r.items():
        assert all(ord(c) < 128 for c in v), (k, [c for c in v if ord(c) >= 128])
with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=H, quoting=csv.QUOTE_ALL)
    w.writeheader()
    w.writerows(rows)
print('wrote', len(rows))
