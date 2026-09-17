---
agent: extro
mode: campaign
date: 2026-09-17
network: s-and-t
people_count: 26
top_priority: Gareth John Davies — ED, Structured Finance & Advisory, 437 Madison Ave, NY (CRD 6657747)
---

# Santander US CIB — IB coverage targets, VP/ED first

**Sourcing only. Nothing drafted, nothing sent.** Drafting happens after Kenneth picks targets.

---

## Lead with the number

| | Count |
|---|---|
| Names surfaced and looked at across all surfaces | **~85** |
| **Cleared FINRA verification at firm CRD 150696** | **26** |
| Of those, in scope (excl. Hermer = barred, Abrahams = research not coverage) | **24** |
| Named individuals whose **title names a coverage group** AND who are **VP/ED** AND **New York** | **2** |
| Named **Directors** at Santander US CIB IB, all surfaces | **0** |
| Names that FAILED verification (absent from BrokerCheck at 150696) | **11** |
| EDGAR signatory names discarded as co-underwriters or issuers | **~30** |

**The honest headline: the VP/ED rung exists and I found six of them, but only two are New York coverage-adjacent seats with a group named in the printed title.** Everything else is either an MD, off-geography, or a non-coverage function. A thin true list.

---

## The finding that matters more than any single name

**No single source gives you both an exact current title and a coverage group.** That is the structural problem in this lane and it is worth naming before the tables:

- **SEC EDGAR signature blocks** give an *exact, first-party, legally-signed title* ("Executive Director") — but a **bare rank with no coverage group.** The group has to be inferred from *what the person signed*.
- **Trade press (eFinancialCareers, GlobalCapital)** gives a *coverage group* — but the title is very often the person's **old Credit Suisse title**, not their Santander one.
- **Conference rosters** give both — but are **stale by construction** (current as of the event) and skew hard to energy/structured finance.

Every row below is labelled with which of those three it came from, because the failure mode differs.

### ⚠ Correction to a closed door that is not actually closed

A parallel sweep this run reported: *"SEC / EDGAR — dead end for coverage bankers. No individual is named in any filing."* **That is wrong, and it is the single highest-yield surface I found.**

Underwriting agreements, terms agreements and ATM/omnibus sales agreements filed as exhibits (EX-1.x, EX-10.x) carry **signature blocks that print `Name:` and `Title:` for the Santander signatory**, plus notice blocks that sometimes print a named person at 437 Madison Avenue. That produced **9 of the 26 verified names**, including three of the six EDs. It is mechanical and repeatable:

1. EDGAR full-text search API — `https://efts.sec.gov/LATEST/search-index?q=%22Santander+US+Capital+Markets%22&forms=8-K,S-1,S-3ASR,424B5,10-Q` (works, no auth, ~5,200 hits).
2. Filter hits to exhibit filenames (`ex1`, `ex-1`, `ex10`, `agree`).
3. Fetch, strip tags, find `SANTANDER US CAPITAL MARKETS LLC`, read the `Name:`/`Title:` pairs that follow.
4. **Truncate at the next firm name or you will attribute a Goldman VP to Santander.** My first pass did exactly that and produced ~30 false positives.

**The sweep's other closed doors were checked properly and should be believed.** `santandercib.com/about-us/our-team` 403s (now confirmed a third time, via WebFetch — stop trying). `events.lsta.org` 404s to fetch. `mobile.imn.org` does not resolve. FINRA cannot enumerate a roster.

### Correction carried in from the coordinator, recorded so no later pass re-derives it

**Financial Sponsors, Leveraged Finance and Healthcare VP reqs are NOT live.** Workday `searchText` returns total 0 for "Healthcare", "Sponsors" and "Leveraged" across the whole tenant. The `santandercareers.com` URLs for those three are **stale search-index entries for closed requisitions** — the same failure mode as Santander's stale programme detail page. A careers-site URL sitting in a search index is not a live req.

**Verified live New York IB coverage reqs:** M&A VP (Req1593256) · Real Estate VP · Power & Utilities/Renewables VP · Tech VP (NY or SF) · DCM Director · Structured Finance ED · IB Analyst · IB Associate.

So the groups Santander is **demonstrably building in New York right now** are **M&A, Real Estate, Power & Utilities/Renewables, Tech, DCM, Structured Finance.** I weighted the ranking below toward those. Requisition bodies name **no reporting line and no individual** — do not spend passes reading them for names.

---

## TIER 1 — VP / ED. The rung that can move a name into a superday slot.

Ranked by: coverage group named in title → New York → verification strength → junior-most (a 2016-registered ED is a more answerable target than a 1996-registered one).

### 1. Gareth John Davies — **the best target on this page**

| Field | Value |
|---|---|
| Exact published title | **"Executive Director, Structured Finance & Advisory"** (company printed as "SANTANDER") |
| Coverage group | **Structured Finance & Advisory** — named in the title, and CIB |
| FINRA | **CRD 6657747** @ firm CRD **150696**, **437 Madison Avenue, 6th Floor, New York NY** |
| At Santander since | **2024-04-02** |
| Prior | HSBC Securities (USA) Inc., 2016-08-22 → 2021-06-09 |
| Disclosures | **None.** `bcScope: Active` |
| Source (title) | https://archive.infocastinc.com/event/energy-tax-equity-credit-markets — Infocast *Energy Tax Equity & Credit Markets*, Houston TX, **2025-09-29/30** |
| Retrieved | 2026-09-17 |

**Why he ranks first.** Title names a group. **FINRA puts him at 437 Madison Avenue, New York** — which resolves the open question the conference sweep flagged (it could not tell whether he was US or London, and correctly refused to guess). **Santander has a live New York "CIB Private Debt Mobilization – Structured Finance, Executive Director" req**, so this is a group actively building at exactly his level. And first registration **2016** makes him the junior-most ED found — roughly ten years in, the rung most likely to actually answer.

⚠ **Title is current as of 2025-09 (the event), not today.** The roster printed only "SANTANDER" — no entity, no city. **FINRA supplies the entity and the city; the conference supplies the title. Neither alone is sufficient and the brief should say so in any draft.**

### 2. Molly Deale Kramer

| Field | Value |
|---|---|
| Exact published title | **"Executive Director"** — signed verbatim: *"SANTANDER US CAPITAL MARKETS LLC as Representative of the several Underwriters By: /s/ Molly Deale Kramer Name: Molly Deale Kramer Title: Executive Director"* |
| Coverage group | **Not printed.** *Inferred* from product: signs SPAC/IPO underwriting agreements alongside Ryan Kelley (MD) → **ECM**. Label the inference in any draft. |
| FINRA | **CRD 6811035** @ **150696**, **437 Madison Avenue, 6th Floor, New York NY** |
| At Santander since | **2023-09-09** |
| Prior | Credit Suisse Securities (USA) LLC, 2018-08-06 → 2023-09-22 |
| Other names on file | MOLLY H DEALE · MOLLY HENNESSEY DEALE · MOLLY DEALE |
| Disclosures | **None.** `bcScope: Active` |
| Sources | https://www.sec.gov/Archives/edgar/data/2079173/000119312525203772/d38750dex11.htm (2025-09-15) · https://www.sec.gov/Archives/edgar/data/2123955/000121390026090210/ea030178901ex1-1.htm (2026-08-14) |
| Retrieved | 2026-09-17 |

**First registration 2018 — the junior-most name in this entire brief.** Title is signed on a legal document rather than printed on a bio page, which is the strongest form of title evidence available. **Group is an inference, not a fact** — she signs equity deals, which is not the same as a published ECM title.

### 3. Richard N. Zobkiw, Jr. — most verification evidence of anyone

| Field | Value |
|---|---|
| Exact published title | **"Executive Director"** — signed, verbatim, in **10 separate SEC filings 2024-08-12 → 2026-06-25** |
| Coverage group | **Not printed.** *Inferred*: signs investment-grade **debt** underwriting and terms agreements as Santander's authorized representative → **DCM / syndicate**. |
| FINRA | **CRD 5769983** @ **150696**, **437 Madison Avenue, 6th Floor, New York NY** |
| At Santander since | **2023-02-06** at the current entity; **continuously at Santander Investment Securities Inc. since 2012-02-23** |
| Other names on file | RICHARD N ZOBKIW JR · RICHARD N ZOBKIW |
| Disclosures | **None.** `bcScope: Active` |
| Sources | https://www.sec.gov/Archives/edgar/data/40987/000119312524197824/d874573dex11.htm (2024-08-09) · https://www.sec.gov/Archives/edgar/data/103682/000119312524198455/d831402dex11.htm (2024-08-12) · https://www.sec.gov/Archives/edgar/data/1552493/000110465926077807/tm2618956d1_ex1-1.htm (2026-06-25) |
| Retrieved | 2026-09-17 |

**~14 years at Santander — the only name here who is not a Credit Suisse import.** He is the firm's habitual signatory on US debt deals. **Santander has a live New York DCM Director req**, so this is his group building. Against him: he is an ED by title but long-tenured, and a DCM syndicate desk is further from the sophomore IB-coverage programme than a sector group.

### 4. Robert Frank Torres

| Field | Value |
|---|---|
| Exact published title | **"Executive Director"** — signed verbatim for SANTANDER US CAPITAL MARKETS LLC on an Omnibus Sales Agreement and Amendments 1 and 2 |
| Coverage group | **ECM — stronger inference than the others.** The agreement's own notice block reads *"Santander US Capital Markets LLC, 437 Madison Avenue, New York, NY 10022 … **Attention: Craig Wiele, Rob Torres**"*, and eFinancialCareers separately prints Wiele as *"a managing director in equity capital markets."* Torres is the named ECM contact beside a confirmed ECM MD. |
| FINRA | **CRD 2760602** @ **150696**, **437 Madison Avenue, 6th Floor, New York NY** |
| At Santander since | **2023-11-06** |
| Prior | Credit Suisse Securities (USA) LLC 2005-09-19 → 2023-11-21; Merrill Lynch 1996-09-16 → 2005-09-22 |
| Disclosures | **None.** `bcScope: Active` |
| Sources | https://www.sec.gov/Archives/edgar/data/1050446/000105044626000031/salesagreementex101-finalt.htm (2026-05-06) · title cross-check for Wiele: https://www.efinancialcareers.com/news/santander-hiring-credit-suisse-bankers (2024-01-25) |
| Retrieved | 2026-09-17 |

⚠ **ED by title, but first registered 1996 — ~30 years in.** This is an ED title on a very senior person. **Do not treat him as a peer-adjacent VP.** The ask should be sized closer to the MD band than the VP band despite the title.

### 5. Jeffrey J. Winston — verified, but the function is wrong

| Field | Value |
|---|---|
| Exact published title | **"an executive director, and global head of leveraged finance business management & change"** |
| Coverage group | Leveraged Finance — **but a business-management/change function inside it, NOT a coverage seat** |
| FINRA | **CRD 4655378** @ **150696**, **437 Madison Avenue, 6th Floor, New York NY** |
| At Santander since | **2024-01-31** |
| Prior | Credit Suisse Securities (USA) LLC 2006-06-30 → 2024-01-29 (~18 yrs) |
| Disclosures | **None.** `bcScope: Active` |
| Source | https://www.efinancialcareers.com/news/santander-hiring-credit-suisse-bankers (**2024-01-25**) |
| Retrieved | 2026-09-17 |

**Verified hardest of the Tier-1 set — a printed Santander title AND a FINRA match at 437 Madison.** But "business management & change" is COO-function, not deal coverage. He will not be on a superday panel for IB coverage. **Deprioritize despite the clean verification.** Also: LevFin's VP req is one of the three confirmed CLOSED.

### 6. Nishanth Billa — right group, wrong city

| Field | Value |
|---|---|
| Exact published title | **"Executive Director, Investment Banking"**, firm printed as *"Santander Corporate & Investment Banking (Santander CIB)"*. Self-authored bio adds: *"As Executive Director at Santander Capital Markets in San Francisco…"* |
| Coverage group | **Technology** — bio: *"advising high-growth technology and software companies on complex M&A, capital raising"*, focus *"infrastructure software (including GenAI and Data)"* |
| FINRA | **CRD 5881385** @ **150696**, **100 California Street, Suite 615, San Francisco CA** |
| At Santander since | **2024-06-24** |
| Prior | Moelis & Company LLC 2023-01-01 → 2024-06-24; Credit Suisse 2011-04-18 → 2013-07-19 |
| Disclosures | **None.** `bcScope: Active` |
| Source | https://councils.forbes.com/profile/Nishanth-Billa-Executive-Director-Investment-Banking-Santander-Corporate-Investment-Banking-Santande/a5caceb1-f523-4fe7-ba2b-c21d62b473e1 |
| Retrieved | 2026-09-17 |

**The only person found whose title says both "Executive Director" and "Investment Banking".** In scope for the division — **the live Tech VP req is posted "New York or San Francisco"**, so Tech coverage is bi-coastal. Against him: **San Francisco, and the source is a self-authored Forbes Councils bio with no date printed** — a first-party claim, not journalism. FINRA independently confirms the entity, the city and the start date, which is what makes him usable at all.

---

## TIER 2 — Director

**ZERO. This is a true zero, not a thin search.**

Two independent sweeps plus my own EDGAR pass found **no named individual carrying a printed "Director" title at Santander US CIB investment banking.** The one "Director" title that surfaced in an EDGAR signature block — Luiz Lanfredi — belongs to **TD Securities (USA) LLC**, not Santander.

Santander has a **live New York DCM Director req**, so the rung is being staffed. Nobody currently in it is publicly named.

---

## TIER 3 — MD / Head. Lowest priority by the level model, highest by press coverage.

`levels.json` rank 7, and the route is **INSTITUTIONAL ONLY** — these are `pirate`'s to invite, not `extro`'s to ask. Listed because they verified, not because they should be written to.

### Group named in title + New York + verified — the only MDs worth considering

| Name | Exact published title | Group | FINRA (CRD @ 150696) | Since | Source |
|---|---|---|---|---|---|
| **Bryan Carlson** | **"Managing Director, Head of M&A, Santander Corporate & Investment Banking"** | **M&A** | **5218572** · 437 Madison Ave 6th Fl, NY | 2023-02-06 (Santander Investment Securities from 2022-02-19) | https://austin2024.exilegroup.com/speakers · Proximo US Power/Renewables, Austin TX, **2024-11-19/20** |
| **Prescott Harrison Johnson** | **"Managing Director, Head of U.S. Power and Renewables, Santander"** | **Energy / Energy Transition** | **5805535** · 437 Madison Ave 6th Fl, NY | **2025-05-27** (newest arrival here) | https://energy.spglobal.com/financing-us-power-conference.html — Financing US Power, Houston, **2025-10-27/29**; also https://www.efinancialcareers.com/news/santander-houston (**2025-07-17**) |
| **Gregory Igor Sefanov** | Santander title **NOT printed.** Press: *"Evercore Senior Managing Director (SMD) Greg Sefanov also joined in New York in December… he'll be building out its tech services team"* — SMD was his **Evercore** title | **Technology** | **4783542** · 437 Madison Ave 6th Fl, NY | 2024-01-04 | https://www.efinancialcareers.com/news/santander-investment-bank-hiring (**2024-02-16**) |
| **Steven Keith Geller** | GlobalCapital renders: **Global Head of Mergers and Acquisitions**. Press at hire: *"appointed to head of investment banking and capital markets M&A"* | **M&A** | **2929185** · 437 Madison Ave 6th Fl, NY | 2023-08-23 | https://www.globalcapital.com/article/2et1j8niee3b23kpc4tts/people-and-markets/southpaw/santanders-balance-gets-ib-whizzing (**2025-05-16**) · https://www.finews.com/news/english-news/57313-santander-nets-investment-bankers-from-credit-suisse |
| **Craig Andrew Wiele** | **"a managing director in equity capital markets"** | **ECM** | **3104264** · 437 Madison Ave 6th Fl, NY | 2023-10-12 | https://www.efinancialcareers.com/news/santander-hiring-credit-suisse-bankers (**2024-01-25**); signed as "Managing Director" in https://www.sec.gov/Archives/edgar/data/1050446/000105044626000031/salesagreementex101-finalt.htm |

⚠ **Unresolved title conflict — Carlson vs Geller. I am not resolving it.** Carlson's roster prints "Head of M&A, Santander CIB"; GlobalCapital gives Geller "Global Head of M&A." Both FINRA-verify at 437 Madison. Plausibly a US-vs-global split or a 2024→2026 succession, but **no retrieved source says so.** Any draft that names either man as "head of M&A" is asserting something unretrieved.

### Verified, New York, but no Santander title ever printed

All FINRA-confirmed @ 150696, **437 Madison Avenue, 6th Floor, New York NY**, all `Active`, all **no disclosures**. Coverage area comes from press describing their *Credit Suisse* seat. **Do not print these as Santander titles.**

| Name | CRD | Since | Area, and what the source actually says |
|---|---|---|---|
| **Jeffrey Alan Cohen** | 1908609 | 2023-08-22 | Leveraged Finance. GlobalCapital: runs *leveraged finance and private credit globally*. Press at hire called him only a *"finance banker."* |
| **Max G. Lipkind** | 5159415 | 2023-08-21 | Leveraged Finance. *"finance banker"* only. Historical seat was **European** levfin — NY per FINRA, but the group's geography is unclear. |
| **Jonathan Ryan Moneypenny** | 4573661 | 2023-08-21 | GlobalCapital: runs *capital markets for leveraged finance and private credit products*. |
| **Robert A. Santangelo** | 2800596 | 2023-08-25 | Energy. CS title: *"co-head of energy and infrastructure."* Also carries a **Houston** branch (1900 West Loop South) from 2025-09-03. |
| **Niron Stabinsky** | 2341411 | 2023-08-31 | SPACs / ECM. **Employment now FINRA-verified**; his "Managing Director" title is **LinkedIn-only and stays UNVERIFIED.** |
| **Marc Simon Bernstein** | 4818760 | — | Signed "Managing Director" for Santander US Capital Markets LLC, 2026-09-14. Also carries a Coral Gables FL branch. |
| **Conrad Philip Rubin** | 4957417 | 2023-10-12 | Signed "Managing Director"; ECM (ATM equity program + underwriting). |
| **Ryan C. Kelley** | 6356344 | 2023-08-30 | Signed "Managing Director"; SPAC IPO underwriting → ECM. See the email note below. |
| **William Carlisle Brett** | 4024404 | — | Signed **"Managing Director"** for Santander US Capital Markets LLC (2023-10-27) and **"Authorized Signatory"** for **Banco Santander, S.A.** (2025-04-25). Two entities, two titles — record both. |
| **Steven Allen Winnert** | 2545820 | — | FINRA places him at 150696 NY, but the filing shows him signing **"Authorized Signatory" for Banco Santander, S.A.**, not the US entity. |

### Verified but OFF-GEOGRAPHY

| Name | CRD | Location | Area |
|---|---|---|---|
| **Thomas Charles Davidov** | 2785927 | **Los Angeles** (10100 Santa Monica Blvd, Ste 1250) | Financial Sponsors — **and the only title available is explicitly sourced to his LinkedIn profile by the article itself. LINKEDIN-ONLY / UNVERIFIED. Profile not fetched.** |
| **Dean James Decker** | 2763591 | **Los Angeles** (same office) | *"a gaming banker"* → Real Estate, Gaming & Lodging. No Santander title printed. |
| **Matthew Edward Rollins** | 5174812 | **Houston TX** | *"Santander's new Houston energy team will be headed by newly hired Matt Rollins"* — https://www.efinancialcareers.com/news/santander-houston (2025-07-17) |

---

## 🚩 Do not contact

**David Anthony Hermer — CRD 2445483 @ 150696, 437 Madison Ave 6th Fl, NY.** *"Head of Corporate & Investment Banking"* (santanderus.com/leadership), *"Head of Santander CIB US"*, Directing Officer of Banco Santander S.A. New York Branch.

`levels.json` on this seat: **ROUTE: INSTITUTIONAL ONLY.** A sophomore DM to the Head of CIB US, inside that division's application window, asking about that division's application, is a request he either ignores or forwards to campus recruiting with his name on it and no context. **That lane is `pirate`'s — a Hall Street Fund speaker invitation — and it does not run inside this window.**

**Steven Wayne Abrahams — CRD 2195897 @ 150696, NY.** Snippets give *"Managing Director and Head of Investment Strategy, Santander US Capital Markets LLC."* **Right entity, wrong function** — investment strategy/research is not IB coverage. Out of scope. (`events.lsta.org` 404s to fetch, so the title is snippet-only anyway.)

---

## FAILED VERIFICATION — 11 names, reported as findings

**Absent from BrokerCheck at firm CRD 150696.** For a US registered seat that absence is meaningful; for a London seat it is expected.

| Name | Printed title | Verdict |
|---|---|---|
| **Sivachandran Sundararajan** | *"an executive director in ECM"* (eFC, 2024-01-25) | **Absent — UNEXPECTED.** An ECM seat at a US broker-dealer would normally be registered. Either departed since Jan 2024, sits on a non-US entity, or the name differs in FINRA. **The most interesting negative here** — he would have been a Tier-1 target. |
| **Janet Kim** | *"Managing Director"*, signed for SANTANDER US CAPITAL MARKETS LLC on an Equinix equity distribution agreement (2023-10-27) | **Absent — UNEXPECTED.** Signed for the US entity; likely **departed** since 2023. |
| **Matthew Joseph** | *"an MD in debt capital markets"* (eFC, 2024-01-25) | Absent. 772 name-hits, none at 150696. Common name — could be a search artifact. |
| **Bart White** | *"Global Head of Structured Finance", "Santander Corporate & Investment Banking"* (Solar & Storage Finance USA, 2026-09-15/16) | Absent — **consistent with the EMEA read.** Other rosters call him European/EMEA Head of Energy Structured Finance. **Title conflict left unresolved.** |
| **Colette Waters** | *"Vice President, Energy Structured Finance, Santander"* (Floating Offshore Wind, **London**, 2025-02-10/11) | Absent — **consistent with London.** The only VP-titled hit anywhere, and almost certainly not US. |
| **Alberto Garcia** | *"Executive Director - Project & Acquisition Finance, Santander"* (REFF Wall Street, **NY**, 2018-06) | Absent. **Roster is eight years old.** Treat as stale, not as a current seat. |
| **Wei Yang** | *"Vice President, Santander Corporate & Investment Banking"* (IMN/Global ABS snippet) | Absent. Global ABS is London; the sibling entries on that roster say "Europe". |
| **Steve Gandy** | *"MD, Head of Private Debt Mobilisation"* (IMN snippet) | Absent — Europe. |
| **David Sanchez Rodríguez** | *"Executive Director, Securitised Products Group – Europe"* | Absent — Europe, says so in the title. |
| **Heike Hoehl** | *"Executive Director Syndicate"* | Absent — Europe. |
| **David Miller** | *"the former head of Credit Suisse's investment bank, joined in November"* (eFC, 2024-01-25) | Not FINRA-checked — the name is too common to discriminate. No Santander title printed. |

**Also excluded by division, no verification attempted:** Richard Khawam (chief risk officer / global head of levfin risk — **risk, not coverage**); Laura Fazio (Santander Bank **Commercial Banking** TMT); London M&A/sponsors seats Christian Bauer, Govind Shanbogue, Brian O'Keefe, Olena Klymenko, Julian Moosuddee; group/EMEA executives José Linares, Mike Bagguley, Benoît Felix and others; and the Santander US non-CIB leadership (Christiana Riley, John Ciulla, Chris Motl, Charles Wilkins, Luis Bermudez, David McClelland).

---

## Coverage-group scorecard — where the zeros are

The ten groups from Santander's own sophomore requisition, scored on whether this run produced a **named, FINRA-verified, New York** person.

| Group | Result |
|---|---|
| **Mergers & Acquisitions** | ✅ Carlson (MD, NY), Geller (MD, NY). **No VP/ED.** Live NY VP req. |
| **Energy and Energy Transition** | ✅ Prescott Johnson (MD, NY), Santangelo (MD, NY/Houston). **No VP/ED in NY** — the only VP/ED found (Waters, Garcia) failed verification or is stale. Live NY VP req. |
| **Equity Capital Markets** | ✅ Wiele (MD), Rubin (MD), Kelley (MD), **Torres (ED)**, **Kramer (ED, inferred)**. Best-covered group. |
| **Technology, Media & Telecommunications** | ⚠ Sefanov (MD, NY, no printed title); **Billa (ED) is San Francisco.** Live NY/SF VP req. |
| **Leveraged Finance** | ⚠ Cohen, Lipkind, Moneypenny (MDs, no printed Santander titles); **Winston (ED) is a business-management function, not coverage.** VP req CLOSED. |
| **Real Estate, Gaming & Lodging** | ⚠ Decker only — **Los Angeles**, no printed title. **Live NY Real Estate VP req and not one name against it.** |
| **Financial Sponsors** | ⚠ Davidov only — **Los Angeles**, and his title is **LinkedIn-only/UNVERIFIED**. VP req CLOSED. |
| **Consumer & Retail** | ❌ **ZERO.** No named person, any level, any surface. |
| **Financial Institutions** | ❌ **ZERO.** |
| **Healthcare** | ❌ **ZERO.** VP req CLOSED. (Charles Wilkins heads *Healthcare Financial Services* — a different Santander US business, excluded.) |
| *DCM (CIB, not in the ten)* | ✅ **Zobkiw (ED, NY)** — most-evidenced name in the brief. Live NY Director req. |
| *Structured Finance (CIB, not in the ten)* | ✅ **Davies (ED, NY)** — the #1 target. Live NY ED req. |

**Three of the ten groups are complete zeros, and a fourth (Real Estate) has a live New York VP req with no name against it.** That is the gap a later pass should work, not the groups already covered.

---

## Two channel findings Kenneth has to decide on

### 1. A first-party corporate email surfaced. I did not construct it.

SEC filings print, verbatim and repeatedly:

> *"Santander US Capital Markets LLC, 437 Madison Avenue, New York, NY 10022, Telephone: (917) 913 0643, Attn: Ryan Kelley, Email: ryan.kelley@santander.us"*

Sources: https://www.sec.gov/Archives/edgar/data/1104659/000114036126000997/ny20054630x5_ex10-4.htm and three other filings, 2024-08 → 2026-01.

**This is retrieved, not pattern-matched.** It is a real published address for a real verified person. **It is also the only one, and it must not be used to construct anyone else's** — that would be exactly the pattern-match the campaign forbids.

### 2. This creates a genuine conflict between the campaign and `levels.json`, and I am not resolving it

The campaign says: **"No constructed email addresses — LinkedIn or nothing."**

`levels.json` `compliance.fatal_rules` says the opposite about the channel:

> *"Never treat LinkedIn silence as signal. LinkedIn DMs are often the MOST restricted channel at a bank (WORM archiving via Smarsh / Global Relay / Theta Lake). **Use LinkedIn to IDENTIFY, use corporate email to REACH.**"*

And its `compliance._finding`: corporate email is the **safe** channel *for the recipient* — already captured and archived under FINRA 3110(b)(4) and SEC 17a-4, and a reply to a student is not a retail communication under FINRA 2210.

**Both rules are in force and they point opposite ways.** The campaign's rule exists to stop fabricated addresses; the level model's exists because LinkedIn DMs at a bank often go to a compliance queue rather than a person. **They are compatible only in the narrow case of a retrieved address — which is now exactly what we have for one person.** That is Kenneth's call, not mine, and it is worth making deliberately rather than by default.

---

## Proposed contact files — NOT written

Per instruction, I wrote no contact files. These are proposals. All would be `entry: sourced`, `network: s-and-t`, `channel: linkedin` (or `unspecified` pending the decision above), `first_touch: ""`, `pirate_overlap: false` unless noted.

**Propose now (6):**

1. `areas/network/contacts/gareth-davies.md` — ED, Structured Finance & Advisory · CRD 6657747 · `tier: vp` · `priority: high`
2. `areas/network/contacts/molly-deale-kramer.md` — ED · CRD 6811035 · `tier: vp` · `priority: high`
3. `areas/network/contacts/richard-zobkiw.md` — ED · CRD 5769983 · `tier: vp` · `priority: high`
4. `areas/network/contacts/bryan-carlson.md` — MD, Head of M&A · CRD 5218572 · `tier: md` · `priority: medium` · **`pirate_overlap: true`**
5. `areas/network/contacts/prescott-johnson.md` — MD, Head of US Power & Renewables · CRD 5805535 · `tier: md` · `priority: medium` · **`pirate_overlap: true`**
6. `areas/network/contacts/robert-torres.md` — ED (senior) · CRD 2760602 · `tier: vp` · `priority: medium`

**Hold (do not create yet):** Winston (wrong function) · Billa (SF) · Sefanov / Geller / Wiele / Rubin / Kelley / Bernstein / Brett / Cohen / Lipkind / Moneypenny / Santangelo / Stabinsky (MD band, `pirate`'s route) · Davidov / Decker / Rollins (off-geography) · Hermer (**barred**) · Abrahams (out of scope).

**Queue-depth note.** The Santander campaign already has **three drafts written and zero sent** (Bracco 09-18, McNeilly 09-22, Bradley 09-25), against a standing lane total of 23 unsent. **Six new contact files is not six new sends.** Adding names while the outbox does not move makes the inventory problem worse, not the network better — and the campaign's own conclusion stands: *the fastest reply Kenneth gets this month is from Bracco, who already took his call.*

---

## Closed doors — do not re-walk

| Surface | Result |
|---|---|
| `santandercib.com/about-us/our-team` | **HTTP 403.** Now confirmed **three times** (plain fetch ×2, WebFetch ×1). Interactive browser only. |
| FINRA firm-roster enumeration, CRD 150696 | **Impossible.** Name-keyed search only. **Verification of a named person works perfectly and is the backbone of this brief.** |
| SEC EDGAR | ✅ **OPEN and high-yield** — see the correction above. 9 of 26 names came from here. |
| `events.lsta.org` | 404 on all fetches (bot block, not a dead site). |
| `mobile.imn.org` | DNS does not resolve. |
| `abseast.com/speakers-2025` · Infocast current-year pages · `ny-best.org` (403) | No qualifying names. |
| `hbsclubhouston.com` Santangelo 2024 bio PDF | **HTTP 402 Payment Required** — a paywall artifact. Still the best unopened door for Santangelo's *current* Santander title. |
| GlobalCapital | Partial paywall. Titles for Geller/Cohen/Moneypenny came back as structured rendering, **not verbatim quotes** — one degree softer than the eFC verbatims. |
| IFR · Bloomberg · Reuters · PE Hub · Axios Pro Rata · Financial News · businesswire · prnewswire | Hard paywalls or nothing. **No Santander US CIB coverage-hire announcement exists on the wires.** |
| Santander CIB press room · NY Branch page · International Banking Conference roster | Retrieved. **Name only David Hermer** (press room) or **zero Santander US bankers** (conference). |
| Conference rosters — NAREIT · G2E · ALIS · SFVegas · Opal · RE+ · DealCatalyst · Debtwire · NYU IHIF · ACORE · healthcare & TMT banking conferences | **Zero.** NY sector-coverage bankers do not work the conference circuit; energy/structured-finance bankers do, heavily. |
| University finance-club event pages · webinars · podcasts | **Complete zero across every query.** |

---

## What the next pass should do, in order

1. **Work the three zero groups and Real Estate** — Consumer & Retail, Financial Institutions, Healthcare, plus the live NY Real Estate VP req with no name against it. Those are the actual gaps.
2. **Extend the EDGAR sweep.** Mine ran 2024-06-01 → 2026-09-17 on eight form types and ~143 exhibit files. Push the window back to **2023-08-01** (when Hermer arrived) and add `FWP`, `424B3`, `S-4` and **M&A merger-proxy fairness-opinion exhibits** — an M&A fairness opinion is signed by the *coverage* team, which is the one EDGAR document class that would reach the sector bankers signature blocks otherwise miss.
3. **Resolve Sundararajan.** A printed ED in ECM who is absent from BrokerCheck is either a departure or a name-spelling miss. Cheap to settle, and he would rank Tier 1.
4. **Do not re-walk the press or the wires.** Structurally empty — they cover MDs and aggregates only. The VP/ED rung is not in the press, and that is the load-bearing finding of this run.

---

## Method + honesty notes

- **Every one of the 26 verified names was checked individually against `api.brokercheck.finra.org/search/individual?query=<name>` and filtered on `firm_id == "150696"`**, then the top targets re-queried at `/search/individual/<CRD>` for branch address, registration begin date and disclosure flag. All are `bcScope: Active` with **no disclosures**.
- **No LinkedIn page was fetched, at any point, by me or by either sweep.** Two names (Davidov, Stabinsky) have LinkedIn-only titles and are labelled UNVERIFIED. Stabinsky's *employment* was upgraded to verified by FINRA; his *title* was not.
- **No email address was constructed.** One was retrieved from an SEC filing and is reported as such.
- **No class year, degree, tenure or title is asserted beyond what a retrieved source prints.** Where a group is an inference from signed product rather than a printed title, the row says so.
- **My first EDGAR extraction pass was wrong** — the regex ran past the Santander signature block into co-underwriters' blocks and produced ~30 false attributions (a Goldman VP, a Deutsche MD, a Wells Fargo MD, all briefly credited to Santander). Every name in this brief was re-derived with the block boundary enforced and then eyeballed against the raw text. **That error is worth recording because it is the natural failure mode of this surface** and the reason the surface got wrongly written off as empty.
