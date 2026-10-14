---
agent: bmw
query: Nightly vertical rotation (Wednesday) - NJ/NY regional CPA / tax / audit / advisory firms, Auctus AI-ops pitch
date: 2026-10-14
industry: Accounting
sub_segment: regional CPA / tax / audit / advisory firms (independent, non-PE)
geo: NJ / NY only
size_band: $5M-$250M revenue, 25-600 headcount (2026-08-27 override)
pitch: Auctus AI-ops - audit/tax workflow automation for multi-office independent CPA firms
leads_delivered: 1
top_signal: none dated - BKC, CPAs (Flemington NJ) ships name-only; Joseph M. Carducci, President, (908) 782-7900 main line
csv: 2026-10-14-njny-accounting.csv
prompt_template: bmw-nightly-verticals.md
---

# Accounting / NJ-NY independent CPA firms lead list: AI-ops for multi-office firms

## Scope
- Industry: Accounting. Sub-segment: regional CPA / tax / audit / advisory, independent (no PE, no platform, not selling AI).
- Geo: NJ/NY HQ only. Size band: 25-600 heads / $5M-$250M (widened band, 2026-08-27).
- Requested: up to 15. Delivered: **1** (name-only). Run date 2026-10-14, Wednesday rotation, 7th sweep of this lane since 2026-08-27.
- Fan-out: three parallel workers. W1 swept trade-press signals (Accounting Today, CPA Practice Advisor, NJBIZ, ROI-NJ; window 08-15 to 10-14). W2 swept NJ directories (NJBIZ rankings and Best Places to Work, NJCPA). W3 swept NY regional lists (LIBN, Albany, Rochester, Buffalo, Crain's, NYSSCPA).

## Verification funnel
- **Candidates sourced: 71** (W1 21, W2 32, W3 18). **Cleared the gate: 1. Shipped: 1.**
- Cut and why:
  - **PE / platform-owned: 9.** CohnReznick (Apax), Citrin Cooperman, Sax (Cobepa minority, Jul 2025), EisnerAmper (TowerBrook), Ascend member firms, Sorren (absorbed Zinman & Co and Alta CPA Group), Adeptus Advisors Group (Crete, 2025-09-10), EFPR (Springline), and Tronconi Segarra.
    - **Tronconi Segarra was returned by W3 as a lead and cut on review.** It joined Ascend / Alpine Investors on 2025-07-01 and has already been settled as a cut in the 09-02, 09-09 and 09-30 briefs. W3's "joins / merger" ownership search missed it, the same blind spot recorded on 09-10.
  - **Absorbed into a larger firm: 13.**
    - NJ: Sternbach & Rose (RLN, 2026-09-01), Paritz & Co (Prager Metis per Owler, unconfirmed; site refuses connections), Mortenson & Associates (inferred Withum: the founder is now Withum's East Brunswick partner-in-charge), Maddaloni Nydick & Keenan (Sax, 2025), Sewald & Anastasia (Sax, 2025-06-01), Vitolo (Smolin, 2026-07).
    - NY: AVZ (PKFOD, 2020), Testone Marshall & Discenza (Bonadio), CDLM (Insero), Janover (Armanino), Berdon (Citrin), Spielman Koenigsberg & Parker (EisnerAmper), Holtz Rubenstein Reminick (Baker Tilly; from worker memory, not re-checked).
  - **Out of band or national: 12.** Prager Metis, Bonadio, Withum, PKFOD, Forvis Mazars, CBIZ, CLA, Grassi, HBK, Weaver, Wiss, RLN US.
  - **Sells AI (competitor): 1.** RLN US LLP (NYC) lists "AI Strategy, Automation & Implementation" as a service line. New to the record.
  - **Corpus or settled duplicates: 18.**
  - **No named DM: 1.** Lutz and Carr, NYC: in band and independent, but no MP is named anywhere.
  - **No first-party site, so no phone: 3.** Hymanson Parnes & Giampaolo, Samuel Klein & Co, Ferraioli Wielkotz Cerullo & Cuva.
  - **Under 25 heads: 2.** Satty Levine & Ciacco, Evans & Bennett.
  - **Unverifiable or unfinished: 8.** Weinick Sanders Leventhal and Mayer Rispler (dead sites), Bennett Kielson Storch DeSantis, Pattison Koskey Howe & Bucci, West & Co, Schall & Ashenfarb, Global Tax Management, Your Part-Time Controller.
  - **Wrong type or no signal: 2.** Kulzer & DiPadova is a law firm; Lawson Rescinio Schibell has only a press quote and is probably under 25 heads.
  - Other workers' bucket counts overlap slightly; the counts above are by primary reason.

## Top leads (ranked by fit x signal x reachability)
1. **BKC, CPAs, PC** (Flemington, NJ; second office in Woodstown, NJ). Two-office independent and a serial small acquirer (Colantano practice; Hodakowski & Hodakowski, Dec 2021). Government/municipal, construction and manufacturing niches. Fit 4 / signal 1 / reach 3. **Name-only (no signal).**

## Signals worth a same-day touch
- None this run. BKC has no dated 2025-26 trigger. The only recent item is the IPA Top 400 2026 listing posted on its insights page (about 2026-07-29), which is a ranking, not a buying signal.
- If dialing anyway, the opening hook is integration debt: two offices plus two absorbed practices on one workpaper and client-file stack.
- Reach Joseph M. Carducci at (908) 782-7900 (main line). Expect a gatekeeper; every CPA firm in this lane publishes only a switchboard.

## Patterns I noticed
- **The lane is exhausted at the independent mid-market tier.** Seven sweeps in seven weeks have consumed ~75 NJ/NY CPA firms. Tonight 71 candidates yielded 1 name-only lead, a 1.4% clear rate, down from 30% on 09-16 and 6% on 09-30. The 09-16 and 09-30 recommendation to drop this lane to MONTHLY stands, and the lane spec's "highest-yield lane in the rotation" note is now false. That note lives in `bin/loops/nightly-vertical.py` and needs Kenneth's call to change.
- **Trade press is now 100% PE.** Every in-window NJ/NY M&A item in Accounting Today and CPA Practice Advisor (08-15 to 10-14) was a PE platform, a PE-backed national, a firm already worked, or an AI seller. NJBIZ ran a dedicated NJ accounting private-equity feature on 2026-10-12. The "merger IS the buying signal" premise now points almost entirely at disqualified buyers.
- **Accounting firms are now selling AI.** Citrin bought AI consultancy Rosetree (2026-10-06), RLN sells AI implementation, and Wiss runs Wiss Labs. Three NJ/NY accounting brands are now Auctus competitors, not prospects.
- **The ownership check still leaks.** A worker missed Tronconi Segarra's Ascend deal despite three prior briefs recording it. The settled-cut list must be pasted into every worker prompt in full, not curated per geography. I omitted Tronconi from W3's list, and that omission is how it got through.

## Where I'm uncertain
- **Carducci's title is from Dec 2021.** He is listed first on the current Executive Team page, which prints no titles. Confirm "President" on the call.
- **BKC headcount** comes from a NJBIZ category (50-249) and a team-page count of 38 managers and up, not a published total.
- **Possibly absorbed, not confirmed:** Paritz (Prager Metis) and Mortenson (Withum) are not confirmed from a primary source. Both are cut either way.
- **Coverage gap:** W1 had no listing coverage for 2026-09-10 to 09-15. Accounting Today's pagination is broken and one CPA Practice Advisor fetch was blocked.

## Sources

Accessed 2026-10-14. Tiers: **primary** (official firm pages), **trade** (industry press), **scraped** (aggregators).

### Primary directories and registries
1. NJBIZ 2026 Best Places to Work honorees (trade): https://njbiz.com/njbiz-2026-best-places-to-work-honorees/
2. NJBIZ top NJ accounting firms (trade, paywalled below the top 10): https://njbiz.com/ernst-young-top-new-jersey-accounting-firms-2025 and https://njbiz.com/new-jersey-accounting-firms-cpa-count-leadership/

### Practice / org leadership pages (primary)
1. BKC team: https://www.bkc-cpa.com/about-bkc/team/
2. BKC contact: https://www.bkc-cpa.com/contact/
3. BKC insights: https://www.bkc-cpa.com/insights/
4. Tronconi Segarra (cut): https://www.tronconisegarra.com/team/
5. RLN US services (cut, sells AI): https://www.rlnus.com/

### Trade press / industry confirmations
1. BKC and Hodakowski merger, Dec 2021: https://www.pr.com/press-release/850667
2. BKC relocation and BDO Alliance membership: https://njbiz.com/bkc-cpas-relocates-flemington/
3. BKC and Colantano: https://njbiz.com/flemington-accounting-firm-grows-through-merger/
4. RLN acquires Sternbach & Rose: https://www.accountingtoday.com/news/rln-us-acquires-sternbach-rose
5. NJBIZ, private equity in NJ accounting (2026-10-12): https://njbiz.com/private-equity-new-jersey-accounting-firms/
6. Adeptus joins Crete (2025-09-10): https://www.businesswire.com/news/home/20250910354637/en
7. Sax and Maddaloni Nydick & Keenan: https://www.cpapracticeadvisor.com/2025/08/14/sax-has-deal-in-place-to-acquire-maddaloni-nydick-keenan-in-new-jersey/167439/
8. Sax and Sewald & Anastasia: https://www.cpapracticeadvisor.com/2025/06/11/sax-acquires-sewald-anastasia-cpas-in-new-jersey/162941/
9. Smolin and Vitolo: https://www.cpapracticeadvisor.com/2026/07/20/smolin-brings-aboard-vitolo-associates-in-new-jersey/186947/
10. Accounting Today M&A index: https://www.accountingtoday.com/tag/mergers-and-acquisitions
11. CPA Practice Advisor M&A: https://www.cpapracticeadvisor.com/tag/mergers-and-acquisitions/
12. Tronconi Segarra to Ascend (2025-07-01): prior-brief evidence in `2026-09-09-njny-accounting.md`

### Job-board signal sources (scraped)
- None used.

### Email pattern verification (scraped)
- None. BKC obfuscates addresses on its site, so email is left for bosch.

### LinkedIn (scraped, profile-level)
- No identity-matched /in/ profile found for Carducci.

### Notes on data hygiene
- **Tronconi Segarra was cut at merge:** a worker shipped it as independent; corpus briefs record its Ascend deal three times.
- Withum's Mortenson people page: https://www.withum.com/our-people/john-m-mortenson
- Owler on Paritz: https://www.owler.com/company/paritz
- Worker scratch files are in `runtime/bmw-1014/w1.md`, `w2.md` and `w3.md`.
