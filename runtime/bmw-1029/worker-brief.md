# bmw nightly worker brief — 2026-10-29 — Investment Banking + Private Equity

## Lane spec (verbatim from bin/loops/nightly-vertical.py)

```
NIGHTLY VERTICAL: Investment Banking + Private Equity
slug           : ib-pe
weekday        : Thursday
sub-segments   : boutique / middle-market M&A advisory, ESOP and valuation shops, lower-mid-market PE sponsors
size band      : 10-500 headcount (floor dropped from 25 - GP and boutique-IB teams run 15-40)   (Kenneth's 2026-08-27 override - see header)
geo            : NEW JERSEY / NEW YORK ONLY - hard gate, non-negotiable
DM title family: CEO, President, Managing Partner, Managing Director, Head of Operations, CFO/COO, Director of Business Development

PRIMARY SOURCES (sweep in this order):
  1. SEC Form ADV via adviserinfo.sec.gov - START HERE for any PE sponsor or registered adviser. Item 1-F(1) gives the principal-office state (settles the NJ/NY gate) and Item 1-F(3) gives a firm-declared telephone. One filing clears footprint + phone. See the lane note for the PDF-reading caveat
  2. Axial NJ/NY investment-bank and M&A-advisory directories (axial.net)
  3. ROI-NJ finance section - DAK Group and peers announce closed deals there
  4. PitchBook / Crunchbase advisor profiles for team size
  5. Firm 'Our Team' and 'Transactions' pages (primary)
  6. FINRA BrokerCheck for broker-dealer-registered advisory shops

LANE NOTE:
  The signal is deal velocity, not headcount: a closed-deal announcement plus a same-quarter analyst or associate hire means execution capacity is behind origination. That is the CIM-drafting / diligence-tracker / buyer-list pitch. Kenneth's Acquisition Network M&A-sourcing internship is the credibility opener on this lane; use it. THE BUYER INSIDE A FUND IS NEVER THE FUND (learned 2026-08-27): a PE GP is 15-40 people with almost no addressable ops load of its own. What is sellable sits in ONE seat - the head of portfolio operations - because an add-on-heavy sponsor carries repeated post-close integration plus LP and portfolio reporting. Search the TITLE FAMILY, not the company name; searching by company finds the deal team and stops. Same shape on the boutique-IB side: the ops owner is often a Director of Finance or firm administrator, and where NO ops-titled seat exists at all (DAK Group is the worked example) that absence IS the opener - the workflow pain has no owner. PHONE REALITY: operating companies publish a main line ~10/10 of the time; funds about half, and aggregators hold only MASKED PARTIALS which are not phone numbers and are never completed by inference. Go to Form ADV instead. ADV PDF CAVEAT: this box has no pypdf/pdfminer and WebFetch cannot read a PDF - fetch the ADV, then decode the saved bytes with zlib + a text-operator scrape (working script: python bin/loops/adv-extract.py <saved.pdf> <out.txt>). Read Item 1-F(3) specifically; the Schedule D branch-office numbers repeat and will mislead you.

DEDUPE CORPUS: 67 BMW CSVs + deals.json = 1,437 unique company names already taken.
```

## Your instruction

Build a verified NJ/NY target list for the vertical above. Sweep the listed primary sources in order. Find the decision-maker by title family, get a real phone, cite a dated buying signal per lead. Ship what clears the gate — do not pad to a count.

## The gate (every returned lead must clear ALL of these)

1. HQ / principal office in NJ or NY — from Form ADV Item 1-F(1) or BrokerCheck main office, NOT a branch or a contact page.
2. Alive and active: registration active, not absorbed into an acquirer (a 301 redirect to an acquirer's site = absorbed; TM Capital -> Capstone was caught that way).
3. Size 10-500 headcount (ADV Item 5.A, firm team page count, or BrokerCheck rep count — say which; a rep count is not payroll). Independent: not a bank/Big-4/insurer subsidiary, not a firm with an in-house AI/data-science team.
4. Named DM in the title family, seniority confirmed. For PE sponsors prefer the ops seat (Operating Partner, Head of Portfolio Operations, COO, CFO) over the deal team. Corroborate on ≥2 independent sources where possible (team page + ADV Schedule A / press / LinkedIn); otherwise mark `single-source` in notes.
5. Phone: a real number seen on a real source (firm site, ADV Item 1-F(3), BrokerCheck main-office phone, a dated press release contact). DM-attributed direct dial = `verified`; firm line = `main-line`. NEVER pattern-guess, complete a masked partial, or construct a number. No number -> do not return the lead (list it in cuts). Do not return a PR agency's number as the firm line.
6. Buying signal: dated and sourced, 2026, preferably Jul-Oct 2026 (closed deal / tombstone, platform or add-on acquisition, fund close, ops/finance/associate hire, promotion, new office). No signal -> may still return, marked `name-only (no signal)`, and it ranks last.
7. Email / LinkedIn: only if actually seen. LinkedIn must be the DM's personal `/in/` URL seen on a real page or search result, never constructed. Otherwise blank.
8. Dedupe BEFORE you spend time verifying: run (PowerShell, from C:\Users\lionelke\Downloads\JARVIS)
   `python runtime/bmw-1029/corpus.py "<Company Name>" "<alt name>"`
   Any `DUP:` = cut. Also already settled as cuts on prior runs (do not return): Sica Fletcher (no phone anywhere), Edison Partners (moved to TN), Vistina (CT), Station Partners (under size), TM Capital (absorbed by Capstone), Castle Harlan (<10), Halle Capital (no DM), NMS Capital (no NY office), Transcend (acquired), Princeton Capital Advisors and MAST Advisors (no SEC filings), Island Investment Management, Trident Management.

## Access notes from prior runs

- Use the PowerShell tool for shell work (the Git-Bash tool has been hanging on pipes on this box).
- sec.gov 403s unless a descriptive User-Agent is sent: `$ua = [Environment]::GetEnvironmentVariable('SEC_USER_AGENT','User'); curl.exe -s -A $ua <url>`.
- Per-firm ADV PDF: https://reports.adviserinfo.sec.gov/reports/ADV/{CRD}/PDF/{CRD}.pdf -> save to runtime/bmw-1029/adv/ and decode with `python bin/loops/adv-extract.py <pdf> <txt>`. Schedule A = named executive officers with seat dates. Liveness/state JSON: https://api.adviserinfo.sec.gov/search/firm/{CRD}
- BrokerCheck firm JSON: https://api.brokercheck.finra.org/search/firm?query=<name>&filter=active=true&hl=true&nrows=12&start=0&wt=json (main office address, CRD, status). Rep count: https://api.brokercheck.finra.org/search/individual?firm=<CRD>&filter=active=true&nrows=1&wt=json (numFound).
- axial.net and masource.org are bot-walled (403 / challenge). Don't burn turns on them.
- Path-level 403s are not domain-level: try /contact-us/ if /contact/ 403s. Grep raw HTML for `tel:` links — firms print direct dials that way. Check /transactions and /news pages for dated tombstones.
- Do NOT write files into the JARVIS repo except scratch under runtime/bmw-1029/. Return results as text only.

## Return format (text, nothing else)

For each lead that clears, one block:

```
COMPANY: <name as the firm brands itself>
CSV: company|industry|hq_city|hq_state|revenue_band|headcount|decision_maker_name|title|phone|phone_confidence|linkedin_url|email_pattern|email_confidence|signal|signal_source|signal_date|fit|signal_score|reachability|notes
EVIDENCE: <URLs proving HQ state + active status, DM (2 sources), phone source, signal source>
```

industry = `Investment Banking (boutique M&A advisory)` or `Private Equity (lower-middle-market sponsor)` (or `... ESOP/valuation advisory`). fit/signal_score/reachability are 1-5. signal_date YYYY-MM-DD. In notes: corroboration status, alternates (other named seats), anything Kenneth must know before dialing. Never put a `|` inside a field.

Then a FUNNEL line: candidates looked at -> cleared -> returned, and one line per cut with the reason (dup / footprint / inactive-absorbed / out of size / out of shape / no DM / no phone / no signal).

Return at most 5 leads. Fewer verified beats more unverified; zero is an acceptable honest answer. Stop when done — budget is tight (aim for under 40 tool calls).
