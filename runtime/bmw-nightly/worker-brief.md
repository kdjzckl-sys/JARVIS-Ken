# bmw nightly worker brief — 2026-10-23 — Hedge Funds + Sales & Trading

## Lane spec (verbatim from bin/loops/nightly-vertical.py)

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

DEDUPE CORPUS: 65 BMW CSVs, 1342 unique companies + deals.json
```

## Your instruction

Build a verified NJ/NY target list for the vertical above. Sweep the listed primary sources in order. Find the decision-maker by title family, get a real phone, cite a dated buying signal per lead. Ship what clears the gate — do not pad to a count.

## The gate (every returned lead must clear ALL of these)

1. HQ / principal office in NJ or NY — confirmed from BrokerCheck or Form ADV main office, NOT a branch or contact page (a prior run cut WallachBeth: Jersey City contact page, Boca Raton FL registered main office).
2. Alive and active: BrokerCheck/ADV registration active, not absorbed into an acquirer (a prior run cut Cuttone & Co — inactive inside DriveWealth).
3. Size 10–500 headcount; independent (not a bulge-bracket subsidiary, not a firm with an in-house quant/dev/AI team).
4. Named DM in the title family above, seniority confirmed, corroborated by ≥2 independent sources where possible (BrokerCheck/ADV Schedule A officer list + firm site/press). Mark `single-source` otherwise.
5. Phone: a real number seen on a real source (firm site, BrokerCheck/ADV Item 1.F business phone, SEC X-17A-5 cover page contact). Direct dial attributed to the DM = `verified`; firm main line = `main-line`. NEVER pattern-guess or construct a number. No number → do not return the lead (list it in cuts).
6. Buying signal: dated and sourced (hire, exec change, acquisition, new desk, new product launch, regulatory action/FINRA AWC, office move, fundraise). No signal → may still return, marked `name-only (no signal)`.
7. Email / LinkedIn: only if actually seen. LinkedIn must be the DM's personal `/in/` URL seen on a real page or search result, never constructed. Otherwise blank.
8. Dedupe: before returning a company, run
   `python C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-nightly/corpus.py "<Company Name>"` (run from the JARVIS dir: `cd C:/Users/lionelke/Downloads/JARVIS`) — any `DUP:` result is a cut. Known dups already: Academy Securities, Siebert Williams Shank, Maxim Group, Network 1, Brean Capital, Dinosaur Financial, R.F. Lafferty, GMS Group, Chelsea Financial, Herold & Lantern, Celadon, Pinnacle Investments, Vanderbilt Securities, IBN Financial, CastleOak, WallachBeth, Alexander Capital, Brighton Securities, ThinkEquity, NW Financial, Themis Trading, R. Seelaus, Garden State Securities.

## Access notes from prior runs
- sec.gov / data.sec.gov return 403 "Undeclared Automated Tool" unless a descriptive User-Agent with contact email is sent (fetch via Bash curl with `-A "$SEC_USER_AGENT"` — a User-scope env var is set for this; check `env | grep -i sec` first). adviserinfo.sec.gov / files.adviserinfo.sec.gov serve Form ADV PDFs.
- BrokerCheck JSON API: `https://api.brokercheck.finra.org/search/firm?query=<name>&filter=active=true&hl=true&nrows=12&start=0&wt=json` — returns main office address, CRD, active status. Detail endpoint 403s.
- SEC X-17A-5 cover pages (EDGAR, form X-17A-5) carry a named contact person + phone — person-attributed phones live there.
- Do not write any files into the JARVIS repo. Return your results as text only.

## Return format (text, nothing else)

For each lead that clears, one block:

```
COMPANY: <legal name>
CSV: company|industry|hq_city|hq_state|revenue_band|headcount|decision_maker_name|title|phone|phone_confidence|linkedin_url|email_pattern|email_confidence|signal|signal_source|signal_date|fit|signal_score|reachability|notes
EVIDENCE: <URLs proving HQ state + active status, DM (2 sources), phone source, signal source>
```
Use `Hedge Funds & Sales/Trading` for industry. fit/signal_score/reachability are 1–5. headcount: state the number AND its source (ADV Item 5.A, BrokerCheck rep count, firm site) — a rep count is not a payroll count; say which.

Then a FUNNEL line: candidates sourced → cleared → returned, and one line per cut with the reason (dup / out of footprint / inactive / out of size / no DM / no phone).

Return at most 5 leads. Fewer verified beats more unverified; zero is an acceptable honest answer. Stop when done — budget is tight.
