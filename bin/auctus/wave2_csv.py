"""$10MM+ wave 2, SIGNAL-FIRST (TORQUE, 2026-11-12/13). Writes the BMW-schema CSV the board ingests at
`sourced` (bmwIngest.ts). Every row has a dated, cited strong signal (Kenneth's rule), a named DM and a
phone. The `email` column holds ONLY an address printed on the person's own bio page: the ingest copies
it straight into channels.email with no confidence check. Detail: os/auctus/2026-11-12-wave2-signal-first.md.
Class C.
"""
import csv
from pathlib import Path

R = Path(__file__).resolve().parents[2]
OUT = R / 'JARVIS/wiki/raw/agents/bmw/2026-11-13-njny-10mm-wave2-signal-first.csv'
H = ['company', 'industry', 'hq_city', 'hq_state', 'revenue_band', 'headcount', 'decision_maker_name', 'title', 'phone',
     'phone_confidence', 'linkedin_url', 'email', 'email_confidence', 'signal', 'signal_date', 'signal_source', 'fit',
     'signal_score', 'reachability', 'notes']
ROWS = [
    ['Kuiken Brothers Company', 'building materials distribution (lumber, millwork)', 'Fair Lawn', 'NJ',
     '$10MM+ (about 240 staff, 9 yards NJ/NY; public profiles, not PPP)', '240', 'Doug Kuiken', 'President', '201-652-1000',
     'main-line', '', '', '',
     'Agreed to acquire Paramus Building Supply (Paramus + Bergenfield NJ yards); Bergenfield joined Kuiken on 2026-10-02',
     '2026-08-26', 'https://www.mdm.com/news/top-distributor-sectors/building-materials-construction/kuiken-brothers-to-acquire-paramus-building-supply-add-2-nj-locations/',
     '5', '5', '3',
     'Signal-first wave 2. Family-owned since 1912; Doug Kuiken president since 2002 (HBSDealer, Patch). Two yards being folded in = two systems, two staffs. '
     'Phone = HQ line on kuikenbrothers.com (Fair Lawn). Only info@ published, so call-first. Sources: kuikenbrothers.com/contact-us ; mdm.com (2026-08-26)'],
    ['Einhorn, Barbarito, Frost, Botwinick, Nunn & Musmanno, P.C.', 'law firm (family, litigation, real estate)', 'Parsippany', 'NJ',
     '$10MM+ (est. $15.1M from PPP 2020 payroll; 60+ attorneys after the combination)', '64 (PPP 2020)', 'Gary R. Botwinick',
     'Co-Managing Partner', '973-586-4915', 'direct-dial (own bio page)', '', 'gbotwinick@einhornlawyers.com', 'verified (mailto on own bio page)',
     'Combined with Hackensack firm Aronsohn Weiner Salerno & Kaufman, effective 2026-07-01; now Morris + Bergen offices',
     '2026-07-01', 'https://njbiz.com/einhorn-barbarito-aronsohn-weiner-bergen-county-merger/', '5', '5', '5',
     'Signal-first wave 2. Co-managing partners Gary Botwinick (since 2019) and Matheu Nunn (since June 2025; mnunn@einhornlawyers.com, 973-586-4910). '
     'Main 973-627-7300; Hackensack 201-487-4747. Also moved HQ from Denville to The Arbors, Parsippany. Sources: einhornlawyers.com/attorneys/gary-r-botwinick/ ; njbiz.com'],
    ['Everflow Supplies', 'wholesale distribution (plumbing, electrical, fire protection master distributor)', 'Carteret', 'NJ',
     '$10MM+ (est. $58.3M from PPP 2020 payroll)', '123 (PPP 2020)', 'Andrew Pacifico', 'CEO', '908-436-1100', 'main-line', '', '', '',
     'Paceline Equity growth investment and new CEO Andrew Pacifico (ex-president of Fortiline Waterworks); founder David Templer stays as chairman',
     '2025-06-04', 'https://www.businesswire.com/news/home/20250604073050/en', '4', '4', '3',
     'Signal-first wave 2. PE-backed growth plan under a new CEO, so systems and reporting get rebuilt. Signal is 17 months old (inside the 18-month window). '
     'Phone = HQ line on everflowsupplies.com. No email published, so call-first.'],
    ['ExtensisHR', 'PEO / HR outsourcing', 'Woodbridge', 'NJ', '$10MM+ (national PEO; public profiles, not PPP)', '', 'Jen Morrow',
     'President & Chief Operating Officer', '888-473-6398', 'main-line (toll-free; 732-791-2267 seen once, unconfirmed)', '', '', '',
     'Named Jen Morrow President & COO to redefine its tech-enabled HR service, effective 2026-01-05', '2026-01-05',
     'https://secure.businesswire.com/news/home/20260107267617/en/ExtensisHR-Appoints-Jen-Morrow-as-President-and-Chief-Operating-Officer-to-Redefine-Tech-Enabled-Human-Centered-HR-Service',
     '4', '4', '2',
     'Signal-first wave 2. Morrow is on extensishr.com/leadership. HQ 900 Route 9 North, Woodbridge. Large firm, so the angle is a single service-ops workflow, not the whole stack. Call-first.'],
    ['Vitaquest International', 'contract manufacturing (dietary supplements)', 'West Caldwell', 'NJ',
     '$10MM+ (national contract manufacturer; public profiles, not PPP)', '', 'Martin Gargiule', 'Chief Financial Officer',
     '973-575-9200', 'directory (NIE sourcebook + Vitamin Retailer guide; not on own site)', '', '', '',
     'Appointed Martin Gargiule CFO, effective 2026-10-12', '2026-10-12', 'https://www.citybiz.co/?p=922736', '4', '5', '3',
     'Signal-first wave 2. A new CFO a month into the seat. Gargiule is named on vitaquest.com. HQ 8 Henderson Drive, West Caldwell. Toll-free 800-526-9095. Call-first.'],
]
OUT.parent.mkdir(parents=True, exist_ok=True)
with open(OUT, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(H)
    w.writerows(ROWS)
print('wrote', OUT, len(ROWS), 'rows')
