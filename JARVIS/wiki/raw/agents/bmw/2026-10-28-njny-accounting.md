---
agent: bmw
query: NJ/NY regional CPA / tax / audit / advisory firms with dated integration signals — nightly vertical rotation (Wed)
date: 2026-10-28
industry: Accounting
sub_segment: regional CPA / tax / audit / advisory firms
geo: NJ/NY only (hard gate)
size_band: $5M-$250M revenue, 25-600 headcount (Kenneth's 2026-08-27 override)
pitch: AI ops infrastructure for post-merger / growth-stage CPA firm operations
leads_delivered: 1
top_signal: none dated. Magone & Company, P.C. (Parsippany NJ) is name-only; Nick Magone, Managing Partner, 973-301-2300 (main line)
csv: 2026-10-28-njny-accounting.csv
prompt_template: bmw-nightly-verticals.md
---

# Accounting / NJ-NY regional CPA firms: post-merger integration pain

## Scope
- **Industry:** Accounting (regional CPA, tax, audit and advisory firms).
- **Geo:** NJ/NY HQ only. **Size band:** $5M–$250M revenue, 25–600 heads.
- **Pitch:** AI ops for integration and growth-stage operations pain.
- **Count:** up to 15 requested, **1 delivered (name-only)**.
- **Run date:** 2026-10-28, the 9th sweep of this lane since 2026-08-27.
- **Design:** Two Sonnet workers, scoped to what is new since the 10-21 run:
  - **(A)** Trade-press delta 10-20..10-28 plus the Prager Metis re-check.
  - **(B)** The re-open queue plus named-firm ops postings from 09-15 to 10-28.
- The May–Oct 20 M&A archive was already swept end to end, so it was not re-swept.

## Verification funnel
- **Candidates:** 15 sourced (7 from trade press, 8 from the re-open queue and job boards) → 1 cleared the gate → 1 shipped (name-only).
- **Cut and why:**
  - **PE / sponsor:** 3.
    - HBK, which took H.I.G. Capital money in Aug 2026. Curchin is its acquiree and was already shipped.
    - Prosperity / FHHP (CPA Practice Advisor, 2026-10-20).
    - PKF O'Connor Davies (Investcorp).
  - **Out of band:** 2.
    - CohnReznick / Aldrich (Top-25 national; Aldrich is an acquiree).
    - Prager Metis: "more than 600 team members" on its own overview page and ~580 / $133.7M in the Accounting Today 2026 Top 100. That is at or over the ceiling.
  - **Footprint:** 1. Lanigan Ryan's new MP (10-16) is in Gaithersburg, MD.
  - **Outside window or already settled:** 2. UHY/RBT and BST/Gallagher Flynn.
  - **No DM:** 2. Schall & Ashenfarb and Lutz and Carr (NYC, ~60 heads, main line 212-697-2299). Neither names a managing partner anywhere public. This is their second miss.
  - **No signal / no headcount:** 3.
    - **Heritage CPAs (Hauppauge NY; MP Bellissimo; 631-543-7700):** HQ and independence verified, but no headcount source and the only merger is Jan 2025. The `DUP?` from dd.py was a false positive on "Heritage".
    - **NCheng:** last dated event is the Jan 2025 managing-principal change.
    - **Caballero & Associates:** undated $40–55k office-manager posting, below the DM family.
  - **Job boards:** 0 named-firm ops postings dated in window. Every COO/firm-administrator hit was recruiter-anonymized. NYSSCPA's board returned 403.

## Top leads (ranked by fit × signal × reachability)
1. **Magone & Company, P.C. / "Magone Advisors"** (Parsippany, NJ). Name-only (no signal).
   - **Fit:** family-owned, ~40 heads after its 2024-05-01 merger with Wurdemann, Pinto & Co.
   - **Pitch to probe:** the site now brands as "Magone Advisors" (rebrand undated), and the firm is hiring audit and accounting managers (postings undated).
   - **Scores:** fit 3 / signal 1 / reach 3.

## Signals worth a same-day touch
- **None tonight.** Magone is a name, not a meeting, so call it after anything signalled in the pipeline.
- If called: reach **Nick Magone, Managing Partner**, at **(973) 301-2300** (firm main line, published on magoneadvisors.com).
- Opening angle: two firms' worth of workpaper and client-file conventions combined in 2024, the rebrand, and a hiring push for a sub-40-person firm (inference).

## Patterns I noticed
- **The lane is exhausted at weekly cadence.** Clear rate by run:
  - 30% (09-16)
  - 6% (09-30)
  - 1.4% (10-14)
  - 1 lead (10-21)
  - 1 name-only tonight
- **Every dated NJ/NY accounting deal in the 10-13..10-20 window had a sponsor or national buyer.** One week of fresh trade press produced 0 independent acquirers.
- **Recommendation (third time logged):** move Accounting to monthly in `bin/loops/nightly-vertical.py`, or swap the Wednesday slot to a lane with refill. That is Kenneth's call; this run does not edit the rotation.
- **The re-open queue is now drained.**
  - Magone shipped name-only.
  - Heritage, NCheng, Schall & Ashenfarb and Lutz and Carr failed again on headcount, signal or DM.
  - Re-open any of them only on a new dated event (merger, MP/COO change, named ops posting), not on a re-sweep.
- **Job-board signal needs a logged-in browser.** WebSearch does not index LinkedIn Jobs or Indeed by posting date, and all public COO/firm-administrator listings in this segment are recruiter-anonymized. The 10-14 Presti & Naegele hit came from a dated public posting. That source class needs browser-use against LinkedIn Jobs filtered to the last 30 days, which a headless nightly run can't do (account risk).
- **Dedupe tooling gap fixed for this run.**
  - `runtime/bmw-nightly/corpus.py` misses long-name variants: "Presti & Naegele" returned net-new against "Presti & Naegele Accounting & Advisory Services".
  - Tonight's merge used `runtime/bmw-1028/dd.py`, which runs exact-stem, then token-subset, then leading-token matching, with an accounting-aware stoplist.
  - Promote it, or fold the subset match into corpus.py.

## Where I'm uncertain
- **Magone signal:** the "Firm Manager" ops posting a prior run reported could not be confirmed. CareerPlug was blocked and Monster returned 403. Confirm the opening on the call before using it as a hook.
- **Magone headcount:** ~40 comes from the 2024 merger report and the firm's own "under 40" posting copy. LeadIQ says ~26. If it's really in the 20s, it sits below the band floor.
- **Name collision:** a Nicholas Magone at World Investment Advisors (Parsippany) is also listed as a partner at Magone & Company. That is likely the same person (CPA + CFP), but unconfirmed.
- **No email or personal LinkedIn found.** Left blank, so the lead goes to bosch's queue.
- **Prager Metis:** sponsor status is still unresolved. The only Armanino link found is a 2021 team lift-out, not ownership. The cut stands on size alone.

## Sources

Accessed 2026-10-28. Tiers: **primary** (official firm page, regulator directory), **trade** (industry press), **scraped** (aggregator).

### Practice / org leadership pages (primary)
1. https://www.magoneadvisors.com/ — firm name, Parsippany HQ, (973) 301-2300 (magonecpas.com 301-redirects here)
2. pragermetis.com/about-us/overview — "more than 600 team members" (size cut)

### Trade press / industry confirmations
1. https://www.cpapracticeadvisor.com/?p=100851 — Magone & Company / Wurdemann, Pinto merger eff. 2024-05-01, ~40 combined (trade)
2. https://patch.com/new-jersey/southorange/an--managing-partner-of-nj-cpa-firm-magone-company-awed5a768205 — Nick Magone, Managing Partner (trade/release)
3. https://www.franchiseexpo.com/ife/speakers/nick-magone — Nick Magone, managing partner, CPA NJ/NY, CFP (second DM source)
4. https://www.cpapracticeadvisor.com/2026/10/19/hbk-adds-curchin-group-in-new-jersey/191949/ — H.I.G./HBK (sponsor cut)
5. https://www.cpapracticeadvisor.com/?p=191859 — Professionals on the Move, Oct 2026 Part 2 (no NJ/NY independent-firm MP item surfaced)
6. consultingmag.com/2021/07/13/armanino-adds-entertainment-industry-team-from-prager-metis — Prager Metis / Armanino (lift-out, not ownership)

### Job-board signal sources (scraped)
1. https://magone-company-p-c.careerplug.com/jobs/3255451 — CPA Firm Accounting Manager, $100–120k (undated; fetch blocked)
2. https://www.monster.com/job-openings/external-audit-manager-parsippany-nj--4b15ba06-a205-424d-996b-66c42e2a3308 — External Audit Manager, Parsippany (403 on fetch; undated)

### Primary directories and registries (scraped)
1. https://local.meadowlands.org/Accountants-Accounting-ServicesRisk-Management/Magone-Company,-PC-3417 — chamber listing, same main line
2. https://leadiq.com/c/magone--company-pc/5a1da5472300005c00980c0a — ~26 heads (conflicts with ~40)

### LinkedIn (scraped, profile-level)
1. None shipped. No personal /in/ surfaced and nothing was guessed.

### Notes on data hygiene
- Dedupe ran at merge via `runtime/bmw-1028/dd.py` against all 66 BMW CSVs + deals.json. Magone was net-new before tonight's CSV was written.
- Workers got the full settled-cut list (shipped + cut names from the 09-30 to 10-21 accounting briefs), not a per-geo subset.
- Spend ~$2.5, under the $8 sub-budget (2 workers, scoped to the delta only).
