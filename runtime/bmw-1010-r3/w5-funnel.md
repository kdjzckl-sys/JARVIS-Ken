# w5 funnel - VC / growth-equity platform seat (NJ/NY), 2026-10-13

**Counts:** about 45 sourced -> 24 deep-checked -> 4 cleared -> 4 shipped (`w5.csv`). Nothing was padded. Two of the four are fit 2: they are MP-only firms, shipped under the vein's 10-25-person Managing Partner rule.

| # | Firm | DM | Fit / Signal / Reach | Signal date |
|---|---|---|---|---|
| 1 | Lerer Hippeau | Stephanie Manning, COO & Head of Platform | 3 / 3 / 4 | 2026-07-09 (Small Door + Bond Vet merger) |
| 2 | Hildred Capital Management | Tom Nee, Operating Partner | 4 / 2 / 4 | 2026-01-05 (OrangeTwist, aggregator-dated) |
| 3 | Coefficient Capital | Franklin Isacson, Founder & MP | 2 / 4 / 3 | 2026-03-11 ($500M+ raise) |
| 4 | Consonance Capital Partners | Stephen McKenna, MP & Co-Founder | 2 / 5 / 2 | 2026-10-09 ($1.35B Fund III final close) |

## How candidates were sourced
1. **Form D cache** (`runtime/bmw-1010/docs.json`). I filtered it with `raw/w5/filt.py`. It holds 99 NJ/NY "Venture Capital Fund" filings and 268 "Private Equity Fund" filings. Outputs are `raw/w5/vc.txt` and `raw/w5/pe.txt`.
2. **The brief's candidate list**, plus web searches for NY consumer and healthcare growth firms with operating seats.
3. **SEC IAPD** (`runtime/bmw-1010/ny_sec.py adv`). Form ADV PDFs were text-dumped with `ny_pdftext.py` into `raw/w5/adv_*.txt`, covering Lerer Hippeau 162263, Hildred 301293, Coefficient 299097, Consonance 167165 and ACG 163639.

## Cuts (by name, with reason)
- **Stripes, Prelude Growth Partners, Silas Capital, Primary Venture Partners, Topspin, Forward Consumer (CT), Align (FL):** pre-cut in the brief. Stripes also came back DUPE.
- **Princeton Equity Group:** DUPE (2026-08-27-njny-ib-pe.csv). It has a fresh signal: Princeton Equity Partners III Form D, $1.257B sold, filed 2026-10-09.
- **Prysm Capital (Princeton NJ):** NEAR to "prysm capital l p" in 2026-09-03-njny-ib-pe.csv. Same company, so treated as a dupe.
- **GenNx360, Revelar Capital, Kinderhook, Sentinel, MidOcean (MPearlRock parent):** DUPE.
- **Bettor Capital (Spring Lake NJ):** Fund II D/A shows $81.2M sold of $100M. Cut as software: the portfolio is online gaming and sports-betting tech (Xpoint, Swish Analytics, Data Skrive, Xtremepush), and there is no operating seat.
- **Edison Partners:** cut as out of footprint plus software. The ADV main office is now 1131 4th Ave S, Nashville TN, and the portfolio is fintech/HCIT/enterprise software.
- **Sandbridge Capital:** out of footprint. ADV main office is Los Angeles.
- **CAVU Consumer Partners:** no NJ/NY adviser found (CAVU Advisors is Westport CT and inactive). Out of footprint.
- **Willow Growth Partners:** out of footprint (ADV main office Malibu CA).
- **Siddhi Capital:** out of footprint (ADV main office Meridian ID).
- **Osage University Partners:** out of footprint (Bala Cynwyd PA).
- **270 Healthcare Growth Fund I / 270 Life Sciences:** a J.P. Morgan Asset Management vehicle, so it is a subsidiary of a large group. Cut.
- **Imaginary Ventures:** no operating or platform seat found. Partners only: Massenet, Brown, Dill, Langberg.
- **Greycroft:** software-heavy (fit 2 at best) and 47 people. The Partner & COO (Kevin Gasque, Washington DC) runs internal firm ops only. Operating Partners Stewart Easterby and Elaine Russell exist, but no 2026 signal was found. Near-miss.
- **Turning Rock Partners:** strong signal (Turning Rock Fund IV, $410.5M sold, Form D/A filed 2026-10-01; 18-person team). Cut because it provides structured credit/hybrid capital, not growth equity, and has no sector focus. Its only operating seat is COO John Hamilton, who handles internal firm ops. Near-miss at fit 2.
- **Third Space Partners (NY):** Fund I Form D (target $350M) filed 2026-10-02. The website names no team ("More information coming soon"). There is no operating seat and no first-party DM. Founder Matt Settle (ex-Carlyle) appears only on a conference profile. Near-miss.
- **Alliance Consumer Growth (NY):** ADV shows 8 employees and phone 212-940-9630. A 2026 deal exists (Create Wellness, 2026-03-30 per PitchBook). Cut because the operating seat is unconfirmed: Alyssa Ferenz is shown as Partner & COO for 2022-2025 per MarketScreener (likely departed), Ron Coughlin is not tied to ACG by any source, and acgpartners.com/team is JS-only. Near-miss.
- **Cutting Horse (NY/Boston):** $75M Fund I closed 2026-02-24. Cut because it is a 3-person firm (under band) with no phone found and no operating seat.
- **BOKA Group / BOKA Growth III (NY):** Form D filed 2026-10-01. The adviser is BOKA Capital Ltd (CEO John James). No IAPD hit, and no web presence describing portfolio or team was found. Not shippable.
- **Harlem Capital:** its platform role is a Director of Platform & Community (Melody Hahm, appointed in an older post). No 2026 fund or hire was found; Fund III was still raising per a 2024 TechCrunch report. Not deep-checked further.
- **Female Founders Fund:** team page returned 404. ff.vc is Fathom Fund, a different firm. No DM found.
- **Brand Foundry Ventures:** domain failed DNS (brandfoundry.vc). No DM found.
- **Collaborative Fund:** team page returned 404 (collabfund.com/team). Not pursued.
- **InnovaHealth Partners (NY):** Fund II D/A shows $65.25M. Cut as medtech/orthopedic device-heavy, not services, with no operating seat found.
- **Arcventis Health, Altes U.S. Reindustrialization, NVP Capital III, Pristine Capital, SPAR Ventures:** Form D funds that are small or sector-mismatched. Not deep-checked because their ops-heaviness is unclear and no platform seat is evident.
- **AF Ventures, Unovis, Big Idea Ventures, Torch Capital, Courtside, Red Sea, Health Enterprise Partners, Emil Capital:** dedupe CLEAR but not reached within budget.

## Near-misses (what is missing)
- **Turning Rock Partners:** needs a portfolio-facing operating seat. COO John Hamilton is the fallback.
- **Greycroft:** needs a 2026 signal. Operating Partners Easterby and Russell are the targets.
- **Alliance Consumer Growth:** needs a current operating partner confirmed on a first-party source.
- **Third Space Partners:** needs a published team.
- **Hildred:** the alt DM Rob Healy is the ops-focused operating partner but is single-source. The shipped lead uses Tom Nee because he is two-source and has a first-party LinkedIn link.

## Sources (accessed 2026-10-13)
- Lerer Hippeau team: https://www.lererhippeau.com/team
- LinkedIn search result "Stephanie Manning - COO at Lerer Hippeau": https://www.linkedin.com/in/stephanie-manningc/
- Small Door / Bond Vet press release: https://pr.davisjournal.com/article/Bond-Vet-and-Small-Door-Veterinary-Merge-to-Expand-Access-to-Trusted-Veterinary-Care/6a4fd46a16e7610b3c53dd81
- Goodwin announcement: https://www.goodwinlaw.com/en/news-and-events/news/2026/07/announcements-technology-hltc-goodwin-advises-small-door-veterinary-merger-bond-vet
- Small Door careers page (investors): https://smalldoorvet.com/careers
- VCJ, Lerer Hippeau Fund IX (2025-04-16): https://www.venturecapitaljournal.com/lerer-hippeau-raises-200m-for-ninth-fund/
- Hildred team and bios: https://www.hildred.com/team, https://www.hildred.com/team/tom-nee, https://www.hildred.com/team/rob-healy
- MarketScreener (Thomas Nee): https://www.marketscreener.com/insider/THOMAS-NEE-A3UUFK/
- Hildred OrangeTwist: https://www.cbinsights.com/investor/hildred-capital-partners, https://ctacquisitions.com/directory/hildred-capital/, https://www.caplight.com/investor/hildred
- Hildred Fund III: https://www.businesswire.com/news/home/20250113771166/en/
- Opalesque continuation fund (dated 2024-03-31, not 2026): https://www.opalesque.com/industry-updates/7357/hildred-capital-closes-multi-asset-continuation-fund-at.html
- Coefficient: https://pulse2.com/coefficient-capital-500-million-raised-across-funds-for-consumer-growth-investing. BusinessWire returned 403: https://www.businesswire.com/news/home/20260311799081/en/
- LinkedIn search results (Isacson profile and Kate Farms post): https://www.linkedin.com/in/franklin-isacson-a55234/
- Consonance: https://www.consonancecapital.com/ (contact), https://www.consonancecapitalpartners.com/team, https://www.consonancecapitalpartners.com/portfolio
- Consonance Fund III: https://www.lw.com/en/news/2026/10/latham-watkins-advises-consonance-capital-partners-on-fund-formation
- Turning Rock team: https://turningrockpartners.com/who-we-are/
- Greycroft: https://www.greycroft.com/team/, https://www.greycroft.com/team/kevin-gasque/
- Third Space Partners: https://www.thirdspacepartners.com/
- Cutting Horse: https://bevnet.com/pr/2026/02/24/cutting-horse-closes-oversubscribed-75-million-fund-i-to-partner-with-founderled-consumer-brands
- Form ADV PDFs: https://reports.adviserinfo.sec.gov/reports/ADV/<CRD>/PDF/<CRD>.pdf for CRDs 162263, 301293, 299097, 167165 and 163639

## Fetch failures
- consonancecapital.com/team: 404. The correct page is on consonancecapitalpartners.com.
- turningrockpartners.com/team: 404.
- coefficientcap.com/team: 404.
- collabfund.com/team: 404.
- femalefoundersfund.com/team: 404.
- brandfoundry.vc: DNS failure.
- businesswire.com (Coefficient release): 403.
- acgpartners.com/team: JS shell with no content.
- The IAPD firm search returned nothing for "BOKA", "Imaginary Ventures" and "270 Life Sciences".
