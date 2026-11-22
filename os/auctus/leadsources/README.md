# Lead sources (os/auctus/leadsources)

Structured, public, free sources that return what bmw's gate needs (a **named decision-maker**, a **phone**, and a **dated signal**) without scraping firm websites. Built 2026-11-16 after a website-by-website pass reached ~54 California firms and shipped 7, because most small-firm sites block automated fetches. Kenneth asked for "more data sources to pull information from for the leads".

Class C: no model, stdlib Python plus `pdftotext`. Nothing contacts anyone.

## Sources

| key | Source | DM from | Phone | Signal | Best for |
|---|---|---|---|---|---|
| `formd` | SEC Form D quarterly data sets | Filing signer / executive officers | Issuer phone on the filing | Raised $X, dated (filing date) | Funded startups and growth companies |
| `advisers` | SEC monthly adviser roster + Form ADV Schedule A PDF | Schedule A officers (title + start month) | Main office line on the ADV | New exec in the last 12 months, headcount up vs ~3 months ago, new SEC registration | RIAs, PE/VC/credit managers |
| `npi` | CMS NPPES NPI Registry API | Authorized official (usually the owner) | Practice location line | New organization NPI (new practice, location or entity) | Dental, PT, chiro, optometry, behavioral, derm, podiatry |
| `nybrokers` | NY DOS licensing on data.ny.gov | Principal broker (never an associate broker) | **none** | none (size only: active licensees per office) | Sizing NY brokerages; target list for bmw/bosch |
| `finra` | FINRA BrokerCheck: firm search, detail JSON, report PDF (Form BD Schedule A) | Owner/CEO on Schedule A (contract officers ranked below owners) | Firm's registered business line | FINRA approval in the last 2 years, or a new CEO/President/COO, managing seat or 25%+ owner in the last year | Owner-run broker-dealers and IB/M&A boutiques (CA/NJ/NY) |
| `lawfirms` | NYS Attorney Registrations (data.ny.gov) | Name partner (surname matches the firm name) | Registered office phone | Office headcount growth vs a stored snapshot (dated from the 2nd run, 21+ days later); recent NY admits (year only) | Independent 3-25 attorney firms in NY/NJ/CT/CA offices |
| `contractors` | CA CSLB License Master + Personnel | Owner-level principal (RMO/RME, CEO/President, LLC manager) | License phone | New license, ownership change or new principal in the last year | CA contractors with employees (corporates, PE add-ons and franchises filtered) |

First runs (2026-11-16):
- `formd`, CA: 184 qualifying companies.
- `formd`, CA/NJ/NY: 317 qualifying companies.
- `advisers`: 18 shipped for NJ/NY and 18 earlier for CA.
- `npi`, CA: 890 new practices.
- `nybrokers`: 893 independent NY metro offices, all needing a phone.

## Run

```
py -3 os/auctus/leadsources/run.py formd --states CA
py -3 os/auctus/leadsources/run.py all --states CA,NJ,NY
py -3 os/auctus/leadsources/run.py advisers --states NJ,NY --promote 15
```

- **Stage (default):** every row goes to `os/auctus/leadsources/out/YYYY-MM-DD-<source>-<states>.csv`, which is not in the pipeline.
- **`--promote N`:** copies the top N gate-passing rows (named DM plus a dialable, non-toll-free phone) into `JARVIS/wiki/raw/agents/bmw/` with a short brief. The cockpit ingests them at `sourced` on the next board load, and CA rows sort to the top (lib/market.mjs).
- **Dedupe:** against deals.json and every prior bmw CSV, by normalized name and by a distinctive first word ("GenNx360 Management" = "GenNx360 Capital Partners").
- **Downloads:** cached outside the repo under `%LOCALAPPDATA%\jarvis\leadsources\<source>\`. They are untrusted data, parsed as CSV/TSV/JSON only.

## What each filter drops, and why

- **formd:**
  - Pooled investment funds (60% of filings), numbered fund vehicles and SPVs.
  - Real-estate deal entities: the filer is the property LLC, not the sponsor you'd call.
  - Insurers, banks and corporate parents.
  - Raises outside $250K-$25M, offerings over $50M (public-company placements) and revenue over $100M.
- **advisers:** wirehouses, bank or insurer arms, and big-brand managers. The size band is 8-60 staff and $250M-$4B AUM.
- **npi:** hospitals, health systems, universities and national chains (Aspen, Western, Pacific Dental, Select PT...).
- **nybrokers:** national franchise brands and big commercial houses. The size band is 10-150 licensees.

## Honest limits

- Every phone is a main or office line from a filing. None is a confirmed direct dial.
- Form D phones at small companies are often the founder's own line, but that is not confirmed.
- One source per lead: the filing. People move, so confirm on the call.
- NPI gives no headcount and the phone is the front desk. A new NPI can be a re-organization rather than a new practice.
- The `advisers` headcount signal compares two monthly snapshots. A jump can be a late amendment rather than new hiring.

## Backlog (scouted 2026-11-17, buildable, not built yet), best first

- **SBA DSBS** (Dynamic Small Business Search): a named contact plus principals with titles and a phone on ~91% of profiles, CA/NJ/NY.
- **USASpending x DSBS:** a dated federal award joined to a DSBS contact on UEI (~80% match).
- **CA DRE CurrList:** the biggest CA brokerage source, a daily 20 MB zip with designated officers, no key.
- **NYC DOB permits:** a named licensee, phone and dated permit in one row.
- **NYC HPD registration contacts:** NY property managers sized by building count, named contact, needs a phone.
- **NJ NJSAVI:** NJ SBE-certified firms with a named contact and a phone on every row.
- **NYC DCWP licenses:** a phone and a new-license date, but no named principal.
- **Overture Places:** fills phones for ~51% of the staged NY brokerages by name.

## Dead ends (don't re-scout)

- **No bulk or open path:** NMLS, HUD/FHA lenders, NY DFS, NJ DOBI/CPA, CA DOI producers, NYSED CPA firms, CA DFPI escrow (per-name widget only).
- **Wrong population:** CA DFPI regulated entities (banks, credit unions, money transmitters), ProPublica nonprofits.
- **Fails the gate on its own:** USASpending without DSBS, CMS DAC, LA permits.
- **Coverage too thin:** Greenhouse/Lever/Ashby/BambooHR (~0.2-0.5% of SMBs), OSM phone fill (~1.5%).
- **Corporate or marketing skew:** PR Newswire, Business Wire, GlobeNewswire, PRWeb.

## Size target (Kenneth 2026-11-21, "option 2")

New leads are aimed at **50-999 people** (or $10M-$1B revenue) to match the site's mid-market audience. Most sources here carry no headcount (CSLB, NPI, the NY broker and attorney registries), so a staged row needs a size check (SEC ADV employee count, offices or locations, a stated headcount) before `--promote`. A row with no size evidence stays staged. The existing small-firm pipeline keeps being worked. Background: `os/auctus/site/2026-11-21-leads-vs-site.md`.
