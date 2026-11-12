# Upmarket segment: $10MM+ businesses near Hoboken, any industry (2026-11-12)

**Kenneth, 2026-11-12:** "I want to target 10MM+ businesses in my area and they can be in any field, and find emails and phone numbers and inject them into my pipeline same as the other leads, I want to be able to charge my prices."

## What changes
- **Size floor:** estimated revenue of $10MM+. The old 5-100 staff / 10-80 agent envelope and its "over-size" flags do NOT apply to this segment. A firm with 50-500 employees is the target, not a borderline cut.
- **Industry:** any industry. Real estate, title and mortgage stay in the pipeline but get no priority here.
- **Area:** distance from Hoboken first. Hudson County, then Bergen/Essex/Passaic/Union and Manhattan, then the rest of North/Central NJ, the outer boroughs and Westchester. The NJ/NY footprint gate in the board ingest still applies.
- **Prices this supports:** Diagnostic $2,499, Build from $6,000, Run from $900/mo, Managed from $2,500/mo on a 6-month term. These are the published and staged tiers, not quotes.

## Where the $10MM+ comes from
`bin/auctus/ppp_filter.py` streams the SBA PPP FOIA file (data.sba.gov, SBA-OCA-2022-07-001, `public_150k_plus_240930.csv`, 968,524 loans) and keeps for-profit borrowers in the area.
- A first-draw PPP loan was 2.5x monthly payroll, so annual payroll = loan x 4.8.
- Estimated revenue = payroll x a sector multiplier: 2.5x for professional services and healthcare, 4x construction and transport, 5x manufacturing, 6x retail, 8x wholesale, 3x default.
- It is an **estimate**, labelled as one everywhere. The data is 2020-21, so every lead needs a liveness check before it ships.
- Demographic columns are dropped at read.

Output:
- `areas/auctus/upmarket/ppp-10mm.csv`: 11,756 firms.
- `bin/auctus/upmarket_worklist.py` splits it into `areas/auctus/upmarket/worklist-{hudson,core,ring}.csv`: 301 / 5,675 / 5,142 net-new after dropping names already in deals.json, trading/FX firms (held clear of OUTCRY) and national-chain franchise units.
- Each band is ordered $10-75M first, since those firms have no in-house IT team and can carry a retainer.

## Strong-signal gate (Kenneth, 2026-11-12: "make sure for the leads there is a strong signal")
A lead in this segment is worked only when it carries a STRONG, dated, cited buying signal from the last ~18 months. Strong means one of:
- an open ops/admin/finance/customer-service/coordinator/estimator role,
- an acquisition or merger (either direction),
- a new location, office, facility or relocation,
- a CEO / president / COO / CFO / managing-partner change,
- a new practice or division with a hiring wave.

Awards, promotions below the C-suite, project wins and director signings are context, not signals.

Leads that clear the contact gate but have no strong signal are parked as RESERVE: `qual.disqualified` with a reason, reversible, and promoted the day a signal is found.
- Deterministic first pass: `bin/auctus/signal_scan.py` reads own careers/news pages and public job-board APIs. Its careers-page text matches are noisy, so a human reviews every hit.
- Then a news search for anything left.
- Then `bin/auctus/signal_apply.py` writes the signals into the BMW CSV and parks the rest.

**First application:** 13 of 70 strong, 57 parked. Of the 14 drafts, 5 were rewritten to open on the signal and 9 moved to the Outlook folder Drafts\Auctus hold - no signal. Future bmw briefs for this segment must make the signal a SHIP condition, not optional.

## How a lead gets into the pipeline
bmw writes a standard BMW CSV to `JARVIS/wiki/raw/agents/bmw/2026-11-12-njny-10mm-<slice>.csv`. The board's intake (`jarvis-ui/apps/web/lib/bmwIngest.ts`) adds net-new companies at `sourced` on the next read, with the footprint gate and name dedupe, same as every other BMW lead.

**Gate:**
- a named decision-maker (owner, president, CEO, COO, CFO, GM, managing partner),
- plus a dialable local phone (main line OK, direct preferred),
- both read on a first-party or primary source,
- plus liveness (the firm is operating in 2025-26).

**Email:** goes in the CSV ONLY when the address is printed on a page and tied to that person. The ingest copies `email` straight into `channels.email` with no confidence check, so a guessed address there would route and bounce. Everything else is left blank, for `bin/enrich/crawlee/profile_hunt.py` and bosch to fill into the sidecar after ingest.
