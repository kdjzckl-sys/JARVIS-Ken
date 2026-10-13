# w3 funnel: NJ funded operators (NJEDA board books + NJ trade press)

Run date: 2026-10-13. Worker: w3. Output: `w3.csv` (4 leads, all NJ).

## Counts

| Stage | n |
|---|---|
| Candidates sourced (named operating companies in the May-Sept 2026 books, minus the skip list) | 75 |
| Cut on the book text or known structure (under 10 heads, software/R&D, subsidiary/large, out of state, acquired) | 23 |
| Deduped (`dedupe.py`) | 58 names run, 0 DUPE, 0 NEAR |
| Deep-checked (site, DM, phone, size) | 15 |
| Cleared the gate | 4 |
| Shipped | 4 |
| Not reached (MVP names, listed below) | 37 |

Why the count is low: the delegated-authority memos for April through August 2026 name only 12 operating companies across five books. Five are on the skip list, and five more sit under 10 employees or are software. Most of the remaining volume is the NJ Manufacturing Voucher (MVP) tables, which give no headcount and no officer. Each of those names needs a citable size and a named DM from outside the book, and most small manufacturers don't publish either.

## Shipped

1. **Lamberti's Sunset Marina and Restaurant** (Margate City). Owner Luciano Lamberti; alt DM Joe Lamberti, GM. Main line. Headcount of 65 from the book. April 2026: a $500K NJEDA direct loan plus a $3.3M participation in a $10.2M TD Bank loan, with 65 new jobs planned.
2. **Berje Inc** (Carteret). CEO Gillian Bleimann-Boucard, confirmed first-party and by ROI-NJ. Main line. 144 heads (Built In). $61,952 MVP disbursement on 2026-04-20.
3. **Accurate Box Company** (Paterson). CEO/President Lisa Hirsh, confirmed first-party, by Packaging Strategies and by Montclair State. Main line. 301-350 heads (PACK EXPO listing); NLRB lists a 240-person production unit. $223,841 MVP disbursement on 2026-03-26.
4. **Unique Wire Weaving Co.** (Hillside). President Ken Beyer, per WireNet and AFS. Main line. 20 heads (WireNet). $210,000 MVP disbursement on 2026-06-08.

LinkedIn: 0 of 4. I ran a dedicated search for every DM. None of them returned a `linkedin.com/in/` profile I could tie to the company; the only hits were company pages, which don't count. These are third- and fourth-generation family manufacturers and a restaurateur, a low-LinkedIn population. All four ship at reach 3: main line, named DM, no direct dial.

## Cuts by name

Cut from the book text itself:
- More Group Fire Protection Engineering (Lyndhurst): 1 employee. Under band.
- Cypress Tree Service (Lafayette): 4 employees. Under band.
- Peak Valley Pure Water (Hackensack): 2 employees. Under band.
- Apollo Accounting and Advisory / Red Pine Forest Consulting (East Brunswick): 1 employee. Under band.
- Highstep Technologies (Haddon Heights, May 2026 direct loan): software/IT and 4 employees.
- Karnival Foods (Camden): HDSRF remediation loan with no headcount. A dessert shop and food trucks, likely under band.
- VIP Mobile Mechanical (Keansburg): HDSRF remediation loan for an auto repair shop. No headcount; likely under band.
- QCF Advantage / Advantage Behavioral Health (Laurel Springs): acquired by QCF/I, a Georgia nonprofit hospital operator, through a bond financing. That makes it a subsidiary of a large group, and with 48 NJ sites plus 7 more states it is likely over band.
- Starman New Photonics (Next NJ Manufacturing): photonics R&D/manufacturing with in-house engineering.
- BeOne Medicines US Manufacturing: enterprise.
- Durand Glass, Mexichem, Oxy Vinyls, Siegfried USA (Salem/UEZ energy exemptions): over band or subsidiaries.
- Sweet Packaging Company (MVP disbursement 2026-06-12): HQ is 5601 Walworth Ave, Cleveland OH, per its own site. Out of footprint.
- Heyco Products (MVP 2026-05-12): subsidiary of PennEngineering since 2017. Not independent. (From prior knowledge; not re-verified this run.)
- Tris Pharma (MVP 2026-06-12): pharma R&D and over band.
- OFS Laboratories (MVP Q1): subsidiary of Furukawa.
- Korber Pharma Packaging Materials, Roller Bearing Company of America, Morgan Advanced Ceramics (MVP Q1 disbursements): subsidiaries of Korber AG, RBC Bearings and Morgan Advanced Materials. (From prior knowledge; not re-verified.)
- Made Scientific (MVP 2026-04-20): cell-therapy CDMO with in-house science/engineering. Not checked further.
- Picaboo Yearbooks, Aspire Bakeries: out-of-state HQs (CA).

Cut after a deep check:
- **Nicholson Corporation / N.C. & Sons, Inc.** (Whitehouse Station; 82 NJ FT jobs; $9.375M NJEDA bond approved 2026-07-22 for a millwork plant in Branchburg). nicholsoncorp.com returns HTTP 500/403 and a WordPress error in a real browser. Two searches found no named officer, so no DM. This is the strongest signal in the vein. A near-miss: re-check when the site is back.
- **Bcuz Snacks** (Mahwah; 14 FT; $1.55M NJEDA direct loan, April 2026). The site gives no founder name, no phone and no address; the About page is first-person and unsigned. Three searches found no name. No DM, no phone. A near-miss.
- **Law Offices of Cesar Martin Estela** (Newark; 11 FT; $1.08M NJEDA loan, April 2026). No first-party site found; estelalaw.com is an unrelated CT/NY firm. No phone; one name source (BCGSearch). A professional-services fit outside the lane. Cut.
- **Ardalin Foods** (Saddle Brook; MVP approved 2026-03-18 for $78K and disbursed 2026-05-12 for $56.8K; supplies Whole Foods and Wegmans). Founder David Feldman appears first-party only, and the main line is (973) 405-6216. No citable headcount, and the DM is single-source. A near-miss: needs size and a second DM source.
- **Winzinger, Inc.** (Hainesport; MVP disbursed 2026-04-30 for $207K). The site says it employs 'hundreds', which is not a citable number inside the band. Founders Robert and JoAnn Winzinger are confirmed from 1960, but no current president was found. A near-miss.
- **Mesorah Publications / ArtScroll** (Rahway; MVP disbursed 2026-04-28 for $250K). President Gedaliah Zlotowitz is named by Jewish Link (2020) and Wikipedia. No headcount source found. A near-miss.
- **Quantum Fulfillment Services** (MVP Phase 2, 2026-01-22, $112.5K; a 3PL with a strong sector fit). The domain fails SSL and no listing was found. Cut.
- **Cartridge Actuated Devices, Keystone Plastics, Zina's Salads**: guessed domains returned 114-byte stubs. Not pursued further on budget.

Not deep-checked. These are the MVP Q1/Q2 2026 names, all dedupe CLEAR, available for a later pass: Bioactive Services, EXPACKUSA, Poly-Dyn International, HighLine Polycarbonate, Initech, SLF Manufacturing, Coatney Craft, Cuboid, Spadina Wood, Inaedis, Pflaumer Brothers, Tri Products, Jersey Tempered Glass, Reuther Manufacturing, Lacas Coffee, Starborn Industries, Power Magnetics, American Comb, Central Metal Fabricators, Unit Pack Company, Lordon, Magna-Power Electronics, Screamin Hill Brewery, Allied Plastics, Century Service Affiliates, Cibao Meat Products, Pierce-Roberts Rubber, Wm. H. Brewster, Yala Print, Custom Labels, Bierig Brothers, Excellence in Baking, Long Tail Advertising, NEXT Medical Products, Jessie Creek Winery, Aerospace Manufacturing Corporation, Intelligent Material Solutions.

## Trade-press vein (NJ VC/PE-funded ops-heavy, June-Oct 2026)

I ran one broad search across ROI-NJ, NJBIZ and the wires. It returned no qualifying June-Oct 2026 NJ round in the target sectors; the hits were pension allocations and undated PE add-ons. I didn't pursue this further on budget, and the vein is still essentially unworked. The next pass should run site-scoped queries per sector (for example `site:roi-nj.com raises 2026 manufacturer`, `site:njbiz.com acquires 2026 logistics`).

## Sources (accessed 2026-10-13)

- NJEDA board index: https://www.njeda.gov/board/
- NJEDA 2026-09-16 book (cached at `runtime/bmw-1010/nj_board_0916.txt`): https://www.njeda.gov/september-16-2026-eda-board-book/
- NJEDA 2026-08-20 book (cached at `runtime/bmw-1010/nj_board_0820.txt`): https://www.njeda.gov/august-20-2026-eda-board-meeting-book/
- NJEDA 2026-07-22 book: https://www.njeda.gov/july-22-2026-eda-board-meeting-book/ (PDF at /wp-content/uploads/2026/08/July-22-2026-EDA-Board-Meeting-book.pdf). Its June 2026 delegated memo held only GKA Snacks (skip list); its Nicholson and QCF bond items are covered above.
- NJEDA 2026-06-10 book: https://www.njeda.gov/june-10-2026-eda-board-book/. Its May 2026 delegated memo held only Highstep; it also carries the Q1 2026 MVP tables.
- NJEDA 2026-05-13 book: https://www.njeda.gov/may-13-2026-eda-board-meeting-book/ (April 2026 delegated memo: Bcuz, Estela, Lamberti, Karnival)
- berjeinc.com/about, berjeinc.com/contact; https://www.roi-nj.com/2021/10/04/lifestyle/bleimann-boucard-elevated-to-ceo-at-berje-to-succeed-her-father/; https://www.socma.org/berje-names-julien-abisset-vice-president-of-global-procurement/; https://builtin.com/company/berj-inc (search result)
- accuratebox.com/about-us; https://www.packagingstrategies.com/articles/103749-accurate-box-company-celebrating-25-years-as-a-woman-owned-business; https://www.montclair.edu/entrepreneur/?p=208790 (search result); https://www.packworld.com/home/company/21710861/accurate-box-co (search result)
- uniquewire.com, uniquewire.com/pgs/about.cfm; https://www.afssociety.org/corporate-sponsor/unique-wire-weaving/; https://www.njmep.org/about-us/manufacturing-in-nj/company/unique-wire-weaving-co-inc/; https://m.wirenet.org/resources/products-services/industry-search/1613-unique-wire-weaving-co-inc (search result only)
- lambertismargate.com; https://downbeach.com/news/2024/may/30/after-5-years-of-construction-lambertis-on-amherst; https://www.inquirer.com/food/restaurants/six-new-restaurants-jersey-shore-2024-20240710.html
- ardalinfoods.com; winzinger.com/about-us; bcuzsnacks.com/pages/about-bcuz

## Fetch failures

- https://www.njeda.gov/board-meetings/ returned 404. The correct index is /board/.
- The July book slug `july-22-2026-eda-board-book` returned 404. The actual slug is `-board-meeting-book`.
- nicholsoncorp.com: HTTP 500 to urllib, 403 to curl, and a WordPress error page in Playwright.
- bcuzsnacks.com: 429 on the first hit, then OK. quantumfulfillment.com: SSL hostname mismatch.
- cartridgeactuateddevices.com, keystoneplastics.com, zinas.com: 114-byte redirect stubs.
- WireNet listing: redirects to a landing page on direct fetch, so its figures are from search snippets only.
- business.chambersnj.com Lamberti listing: MemberNotFound.
- `pypdf` is not importable under `python -I`, so the PDFs were extracted with `pdftotext -layout`.
