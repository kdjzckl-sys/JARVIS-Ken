---
agent: bmw
date: 2026-11-18
query: "Build a target list of 25 small/mid-market companies in the Real estate appraisal firms vertical where the highest-fit AI gap from the Mercedes brief is most likely to land. Find decision-makers (ops VP / COO / equivalent). Surface buying signals."
industry: Real estate appraisal firms
segment: Tri-State multi-appraiser independents (NY downstate + Hudson Valley first; NJ thin)
source_brief: JARVIS/wiki/raw/agents/mercedes/2026-11-17-re-appraisal-firms.md (mode gap; no newer consultant brief on this vertical)
target_gap: "Gap 3 Appeal Season Desk (primary), Gap 6 Trainee Pre-Review and Gap 4 Narrative Assembly (secondary)"
leads_delivered: 14
leads_with_phone: 10
top_signal: "Standard Valuation Services (Mineola, 13 NY licensees) added a Certified General 2026-06-12 and a trainee 2026-07-30; Andrew W. Albro, 516-248-6922"
csv: 2026-11-18-re-appraisal-firms.csv
prompt_template: bmw-weekly.md
run: bmw-weekly (Tuesday 06:00 ET scheduled task), retry after a 0-account attempt
---

# BMW: Real estate appraisal firms, Tri-State target list

**14 named firms, 14 named DMs, 10 with a published phone (all main lines, 0 direct dials), 4 flagged no-phone for bosch.** That is short of 25. The whole downstate NY roster holds about 24 independent multi-licensee firms, so 25 would have meant padding with solo appraisers or CBRE desks. Mercedes called this pool thin (92 Tri-State establishments in the 5-49 band). The roster agrees: after cutting enterprise, bank and national desks, **24 independent firms in downstate NY have 2 or more licensees.** 14 ship.

**One answer to Mercedes' VERIFY #1 (ASC phone fill).** Seven ASC records I parsed directly carry a NY credential, and 5 of the 7 have a **blank Telephone field**: Creagh 746512, Salerno 752295, Smith & Salerno 751563, Landmark 751761, Aaron 748620. Across all 10 ASC records touched this run, 4 carried a phone (Standard Valuation via its **NJ** credential 42RG00265000, Domus 751800, All Island 774873, Beckmann 749543). That's **40% on n=10**, under Mercedes' 50% kill line but far short of the 50-firm sample the kill condition specifies. Firm sites, ALM Experts, CRE and press releases filled the rest: 10 of 24 candidate firms reached a phone (42%). Read: NY appraisal leads mostly need bosch, and NJ is likely *more* sourceable through ASC than NY, because NJ credentials carry the phone.

## Funnel (gate outcome)

- **Source:** NY DOS Real Estate Appraisers roster, data.ny.gov `3nr4-s9yt` (3,596 records). Grouped by `prin_bus_name` across 12 downstate + Hudson Valley counties.
- **Firms with 3+ licensees:** 28 names. **Firms with exactly 2:** 20 independents after a bank/enterprise regex.
- **Candidates sourced: 25 firms**, each with its full licensee list (name, license type, original license date) → **cleared the gate: 14 → shipped: 14** (10 phone + 4 no-phone flagged).
- **Cut before candidacy, out of shape (enterprise/bank/national or in-house tech), 11 firms:** CBRE (10+5 licensees), Cushman & Wakefield (3 name variants, 21), Colliers (7), JLL (6+5), Newmark (4), Chase/JPMorgan Chase (9+4+3), BBG (9+3), Altus Group (3), Stout (3), **Bowery Valuation** (21 licensees; VC-backed appraisal-tech, so already has the in-house AI team), **Partner Valuation Advisors** (23 NY licensees, HQ Washington DC; part of a national engineering firm).
- **Cut from the 25, 11 firms:**
  - Name collision, 1: Prestige Appraisals (roster mixes a Smithtown NY and a Port Charlotte FL address).
  - Single licensee, 1: A & S Real Estate Appraisals.
  - Address/DM conflict, 1: Property Appraisal Services Inc. The roster has Peter J. Collins + Richard Evans at 1500 Astor Ave. HGAR and the Bronx Chamber list 3609 E Tremont Ave, 718-885-3800, president Richard Anastasio. Unresolved, held.
  - No phone and no signal, 3: Valuation Plus Inc (4 CGs; roster says 875 Mamaroneck Ave, BBB says 444 E Boston Post Rd Ste 101), Highland Appraisals Inc (ASC 739481 phone blank), Affirmative Appraisals Inc.
  - No phone, 1: Richard Hahn Appraisal.
  - Not searched (2-licensee family shops, queued), 3: Taft Appraisal Service, 21st Century Appraisers, National Realty Advisors Group.
  - National, 1: Partner Valuation (pulled for licensee count, then cut).
- **Deduped:** 0 hits against every prior bmw CSV and the 2026-06 / 2026-09 real-estate lists.

## Top leads (ranked by fit × signal × reachability)

1. **Standard Valuation Services** (Mineola, NY): 13 licensees, 4 of them trainees. Added Gary K. DeClark (CG, 2026-06-12) and trainee Gregory M. Cunney (2026-07-30). A new entity, *Smith & Salerno Valuation*, shows up at the same 27 E Jericho Tpke on a 2026-06-20 credential (Albert Babino, CG; Neal Peysner also on file). **Andrew W. Albro**, longest-tenured CG (1991), **516-248-6922**. Wedge: Gap 6 Trainee Pre-Review, plus Gap 3 for the Nassau window. Scores: fit 4 / signal 4 / reach 3.
2. **Goodman-Marks Associates Inc** (Mineola, NY): 11 NY licensees, offices in Mineola/NYC/Morristown NJ/LA/Miami. Ad valorem (certiorari) is a listed practice in the ALM Experts 2025 directory, so it is the textbook Appeal Season Desk buyer. **Matthew J. Guzowski, President**, **516-248-9777**. Size risk: 5 offices may put it over 49 employees. Scores: fit 4 / signal 3 / reach 3.
3. **LW Hospitality Advisors** (New York, NY): 9 NY Certified General appraisers, 5 licensed since 2022, latest Christopher R. Ballou on 2025-12-24. **Daniel H. Lesser, President & CEO**, **212-300-6684 x101** (extension and daniel.lesser@lwhadvisors.com from a 2021 release). Wedge: Gap 4 Narrative Assembly, only if they're not already on Valcre Professional. Scores: fit 3 / signal 3 / reach 4.
4. **Miller Samuel Inc** (New York, NY): 5 licensees; Sharon Raizer-Amit CG added 2024-08-08. Lender residential work faces UAD 3.6 (mandatory 2026-11-02). **Jonathan J. Miller, President & CEO**, **212-768-8100**. Caveat: author of the Elliman reports, so check for in-house data capacity before pitching. Wedge: Gap 2 Revision Desk. Scores: fit 3 / signal 2 / reach 3.
5. **Salerno Appraisal Services Inc** (Hauppauge, NY): posted a full-time **Commercial Real Estate Appraiser** role (fee split, Boroughs + LI) on the Appraisal Institute Career Center, **2026-05-18**. 2 trainees on file (Yanke 2021, Justin R. Salerno 2024-08-15). **Thomas C. Salerno** (CG 1991). **No phone found**, so it goes to bosch. Scores: fit 4 / signal 4 / reach 1.
6. **Beckmann Appraisals Inc** (Tappan, NY): 2 CGs, MAI-led commercial shop (appears in a NY Gaming Commission casino filing). **William R. Beckmann, MAI**, **845-359-0070** (same number on the firm site, ZoomInfo and ASC). No signal (name-only). Scores: fit 3 / signal 1 / reach 4.
7. **Aaron Valuation Inc** (Brooklyn, NY): 4 CGs. **Amanda G. Aaron, Principal**, **347-696-7600**, amanda@aaronvaluation.com (published on her 2025 CRE resume). No signal (name-only). Scores: fit 3 / signal 1 / reach 3.
8. **Creagh and Associates** (Rockville Centre, NY): added a Licensed Residential appraiser (Anthony S. Magaraci, 2025-06-16) and a trainee (William Maina, 2025-07-09). Does tax grievance appraisals, in Nassau. **Robert J. Creagh**. **No phone found**, so it goes to bosch. Scores: fit 3 / signal 3 / reach 1.
9. **Platinum Appraisals Inc** (Piscataway, **NJ**, relocated from Dix Hills NY per roster): Srivatsa Kota CG added **2026-06-05**. **Roy Barrera**. The only number found (631-242-1213) sits on an ASC record that expired in 2019, so it wasn't shipped. Its NJ ASC credential should carry a phone; bosch. Scores: fit 3 / signal 3 / reach 1.
10. **Valutron Appraisal Services Inc** (Roslyn Heights / East Hills, NY): **Kenneth H. Lippe**, **516-621-4477** (valutron.com). Name-only. Scores: fit 2 / signal 1 / reach 3.
11. **Domus Appraisals** (Yonkers, NY): **Ronald W. McInerney Jr.**, **914-969-2890** (ASC active record + BBB). Name-only. Scores: fit 2 / signal 1 / reach 3.
12. **All Island Valuation Services LLC** (Mount Sinai, NY): **Karen Esposito**, **631-732-8500** (ASC 774873). Name-only. Scores: fit 2 / signal 1 / reach 3.
13. **BCS Valuations Inc** (Plainview, NY): **Bruce C. Schwartz**, **516-472-7400**. That number comes from an *inactive* ASC record at the roster address, while BBB now shows 255 Executive Dr, so confirm first. Name-only. Scores: fit 2 / signal 1 / reach 2.
14. **The Landmark Appraisal Group Inc** (Mamaroneck, NY): 6 licensees, est. 1987. **Richard F. Whittemore** (CG 1992). **No phone found**, bosch. Name-only. Scores: fit 3 / signal 1 / reach 1.

## Signals worth a same-day touch

- **Standard Valuation Services**: 2 licensees added in 2026 (CG 2026-06-12, trainee 2026-07-30) plus a sister credential at the same address (2026-06-20). Source: data.ny.gov `3nr4-s9yt`; ASC 751563. Reach Andrew W. Albro at 516-248-6922.
- **Goodman-Marks Associates**: certiorari practice, and the Nassau 2028-29 grievance window opens **2027-01-04**. That is 47 days out, which is exactly Mercedes' Gap 3 timing. Reach Matthew J. Guzowski at 516-248-9777.
- **Salerno Appraisal Services**: commercial appraiser hire posted 2026-05-18. A firm recruiting on fee split is buying capacity, which is the Trainee Pre-Review pitch. No phone yet; bosch first.

## Patterns

1. **The independents are Nassau-heavy.** Standard Valuation, Goodman-Marks, Creagh, Valutron and BCS (5 of 14) sit in Nassau, so Mercedes' Gap 3 / Nassau window wedge has a real list behind it.
2. **Trainee counts are the cleanest Gap 6 signal on a public roster.** Firms with a Licensed Appraiser Assistant on file: Standard Valuation (4), Goodman-Marks (2), Salerno (2), Creagh (1), Landmark (1). Firms that added a trainee in 2025-26: Standard Valuation and Creagh.
3. **Every DM in this vertical is an owner-appraiser.** No firm under 15 licensees has a COO or ops VP. The title family is President / Principal / senior Certified General. Titles are published for 5 of 14 (Guzowski, Lesser, Miller, Beckmann, Aaron) and inferred from license seniority for the rest, marked in the CSV.
4. **Kill-condition read for Mercedes:** ASC phone fill was 40% on n=10. Kenneth's call stands, but this is the first data point against the vertical's sourceability.

## Next pass

- **NJ via ASC:** NJ credentials carry the phone (Standard Valuation's 42RG record proved it). Pull the ASC registry export for NJ certified general + certified residential appraisers and group by company. Mercedes counts NJ's in-band pool at 38 establishments.
- **Hand to bosch:** Salerno, Creagh, Platinum, Landmark.
- **Unsearched queue:** Taft Appraisal Service (Pleasant Valley), 21st Century Appraisers (Oceanside), National Realty Advisors Group (Bedford Hills).
- **Resolve:** Property Appraisal Services (Collins/Evans vs Anastasio) and Valuation Plus address.

## Sources

Accessed 2026-11-18.

### Primary
- NY DOS Real Estate Appraisers, data.ny.gov 3nr4-s9yt: https://data.ny.gov/resource/3nr4-s9yt.json
- ASC National Registry records: 812815, 746512, 745168, 752295, 751563, 751761, 748620, 751800, 774873, 749543, 751333, 739481, at https://www.asc.gov/individual-appraiser-public/<id>
- Mercedes source brief: JARVIS/wiki/raw/agents/mercedes/2026-11-17-re-appraisal-firms.md

### Firm and trade
- Goodman-Marks / Guzowski, ALM Experts: https://law.com/expert-witness/expertsbio/matthew-j-guzowski-president-goodman-marks-associates-inc
- LWHA: https://www.hospitalitynet.org/organization/17020225.html ; https://www.globenewswire.com/news-release/2021/11/16/2335084/21573/en/LW-Hospitality-Advisors-LWHA-Announces-Appointment-of-Peter-Kressaty-as-Chief-Commercial-Officer.html
- Miller Samuel: https://millersamuel.com/about/ ; https://cre.org/member/miller-jonathan
- Salerno posting: https://careercenter.appraisalinstitute.org/jobs/state_province/new-york
- Aaron: https://cre.org/wp-content/uploads/gravity_forms/1-27245a3d83e784031242b8d32beb9e3a/2025/04/Amanda-Aaron-resume.pdf
- Beckmann: https://www.beckmannappraisals.com ; https://www.zoominfo.com/c/beckmann-appraisals-inc/4276962
- Valutron: https://valutron.com
- Property Appraisal Services (held): https://www.hgar.com/office/property-appraisal-services ; https://business.bronxchamber.org/list/member/property-appraisal-services-2144

### Scraped
- MapQuest (Standard Valuation "Closed" flag; Creagh service lines), BBB (Domus, BCS, Valuation Plus addresses), naicslist (Valuation Plus ~5 employees), OneKey MLS (Domus).

Brief landed at JARVIS/wiki/raw/agents/bmw/2026-11-18-re-appraisal-firms.md (+ sibling .csv). 14 leads (10 with phone, 4 flagged no-phone); they auto-enter the Auctus pipeline at `sourced` on the next board/dashboard load.
