# w2 funnel: SEC Form D operating issuers (NJ/NY), bmw 2026-10-10 lane rerun 2026-10-13

## Counts

| Stage | Count |
|---|---|
| Pool A: `runtime/bmw-1010/keep.json` (Form D / D/A filed 2026-09-05..2026-10-09) | 133 records, ~118 unique issuers |
| Pool B: backward sweep (2026-08-15..2026-09-04), `raw/w2/keep.json` | 559 NJ/NY filings -> 68 kept by unchanged `filter.py` (~63 unique issuers) |
| Pool C: non-fund names in industries `filter.py` skips (energy, commercial/other RE, insurance, other financial), both windows, `raw/w2/energy.py` | 40 reviewed |
| Triaged as possible ops-heavy non-software operators | 27 |
| Deduped (`dedupe.py`) | 34 names, all CLEAR (no DUPE, no NEAR) |
| Deep-checked (web + first-party site + EDGAR submissions JSON) | 22 |
| Cleared the gate | 1 |
| Shipped (`w2.csv`) | 1 |

Pool A gave 0 clears, so I extended backward as briefed (`raw/w2/sweep.py` and `raw/w2/filter.py`, with only the date window changed). The one clear, The Halal Shack, came from Pool B.

**Read on the vein:** the Form D operating-issuer pool for NJ/NY is overwhelmingly software/AI/fintech startups, Broadway and film SPVs, real-estate vehicles and sponsor holdcos. Ops-heavy operators with 10-500 heads are rare. Most that show up are either micro (under 10 heads, no site) or over band (Lightwave Dental 1,800, Blank Street ~1,300, Cityblock, Rightway). The vein is worked; padding was not attempted.

## Shipped

1. **The Halal Shack (Halal Shack Holdings, LLC)**, Ballston Lake / Albany NY. DM Jamal Rasoully, Founder & CEO. Main line 518-779-2829 (first-party privacy policy). Signal: Form D CIK 2150222, accession 0002150222-26-000001, $18.0M of $18.0M sold, first sale 2026-08-10, filed 2026-08-21, Hauser PE on the board. 57 campus locations. Gaps: no personal LinkedIn found; headcount is soft (Prospeo 51-100); the phone may route to the privacy officer. The Form D address and phone are the sponsor's (445 Park Ave / 212-430-8400) and were NOT used.

## Near-misses (what's missing)

- **TownHome Health Inc.** (CIK 1983565; Form D 2026-08-26, $860K of $2M, first sale 2026-04-27). Crisis-care residences (up to 28-day stays), 14 employees (builtin.com/company/townhome-health). The site's page JSON gives the business location as 3402 Clarendon Road, Brooklyn NY 11203. DMs on the Form D are Charles Raisch and Richard Park. **Missing: any published phone** (the site has none, and townhomehealth.com returns 403 to WebFetch), and a second DM source beyond Form D-derived aggregators. Close one, but it's a 14-head pre-scale operator.
- **Kiddieprise LI LLC** (CIK 2156564; Form D 2026-09-23, $500K of $500K, 6 investors). A Brooklyn pre-K operator: NYC DOE lists sites at 1518/1520 and 1440 86th St (school KCNH, phone 718-232-1936, now shown as "Purple Crayon (NYCEEC)"). The issuer's business address is 272 4th Ave, Brooklyn, and its mailing address is in Roslyn NY. The DM is Stefanie Tak-Yee Li, Form D only. **Missing: an operator website, a citable headcount, and a second DM source.** The Form D phone 718-360-5240 is unverified.

## Cuts (by name, reason)

Pool A (2026-09-05..10-09):
- Light Wave Holding Company, LLC: this is Lightwave Dental (DSO). Over band at 1,800+ team members (citybiz), and the filing address is the sponsor's (c/o Goldberg Lindsay & Co.).
- Intelligent Bio Solutions Inc. (NASDAQ INBS): its FY2026 10-K says the NY office holds "two US employees" and operations are in Sydney and Cambridge UK. Not a NJ/NY operating HQ.
- 65 TUTHILL LLC (Jesse Joeckel / Whalebone Creative, Montauk): a two-store surf/apparel shop plus a magazine. No citable 10+ headcount and no published phone. The issuer looks like a property-address vehicle.
- AmorSui Inc.: CB Insights places it in Torrance CA with 3 people. Out of footprint and under band.
- Mary & Pip Co.: personal-finance app (software).
- Birch Hill Holdings: onchain lending (crypto).
- Steady Technologies: financial software.
- Vicora Inc. (Buffalo): could not identify it. The CEO's background is cell therapy, so likely biotech R&D.
- Seen Partners, Softworks Holdings, Emmi Health, Curated Drops, Arcweaver Systems: no identifiable operating business or under band. All tagged tech.
- IT'S A FLEX LLC: theatrical (c/o DR Theatrical Management, per EDGAR).
- Semester LLC: theatrical (c/o 321 Theatrical Management, Universal Stage Productions).
- YM Corp (Sewell NJ): formerly Avatar Ventures Corp, a Reg A shell-type amusement issuer. No operating business found.
- Your Dad LLC (Albany), DTV Enterprises (Kings Park), ZT Technology PE 1 (Moorestown, a "PE 1" vehicle, $0 sold), Chicago Football Club: no operating footprint found, a vehicle, or not NJ/NY ops.
- Rightway Healthcare, Cityblock Health: over band, with in-house engineering.
- Precision Neuroscience, PreciseDx, Click Therapeutics, Amani, CAD, Lisata, Xenon, Pierrepont, iQure, GLEAN IP: R&D, software or IP.
- Deloitte entities, Simon & Schuster: enterprise.
- CMG ManagementCo, OSP Lakeside Holdings, Buxton Helmsley, Definition II-E/II-F, Telos Astra: investment or holdco vehicles.
- All Broadway/film LLCs (Old Flame, Paranormal, Terribly Kind People, This Is Red Hook, 222 Show, Beba Live, Blueberries, Cake To Go, Florin, Hadestown UK Tour, Jellicle, MTM 2027, Sail Us to Elsinore, Three Chords, Three Bucks Two Bags One, KAYLEE MOTHER): skipped per brief.
- 431 Union St: real-estate SPV.
- All software/AI/crypto names in "Other Technology" (AgentSmyth, AgentTeams, Stuut, UrgentIQ, Zedge, LiquidX, Clasp, Every Media, Atari, Settle Data, Negosh, etc.): skipped per brief.
- Skip-list names were not re-worked.

Pool B (2026-08-15..09-04):
- Blank Street Inc. ($105M Form D): over band, about 1,300 employees across 100+ shops (aggregators), with a large UK footprint.
- Live Event Partners, Inc.: formerly SI Tickets, Inc. (EDGAR former name). A ticketing marketplace, so software.
- Tollpass, LLC (Albany): toll-payment platform (Bestpass/Fleetworthy, CEO Tom Fogarty). Software/fintech, over band.
- SpeedLabs, Inc.: AI in-game betting markets (software).
- KJH Brand Holdings (Katie Jane Hughes beauty): DTC brand at a Brooklyn apartment address with a micro team. No citable 10+ headcount or phone.
- Innabox, Inc. (Matawan NJ, $9.8M): no identifiable business. Residential address; innabox.com/.ai/.io all fail. The listed exec's background is AI/data science.
- Anvil Talent Holdings (Brooklyn, $6.6M): no web presence found for the entity or address.
- MP Industrial Holdings (Lakewood NJ): no web presence. The issuer phone is a Houston number, and the only "MP Industrial" found is a Tacoma WA company acquired in 2024.
- Icarus Ventures LLC (Great Neck): investment-style vehicle with no operating business found.
- SIPPI Kids LLC, Brilliskin, OLI Technologies ($0 sold), Maisonette World ($300K): micro, no operating footprint, or e-commerce.
- Person Health, K Health, Spotnana, Modal Labs, Kalshi, Ultra Robotics, Qualitate, Quilt, Gnau, HIFI Bridge and the rest of "Other Technology": software/AI/fintech.
- Episteme Prognostics: biotech R&D.
- Gewang International: foreign holdco with $0 sold.
- 599 Holdings, Heights Management Holdco, Masterworks, Definition II-A, Telos Artifex: RE/finance/vehicles.
- All theatrical LLCs (Approval of Strangers, Delirium, Eurofire 24, Nincompoopery, Our Junk, Part of the Sound, Walk on the Moon, Not Him Film): skipped.
- VCR Group LLC (Gary Vaynerchuk restaurant entity, $100K): micro, not pursued.

Pool C (skipped industries): every name was a fund, RE vehicle, fintech or captive insurer. XN Companies Inc. ($30.5M, insurance) is XN Capital, a captive insurer HQ'd in Cheyenne WY per Coverager. Mortgage Automation Technologies and Kashable are software/fintech. MicroVPP is energy tech, with a 425 phone. Nothing ops-heavy.

## Sources used (accessed 2026-10-13)

- SEC EFTS full-text search and Form D primary_doc.xml (via `raw/w2/sweep.py`); EDGAR submissions JSON https://data.sec.gov/submissions/CIK##########.json (via `raw/w2/subs.py`)
- https://www.sec.gov/Archives/edgar/data/2150222/000215022226000001/ (Halal Shack Form D)
- https://thehalalshack.com/legal/privacy-policy (phone, address, generic email; raw saved as `raw/w2/halalshack_privacy.html`)
- https://thehalalshack.com/all-locations (57 locations; `raw/w2/halalshack_locations.html`)
- https://thehalalshack.com/ , /about-us , /customer-support/contact-us
- https://www.vcbacked.co/company/the-halal-shack ; https://prospeo.io/c/the-halal-shack ; https://www.cbinsights.com/company/the-halal-shack/people
- https://www.businesswire.com/news/home/20200302005183/en/Impossible-Foods-Partners-Halal-Shack-Serve-Halal ; https://www.qsrmagazine.com/news/impossible-foods-teams-halal-shack
- https://www.foodservicedirector.com/colleges-universities/stories-from-the-front-lines-the-halal-shack-founder-pushes-ahead-with-new-college-and-university-locations
- https://formds.com/issuers/halal-shack-holdings-llc (confirms the Form D address is the sponsor's)
- https://builtin.com/company/townhome-health ; https://www.townhomehealth.com (page JSON, `raw/w2/townhome.html`)
- https://schools.nyc.gov/schools/KCNH (Kiddieprise / Purple Crayon)
- https://www.citybiz.co/?p=906506 (Lightwave Dental, 1,800 team members)
- https://www.sec.gov/Archives/edgar/data/0001725430/000149315226039136/form10-k.htm (INBS FY2026 10-K, two US employees)
- https://www.cbinsights.com/compare/amorsui-vs-koi-design ; https://www.businesswire.com/news/home/20260211400196/en/ (Birch Hill) ; https://www.createcultivate.com/maryhollandnader
- https://menastartupdigest.com/?p=50282 and https://bitscale.ai/directory/blank-street (Blank Street)
- https://www.thesaasnews.com/news/speedlabs-raises-6-5m-seed/ ; https://coverager.com/company/xn-capital/ ; https://www.freightwaves.com/news/bestpass-ceo-emphasizes-innovation-and-integrity-grows-team-by-25
- https://formds.com/issuers/semester-llc ; https://formds.com/issuers/townhome-health-inc

## Fetch failures

- www.halalshack.com / halalshack.com: TLS cert mismatch (Turbify host). The live site is thehalalshack.com.
- townhomehealth.com: HTTP 403 to WebFetch. The urllib fetch got the Wix shell, with the address in the JSON but no phone.
- innabox.com: SSL EOF. innabox.ai: TLS alert. innabox.io: no DNS.
- formds.com/issuers/live-event-partners-inc: 404.
- schools.nyc.gov KCNH: first 100K chars were nav only, so it needed an offset read.
- One Dealroom search result carried an embedded instruction aimed at AI readers. Ignored.

## Scripts (all in `raw/w2/`)

`dump.py` (compact pool print), `sweep.py` + `filter.py` (date window 2026-08-15..2026-09-04 only), `energy.py` (skipped-industry review), `subs.py` (EDGAR submissions metadata), `fetch.py` (first-party page fetch + phone/link extraction), `write_csv.py`.
