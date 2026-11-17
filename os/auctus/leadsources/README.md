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

## Not yet wired

- **FINRA BrokerCheck** (boutique broker-dealers / IB, Form BD Schedule A): its API answered "Search unavailable" on 2026-11-16.
- **CA DRE broker roster and CA DFPI escrow licensees.**
- **NJ licensing:** no open-data API.
- **Press-release feeds** for dated signals on existing leads.
