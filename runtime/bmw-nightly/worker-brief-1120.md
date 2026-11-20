# bmw nightly worker brief — 2026-11-20 — Hedge Funds + Sales & Trading (5th pass)

## Lane spec (verbatim from bin/loops/nightly-vertical.py, run 2026-11-20)

```
NIGHTLY VERTICAL: Hedge Funds + Sales & Trading
slug           : hedgefund-st
weekday        : Friday
sub-segments   : independent broker-dealers, prop and agency trading desks, hedge-fund and asset managers, outsourced-trading providers
size band      : 10-500 headcount   (Kenneth's 2026-08-27 override - see header)
geo            : NEW JERSEY / NEW YORK ONLY - hard gate, non-negotiable
DM title family: CEO, President, COO, Chief Compliance Officer, Head of Trading, Director of Operations, CTO-without-a-team

PRIMARY SOURCES (sweep in this order):
  1. FINRA BrokerCheck firm search - the authoritative NJ/NY broker-dealer roster
  2. SEC Form ADV via adviserinfo.sec.gov (AUM, employee counts, NJ/NY principal office)
  3. MSRB registrant lists for municipal underwriters
  4. Alternatives Watch, HFM, Traders Magazine for dated firm news
  5. GlobeNewswire / PR Newswire firm releases

LANE NOTE:
  Thinnest lane - say so honestly in the funnel rather than padding. The band splits this segment badly: sub-25-person funds have no ops load to sell, and multi-billion shops run in-house quant/dev. The qualifying shape is the INDEPENDENT BROKER-DEALER and the outsourced-trading or fund-services provider, not the fund. Form ADV is the unlock - it lists the principal office state and an employee count, so the NJ/NY + size gate can be cleared from one filing. Every lead here is compliance-bound: MSRB/FINRA books-and-records constrains any tooling, so lead with that.

DEDUPE CORPUS (every company below is already taken - check before you ship):
  86 BMW CSVs, 1620 unique companies
  1684 deals already in areas/auctus/lambo/deals.json
  corpus dir: JARVIS/wiki/raw/agents/bmw/

OUTPUT SLUG: 2026-11-20-njny-hedgefund-st
```

## Your instruction

Build a verified NJ/NY target list for the vertical above. Sweep the listed primary sources in order. Find the decision-maker by title family, get a real phone, cite a dated buying signal per lead. Ship what clears the gate — do not pad to a count.

## The gate (every returned lead must clear ALL of these)

1. **HQ / main office in NJ or NY**, confirmed from BrokerCheck or Form ADV main office, NOT a branch or contact page. (A prior run cut WallachBeth: Jersey City contact page, Boca Raton FL main office.)
2. **Alive and active**: registration active, not absorbed into an acquirer. (Cuttone & Co was cut as inactive inside DriveWealth.)
3. **Size 10–500 headcount, independent.** Not a bank/bulge-bracket/foreign-group subsidiary, not a firm with an in-house quant/dev/AI team. (Outset Global was cut as London-group-led.) A registered-rep count is not a payroll count; say which you have.
4. **Named DM in the title family**, seniority confirmed, corroborated by ≥2 independent sources where possible (X-17A-5 oath signer, firm site, press, ADV Schedule A). Mark `single-source` otherwise. On an X-17A-5 the contact person is often the CFO/FINOP: read the oath signer's title first. CFO/FINOP alone is NOT the title family.
5. **Phone**: a real number seen on a real source (firm site, BrokerCheck business phone, ADV Item 1.F, X-17A-5 cover contact). A direct dial attributed to the DM = `verified`; firm main line = `main-line`. **Never pattern-guess or construct a number.** No number → cut it.
6. **Buying signal: dated and sourced** (enforcement action/AWC, exec hire, acquisition, new desk, launch, office move). No signal → may still return, marked `name-only (no signal)`.
7. **Email / LinkedIn only if actually seen.** LinkedIn must be the DM's personal `/in/` URL seen on a real page or search result, never constructed. Otherwise blank.
8. **Dedupe** before returning any company: from `C:/Users/lionelke/Downloads/JARVIS`, run `python runtime/bmw-nightly/corpus.py "<Company Name>"`. `DUP:` = cut. `NEAR:` = check the listed names by hand and say what you decided.

## Access notes

- sec.gov / efts.sec.gov return 403 unless you send the descriptive User-Agent held in the env var: `curl -s -A "$SEC_USER_AGENT" ...` (it is set in the process env; never print its value). EDGAR full-text search: `https://efts.sec.gov/LATEST/search-index?q="..."&forms=X-17A-5` and filings under `https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=<cik>&type=X-17A-5`.
- BrokerCheck JSON: `python -I runtime/bmw-nightly/tools-1106/bc_name.py "<name>"` (main office, phone, active reps) or `python -I runtime/bmw-nightly/bc_check.py <CRD>`. The detail endpoint 403s.
- FINRA AWC documents: `https://www.finra.org/sites/default/files/fda_documents/<CASE#>.pdf` (pdftotext is installed at /mingw64/bin/pdftotext; no pypdf). Save any downloads under a NEW folder `C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-nightly/w1120-<your id>/` and nowhere else.
- Do not write any other file in the JARVIS repo. Return results as text.

## Return format (text, nothing else)

For each lead that clears, one block:

```
COMPANY: <legal name>
CSV: company|industry|hq_city|hq_state|revenue_band|headcount|decision_maker_name|title|phone|phone_confidence|linkedin_url|email|email_confidence|signal|signal_source|signal_date|fit|signal_score|reachability|notes
EVIDENCE: <URLs proving HQ state + active status, DM (2 sources), phone source, signal source>
```

Use `Hedge Funds & Sales/Trading` for industry. fit/signal_score/reachability are 1–5. headcount: give the number AND its source.

Then a FUNNEL line: candidates sourced → cleared → returned, and one line per cut with its reason (dup / footprint / inactive / size / shape / no DM / no phone).

Return at most 6 leads. Fewer verified beats more unverified; zero is an honest answer. Stop when done — budget is tight.
