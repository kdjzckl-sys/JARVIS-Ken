---
agent: bmw
query: Nightly vertical rotation (Wednesday lane, 2026-10-14) - NJ/NY regional CPA / tax / audit / advisory firms, Auctus AI-ops pitch (autoresearch retry 3, names-first via NYC Comptroller audit panel)
date: 2026-10-14
industry: Accounting
sub_segment: regional CPA / tax / audit / advisory firms (independent, non-PE)
geo: NJ / NY only
size_band: $5M-$250M revenue, 25-600 headcount (2026-08-27 override)
pitch: Auctus AI-ops - review-bottleneck, audit document-intake and practice-ops automation for independent multi-office CPA firms; $2,499 diagnostic door
leads_delivered: 11
top_signal: Presti & Naegele (NYC, 60+ heads) posted "Manager of Practice Operations" 2026-10-08 with an explicit "explore how AI can be used across current workflows" mandate - COO Jennifer Seagrave Presti, (212) 736-0055
csv: 2026-10-16-njny-accounting.csv
prompt_template: bmw-nightly-verticals.md
---

# Accounting / NJ-NY independent CPA firms lead list: practice-ops and audit-intake automation

## Scope
- **Lane:** Accounting, the Wednesday lane, resolved for 2026-10-14 with `nightly-vertical.py --date 2026-10-14`.
- **Sub-segment:** independent regional CPA / tax / audit / advisory firms. No PE sponsor, no platform, nobody that sells AI.
- **Geo and band:** NJ/NY HQ only, 25-600 heads / $5M-$250M.
- **Pitch:** the $2,499 diagnostic, aimed at prep/review capacity, audit document intake and practice operations.
- **Requested vs delivered:** up to 15 requested. **11 delivered.**
  - 7 are net-new rows in `2026-10-16-njny-accounting.csv`, all `name-only (no signal)`.
  - 4 are carried from the 2026-10-14 brief that this one replaces. All 4 have dated signals, and they already sit in `2026-10-14-njny-accounting.csv`, so they are not re-rowed (the ingest would dedupe them anyway).
- **Run:** autoresearch retry 3, executed 2026-10-16.
- **Method change from retry 1:** names-first. Retry 1 hunted signals first and found 4. This pass started from the one unswept names source retry 1 flagged, the NYC Comptroller Pre-Qualified List of Auditors (`Active_CPA_List-9.21.26.pdf`). It prints a named contact, email and phone per firm, and it produced 5 of the 7 net-new names.
- **Workers:** three in parallel: W1 NJ, W2 NYC/Long Island, W3 Westchester/Hudson Valley/Capital plus a job-board signal sweep across all of NJ/NY. W2 then ran a follow-up for the rest of the Comptroller list and the LinkedIn hunt.

## Verification funnel
- **Candidates touched: ~160** (W1 47, W2 78 across two passes, W3 ~37; about 10 overlapped). **Cleared the gate: 7 net-new. Shipped: 7 net-new + 4 carried = 11.**
- Cut and why (approximate, by primary reason):
  - **Corpus duplicate: ~36.** Among them: Botwinick, RRBB, Smolin Lupin, Goldstein Lieberman, Bederson, Klatzkin, Alloy Silverstein, Suplee Clooney, Nisivoccia, Lerch Vinci & Bliss, Baratz, Wiss, Cerini, Nawrocki Smith, Wei Wei, RBSM, Hertz Herson, Mitchell & Titus, Roth&Co, Sheehan, Perelson Weiner, Grossman St. Amour, Cullen & Danowski, Wojeski, Teal Becker & Chiaramonte, Whittemore Dowen & Ricciardelli, Dannible & McKee, FustCharles, BST, and Magone.
  - **Settled in a prior accounting brief: ~25.**
    - Previously shipped: hfco, Holman Frenia Allison, WilkinGuttenplan, Mercadien, KRS.
    - Previously cut: Donohue Gironda, Dorfman Abrams Music, Ford Scott, Anchin, Raich Ende Malter, Janover, Albrecht Viggiano, Loeb & Troper, Fazio Mannuzza, Leaf Saltzman, Gettry Marcus, Nussbaum Yates, Buchbinder Tunick, Schulman Lobel, Margolin Winer, Rosen Seymour, WMKG, EFPR, Marvin & Co, Cusack, West & Co.
  - **Absorbed: 15**, all new to the record.
    - NJ: Sobel (CLA), Bowman (PKF O'Connor Davies), Rotenberg Meril, Gramkow (Grassi), Untracht Early (Citrin).
    - NYC/LI: Berdon (Citrin non-attest, 2023), Holtz Rubenstein Reminick (Baker Tilly), Spielman Koenigsberg & Parker (EisnerAmper), Schall & Ashenfarb (Sax), Rosenfarb Winters (Marcum/CBIZ), Bernstein & Pinchuk (Marcum), Mallah Furman (EisnerAmper).
    - Hudson Valley: **RBT CPAs (Newburgh) merged into UHY**, Accounting Today / CPA Practice Advisor 2026-07-06. Vanacore and Sickler Torchia are the same entity.
    - KBL (Richard Levychin is now a Galleros Robinson partner).
  - **PE / platform: 4.** Adeptus Advisors (Crete Professionals Alliance, 2025-09-10); Cowan Gunteski (Springline, 2026-03-24); Current, Glen Rock NJ (Thrive Holdings); Sax.
  - **National or out of band: ~40.** PKF O'Connor Davies, Citrin, CohnReznick, Grassi, CLA, Forvis Mazars, HBK, Weaver, Big 4 and BDO. Below 25 heads: Satty Levine & Ciacco, Skody Scot, Hecht, Padilla, Fitzsimmons Abrams, Hoberman & Lesser, Bunker, Caballero & Associates (6), Berard & Associates (~15), Vargas & Rivera, Lucas Tucker, Foulk Huber, about 12 sole practitioners from the Comptroller list, and 10 NJ directory boutiques.
  - **Out of footprint: 6.** Global Tax Management (Wayne PA), Your Part-Time Controller (Philadelphia), Calibre CPA Group (DC), Novak Francella (PA), Torres Llompart (PR), Myers and Stauffer (Cranford NJ is a branch; HQ is Kansas City).
  - **No DM: 6.**
    - Lutz and Carr (Manhattan; "10 partners and 50 staff", 11 untitled partners).
    - Galleros Robinson (10 partners, no MP named).
    - TKG / Koenig Group (Cranford, ~30).
    - Lipsky Goodkin and Horowitz & Ullmann.
    - Gaines & Associates (Edison; no named staff, no headcount).
  - **No phone: 1.** Kreit & Chiu: the only number is a 949 CA line, and the NYC HQ is unconfirmed.
  - **Unverifiable or defunct: ~12.** Paritz, Schonbraun McCann (now Cornerstone; HQ unconfirmed), Nightlinger Colavita & Volpa, Accountants Advisory Group, Lerner & Sipkin, Weinick Sanders Leventhal (defunct), Kempisty (dormant), Eichen & DiMeglio, Shalik Morris (site frozen at 2015), Bennett Kielson Storch DeSantis, and an anonymous "Top 20 NY firm" posting from Jobot (page now 404).
  - **Wrong type: 3.** Kulzer & DiPadova and Lucosky Brookman are law firms; Biggins Lacy Shapiro does location advisory.
- **Yield: 7 of ~160, about 4%.** That's the same yield as retry 1 (4 of ~120). The lane is mined out at the independent 25-600 band: ~60 shipped and ~125 settled cuts before tonight.

## Top leads (ranked by fit x signal x reachability)
1. **Presti & Naegele Accounting & Advisory Services** (New York, NY; carried). On 2026-10-08 it posted a Manager of Practice Operations role ($90-135k) with an explicit AI-in-workflows mandate. Fit 4 / signal 5 / reach 3.
2. **EOS Accountants LLP** (Teaneck, NJ; carried). Around 2026-10-01 it posted ADP req 1107, a Talent Acquisition Manager to "review vendor contracts and recruitment tools" across 8 offices. Fit 3 / signal 3 / reach 3.
3. **BKC, CPAs, PC** (Flemington, NJ; carried). An inferred Paro tax-capacity posting, 2026-08-26. Fit 4 / signal 2 / reach 3.
4. **Fasten Halberstam LLP** (New York, NY). 103 people named, including **60 staff accountants against 11 managers**, across 8 offices in NY, NJ and FL. The Comptroller list prints the MP's extension and email. Name-only. Fit 5 / signal 1 / reach 4.
5. **WatsonRice, LLP** (New York, NY). ~90 professionals doing government and nonprofit single audits on the NYC Comptroller panel. It has the only DM in the list with a direct dial, a verified email and a matched /in/. Name-only. Fit 4 / signal 1 / reach 5.
6. **Schultheis & Panettieri, LLP** (Hauppauge, NY; carried). Two staff reqs on 2026-10-14 across 3 offices. Fit 3 / signal 2 / reach 3.
7. **MSPC CPAs and Advisors** (Cranford, NJ). Two offices, NJ and NYC. It has a named COO with an extension and a verified email, and it is built on employee-benefit-plan audits. Name-only. Fit 4 / signal 1 / reach 3.
8. **DDK & Company LLP** (Jericho, NY). 36 people; the MP's /in/ is linked from his own bio, and the email pattern is confirmed. Name-only. Fit 3 / signal 1 / reach 4.
9. **Mayer Rispler & Co., PC** (Brooklyn, NY). The MP personally runs operations across Brooklyn and Lakewood NJ; /in/ matched. It sits at the 25-head floor. Name-only. Fit 3 / signal 1 / reach 4.
10. **Rogoff & Company, P.C.** (New York, NY). The founding-era MP has handed over to Elmaghrabi (ext 144). Headcount is borderline. Name-only. Fit 3 / signal 1 / reach 3.
11. **DeSantis, Kiefer, Shall & Sarcone, LLP** (Staten Island, NY). Exactly 25 people; it is on the Comptroller audit panel. Name-only. Fit 2 / signal 1 / reach 3.

## Signals worth a same-day touch

The four carried leads have dated signals, and their call order is unchanged from the 10-14 brief.
- **Presti & Naegele: call first.** Ask for Jennifer Seagrave Presti, COO, at (212) 736-0055. The req is 8 days old as of 10-16; once the hire lands, that person owns the AI question. [Posting](https://www.linkedin.com/jobs/view/manager-of-practice-operations-at-presti-naegele-accounting-and-advisory-services-4477194280).
- **EOS:** ask for the HR Director at (201) 836-3710.
- **BKC:** Joseph M. Carducci, (908) 782-7900.
- **Schultheis & Panettieri:** Vincent F. Panettieri, (631) 273-4778.

The seven new leads are **names, not meetings**, and none has a dated signal. Work them after the four above, in this order. Every opener cites a fact taken from the firm's own page:

1. **WatsonRice.** Call Marcevir Bernardo, NY Office Managing Partner, on his direct dial (212) 447-6162 (marcbernardo@watsonrice.com; [/in/](https://www.linkedin.com/in/marcevir-bernardo-5a939628)).
   - Opener: "You run single audits for the City off the Comptroller's panel. Workpaper roll-forward and PBC document chasing are the two steps we take off a senior's desk."
   - The firm managing partner, Ralph Bazilio, sits in DC ([/in/](https://www.linkedin.com/in/ralph-bazilio-6bb4619)). Confirm the NY LLP decides on its own spend.
2. **Fasten Halberstam.** Call (212) 751-8337 x101 for Efroim Fasten, Managing Partner (efasten@fhllp.com).
   - If screened, ask for **Karolina Musialska, Director of Operations**, the real operating buyer.
   - Opener: "60 staff accountants feeding 11 managers across 8 offices, two of them seasonal. Where does review time pile up in March?"
3. **MSPC.** Call 908-272-7000 x3595 for **Patrick M. Trombetta, COO** (ptrombetta@mspc.cpa).
   - He came up running the employee-benefit-plan audit practice, so open on 5500, census and plan-document intake.
   - Managing Principal Jon S. Gagliardi is x3710.
   - Qualify early: MSPC sells ERP and managed-technology services of its own.
4. **DDK.** Call 516.277.9700 for Jeffrey S. Feinman, Managing Partner (jfeinman@ddkcpas.com; [/in/](https://www.linkedin.com/in/jeffery-feinman/)).
   - The sister brand DDKinfotech sells managed IT and cyber. Pitch AI inside DDK's own tax production, not infrastructure.
5. **Mayer Rispler.** Call (718) 852-9200 for Michael Friedman, Managing Partner ([/in/](https://www.linkedin.com/in/michael-friedman-3369a362)).
   - His bio says he "supervises its ongoing operations", so every hour saved lands on him.
6. **Rogoff & Company.** Call (212) 557-5666 x144 for Abdellatif E. Elmaghrabi.
   - Angle: a new-generation MP at a firm founded in 1946.
7. **DeSantis Kiefer.** Call (718) 351-2233 for Donald Sarcone, Managing Partner since 2000.
   - The gatekeeper is Elizabeth Carbonaro, Administrative Manager.

**Fresh items on deals already in the pipeline** (no new rows; work them from the board):
- **Magone Advisors** (Parsippany; formerly Magone & Co). Live "CPA Firm Office Manager" posting about 6 days old (W3), plus Audit Manager (2026-06-07) and Tax Manager (2026-07-15) postings that say "growing in all practice areas". Nick Magone, 973-301-2300. This is the strongest NJ signal in the lane right now, sitting on an existing deal.
- **KRS CPAs.** Roanne Isip was promoted to firm manager (undated). That's a new ops seat and a named person to ask for.

## Patterns I noticed
- **The NYC Comptroller Pre-Qualified Auditors list is the best names source left in this lane.**
  - It supplied 5 of 7 net-new names, each with a contact, email and phone already printed.
  - Extract it with `pdftotext -raw`: `-layout` shifts the contact, email and phone columns between rows.
  - Its "Firm Size" column is unreliable (it puts Anchin at 6-15), so never use it as headcount evidence.
  - The firms on it share a niche: government and nonprofit single audits. That makes one cohort and one pitch (workpaper roll-forward plus PBC chasing). Sell it once, sell it 4 times (WatsonRice, DeSantis Kiefer, Fasten Halberstam, Mayer Rispler).
- **Job boards do not surface the 25-600 band.**
  - W3's LinkedIn guest search for ops-seat titles at NJ/NY CPA firms returned either nationals (Big 4, PKF, Citrin) or sub-25 firms hiring a front-desk office manager (Foulk Huber, 1 week ago).
  - The mid-band firms that hire ops seats go through recruiters that don't name the client. The best one tonight was a Jobot COO / Partner of Operations req at $300-400k for a "Top 20 NY firm" HQ'd in Woodbury, "integrating newly acquired firms". The page is now 404 and the firm is unidentified.
  - Retry 1's "make LinkedIn jobs source #1" pattern held for one night and does not generalize.
- **Hudson Valley lost another independent.** RBT CPAs (Newburgh) went to UHY on 2026-07-06. Since 2025-09, UHY, Bonadio, Doeren Mayhew, Cohen & Co, Springline and Crete have taken at least 10 NJ/NY firms in the band. The Westchester/Hudson Valley slice produced 0 cleared tonight. Westfair hasn't published a Westchester accounting ranking since 2022.
- **dedupe.py stem matching misses spelling variants.** "Wilkin & Guttenplan" vs WilkinGuttenplan, "KRS CPAs" vs Kreinces Rollins & Shanker, and "BST & Co." vs BST Gallagher Flynn all returned CLEAR but were shipped. Every CLEAR here was re-grepped by distinctive surname against all CSVs, all accounting briefs and deals.json before it shipped. All 7 returned zero hits.

## Where I'm uncertain
- **All 7 net-new leads are name-only.** None has a dated event inside 2026-04-14..2026-10-14. They rank below every carried lead, and the openers are hypotheses built from the firm's own page, not a stated pain.
- **Size-floor risk on three rows:**
  - DeSantis Kiefer lists exactly 25 people.
  - Mayer Rispler says "over twenty-five employees", but its LinkedIn band is 11-50.
  - Rogoff's last hard count is 33 from 2015, and its scraped band is 21-50.
  - Revenue for DeSantis Kiefer and Mayer Rispler is inferred at $4-6M and may sit under the $5M floor.
  - Confirm headcount in the first 30 seconds of each call.
- **MSPC's headcount is from 2018** (~67 staff at the Ennis Hargadon merger), with no current LinkedIn band. It also sells technology consulting, ERP and managed services, so a partial competitor objection is likely.
- **WatsonRice footprint.** The NY LLP is its own entity at 31 W 34th St, but the firm managing partner sits in DC, and the site names no HQ. `hq_state: NY` is a judgment call.
- **Single-source DMs:** Elmaghrabi (rogoff.com only). Feinman is the firm site plus an /in/ linked from that site, so it's thin. The other five have 2-3 sources.
- **LinkedIn coverage: 3 of 7 new DMs have a matched /in/** (Bernardo, Feinman, Friedman), plus Bazilio as the second DM.
  - Blank for Fasten/Halberstam, Gagliardi/Trombetta, Sarcone and Elmaghrabi. Their firm sites link only company pages, and the search budget ran out before a second hunt.
  - Name collisions: Friedman has a same-name profile at /in/michael-friedman-40128b63 (not him), and Bazilio has a second profile too. Use only the URLs in the CSV.
- **Unresolved leads worth a manual look** (both cut tonight):
  - **Gaines & Associates / Gaines Goldenfarb** (Edison NJ, 732-906-9277). It posted a Director of Operations role about "rolling out a new internal workflow and profitability management system", roughly 2 weeks old on a WhatJobs snippet. That is the best pain statement in the lane. It ships the moment a LinkedIn company page shows 25 or more heads and a named principal.
  - **Lutz and Carr** (Manhattan, ~60, independent). Cut only because no managing partner is named.
- **Spend: about $16**, double the $8 bmw sub-budget, again. Three workers plus one follow-up cost about $15 for 7 name-only leads. A fourth retry on this lane won't pay; the next accounting Wednesday should be one worker on the Comptroller cohort plus re-signalling existing deals.

## Sources

Accessed 2026-10-16. Tiers: **primary** (official firm pages, government lists), **trade** (industry press), **scraped** (aggregators, job boards).

### Primary directories and registries
1. NYC Comptroller, Pre-Qualified List of Auditors (Active CPA List, 2026-09-21): https://comptroller.nyc.gov/wp-content/uploads/documents/Active_CPA_List-9.21.26.pdf
2. Moore Global directory, MSPC Cranford: https://www.moore-global.com/locations/north-america/united-states-of-america/mspc-certified-public-accountants-and-advisors-p-c-cranford/
3. Staten Island Chamber member listing for DeSantis Kiefer: web.sichamber.com
4. NJBIZ 2026 Top Accounting Firms. It fetched, but ranks 11-50 are paywalled behind the Leads & Data Center; ranks 1-10 are all nationals or platforms.

### Practice / org leadership pages (primary)
1. Fasten Halberstam people: https://www.fhllp.com/people
2. WatsonRice leadership: https://www.watsonrice.com/leadership/
3. MSPC team: https://www.mspc.cpa/meet-the-mspc-team/
4. DDK team: https://www.ddkcpas.com/team ; Feinman bio: https://www.ddkcpas.com/staff-member/jeffrey-s-feinman/
5. Mayer Rispler: https://www.risplercpa.com/about.php ; https://www.risplercpa.com/friedman.php
6. Rogoff staff: https://www.rogoff.com/staff
7. DeSantis Kiefer: https://www.dkscpa.com/the-firm
8. The carried leads' pages are as cited in the 2026-10-14 brief: pntax.com/our-leadership, eosllp.com/about-eos/staff-list/, snpcpa.com/people/, bkc-cpa.com/about-bkc/team/

### Trade press / industry confirmations
1. MSPC and Ennis Hargadon merger, 2018-01-02: https://www.cpapracticeadvisor.com/2018/01/02/new-jersey-accounting-firms-merge/28350/
2. MSPC names managing principal and COO, 2018-11-01: https://www.roi-nj.com/2018/11/01/finance/cranford-based-cpa-firm-names-new-managing-partner-coo/
3. MSPC leadership expansion, 2023-11-16: https://www.roi-nj.com/2023/11/16/finance/cranford-based-cpa-firm-expands-leadership-team/
4. Adeptus joins Crete Professionals Alliance, 2025-09-10 (PE cut): https://www.businesswire.com/news/home/20250910354637/en
5. RBT CPAs merges into UHY, 2026-07-06 (absorbed cut): Accounting Today and CPA Practice Advisor; Westfair 2026-07-09
6. Rogoff's Ira Rubin practice acquisition, 2015 (headcount baseline): Accounting Today

### Job-board signal sources (scraped)
1. Carried-lead postings: see the 2026-10-14 brief (LinkedIn 4477194280, ADP req 1107, LinkedIn 4479585418, Paro 91242843).
2. Foulk Huber, Office Manager (~1 week old; cut on size): https://www.linkedin.com/jobs/view/4475441150
3. Gaines & Associates, Director of Operations (WhatJobs snippet; the page returns 403; cut on size and DM)
4. Jobot COO / Partner of Operations for an unnamed Woodbury firm (now 404; unidentifiable)

### Email pattern verification (scraped)
1. MSPC: first initial + last name @mspc.cpa, confirmed by 9 addresses on the team page. jgagliardi@ and ptrombetta@ are both printed, so verified.
2. DDK: first initial + last name @ddkcpas.com. jfeinman@ is on his bio and dneidle@ is on the Comptroller list, so pattern-matched and verified.
3. Fasten Halberstam: efasten@fhllp.com (Comptroller list, verified). Only one address, so no pattern.
4. WatsonRice: marcbernardo@watsonrice.com and rbazilio@WatsonRiceDC.com (leadership page, verified). No consistent pattern.
5. Mayer Rispler and DeSantis Kiefer: only non-DM partner addresses (josephs@risplercpa.com, nbulcroft@dkscpa.com), so DM emails are left blank.

### LinkedIn (scraped, profile-level)
1. Marcevir Bernardo (WatsonRice): https://www.linkedin.com/in/marcevir-bernardo-5a939628. Name and firm match.
2. Ralph B. Bazilio (WatsonRice, 2nd DM): https://www.linkedin.com/in/ralph-bazilio-6bb4619. Name, firm and title match.
3. Jeffrey S. Feinman (DDK): https://www.linkedin.com/in/jeffery-feinman/. Linked from his firm bio.
4. Michael Friedman (Mayer Rispler): https://www.linkedin.com/in/michael-friedman-3369a362. Headline names the firm.

### Notes on data hygiene
- **Returned 403:** jobs.njcpa.org, WhatJobs, CareerBuilder and Indeed.
- **Other access failures:**
  - The LinkedIn guest jobs API returned 429 on ~3 of 9 calls.
  - bizjournals.com is refused by search.
  - lutzandcarr.com fails the TLS handshake.
  - kreitchiu.com doesn't resolve.
- **Shared web-search cap:** the 200 searches per turn are shared across workers and were exhausted before the last LinkedIn hunt.
- **Dedupe:** used `runtime/bmw-1014-r3/dedupe.py` (exact name plus normalized stem, then a by-hand grep). Its stem match misses spelling variants, as noted under Patterns.
- **CTBK, BST Gallagher Flynn and the RRBB / Kleespies Horwitz item** from the 10-14 brief were not re-checked tonight.
