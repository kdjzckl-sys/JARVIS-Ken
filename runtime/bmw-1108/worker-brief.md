# bmw nightly worker brief — 2026-11-08 — Financial Services

## Lane spec (verbatim from bin/loops/nightly-vertical.py)

```
NIGHTLY VERTICAL: Financial Services (RIA / banking / insurance / fund administration)
slug           : financial-services
weekday        : Sunday
sub-segments   : registered investment advisors and wealth managers, community banks and credit unions, insurance brokers and agencies, fund administrators and third-party administrators
size band      : $5M-$250M revenue, 25-600 headcount   (Kenneth's 2026-08-27 override - see header)
geo            : NEW JERSEY / NEW YORK ONLY - hard gate, non-negotiable
DM title family: CEO, President, COO, Chief Operating Officer, Director of Operations, Chief Compliance Officer, Firm Principal

PRIMARY SOURCES (sweep in this order):
  1. SEC Form ADV (adviserinfo.sec.gov) - NJ/NY RIAs with principal office in footprint
  2. FDIC BankFind + NCUA credit-union locator for NJ/NY institutions
  3. AdvisorHub, WealthManagement.com, Citywire RIA M&A coverage
  4. NJ DOBI and NY DFS licensee registries for insurance producers
  5. NAPFA and Fee-Only Network firm directories

LANE NOTE:
  Second-richest lane after accounting, and the same mechanic drives it: RIA roll-up M&A is relentless and every deal is published with names and dates. The strongest single signal in this whole rotation is a NEWLY APPOINTED COO at a firm that closed an acquisition in the same quarter - that seat often did not exist before the deal, and its occupant has a 90-day window to name their own problems. Everything here is GLBA-covered: pitch on-prem or retrieval-bounded architecture, never 'send us your client list'.

DEDUPE CORPUS (every company below is already taken - check before you ship):
  71 BMW CSVs, 1386 unique companies
  1457 deals already in areas/auctus/lambo/deals.json
  corpus dir: JARVIS/wiki/raw/agents/bmw/
```

## Your instruction

Build a verified NJ/NY target list for the vertical above. Sweep the listed primary sources in order. Find the decision-maker by title family, get a real phone, cite a dated buying signal per lead. Ship what clears the gate — do not pad to a count.

## What prior passes on this lane already learned (09-20, 10-18) — do not relearn

- **Source acquirers / independents, never acquirees.** ~45 of 178 candidates on 10-18 were acquired-and-absorbed (no local DM left). Every 2026 NJ/NY insurance-agency deal had a consolidator buyer (World, King Risk, ALKEME, Alera, Hub, Acrisure, BroadStreet, Gallagher, Patriot Growth, Hilb, Risk Strategies, Inszone). An agency owned by one of these = CUT. An RIA owned by Focus, Mercer, Wealth Enhancement, CAPTRUST, Creative Planning, Hightower, Beacon Pointe, Mariner, Cerity, Wealth Partners, Allworth, Corient, etc. = CUT.
- Independent RIAs surface through **non-M&A signals**: fund launches, credit facilities, new COO/CFO/CCO in ADV Schedule A, office expansion, rebrand. Not through "acquires."
- **ADV unlock:** IAPD API + ADV Part 1 PDF settles RIA headcount (Item 5.A), main-office phone (Item 1.F) and owners/CCO (Schedule A) in one fetch. IAPD JSON: `https://api.adviserinfo.sec.gov/search/firm?query=<name>&hl=true&nrows=12&start=0&r=25&sort=score+desc&wt=json`. ADV PDF: `https://reports.adviserinfo.sec.gov/reports/ADV/<CRD>/PDF/<CRD>.pdf`.
- **Banks:** FDIC `https://api.fdic.gov/banks/financials?filters=STALP:NJ%20AND%20REPDTE:20260630&fields=NAME,CERT,ASSET,NUMEMP,CITY&limit=200` (the `/institutions` endpoint drops NUMEMP). Thrift conversions (EDGAR full-text "plan of conversion" on S-1/424B3) and the NCUA proposed-merger page (the ACQUIRING credit union, dated member vote) were the best bank/CU signals.
- sec.gov / efts.sec.gov need a descriptive User-Agent: use Bash `curl -s -A "$SEC_USER_AGENT" <url>` (env var is set). EDGAR full-text: `https://efts.sec.gov/LATEST/search-index?q=%22plan%20of%20conversion%22&forms=S-1,424B3&dateRange=custom&startdt=2026-06-01&enddt=2026-11-08`.
- **Named gate added 09-16:** "does this firm already SELL AI implementation / have an in-house AI arm?" → if yes, CUT (it's a competitor, e.g. Wiss Labs).
- Zero emails / zero LinkedIn on prior passes is fine — a downstream agent (bosch) fills channels. Do not construct any.

## The gate (every returned lead must clear ALL of these)

1. HQ / principal office in NJ or NY — from ADV Item 1.F, FDIC/NCUA main office, or state license record. Not a branch.
2. Alive and independent: not closed, not acquired-and-absorbed, not PE/consolidator-controlled (minority PE stake: flag it, say what you found).
3. Size 25–600 headcount (and/or $5M–$250M revenue). State headcount AND its source.
4. Named DM in the title family, seniority confirmed, ≥2 independent sources where possible (ADV Schedule A / FDIC / 8-K + firm site/press). Mark `single-source` otherwise.
5. Phone: a real number seen on a real source (firm site, ADV Item 1.F, FDIC/NCUA, SEC filing cover). Direct dial attributed to the DM = `verified`; firm main line = `main-line`. NEVER pattern-guess or construct a number. No number → do not return the lead.
6. Buying signal: dated and sourced (new COO/exec, acquisition AS BUYER, conversion, core switch, fund launch, credit facility, merger as acquirer, office expansion, regulatory action). No signal → may return marked `name-only (no signal)`; ranks last.
7. Email / LinkedIn: only if actually seen on a real page. LinkedIn must be the DM's personal `/in/` URL. Otherwise blank.
8. Dedupe: before returning a company run, from `C:/Users/lionelke/Downloads/JARVIS`:
   `python runtime/bmw-nightly/corpus.py "<Legal Name>" "<Public/short name>"` — check BOTH names (a rebrand hid a dup on 11-02). Also eyeball `runtime/bmw-nightly/corpus-names.txt` with grep on the distinctive token. Any hit = CUT.
   Already-shipped financial-services firms (all CUT): Alma Bank; AmeriCU; BCB Bancorp; Bogota Savings; Botwinick; Carver Federal; Coastline Wealth; Esquire Financial; First New York FCU; Garden Savings FCU; Hanover Bancorp; Lawley; Marshall+Sterling; Modera Wealth; OnePoint BFG (Bleakley); Otterstedt Insurance; Ponce Financial; RRBB; Rhinebeck Bancorp; SAX; Seneca Bancorp; Siebert Williams Shank; Simon Quick; Smolin Lupin; Socium Fund Services; SterlingRisk; Summit Financial; Bank of Greene County; The DAK Group; URSB Bancorp; Unity Bank; Wiss & Company.

## Rules

- Do NOT write any files into the JARVIS repo. You may write scratch files only under `C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1108/` (it is NOT gitignored and gets auto-committed — keep scratch small, delete any downloaded PDF/zip once parsed, prefix your files with your worker id). Return results as text.
- If a fetch fails, say so — never fill the gap from memory. Training-data recall about a firm's ownership or leadership is NOT a source; confirm on a live page.
- Budget: ~35 tool calls. Stop when done.

## Return format (text, nothing else)

For each lead that clears, one block:

```
COMPANY: <legal name>
CSV: company|industry|hq_city|hq_state|revenue_band|headcount|decision_maker_name|title|phone|phone_confidence|linkedin_url|email_pattern|email_confidence|signal|signal_source|signal_date|fit|signal_score|reachability|notes
EVIDENCE: <URLs proving HQ state + independence, DM (2 sources), phone source, signal source>
```
industry values: `Financial Services - RIA`, `Financial Services - Community Bank`, `Financial Services - Credit Union`, `Financial Services - Insurance Brokerage`. fit/signal_score/reachability are 1–5. signal_date = YYYY-MM-DD of the event (blank if name-only).

Then a FUNNEL line: candidates sourced → cleared → returned, and one line per cut with the reason (dup / out of footprint / absorbed / PE-controlled / out of size / no DM / no phone / sells AI).

Return at most 7 leads. Fewer verified beats more unverified; zero is an acceptable honest answer.
