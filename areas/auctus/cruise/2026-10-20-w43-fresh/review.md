# w43-fresh first touches (cruise), 2026-10-20

DRAFT ONLY. Nothing here is authorized or sent. Kenneth runs the send verb; the gate caps live sends at 10 per day, so this batch is about 7 send days in rank order.

Scope: stage=sourced leads whose address is in send_gate.load_verified_recipients('auctus') = 115. The 106 stage=contacted follow-ups belong to the sibling run.

Counts: eligible 115, already touched (person-keyed, prior_touch.py sources) 28, fresh 87, drafted 71, skipped 16. Suppressed 0, replied 0.
Angle mix: A (useful fact) 17, B (situation question) 33, C (AI Adoption Pulse research) 21.
Gates: human_voice.py 71/71 pass; batch 5-gram share max 29%, mean 23% (cap 30%); send_gate.check_fact passes on all 17 angle-A facts; slop scorer: 0 named tells, 0 tricolons. 18 drafts still trip the convention-only sentence-length-variance feature (scorer floors any doc under 150 words, so it is not evidence on a 60-word email).

Link on every message: BOOK_BASE + utm_source=email&utm_campaign=w43-fresh&utm_content=<A|B|C>. Times offered are Friday or Saturday only, a unique pair per lead. CHEMED (Dr. Dovid Friedman, Lakewood) and Fasten Halberstam (Efroim Fasten) get Friday-morning slots only, since Saturday is likely Shabbat.

## Queue

| Rank | Company | Contact | To | Angle | Subject | Ask |
|---|---|---|---|---|---|---|
| 1 | Team Francesco / Christie's International Real Estate Group Hoboken | Francesco Mazzaferro | francesco@teamfrancesco.com | A (A-inman-own-tools) | Agents on their own AI | Friday 11 / Saturday 10 |
| 2 | Kislak Company | Davis Briones | davis.briones@kislakrealty.com | B (B-rent-roll-cleanup) | Rent rolls on Hudson deals | Friday 2 / Saturday 11:30 |
| 3 | North Star Title Agency LLC | Dave Rickenbach | dave@northstartitle.com | B (B-order-intake) | 25 people since February 2025 | Friday 10 / Saturday 9:30 |
| 4 | Camassa Agency, Inc. | Frank P. Camassa Jr. | frank@camassaagency.com | B (B-co-filing-window) | Eatontown's new CO rules | Friday 1 / Saturday 10:30 |
| 6 | Fortune Title Agency | Nick Timpanaro; Nicole Timpanaro | nicole@fortunetitle.com | A (A-alta-impersonation) | Seller impersonation at Fortune | Friday 3 / Saturday 11 |
| 7 | First Bergen Title Agency | Allen Meccia Jr. | ameccia@firstbergentitle.com | A (A-fincen-vacated) | Where FinCEN's rule stands | Friday 9:30 / Saturday 1 |
| 8 | TLC Loans | John V. Fornino | john@tlcloans.com | A (A-hmda-nj-withdrawn) | 26.5% of NJ files | Friday 4 / Saturday 9 |
| 9 | Compass NJ (JC office) | Joelle Chilazi | joelle.chilazi@compass.com | B (B-relocation-intake) | Relocation buyers in Jersey City | Friday noon / Saturday 10:30 |
| 10 | Compass NJ (Hoboken office) | Matt Perasso | matt.perasso@compass.com | A (A-nar-no-impact) | The 46% in NAR's survey | Friday 3:30 / Saturday noon |
| 11 | Team Francesco / Christie's IRE Group Hoboken | Robert Harris | robert@teamfrancesco.com | C (C-ai-pulse) | A short AI research ask | Friday 10:30 / Saturday 2 |
| 12 | NW Financial Group LLC / NW Capital Markets Inc. | Howard H. Mackey | hmackey@nwfinancial.com | B (B-closing-docs) | Orange Township notes | Friday 11:30 / Saturday 9 |
| 13 | The Chen Agency / Port Imperial Real Estate Studio | Nelson Chen | nelson@chenagency.com | B (B-two-office-inquiries) | Fort Lee and Port Imperial | Friday 2:30 / Saturday 11 |
| 14 | Building Equity Management | Brian Reilly; Michael Vinocur | info@buildingequitymgmt.com | B (B-rent-stab-renewals) | Rent-stabilized renewals | Friday 1:30 / Saturday 10 |
| 15 | Themis Trading LLC | Joseph Saluzzi | jsaluzzi@themistrading.com | C (C-ai-pulse) | AI on an agency desk | Friday 9 / Saturday 11:30 |
| 16 | Renaissance Real Estate of Hoboken Inc | Demetrius Thompson | info@renaissancerealtors.com | B (B-hoboken-rent-filing) | Hoboken's June 30 filing | Friday 10 / Saturday 12:30 |
| 17 | Hallmark Real Estate Services Inc | Carl (Hallmark owner) | info@hallmarkrealestateservices.net | C (C-ai-pulse) | Forty-seven years of brokerage | Friday 4 / Saturday 9:30 |
| 18 | Marcus & Millichap New Jersey | Jonathan Zamora | jonathan.zamora@marcusmillichap.com | C (C-ai-pulse) | AI and multifamily brokers | Friday 12:30 / Saturday 11 |
| 19 | CHEMED Health Center | Dr. Dovid Friedman | dfriedman@chemedhealth.org | C (C-ai-pulse) | AI at health centers | Friday 9 / Friday 10:30 |
| 20 | Gebroe-Hammer Associates | Greg Pine | gpine@gebroehammer.com | B (B-bov-prep) | BOVs in North Jersey | Friday 2:30 / Saturday 9 |
| 21 | CFO Consulting Partners, LLC | David P. DeMuth | ddemuth@cfoconsultingpartners.com | B (B-reporting-pack) | The monthly reporting pack | Friday 3 / Saturday 10 |
| 22 | Meadowbrook Financial Mortgage Bankers Corp. | Erica Wetherall | ewetherall@mfmbankers.com | A (A-mba-cost-to-originate) | The $10,936 loan | Friday 9:30 / Saturday 11:30 |
| 23 | East Coast Capital Corp. | Seth Fass | pbrowning@eastcoastcap.com | C (C-ai-pulse) | A question for loan operations | Friday 12:30 / Saturday 9 |
| 24 | Blue Owl Management LLC | Dion Fotopoulos | dion@blueowlglobal.com | B (B-hpd-registration) | HPD registrations on 46 buildings | Friday 2 / Saturday 10:30 |
| 25 | Acres Land Title Agency | Peter A. Uzzolino | puzzolino@acrestitle.com | B (B-examiner-time) | Examiner time at Acres | Friday 1:30 / Saturday 11:30 |
| 26 | Century 21 Semiao & Associates - Secaucus | Frank DeMaria | frank.demaria@century21.com | A (A-nar-delayed-settlement) | One file in eight | Friday 10:30 / Saturday noon |
| 27 | RE/MAX On The Hudson Hoboken | Sean Shallis | sean.shallis@remax.net | C (C-ai-pulse) | Hoboken offices and AI | Friday 4:30 / Saturday 11 |
| 28 | Bussel Realty Corp | Steve Bussel | steve@bussel.com | C (C-ai-pulse) | AI in industrial brokerage | Friday 3 / Saturday 1 |
| 29 | Fischer Real Estate Brokers (Richard C. Fischer Inc.) | Thomas M. Fischer | tom@fischerbrokers.com | B (B-town-rules) | Seven counties of town rules | Friday 11 / Saturday 9:30 |
| 31 | Forescene Title Agency, LLC | Trudy Grimaldi | trudy@forescenetitle.com | C (C-ai-pulse) | AI at title agencies | Friday 1 / Saturday 11:30 |
| 32 | Pasch Real Estate | Mark Pasch | mark@paschrealestate.com | B (B-lead-paint-tracking) | Bradley Beach lead paint rule | Friday 4 / Saturday 10 |
| 33 | Platzner International Group, Ltd. | Harrin K. Platzner | harrin@platznerinternational.com | C (C-ai-pulse) | A research question for Platzner | Friday 4:30 / Saturday noon |
| 34 | Lynx Mortgage Bank LLC | Zahra Jafri | zjafri@lynxmortgageny.com | A (A-hmda-ny-withdrawn) | New York's 19.7% | Friday 11:30 / Saturday 9:30 |
| 35 | IBN Financial Services, Inc. | Richard James Carlesco Jr. | rcarlesco@ibrokernet.com | B (B-supervision-review) | Supervision review at IBN | Friday noon / Saturday 1:30 |
| 36 | Rise Real Estate | Debra Brus | dbrus@riserealestatenj.com | B (B-turnover-inspections) | South Amboy turnover inspections | Friday 2 / Saturday 1 |
| 37 | Fasten Halberstam LLP | Efroim Fasten | efasten@fhllp.com | B (B-manager-review) | Review load on 11 managers | Friday 9:30 / Friday 11 |
| 39 | Karen DeMarco Real Estate | Karen DeMarco | info@karendemarco.com | B (B-town-co-rules) | Five towns of CO rules | Friday 1:30 / Saturday 11 |
| 40 | Devine Real Estate LLC | Tina Devine | info@kdevinehomes.com | C (C-ai-pulse) | AI in Kearny real estate | Friday 3:30 / Saturday 9 |
| 41 | All Ways Lending | Ryan Murray | ryan@allwayslending.com | B (B-lender-compare) | Comparing lender pricing | Friday 4:30 / Saturday 10 |
| 42 | Prominent Properties Sotheby's - Weehawken | Lisa M. Cataldi | lisa.cataldi@prominentproperties.com | A (A-inman-own-tools) | Your own AI tools | Friday 11 / Saturday 2 |
| 43 | Realmart Realty LLC | Gary Ragusa | gary@realmart.com | B (B-listing-paperwork) | Office time per listing | Friday 9 / Saturday noon |
| 44 | Pierson Commercial | Jason Pierson | jason@piersonre.com | B (B-tenant-matching) | Retail tenant tracking | Friday 3:30 / Saturday 11 |
| 45 | Exclusive Properties Realty | Monis Young | info@exclusivepropertiesrealty.com | A (A-inman-gains) | What your 30 agents use | Friday 2:30 / Saturday 9:30 |
| 46 | Lois Schneider Realtor | Karen Schneider | kschneider@lsrnj.com | A (A-nar-no-impact) | What NAR found on AI | Friday 3 / Saturday 10:30 |
| 47 | Premium Mortgage Corporation | Mike Donoghue | mdonoghue@premiummortgage.com | A (A-mba-cost-to-originate) | Cost to make a loan | Friday 1 / Saturday 11 |
| 48 | Kaled Management Corporation | Jordan Platt | jordan@kaled.com | C (C-ai-pulse) | Research on NYC managers | Friday 10:30 / Saturday 9 |
| 51 | Rondinelli Real Estate | Vincent Rondinelli | rondinellire@gmail.com | B (B-leasing-calls) | Leasing calls versus sales | Friday 12:30 / Saturday 1:30 |
| 52 | Metro Title Agency, Inc. | Samuel Adams | sadams@metrotitle.net | A (A-sci-deed-fraud) | 135 deed fraud cases | Friday 9:30 / Saturday noon |
| 53 | FinePrint Settlements, LLC | Jennifer Biddulph | jennifer@fpstitle.com | C (C-ai-pulse) | Title agencies and AI | Friday 2 / Saturday 10 |
| 54 | GuardHill Financial LLC | Alan Rosenbaum | ar@guardhill.com | B (B-wholesale-conditions) | Thirty wholesale lenders | Friday 3:30 / Saturday 10:30 |
| 55 | Dalling & Dalling Real Estate Inc | Trevor Dalling | dallingrealestate@gmail.com | B (B-lead-registry) | Mount Vernon lead registry | Friday 11:30 / Saturday 1 |
| 56 | WatsonRice, LLP | Marcevir Bernardo | marcbernardo@watsonrice.com | C (C-ai-pulse) | AI in audit work | Friday 10 / Saturday 2 |
| 57 | NextHome Prime | Lionel Cruz | info@thenexthomelink.com | B (B-shared-back-office) | Two offices, one back office | Friday 4 / Saturday 11:30 |
| 59 | Robert A. McCaffrey Realty, Inc. | Bill Hussung | bhussung@mccaffreyrealty.com | C (C-ai-pulse) | AI in the Hudson Valley | Friday 1:30 / Saturday 9 |
| 60 | GoodBuy Homes NJ Realty (GBHNJ) | Malik Crichlow | mrmalikcrichlow@gmail.com | C (C-ai-pulse) | A Seton Hall research ask | Friday 4 / Saturday 12:30 |
| 61 | Simon Harrison Real Estate | Simon C. Harrison | simonthebroker@aol.com | A (A-nar-delayed-settlement) | Late settlements this summer | Friday 9:30 / Saturday 11 |
| 62 | CoreTitle | David Dannheim | ddannheim@coretitle.com | B (B-qualia-keying) | Hiring for Core Shore | Friday noon / Saturday 9:30 |
| 63 | Penzone Realty, LLC | Joseph Penzone | jpenzone@penzonerealty.com | B (B-tenant-call-routing) | Tenant calls at Penzone | Friday 1 / Saturday 9 |
| 64 | Integrated Coverage Group | Gregg Knepper | gknepper@icgrisk.com | B (B-renewal-docs) | Renewals at ICG | Friday 3 / Saturday noon |
| 66 | HarborView Properties | Dale Kaufteil | dk@hvp.com | B (B-lead-certification) | Lead registry for Echo Bay | Friday 10 / Saturday 1:30 |
| 67 | MSPC Certified Public Accountants and Advisors P.C. | Jon S. Gagliardi | jgagliardi@mspc.cpa | C (C-ai-pulse) | How CPA firms use AI | Friday 12:30 / Saturday 11:30 |
| 69 | Douglas Elliman of NJ LLC | Lisa Poggi | lisa.poggi@elliman.com | B (B-launch-inquiries) | New development inquiries | Friday 11:30 / Saturday 10 |
| 72 | Levin Management Corporation | Matthew Harding | matthew.harding@levinmgt.com | B (B-cam-reconciliation) | CAM reconciliations at Levin | Friday 9:30 / Saturday 10 |
| 73 | Welco Realty Inc | Jeffrey Howard | jeffrey.howard@welcorealty.com | C (C-ai-pulse) | Research on retail leasing | Friday 2 / Saturday 9:30 |
| 74 | Shore View Property Management | Brian Johnson | brian@shoreviewpm.com | B (B-maintenance-intake) | Maintenance calls at Shore View | Friday 9 / Saturday 1 |
| 76 | Hamptons Realty Associates | Denise E. Rosko | drosko@hamptonsrealtyassoc.com | C (C-ai-pulse) | East End brokers and AI | Friday 11:30 / Saturday 10:30 |
| 78 | Netter Real Estate Inc. | James A. Netter | jan@netterrealestate.com | B (B-village-rules) | Fire Island building departments | Friday 1:30 / Saturday 12:30 |
| 79 | Premium Group Realty (P Realty NY) | Diego Rodriguez | drodriguez@prealtyny.com | A (A-inman-productivity) | What changed since 2024 | Friday 3:30 / Saturday 1 |
| 80 | DDK & Company LLP | Jeffrey S. Feinman | jfeinman@ddkcpas.com | A (A-mit-shadow-ai) | The 40% and the 90% | Friday 4:30 / Saturday 9:30 |
| 85 | Michelle David Realty Group | Michelle David | michelle@michelledavidgroup.com | A (A-ic3-re-fraud) | The FBI's real estate number | Friday 10:30 / Saturday 9:30 |
| 86 | Our Shore Real Estate | Joseph E. Haberl | jhaberl@ourshorerealestate.net | C (C-ai-pulse) | Shore brokerages and AI | Friday 10:30 / Saturday 1 |
| 87 | e-Title Solutions, LLC | Rosemarie Fedak | rosemary@e-titlesolutions.com | C (C-ai-pulse) | Small title shops and AI | Friday 3 / Saturday 12:30 |

## Skipped (fresh but not drafted)

no named decision-maker: Skye Management, Galaxy Realty / Hudson One Realty, Compass NJ (JC team-branded entities), Lee & Associates New Jersey, Exit Golden Realty Group, Harrison Realty, Halstead Property Hoboken, Lighthouse Realty of NJ.

contact record malformed (role unknown, BMW fit 0): Lumsden McCormick (Lumsden & McCormick, LLP).

BMW-marked awareness / warm-intro only (too senior for a cold first touch): Cushman & Wakefield East Rutherford - Multifamily Advisory Group, Cushman & Wakefield East Rutherford - Industrial, JLL Morristown - Northeast Industrial, Newmark NJ Rutherford, Cushman & Wakefield East Rutherford - Investment Sales Group, CBRE Saddle Brook - Newport leasing team, NAI James E. Hanson.

Already touched, skipped as not-first-touch (28): AEC Advisors, Abstracts, Incorporated, Amodio Real Estate and Properties LLC, BST & Co. CPAs, LLP (now BST Gallagher Flynn), Berardi Realty, Chelsea Financial Services, Cornell Pace Inc., Corner Property Management, Corporate Fuel Advisors, Donovan Realty & Development Inc, Double C Realty, Fleetwood Realty, Gumley Haft, Herold & Lantern Investments, Inc., Jamie Pavlis Real Estate, Inc., JonCar Realty Inc, Katora Realty, Lone Eagle Management, MD Squared Property Group, Matthew Adam Properties, Mega Title LLC, Partners Realty Group, Pinnacle Investments, LLC, R.E.M. Residential, Shaw Properties, Silvera Realty Co., TLC Loans (Trinity Lending Company), Vanderbilt Securities, LLC.

## Flags before send

CoreTitle (ddannheim@coretitle.com) and CHEMED (dfriedman@chemedhealth.org): dyno cleared both, but BMW notes say the address is pattern-inferred (from observed colleague addresses / RocketReach). Both are bounce risks to the new domain; consider holding them until bosch confirms.

East Coast Capital is addressed to Peter Browning (Operations Manager), who owns the verified address, not the titled DM Seth Fass. Team Francesco has two contacts (Francesco Mazzaferro rank 1, Robert Harris rank 11), which falls on different send days at the 10/day cap.

## Send blocker: duplicate staged copies

13 people in this batch still sit in other STAGED queues. If those run too, they get two first touches. Pull these addresses from the older files (or retire the files) before any send:

os/auctus/sprints/2026-10-19/queue-tue.json: MDonoghue@PremiumMortgage.com, AR@guardhill.com
os/auctus/sprints/2026-10-19/queue-wed.json: jordan@kaled.com, dbrus@riserealestatenj.com, joelle.chilazi@compass.com, tom@fischerbrokers.com, SimonTheBroker@aol.com, jpenzone@penzonerealty.com, drosko@hamptonsrealtyassoc.com
os/auctus/sprints/2026-10-19/queue-thu.json: drodriguez@prealtyny.com, jhaberl@ourshorerealestate.net
areas/auctus/cruise/2026-10-20-njny-accounting-1/outbox.json: efasten@fhllp.com, jfeinman@ddkcpas.com

(w43-rewrite.json, held.json, held-w43.json and outbox.all-20.json also carry some of these, but they are held/working files, not queues.)

## Superseded unsent drafts

This batch supersedes these earlier unsent drafts for the same people (the 10-17 batch carries the false 'paid on results' offer). Do not send them.

Camassa Agency, Inc.: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-tue.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/held-w43.json; os/auctus/sprints/2026-10-19/verify/address-check-c.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Compass NJ (JC office): areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-wed.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/queue-wed.json; os/auctus/sprints/2026-10-19/verify/address-check-d.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Gebroe-Hammer Associates: os/auctus/sprints/2026-10-19/held.json; os/auctus/sprints/2026-10-19/outbox.all-20.json; os/auctus/sprints/2026-10-19/verify/address-check-b.json; os/auctus/sprints/2026-10-19/verify/address-evidence.json

CFO Consulting Partners, LLC: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-mon.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/held.json; os/auctus/sprints/2026-10-19/outbox.all-20.json; os/auctus/sprints/2026-10-19/verify/address-check-a.json; os/auctus/sprints/2026-10-19/verify/address-evidence.json

Meadowbrook Financial Mortgage Bankers Corp.: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-tue.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/held-w43.json; os/auctus/sprints/2026-10-19/verify/address-check-c.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Fischer Real Estate Brokers (Richard C. Fischer Inc.): areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-wed.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/queue-wed.json; os/auctus/sprints/2026-10-19/verify/address-check-d.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Lynx Mortgage Bank LLC: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-tue.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/held-w43.json; os/auctus/sprints/2026-10-19/verify/address-check-c.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Rise Real Estate: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-wed.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/queue-wed.json; os/auctus/sprints/2026-10-19/verify/address-check-d.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Fasten Halberstam LLP: areas/auctus/cruise/2026-10-20-njny-accounting-1/outbox.json

All Ways Lending: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-mon.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/held-w43.json; os/auctus/sprints/2026-10-19/verify/address-check-c.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Premium Mortgage Corporation: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-tue.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/queue-tue.json; os/auctus/sprints/2026-10-19/verify/address-check-c.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Kaled Management Corporation: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-wed.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/queue-wed.json; os/auctus/sprints/2026-10-19/verify/address-check-d.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Metro Title Agency, Inc.: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-tue.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/held-w43.json; os/auctus/sprints/2026-10-19/verify/address-check-c.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

GuardHill Financial LLC: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-tue.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/queue-tue.json; os/auctus/sprints/2026-10-19/verify/address-check-c.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Simon Harrison Real Estate: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-thu.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/queue-wed.json; os/auctus/sprints/2026-10-19/verify/address-check-d.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Penzone Realty, LLC: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-thu.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/queue-wed.json; os/auctus/sprints/2026-10-19/verify/address-check-d.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

HarborView Properties: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-wed.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/held.json; os/auctus/sprints/2026-10-19/outbox.all-20.json; os/auctus/sprints/2026-10-19/verify/address-check-b.json; os/auctus/sprints/2026-10-19/verify/address-evidence.json

Douglas Elliman of NJ LLC: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-thu.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/held-w43.json; os/auctus/sprints/2026-10-19/verify/address-check-d.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Hamptons Realty Associates: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-thu.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/queue-wed.json; os/auctus/sprints/2026-10-19/verify/address-check-d.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Netter Real Estate Inc.: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-thu.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/held-w43.json; os/auctus/sprints/2026-10-19/verify/address-check-d.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

Premium Group Realty (P Realty NY): areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-thu.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/queue-thu.json; os/auctus/sprints/2026-10-19/verify/address-check-d.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

DDK & Company LLP: areas/auctus/cruise/2026-10-20-njny-accounting-1/outbox.json

Our Shore Real Estate: areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-thu.json.HELD-false-claim; areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim; os/auctus/sprints/2026-10-19/queue-thu.json; os/auctus/sprints/2026-10-19/verify/address-check-d.json; os/auctus/sprints/2026-10-19/verify/w43-remaining.json; os/auctus/sprints/2026-10-19/w43-rewrite.json

## Bodies

### 1. Team Francesco / Christie's International Real Estate Group Hoboken (A)

To: francesco@teamfrancesco.com  
Subject: Agents on their own AI
Fact: "71% of agents use their own AI tools more than the ones their brokerage gives them" (https://www.inman.com/2026/05/18/real-estate-brokerage-ai-adoption/, read 2026-08-27)

```
Francesco,

Inman's April survey found 71% of agents use their own AI tools more than the ones their brokerage gives them. On a team your size, nobody can say which of those tools help a file close.

Fixing that is mostly a setup job. Could you do Friday at 11 or Saturday at 10 for a free 20 minutes on where AI belongs on Team Francesco?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 2. Kislak Company (B)

To: davis.briones@kislakrealty.com  
Subject: Rent rolls on Hudson deals

```
Davis,

When a deal like 70 Central Lofts comes in, who turns the seller's rent roll and T12 into the version you underwrite from? And how long does it take?

That cleanup is a job AI handles well. I'd like 20 minutes with you, at no cost, Friday at 2 or Saturday at 11:30, to see if it fits Kislak's Hudson book.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 3. North Star Title Agency LLC (B)

To: dave@northstartitle.com  
Subject: 25 people since February 2025

```
Dave,

North Star went from opening in February 2025 to more than 25 people. When a new order comes in today, how does it reach a working file, and who handles that step?

That process is still being set. Good time to build AI in. Could we talk Friday at 10 or Saturday at 9:30? Twenty minutes, free, on intake at North Star.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 4. Camassa Agency, Inc. (B)

To: frank@camassaagency.com  
Subject: Eatontown's new CO rules

```
Frank,

Eatontown replaced its whole certificate of occupancy chapter in August. Long Branch changed its CO rules in July. Both are on your farm list.

When a rental of yours turns over, who tracks the owner's filing window? I build AI tools for that tracking. I could show you in 20 free minutes, 10:30 on Saturday or 1 on Friday, using Camassa's own rentals.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 6. Fortune Title Agency (A)

To: nicole@fortunetitle.com  
Subject: Seller impersonation at Fortune
Fact: "59% of title firms saw a seller impersonation attempt in 2025, up from 28% two years earlier" (https://alta.org/file/Seller-Impersonation-Fraud-Study-Report.pdf, read 2026-10-08)

```
Nicole,

ALTA's September study found 59% of title firms saw a seller impersonation attempt in 2025, up from 28% two years earlier. Twice as many catch it at curative as at intake.

Moving that check to intake is a good AI job. Is Friday at 3 or Saturday at 11 open? I'd keep it to 20 minutes, no charge, focused on Fortune's order desk.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 7. First Bergen Title Agency (A)

To: ameccia@firstbergentitle.com  
Subject: Where FinCEN's rule stands
Fact: "on March 19 a federal court vacated it nationwide" (https://www.gibsondunn.com/fincen-residential-real-estate-reporting-rule-vacated-nationwide/, read 2026-08-27)

```
Allen,

FinCEN's residential real estate reporting rule took effect March 1, and on March 19 a federal court vacated it nationwide. If it comes back, it covers cash sales to LLCs and trusts.

AI can carry most of that collection work. Twenty free minutes, Friday at 9:30 or Saturday at 1? I'd show you how it would sit inside First Bergen's intake.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 8. TLC Loans (A)

To: john@tlcloans.com  
Subject: 26.5% of NJ files
Fact: "26.5% of New Jersey first-mortgage applications last year were withdrawn or closed incomplete" (https://ffiec.cfpb.gov/data-browser/, read 2026-10-08)

```
John,

Federal HMDA data shows 26.5% of New Jersey first-mortgage applications last year were withdrawn or closed incomplete. Nobody said no.

You're building TLC's intake from scratch, the cheapest point to have AI chase missing documents before a file stalls. I'm free Saturday at 9 or Friday at 4 for 20 minutes, no cost, to sketch it for TLC Loans.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 9. Compass NJ (JC office) (B)

To: joelle.chilazi@compass.com  
Subject: Relocation buyers in Jersey City

```
Joelle,

When a relocation buyer comes to your group, how much of the first week goes to answering the same building and commute questions by hand?

Small teams lose real hours there. AI can take most of it. If you're open to it, could we grab 20 minutes Friday at noon or Saturday at 10:30? Free, and specific to relocation work at the Chilazi Group.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 10. Compass NJ (Hoboken office) (A)

To: matt.perasso@compass.com  
Subject: The 46% in NAR's survey
Fact: "46% of Realtors reporting no noticeable impact from AI on their business" (https://cms.nar.realtor/sites/default/files/2025-09/2025-realtors-technology-survey-report-09-18-2025.pdf, read 2026-08-27)

```
Matt,

NAR's 2025 technology survey had 46% of Realtors reporting no noticeable impact from AI on their business. Most of that use is listing copy and social posts. That isn't where a two-person team loses its hours.

I'd like to show you where it does help. Friday at 3:30 or Saturday at noon, 20 minutes, free, about your Hoboken team.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 11. Team Francesco / Christie's IRE Group Hoboken (C)

To: robert@teamfrancesco.com  
Subject: A short AI research ask

```
Robert,

I'm studying how Hudson County real estate teams use AI. Has it made its way onto Team Francesco, and for which jobs? Where do most of your hours go? A tool that flopped is a useful answer too.

Everyone who answers gets the results. Or we could talk 10:30 on Friday or 2 on Saturday, free for 20 minutes, about AI on your side of the team.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 12. NW Financial Group LLC / NW Capital Markets Inc. (B)

To: hmackey@nwfinancial.com  
Subject: Orange Township notes

```
Howard,

On a deal like Orange Township's March note sale, where NW was financial advisor, how much of the closing paperwork still gets assembled by hand? And by whom?

Repeat document work like that is where AI pays for itself. I'd walk you through it by phone, 20 minutes and free, 11:30 Friday or 9 Saturday morning.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 13. The Chen Agency / Port Imperial Real Estate Studio (B)

To: nelson@chenagency.com  
Subject: Fort Lee and Port Imperial

```
Nelson,

With Fort Lee and the Port Imperial studio both running, how do rental and buyer inquiries get split between the two offices? Who follows up when nobody picks up?

That handoff is a good fit for AI. Would Saturday at 11 or Friday at 2:30 work? I'll keep it to 20 minutes at no cost, just the Weehawken studio.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 14. Building Equity Management (B)

To: info@buildingequitymgmt.com  
Subject: Rent-stabilized renewals

```
Brian and Michael,

With a heavily rent stabilized portfolio uptown, how are renewal offers and the annual DHCR registrations tracked today? Who catches it when one runs late?

Deadline tracking like that is what I build AI for. Can I get 20 free minutes Friday at 1:30 or Saturday at 10 to walk through it for Building Equity?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 15. Themis Trading LLC (C)

To: jsaluzzi@themistrading.com  
Subject: AI on an agency desk

```
Joseph,

I'm studying AI use at small Tri-State firms. Does anyone at Themis use AI tools during the trading day? What job swallows the most time, and what did you try and abandon?

I'll send every respondent the results. If a conversation is easier, 9 on Friday or 11:30 on Saturday works, 20 minutes, free, on where AI could fit in an agency-only shop.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 16. Renaissance Real Estate of Hoboken Inc (B)

To: info@renaissancerealtors.com  
Subject: Hoboken's June 30 filing

```
Demetrius,

For the Hoboken landlords you rent for, who keeps track of the June 30 rent control registration? You, or the owner?

A deadline like that is something I build AI reminders and paperwork for. Do you have 20 minutes Saturday at 12:30 or Friday at 10? It's free, and I'd focus on Renaissance's rental side.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 17. Hallmark Real Estate Services Inc (C)

To: info@hallmarkrealestateservices.net  
Subject: Forty-seven years of brokerage

```
Carl,

Licensed since 1978, you've watched plenty of tools come and go. I'm researching how Hudson County offices use AI now. Is anyone at Hallmark using it? What part of the work takes the most hours, and has anything you tried flopped?

I'll mail the findings to everyone who replies. Or call me Friday at 4 or Saturday at 9:30 for 20 free minutes on AI at Hallmark.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 18. Marcus & Millichap New Jersey (C)

To: jonathan.zamora@marcusmillichap.com  
Subject: AI and multifamily brokers

```
Jonathan,

I'm a Seton Hall student looking at how NJ multifamily brokers use AI. Are you or your team using it, and on what? On a deal like your 21-unit Jersey City sale, which task took the most hours? Misses count too.

I'll share what I find. Happy to do 20 minutes instead, free, Friday at 12:30 or Saturday at 11, on your Marcus & Millichap deals.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 19. CHEMED Health Center (C)

To: dfriedman@chemedhealth.org  
Subject: AI at health centers

```
Dr. Friedman,

I'm studying how New Jersey organizations use AI day to day, and a health center's answer matters. Is anyone at CHEMED using it now? Which administrative task eats the most staff hours, and did anything you tried fail to stick?

I'll send the summary in November. A free 20 minutes is also an option, Friday morning at 9 or 10:30, about the front desk at CHEMED.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 20. Gebroe-Hammer Associates (B)

To: gpine@gebroehammer.com  
Subject: BOVs in North Jersey

```
Greg,

When a Bergen or Hudson owner asks for a broker opinion of value, how long does your team take to turn their rent roll and expenses into the package? Who builds it?

AI is good at that prep. Friday at 2:30 or Saturday at 9 would work for me, 20 minutes, no charge, on BOV turnaround at Gebroe-Hammer.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 21. CFO Consulting Partners, LLC (B)

To: ddemuth@cfoconsultingpartners.com  
Subject: The monthly reporting pack

```
David,

When your team runs a client's month-end close and reporting pack, how much of the work repeats every month, the same pulls and reformatting? Who on the team owns it?

Repetition like that is where AI earns its keep. Could we take 20 minutes, free, Saturday at 10 or Friday at 3, on the reporting side of CFO Consulting Partners?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 22. Meadowbrook Financial Mortgage Bankers Corp. (A)

To: ewetherall@mfmbankers.com  
Subject: The $10,936 loan
Fact: "spending $10,936 to produce each loan and keeping $973 of it" (https://www.mba.org/news-and-research/newsroom/news/2026/08/18/imbs-production-profits-increase-in-second-quarter-of-2026, read 2026-10-09)

```
Erica,

MBA's Q2 2026 report had independent mortgage banks spending $10,936 to produce each loan and keeping $973 of it. As ESMBA president you likely hear about that gap from every member.

I'd like to show you where AI takes hours out of a file. Would Friday at 9:30 or Saturday at 11:30 suit you? Twenty minutes, free, on Meadowbrook's pipeline.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 23. East Coast Capital Corp. (C)

To: pbrowning@eastcoastcap.com  
Subject: A question for loan operations

```
Peter,

Long Island mortgage operations teams are the focus of a study I'm running on AI. Is anyone at East Coast Capital using it? Which part of the loan process eats your ops team's week? Failed experiments are useful too.

Every answer gets the results back. A free 20-minute talk is open as well, 12:30 Friday or 9 Saturday, on loan operations at East Coast.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 24. Blue Owl Management LLC (B)

To: dion@blueowlglobal.com  
Subject: HPD registrations on 46 buildings

```
Dion,

With Blue Owl listed as managing agent on 46 buildings at HPD, who tracks the annual registrations? How do you find out when one lapses?

An unregistered building can't recover rent in a nonpayment case until it re-registers. I build AI tracking for exactly this. Free Friday at 2 or Saturday at 10:30 for 20 minutes on the Blue Owl portfolio?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 25. Acres Land Title Agency (B)

To: puzzolino@acrestitle.com  
Subject: Examiner time at Acres

```
Peter,

With 90-plus people at Acres, how long does an examiner spend on a typical search before it's ready for the commitment? How much of that is reading and retyping?

AI is good at shortening exactly that. I'd be glad to talk Saturday at 11:30 or Friday at 1:30, free, 20 minutes, about the exam desk at Acres Land Title.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 26. Century 21 Semiao & Associates - Secaucus (A)

To: frank.demaria@century21.com  
Subject: One file in eight
Fact: "12% of contracts with a delayed settlement over the past three months" (https://www.nar.realtor/sites/default/files/2026-08/2026-07-realtors-confidence-index-08-11-2026.pdf, read 2026-08-28)

```
Frank,

NAR's July Confidence Index had 12% of contracts with a delayed settlement over the past three months, and only 6% of the late ones had appraisal issues. It has barely moved in a year.

Chasing the follow-ups behind those delays is work AI can take off an office. Could I show you Friday at 10:30 or Saturday at noon? Free, 20 minutes, about Semiao's Secaucus desk.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 27. RE/MAX On The Hudson Hoboken (C)

To: sean.shallis@remax.net  
Subject: Hoboken offices and AI

```
Sean,

I'm doing research on how Hoboken offices use AI. Are agents at RE/MAX On The Hudson using it? Which part of running the office takes the most hours, and what got tried and dropped?

I'll send the results to everyone who answers. We could also talk Friday at 4:30 or Saturday at 11, no cost, 20 minutes, about Washington Street.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 28. Bussel Realty Corp (C)

To: steve@bussel.com  
Subject: AI in industrial brokerage

```
Steve,

I'm a math finance student at Seton Hall studying how NJ brokerages use AI. Has anyone at Bussel started using AI tools? Which part of an industrial deal takes the longest? If something you tried didn't stick, I want that too.

You'll get the results when they're published. Or I'm free 3 on Friday or 1 on Saturday for 20 minutes, no cost, on AI for an industrial shop.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 29. Fischer Real Estate Brokers (Richard C. Fischer Inc.) (B)

To: tom@fischerbrokers.com  
Subject: Seven counties of town rules

```
Tom,

Selling across seven counties means a different CO and inspection process in nearly every town. When a listing goes under contract, who at Fischer works out what that town requires? How?

Keeping those rules straight is a good job for AI. Saturday at 9:30 or Friday at 11? I'd spend 20 free minutes mapping it across Fischer's seven counties.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 31. Forescene Title Agency, LLC (C)

To: trudy@forescenetitle.com  
Subject: AI at title agencies

```
Trudy,

I'm gathering answers from title agency owners on how they use AI, for a study I'll publish next month. Is anyone at Forescene using it now? Which job in the file takes the most hours? Anything you tried and dropped would help.

Everyone who replies gets the study. Or spend 20 free minutes with me Friday at 1 or Saturday at 11:30 on where AI fits in Oradell.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 32. Pasch Real Estate (B)

To: mark@paschrealestate.com  
Subject: Bradley Beach lead paint rule

```
Mark,

Bradley Beach's May ordinance puts the agent on the hook, along with the owner, for a lead paint inspection on each rental every three years. For your year-round rentals, who tracks which units are due?

That tracking is a natural AI job. Friday at 4 or Saturday at 10? Twenty minutes, free, on the rental book at Pasch.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 33. Platzner International Group, Ltd. (C)

To: harrin@platznerinternational.com  
Subject: A research question for Platzner

```
Harrin,

I'm studying how Westchester owner-operators use AI. Has it shown up anywhere in Platzner's daily operations? Where does your staff lose the most hours? If you tried a tool and dropped it, tell me why.

You'd get the findings like every other respondent. Or I can talk at noon Saturday or 4:30 Friday, 20 minutes and free, about the Davenport Avenue buildings.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 34. Lynx Mortgage Bank LLC (A)

To: zjafri@lynxmortgageny.com  
Subject: New York's 19.7%
Fact: "19.7% of New York first-mortgage applications were withdrawn or closed incomplete" (https://ffiec.cfpb.gov/data-browser/, read 2026-10-08)

```
Zahra,

HMDA data for 2025 shows 19.7% of New York first-mortgage applications were withdrawn or closed incomplete. None were denials. They're files a lender paid to start and never closed.

Keeping a file moving is the part AI does well. Twenty minutes on the phone, free, 11:30 Friday or 9:30 Saturday, and I'd keep it to Lynx's pipeline.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 35. IBN Financial Services, Inc. (B)

To: rcarlesco@ibrokernet.com  
Subject: Supervision review at IBN

```
Richard,

When a rep at IBN makes a recommendation, how does the supervisory review get done today? How long does it take someone to pull the records together for it?

AI can prepare reviews like that so your principals only check them. I'd offer 20 minutes, free, Friday at noon or Saturday at 1:30, on supervision at IBN Financial.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 36. Rise Real Estate (B)

To: dbrus@riserealestatenj.com  
Subject: South Amboy turnover inspections

```
Debra,

South Amboy now requires a lead paint inspection at every tenant turnover, and the agent can be liable along with the owner. When a rental you handle there turns over, who books the inspection?

I put AI to work on follow-through like that. Saturday at 1 or Friday at 2? Free, 20 minutes, on the Keyport office's rentals.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 37. Fasten Halberstam LLP (B)

To: efasten@fhllp.com  
Subject: Review load on 11 managers

```
Efroim,

With about 60 staff accountants and 11 managers across eight offices, how does a return get from prep to manager review today? Where does it usually wait?

Getting files review-ready is something AI handles well. Could I have 20 minutes Friday morning at 9:30 or 11, free, on the review queue at Fasten Halberstam?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 39. Karen DeMarco Real Estate (B)

To: info@karendemarco.com  
Subject: Five towns of CO rules

```
Karen,

You cover five Hudson towns from your Secaucus office, Guttenberg down to Harrison. When a deal goes under contract, how do you keep each town's resale CO rules straight?

I build AI that keeps that town-by-town detail in one place. Would 20 minutes Friday at 1:30 or Saturday at 11 work? No charge, just your Secaucus listings.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 40. Devine Real Estate LLC (C)

To: info@kdevinehomes.com  
Subject: AI in Kearny real estate

```
Tina,

Small Hudson County brokerages are who I'm surveying on AI use this month. Are you using it for anything yet? What part of a sale eats your week? If a tool didn't stick, I'd like to know why.

I'll send you the results when they're done. If you'd rather talk, I'm around 3:30 Friday and 9 Saturday, 20 minutes, no charge, for Devine Real Estate.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 41. All Ways Lending (B)

To: ryan@allwayslending.com  
Subject: Comparing lender pricing

```
Ryan,

When a borrower comes in, how do you compare pricing and conditions across your lending partners today? How long does that take per file?

That side-by-side work suits AI. Saturday at 10 or Friday at 4:30, 20 minutes, free? I'd look only at the comparison step at All Ways Lending.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 42. Prominent Properties Sotheby's - Weehawken (A)

To: lisa.cataldi@prominentproperties.com  
Subject: Your own AI tools
Fact: "71% said they reach for their own AI tools over the ones their brokerage provides" (https://www.inman.com/2026/05/18/real-estate-brokerage-ai-adoption/, read 2026-08-27)

```
Lisa,

Inman surveyed 435 real estate professionals this spring, and 71% said they reach for their own AI tools over the ones their brokerage provides. I'm curious which ones you use, if any.

I help agents work out where AI actually saves time. Could we talk Friday at 11 or Saturday at 2? It's free, 20 minutes, around your Port Imperial listings.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 43. Realmart Realty LLC (B)

To: gary@realmart.com  
Subject: Office time per listing

```
Gary,

A low-fee model like Realmart's only works if each listing takes little office time. Where does a typical listing still need a person, from intake to the MLS entry?

That's the step I'd automate with AI. Would Friday at 9 or Saturday at noon work for 20 minutes, free, on the Millburn back office?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 44. Pierson Commercial (B)

To: jason@piersonre.com  
Subject: Retail tenant tracking

```
Jason,

With retail assignments across New Jersey, how does your team keep tenant requirements matched to available space? Who updates it when a tenant's criteria change?

Matching like that is something AI does well. Saturday at 11 or Friday at 3:30 could work for a free 20 minutes on tenant rep at Pierson Commercial.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 45. Exclusive Properties Realty (A)

To: info@exclusivepropertiesrealty.com  
Subject: What your 30 agents use
Fact: "agents on outside AI tools reported major gains at 33%, against 17% for agents on brokerage tools" (https://www.inman.com/2026/05/18/real-estate-brokerage-ai-adoption/, read 2026-08-27)

```
Monis,

Inman's spring survey found agents on outside AI tools reported major gains at 33%, against 17% for agents on brokerage tools. With 30 agents across three counties, it's hard to know which tools each one leans on.

I'd like to help you find where AI pays off. Free for 20 minutes Friday at 2:30 or Saturday at 9:30, about the agents at Exclusive Properties?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 46. Lois Schneider Realtor (A)

To: kschneider@lsrnj.com  
Subject: What NAR found on AI
Fact: "46% of Realtors said AI had made no noticeable impact on their business" (https://cms.nar.realtor/sites/default/files/2025-09/2025-realtors-technology-survey-report-09-18-2025.pdf, read 2026-08-27)

```
Karen,

In NAR's 2025 technology survey, 46% of Realtors said AI had made no noticeable impact on their business. Seventeen percent saw a big positive one.

The difference is usually what the tool is pointed at. I can walk you through where it fits at Lois Schneider in 20 free minutes, 3 on Friday or 10:30 on Saturday, using your Summit agents.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 47. Premium Mortgage Corporation (A)

To: mdonoghue@premiummortgage.com  
Subject: Cost to make a loan
Fact: "the cost of producing a mortgage at $10,936 in the second quarter, against $973 of profit per loan" (https://www.mba.org/news-and-research/newsroom/news/2026/08/18/imbs-production-profits-increase-in-second-quarter-of-2026, read 2026-10-09)

```
Mike,

MBA's latest performance report put the cost of producing a mortgage at $10,936 in the second quarter, against $973 of profit per loan. After 25 years you know where that money goes better than I do.

AI can win some of that back. Want to see where? I'm free at 1 Friday or 11 Saturday for 20 minutes, no cost, on Premium's processing desk.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 48. Kaled Management Corporation (C)

To: jordan@kaled.com  
Subject: Research on NYC managers

```
Jordan,

I'm running a research project on how New York property managers use AI. Has AI made it into Kaled's daily operations yet? Which task takes your team the most hours across 52 buildings? If something you tried didn't stick, tell me that too.

Results go out to everyone who answers. A phone call works too, 9 on Saturday or 10:30 on Friday, 20 minutes, free.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 51. Rondinelli Real Estate (B)

To: rondinellire@gmail.com  
Subject: Leasing calls versus sales

```
Vincent,

Running sales and management for 80-plus properties under one roof, how do leasing and maintenance calls get handled when you're out on a showing?

Catching those calls is a job I set AI up to do. How's 12:30 Friday, or 1:30 Saturday? Twenty minutes, free, about Rondinelli's rentals.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 52. Metro Title Agency, Inc. (A)

To: sadams@metrotitle.net  
Subject: 135 deed fraud cases
Fact: "about 135 FBI-reported deed fraud cases in New Jersey since 2020" (https://www.nj.gov/sci/documents/Final%20Deed%20Fraud%20Report%209-9-2026.pdf, read 2026-10-08)

```
Samuel,

The State Commission of Investigation's September report counts about 135 FBI-reported deed fraud cases in New Jersey since 2020. Only Florida has more. Settlement agents here still need no license.

Catching the red flags at intake is where AI earns its place. I could show you on a free 20-minute call, 9:30 Friday or noon Saturday, using Metro Title's intake as the example.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 53. FinePrint Settlements, LLC (C)

To: jennifer@fpstitle.com  
Subject: Title agencies and AI

```
Jennifer,

As NJLTA's agency section chair, you'd see more AI in title than most. I'm researching how New Jersey agencies use it. Has FinePrint put it to work yet? Which part of a file takes the longest, and what got tried and shelved?

I'll send results to every agency that answers. Talking is fine too, 2 on Friday or 10 on Saturday, free for 20 minutes.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 54. GuardHill Financial LLC (B)

To: ar@guardhill.com  
Subject: Thirty wholesale lenders

```
Alan,

Working with more than 30 wholesale lenders, how does GuardHill keep track of each one's conditions and turn times on a live file? Who updates it?

I build AI tools for tracking like that. Would Saturday at 10:30 or Friday at 3:30 work for 20 minutes? No charge, and I'd stick to the lender side of GuardHill.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 55. Dalling & Dalling Real Estate Inc (B)

To: dallingrealestate@gmail.com  
Subject: Mount Vernon lead registry

```
Trevor,

Westchester's August notice tells Mount Vernon landlords to register every pre-1980 rental with two or more units and pass a lead inspection every three years. For the investor buyers you work with, who keeps track of that after closing?

I build AI that handles that follow-up. Friday at 11:30 or Saturday at 1, free for 20 minutes, on how it would work at Dalling & Dalling?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 56. WatsonRice, LLP (C)

To: marcbernardo@watsonrice.com  
Subject: AI in audit work

```
Marcevir,

I'm studying how New York accounting firms use AI, especially on audit work like your single audits. Has it reached the WatsonRice engagement teams yet? Which part of an engagement burns the most time, and what was tried and dropped?

Everyone who replies gets the summary. I'm also happy to get on the phone at 10 Friday or 2 Saturday, free, 20 minutes, about the 34th Street practice.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 57. NextHome Prime (B)

To: info@thenexthomelink.com  
Subject: Two offices, one back office

```
Lionel,

With NextHome Prime running Jersey City and North Bergen, who handles the paperwork checks for both offices? Does it all funnel to one person?

That back-office work is a good AI fit. Saturday at 11:30 or Friday at 4, 20 minutes, free? I'd focus on how the two offices share the load.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 59. Robert A. McCaffrey Realty, Inc. (C)

To: bhussung@mccaffreyrealty.com  
Subject: AI in the Hudson Valley

```
Bill,

Hudson Valley brokerages are part of a study I'm doing on AI. Have your agents at McCaffrey started using it? Where does most of your own week go? Tools that didn't last count as answers too.

Results go to everyone who answers. Or we can talk 1:30 on Friday or 9 on Saturday, 20 minutes, free, about Cold Spring.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 60. GoodBuy Homes NJ Realty (GBHNJ) (C)

To: mrmalikcrichlow@gmail.com  
Subject: A Seton Hall research ask

```
Malik,

I study math finance at Seton Hall and I'm researching AI use at New Jersey brokerages. Do your agents at GoodBuy use any AI tools? Where does a deal soak up the most time? If one didn't work out, tell me why.

Results get shared with every respondent. Or talk to me Saturday at 12:30 or Friday at 4 for 20 free minutes about GoodBuy's agents.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 61. Simon Harrison Real Estate (A)

To: simonthebroker@aol.com  
Subject: Late settlements this summer
Fact: "one contract in eight settling late over the prior three months" (https://www.nar.realtor/sites/default/files/2026-08/2026-07-realtors-confidence-index-08-11-2026.pdf, read 2026-08-28)

```
Simon,

NAR's July survey had one contract in eight settling late over the prior three months. Only 6% of those late files were held up by appraisals.

So the rest comes from somewhere else in the file, and that's where I'd look with AI. Friday at 9:30 or Saturday at 11 for a free 20 minutes on your Sag Harbor deals?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 62. CoreTitle (B)

To: ddannheim@coretitle.com  
Subject: Hiring for Core Shore

```
David,

Your July processor posting for the Core Shore Division asked for Qualia experience. As that division grows, how much of a processor's day is still keying data from emails and PDFs into Qualia by hand?

AI can take most of that keying off the desk. Would Friday at noon or Saturday at 9:30 work, free, 20 minutes, on Northfield's processors?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 63. Penzone Realty, LLC (B)

To: jpenzone@penzonerealty.com  
Subject: Tenant calls at Penzone

```
Joseph,

With Penzone running sales and property management from the same office, how do maintenance requests and tenant calls get routed so they don't land on you?

Routing like that is something I build with AI. Saturday at 9 or Friday at 1, free, 20 minutes? I'd look at the management side first.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 64. Integrated Coverage Group (B)

To: gknepper@icgrisk.com  
Subject: Renewals at ICG

```
Gregg,

With complex workers comp and cyber accounts, how do renewals get tracked at ICG today? How much of the documentation behind each recommendation do you write yourself?

Those are both jobs AI can take on. Friday at 3 or Saturday at noon works for a free 20 minutes, on the renewal side of Integrated Coverage.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 66. HarborView Properties (B)

To: dk@hvp.com  
Subject: Lead registry for Echo Bay

```
Dale,

New Rochelle is one of the ZIPs under New York's lead rental registry, which took effect last November. At a building like Echo Bay, who tracks each unit's certification and the re-inspection dates?

I set AI up to keep dates like those from slipping. Free on Friday at 10 or Saturday at 1:30? Twenty minutes on HarborView's Westchester buildings.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 67. MSPC Certified Public Accountants and Advisors P.C. (C)

To: jgagliardi@mspc.cpa  
Subject: How CPA firms use AI

```
Jon,

I'm collecting answers from New Jersey CPA firms on how they use AI internally. Is MSPC's team using it on client work yet? Which season eats the most hours? Anything you abandoned is worth telling me.

Respondents all get the results. Or phone me 11:30 Saturday or 12:30 Friday for a no-cost 20 minutes about the Cranford practice.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 69. Douglas Elliman of NJ LLC (B)

To: lisa.poggi@elliman.com  
Subject: New development inquiries

```
Lisa,

On a new development launch in Hoboken, how does the first wave of buyer inquiries get answered and sorted? How much of that does your team do by hand?

Answering and sorting those is a strong use of AI. Would Friday at 11:30 or Saturday at 10 be worth it, free for 20 minutes, on River Street launches?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 72. Levin Management Corporation (B)

To: matthew.harding@levinmgt.com  
Subject: CAM reconciliations at Levin

```
Matthew,

Across 125 retail properties, how long does Levin's year-end CAM reconciliation take? How much of that time goes to pulling numbers from one system into another?

AI can take over that pulling and checking. Can you spare 20 free minutes, 10 Saturday or 9:30 Friday, to look at reconciliation at Levin?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 73. Welco Realty Inc (C)

To: jeffrey.howard@welcorealty.com  
Subject: Research on retail leasing

```
Jeffrey,

I'm putting together research on how retail leasing firms in the Tri-State use AI. Is anyone at Welco using it yet? Which task eats the most of your week? Anything that fell flat is worth knowing too.

I'll send you the results when they're ready. Or we could talk Friday at 2 or Saturday at 9:30 at no cost for 20 minutes, about Welco's New Jersey leasing.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 74. Shore View Property Management (B)

To: brian@shoreviewpm.com  
Subject: Maintenance calls at Shore View

```
Brian,

As Shore View's portfolio grows, how do tenant maintenance requests come in and get assigned? Does it still mostly run through you and Phil?

A small team gets a lot of time back when AI handles that intake. I'd offer 20 minutes Friday at 9 or Saturday at 1, free, on maintenance at Shore View.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 76. Hamptons Realty Associates (C)

To: drosko@hamptonsrealtyassoc.com  
Subject: East End brokers and AI

```
Denise,

East End brokerages are the subject of a short study I'm doing on AI. Do you or your agents use it yet? Which chore swallows your week? Failed tries count.

I'll pass the findings to every broker who replies. Or give me 20 minutes, no charge, 10:30 Saturday or 11:30 Friday, on Southampton listings.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 78. Netter Real Estate Inc. (B)

To: jan@netterrealestate.com  
Subject: Fire Island building departments

```
James,

Every Fire Island village runs its own building department. When a Netter listing out there goes under contract, who works out what that village needs before closing? How long does it take?

Keeping each village's rules in one place is work I build with AI. Could we take 20 minutes Friday at 1:30 or Saturday at 12:30, free, on your Fire Island deals?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 79. Premium Group Realty (P Realty NY) (A)

To: drodriguez@prealtyny.com  
Subject: What changed since 2024
Fact: "28% of real estate pros said AI made them much more productive, up from 11% in December 2024" (https://www.inman.com/2026/05/18/real-estate-brokerage-ai-adoption/, read 2026-08-27)

```
Diego,

Inman's spring survey found 28% of real estate pros said AI made them much more productive, up from 11% in December 2024. That still leaves most agents without a real gain.

As general manager you'd see that first. Give me 20 free minutes, 3:30 Friday or 1 Saturday, and I'll show you where AI fits at P Realty.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 80. DDK & Company LLP (A)

To: jfeinman@ddkcpas.com  
Subject: The 40% and the 90%
Fact: "only 40% of companies had bought an official AI subscription" (https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf, read 2026-08-27)

```
Jeffrey,

MIT's GenAI Divide study found only 40% of companies had bought an official AI subscription, while workers at more than 90% used personal AI tools for work anyway. I'd bet a few people at DDK are already in that second group.

I'd like to show you where AI fits in DDK's own tax production, separate from the IT side. Twenty minutes, free, 4:30 Friday or 9:30 Saturday?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 85. Michelle David Realty Group (A)

To: michelle@michelledavidgroup.com  
Subject: The FBI's real estate number
Fact: "real estate fraud losses at $275.1 million across 12,368 complaints" (https://www.fbi.gov/file-repository/2025_ic3report.pdf, read 2026-08-27)

```
Michelle,

The FBI's 2025 internet crime report put real estate fraud losses at $275.1 million across 12,368 complaints. A spoofed email with new wire instructions is a common way in.

Checking emails like that before anyone wires money is work AI can help with. Do you have 20 free minutes, 9:30 Saturday or 10:30 Friday, to look at how wires get checked at Michelle David Realty?
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 86. Our Shore Real Estate (C)

To: jhaberl@ourshorerealestate.net  
Subject: Shore brokerages and AI

```
Joseph,

How are Jersey Shore brokerages using AI? That's the question behind a small study I'm running. At Our Shore, does anyone use it, and on what? Where do the hours go? Anything that flopped counts.

Results go to everyone who answers, in November. If talking suits you better, Friday at 10:30 or Saturday at 1 works, free for 20 minutes, about Toms River.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 87. e-Title Solutions, LLC (C)

To: rosemary@e-titlesolutions.com  
Subject: Small title shops and AI

```
Rosemarie,

I'm studying how New Jersey's smaller title agencies use AI. Has e-Title tried any of it yet? Which step in a file eats your day? A tool that didn't last is a good answer too.

Every answer gets the results back. Or we talk 12:30 Saturday or 3 Friday, 20 minutes, free, on where AI fits in Hamilton.
https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-fresh&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```
