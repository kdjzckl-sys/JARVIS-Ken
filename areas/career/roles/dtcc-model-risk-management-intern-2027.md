---
employer: The Depository Trust & Clearing Corporation (DTCC)
role: "Model Risk Management Intern [2027 Internship Program]"
lane: fit-other
status: open
term: Summer 2027
class_years: "Verbatim: \"Currently pursuing a bachelor's degree in Risk, Statistics, Economics, Finance, Computer Science, Business and Technology Management, MIS, or a related quantitative field. Expected graduation date: Spring2028 Minimum GPA: 3.2 Authorization to work permanently in the United States without current or future sponsorship.\""
eligible: no
location: "Jersey City, NJ (hybrid)"
seat: nyc
seat_note: "Jersey City, NJ, 570 Washington Blvd (requisition primary location). Jersey City commutes as NYC."
work_mode: hybrid
pay: paid
pay_note: "Requisition field 'Salary Range': 'Intern-$27-$40/hour'; body: 'Competitive hourly compensation.' The body adds: 'The salary range is indicative for roles at the same level within DTCC across all US locations.'"
opens: 2026-08-25
closes: 2026-12-04
date_confidence: stated
score: 46
score_note: "Eligibility 0/35 (verbatim 'Expected graduation date: Spring2028', class of 2028; recorded eligible no, routed open per the 2026-09-03 class-year rule). Edge 17/25 (Python validation scripts, a Fed reaction-function model benchmarked against futures, an order-book sim calibrated to real tape: this is model-validation-shaped work). Vector 9/20 (risk at market infrastructure, quant-adjacent, not S&T). Timing 10/10. Logistics 10/10 (Jersey City, 3 days in office)."
apply_url: https://ebxr.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/214401
source_urls:
  - https://ebxr.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/214401
  - https://ebxr.fa.us2.oraclecloud.com/hcmRestApi/resources/latest/recruitingCEJobRequisitionDetails?expand=all&onlyData=true&finder=ById;Id=%22214401%22,siteNumber=CX_1
lead_urls: []
crm_link: "none (2 cold CRM files mention DTCC in a bio line; not a path)"
packet: drafted
cv_variant: "FINANCE"
ats: "pass (2026-11-21)"
reviewed: "2026-11-21"
sourced: 2026-11-08
applied: ""
revisit: ""
last_verified: 2026-11-21
resume_as_of: 2026-11-12
cv_note: "Diverges from the fit-other MASTER default: the FOMC model-validation project, the only direct evidence for this seat, is printed on FINANCE, not MASTER (MASTER text layer re-read 2026-11-18)."
---

# DTCC: Model Risk Management Intern [2027 Internship Program] (req 214401)

## Why this fits (or doesn't)
The best of the three DTCC seats for him. Model validation means writing Python/R scripts to test model behavior, assumptions and performance. He has built a Fed reaction-function model and published that it lost to the futures strip, and he calibrated an order-book simulator to real Nasdaq data. That is the same discipline, and it is real. The cap is the vector: this is risk at a clearing utility, not a trading seat, so it compounds toward S&T only indirectly (model risk is a recognized markets-adjacent path, but it is not the compass). Pay is strong at the stated $27-$40/hour.

## Eligibility check
Posting, verbatim: *"Expected graduation date: Spring2028"*, *"Minimum GPA: 3.2"*, *"Authorization to work permanently in the United States without current or future sponsorship."* Kenneth graduates May 2029, so this is a class-year miss: `eligible: no`. Per the 2026-09-03 class-year rule that alone does not route it to watch or killed, and Kenneth's standing instruction is to apply regardless of class year. The resume prints no grad year (Kenneth 2026-11-11, `bin/resume/content.py` GRAD YEAR note); the form gets the true May 2029, and nothing in a packet may alter it. GPA: resume prints 3.9, above the 3.2 floor. Work authorization: `profile.yml` records authorized without sponsorship, which matches the posting's wording.

## Referral path

None warm. A 2026-11-18 grep of `areas/network/contacts/` for DTCC returns two files, `elisabeth-kirby.md` (Tradeweb) and `shelly-brown.md` (MIAX). Both are `status: cold` and mention DTCC only in a bio line. Neither is a path in. Extro is 20+ drafts deep unsent, so no referral ask is generated. Apply direct.

## Packet

### Header
**DTCC · Model Risk Management Intern [2027 Internship Program], req 214401 · closes 2026-12-04 4:08 PM ET (ExternalPostedEndDate 2026-12-04T21:08Z, re-read 2026-11-18) · $27-$40/hour · Jersey City, hybrid 3 days in office.**
**Time to submit: ~25 min** first DTCC application (Oracle candidate account, upload, letter, screening questions); ~10 min if FRG is already in.
resume_as_of: 2026-11-12 (FINANCE PDF). Class-year miss (Spring 2028 asked, May 2029 actual): packeted under the class-year rule, score 46.

### Where to apply
https://ebxr.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/214401

### CV variant + ATS result
**FINANCE, a deliberate divergence from the table's MASTER default for fit-other.** The MASTER PDF no longer prints the FOMC engine, and that model-validation project is the only direct evidence for this seat. A packet built on it has to attach the resume that shows it.
**ATS (2026-11-21): pass.** `bin/resume/ats_check.py` on `Lionel, Kenneth Resume - FINANCE.pdf` vs the full posting text (Oracle REST 214401): text layer 5,133 chars / 1 page, name, email, phone, LinkedIn all read back, sections in order. Keyword coverage 26.7% of top 30 (missing "validation", "governance", "documentation": reported, not added; the PDF does not use those terms and the packet does not claim them).

### Tailored resume bullets
- Built an ordered-logit model of Federal Reserve policy decisions in dependency-free Python, scored walk-forward on 233 meetings on point-in-time ALFRED vintages: 84.6% directional accuracy against a 68.7% always-hold baseline.
- Benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost.
- Built a three-statement model, DCF and comparable company analysis on Li Auto Inc. in a four-person team for the Point72 Equity Research Case Study; delivered a Buy-rated pitch grounded in valuation, sensitivity and an explicit risk/reward case.
- Investment Banking Intern (Deal Sourcing), Acquisition Network: screened 300+ lower middle-market targets through CIMs, P&Ls and full financial statements; advanced 100+ to the pre-LOI stage.

### Cover letter (about 250 words; built to `os/career/cover-letters/PLAYBOOK.md`)

Dear DTCC Early Talent Recruiting Team,

I'm a Mathematical Finance student at Seton Hall's Stillman School of Business (GPA 3.9). I built a Python model of Federal Reserve policy decisions, benchmarked it against the market, and published the loss. I'm applying for the Model Risk Management Intern role in the 2027 Summer Internship Program.

The model is an ordered logit of the Fed's reaction function, written in dependency-free Python and scored walk-forward on 233 meetings on point-in-time ALFRED vintages. It reached 84.6% directional accuracy against a 68.7% always-hold baseline. Then I benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost. Scoring it walk-forward and publishing the loss is the part of that project I learned the most from.

On the finance side, I worked on the three-statement model, DCF and comparable company analysis on Li Auto in a four-person team for the Point72 Equity Research Case Study. At Acquisition Network I screened 300+ lower middle-market targets through their CIMs, P&Ls and full financial statements.

Model Risk Management interests me because DTCC's models feed the margin and liquidity that clearing members meet every day, so a weak assumption shows up in what the market posts. I would like to learn validation from a team where that is the stake.

I live in Hoboken, so three days a week in Jersey City works. I'm reachable at 917-703-1115 or lionelke@shu.edu.

Kenneth Lionel

### Short-answer bank
**Why Model Risk Management? (if asked, ~100 words)** The part of my Fed model I learned the most from was the loss. It reached 84.6% directional accuracy against a 68.7% always-hold baseline; then I benchmarked it against the fed funds futures strip rather than a baseline it could beat, and the market prices moves 18.5 points better at equal false-alarm cost. Model validation is that step done as a job: independent testing of model behavior, assumptions, performance and results, documented so governance can act on it. Doing it at DTCC means the models in question set real margin and liquidity.

**Programming / technical tools?** Python (the Fed model is dependency-free Python) and Excel, plus financial statement analysis, valuation (DCF, comps, precedent transactions) and three-statement modeling, as the resume's Technical line lists them. R and Power BI are not on the resume: if you have not used them, say so, and say you would learn whichever one the team uses.

**Expected graduation date:** May 2029. Enter it as it is. The posting asks for Spring 2028; that is the one hard miss, and it is recorded `eligible: no`.

**GPA:** 3.9 / 4.0 (as printed on the FINANCE resume). The posting minimum is 3.2.

**Authorized to work permanently in the US without sponsorship now or in the future?** Yes / no sponsorship needed, per profile. Confirm before you click.

**How did you hear about this role?** DTCC careers site.

**Preferred location:** Jersey City, NJ (570 Washington Blvd). Do not pick Dallas.

**Have you applied for another DTCC internship?** If you also submit Financial Risk & Governance (req 214400), say yes and name it.

### What's missing: Kenneth must supply
- Oracle candidate account on DTCC's CX_1 site, EEO answers, the work-authorization click, submit.
- Attach **FINANCE**, not MASTER (see CV variant above).
- If DTCC only lets you choose one, choose this one.

## Log
- 2026-11-08 - Sourced from a batch of 5 candidates. Verified first-party via DTCC's Oracle HCM candidate-experience page (HTTP 200, SPA) and its requisition REST endpoint (HTTP 200): ExternalPostedStartDate 2026-08-25, ExternalPostedEndDate 2026-12-04, primary location Jersey City NJ, hybrid '3 days in office and 2 days remote', salary-range field 'Intern-$27-$40/hour'. Posting is open now. Gate: pass. Filed open, packet none, score 46. The rendered SPA page was not read in a browser; the data came from the same backend the page loads, so Kenneth should confirm on the page before submitting.
- 2026-11-18 - hunter daily: re-read Oracle REST first-party (HTTP 200): ExternalPostedEndDate unchanged, 2026-12-04 ~4:07 PM ET, 16 days. Packet built under the class-year rule (owed since 11-17). Referral: none. cv_variant FINANCE. resume_as_of 2026-11-12. Not in the queue (score <70); the draft lands in drafts/ for review.
- 2026-11-20 — OUTCRY: the remaining 3.8 GPA lines in this packet now read 3.9 (Kenneth 11-12: every variant "GPA: 3.9 / 4.0", "expected" removed). Dated history above is unchanged.
- 2026-11-21 - hunter verify: Oracle REST 214401 HTTP 200, first-party. ExternalPostedEndDate 2026-12-04T21:08Z (4:08 PM ET), unchanged: **13 days left**. Verbatim "Expected graduation date: Spring2028 Minimum GPA: 3.2", "Hybrid work model: 3 days in office and 2 days remote", Salary Range "Intern-$27-$40/hour", Jersey City. Gate: pass (paid above $20/hr, Jersey City counts as NYC, not an IB or M&A seat; quant risk, not S&T). eligible stays no on class year; grad date not altered. Still blocked from the queue: `ats:` and `reviewed:` are blank, so the ATS gate and reviewer pass are owed before 12-04.
- 2026-11-21 - hunter daily (11-20 pass): Oracle REST re-read 11-20 ~23:50 ET: ExternalPostedEndDate 2026-12-04T21:08Z (4:08 PM ET), unchanged. **13 days** from 11-21.
- 2026-11-21 - hunter claims review vs the FINANCE PDF text layer (pypdf): 9 claim fixes. Letter: "sophomore" and "expected May 2029" cut (PDF prints neither; grad year is off every resume per Kenneth 11-11, the form still gets May 2029); "the hardest benchmark I could find" restated as the PDF's "rather than a baseline it could beat ... published the loss"; "so each forecast only used data that was public at the time" cut; "Checking assumptions, testing out of sample" restated as "Scoring it walk-forward and publishing the loss"; "233 FOMC meetings" -> "233 meetings"; "Point72 equity research case (team)" -> "four-person team for the Point72 Equity Research Case Study" (letter and bullet); "300+ companies from their CIMs and financial statements" -> "300+ targets through their CIMs, P&Ls and full financial statements". Short answers: "instead of an always-hold baseline" restated (he beat that baseline; the futures were the added benchmark), "came out 18.5 points better" -> the PDF's exact clause; "I have not used R or Power BI" (asserted, not on the PDF) turned into an instruction for Kenneth; "Excel for financial statements and valuation" -> the Technical line as printed. Eligibility note corrected: the resume prints no grad year. ATS gate run: pass. Posting re-read: close 2026-12-04T21:08Z unchanged. reviewer: claims review done; reviewed 2026-11-21.
