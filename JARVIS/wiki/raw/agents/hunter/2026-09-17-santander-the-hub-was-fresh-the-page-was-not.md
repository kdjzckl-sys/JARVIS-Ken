---
agent: hunter
date: 2026-09-17
mode: scan
subject: Santander US CIB Sophomore Summer Analyst Program — programme-half verification
role_file: areas/career/roles/santander-cib-sophomore-summer-analyst.md
tags: [hunter, career, santander, sophomore, summer-2027, stale-page, verification]
---

# Santander CIB Sophomore — the hub was fresh, the programme page was not

**The headline: the programme IS running for Summer 2027, the window IS stated first-party, and
the requisition is NOT up yet.** Nothing here is dead. Nothing here is applyable today either.

Four of Santander's five US CIB programme pages were last edited **2025-11-12** and every one of
them still serves **last cycle's** application window. The **Future Talents hub page** was edited
**2026-09-09** and carries **this** cycle's. Same domain, two stores of the same state, one never
refreshed. The hub wins, and it says:

> **Corporate & Investment Banking Sophomore Summer Analyst Program**
> **Application date: September 2026 — October 2026**

---

## 1. Is there a live posting for Kenneth's cycle (Summer 2027)?

**No — verified absent, and "absent" here means "not yet posted," not "closed."** `verified`

Three surfaces checked 2026-09-17:

| Surface | Query | Result |
|---|---|---|
| Workday CXS API (tenant `santander`, site `SantanderCareers`, **1,070 reqs**) | `"Sophomore"` | **total 0** |
| same | `"2027"` | **total 0** |
| same | `"Summer Analyst"` | 1 hit — unrelated Dallas model-development associate |
| same, US-filtered | `"Intern"` | 74 hits, **no campus programme among them** |
| Workday job detail | `Req1531782` (2027 Markets S&T SA), `Req1510465` (2027 IB SA – LA) | **HTTP 404 both** |
| santandercareers.com | `/en/search-jobs/sophomore` | **zero job titles** |
| santandercareers.com | `/en/search-jobs/summer analyst` | 8 hits, all full-time analyst roles |

There is no separate campus Workday tenant either — `SantanderCampus`, `SantanderUS`, `Campus`
all return 404 against the CXS endpoint. So the absence is not a "we looked in the wrong place."

**Source:** `https://santander.wd3.myworkdayjobs.com/wday/cxs/santander/SantanderCareers/jobs` ·
`https://www.santandercareers.com/en/search-jobs/sophomore`

**Note the caller's warning was right and then some.** The santander.com programme landing page
does publish a stale eligibility/date block — but the stale field is the *date*, not the grad
window; the detail page publishes **no eligibility text at all**. See §3.

---

## 2. Exact open date and deadline

**Stated at MONTH granularity. No day-level date is published anywhere.** `verified`

**Live, first-party, Future Talents hub, US block, `modifyDate: 2026-09-09T15:07:23Z`:**

```
Corporate & Investment Banking Sophomore Summer Analyst Program
Application date: September 2026 - October 2026
```
`https://www.santander.com/en/careers/where-you-want-to-create-an-impact/santander-future-talent`

**Stale, first-party, programme detail page, `modifyDate: 2025-11-12T13:54:22Z`:**

```
Application date: September 29, 2025 - October 10, 2025
```
`.../santander-future-talent/us-corporate-investment-banking-sophomore-summer-analyst-program`

### The stale-page pattern is systemic, not a one-off

Every US CIB programme detail page carries the same November-2025 timestamp and the same
expired window:

| Page | `modifyDate` | Published window |
|---|---|---|
| Sophomore Summer Analyst | 2025-11-12T13:54:22Z | Sep 29 – Oct 10, **2025** |
| Summer Analyst (junior) | 2025-11-12T13:57:36Z | Jan 4 – Mar 13, **2026** |
| Summer Associate (MBA) | 2025-11-12T13:59:36Z | Sep 22 – Dec 1, **2025** |
| Corporate Internship | 2025-11-12T13:29:29Z | Aug 2025 – Feb 28, **2026** |

Meanwhile the hub's current US cards read: Corporate Internship **Aug 2026 – Feb 2027** · CIB
Summer **Associate** **Sep 2026 – Dec 2026** · CIB **Sophomore** **Sep 2026 – Oct 2026** · CIB
**Summer Analyst** (junior) **Jan 2027 – Mar 2027**. Internally coherent, all forward-looking.

### The tracker-defect discipline, applied

- **A "posted on" date is not a deadline.** Not used as one.
- **A month is not a day.** `opens`/`closes` left **blank** in the role file. Writing 2026-09-28
  would be inventing precision the source does not carry.
- **A closed posting can be a recurring programme that merely recurred.** That is exactly what
  the 404s on Req1531782/Req1510465 are — last cycle's reqs retired, this cycle's not yet cut.
  They are **not** evidence the programme was cancelled, and the hub proves it wasn't.
- **The prior window is the shape, not the number.** Last cycle ran a hard **~2-week window
  opening in the final week of September**. Planning shape: expect the req late September,
  closing early-to-mid October. **`estimated`, and it stays labelled that way.**
- **Bot gates / render walls encountered:** all `santander.wd3.myworkdayjobs.com` *human-facing*
  req pages are JS-rendered and return empty to a fetcher — which is why the CXS JSON API was
  used instead, and why the API's `total 0` is the load-bearing evidence rather than a blank page.

**Operationally: check daily from 2026-09-21.** A monthly cadence misses a two-week window
outright. `revisit` held at 2026-09-21 in the role file.

---

## 3. GPA, class year, location, groups, pay, conversion

**Almost none of this is published on a live Santander page.** `not published`

The detail page publishes exactly four things: New York office · week-long immersive training
before joining groups · mentorship, leadership speaker series, networking, volunteer events ·
mid- and end-of-summer evaluation. **No eligibility block. No GPA. No pay. No apply link. No
group list. No conversion language.**

| Field | Status |
|---|---|
| **GPA floor** | **Not published live.** `3.5 cumulative` appears in .edu reposts of **prior-cycle** req text. Prior-cycle context, not this cycle's rule. `inferred` |
| **Class year / grad date** | **Not published.** `stated: none`. The word "Sophomore" is in the **title only** — and this board has been burned before by scoring a title word as an eligibility rule. `unknown` |
| **Location** | **New York** (Madison Ave). `verified` — detail page + hub |
| **Groups** | **Investment Banking Division only** for the sophomore programme. The **junior** programme spans IB, Corporate Banking, **Markets (Sales & Trading)** and Global Transaction Banking. `verified` — hub card copy |
| **Pay** | **Not published.** `$52.88/hr` circulates via aggregators off a prior-cycle req. `inferred`, prior cycle |
| **Conversion to the junior SA class** | **Not published anywhere.** No return-offer or priority-consideration language on any live Santander page. `unknown` — do not assume it converts |

### The cross-programme date bleed — the trap on this employer

Search summarizers repeatedly merge the two programmes and report *"grad Dec 2026 – May 2027,
applications Jan 2027 – Mar 2027"* for the **sophomore** programme. That is the **junior CIB
Summer Analyst Program**. The tell is self-evident once stated: **a December-2026-to-May-2027
graduation date on a programme called "Sophomore" is a contradiction.** On the hub they are two
separate cards with two separate windows. Do not let this land in an outreach message.

### The more valuable finding on that hub page

| Summer | Kenneth's year | Santander programme | Window (hub-stated) |
|---|---|---|---|
| **2027** | after sophomore | CIB **Sophomore** Summer Analyst — IB Division, NY | **Sep 2026 – Oct 2026 — live now** |
| **2028** | after junior | CIB Summer Analyst — IB / Corp Bkg / **Markets (S&T)** / GTB | **Jan 2027 – Mar 2027** |

**The second row is his penultimate-summer flagship cycle, it includes the S&T desk, and it
opens in about fifteen weeks.** It is not yet a file on this board. That is a gap worth closing
before January, and it is the row that actually serves the compass.

---

## 4. Target schools / Seton Hall

**No published target-school list. No public evidence of a Seton Hall relationship.**
`verified` (absence on Santander's side) / `unknown` (SHU Handshake)

- Nothing on santander.com, santandercareers.com or santandercib.com names a school, a campus
  schedule or a university partner for CIB. Four first-party surfaces read.
- **Seton Hall:** SHU's own Spring 2025 career-expo recap names **Deloitte, JPMorgan Chase, PwC,
  KPMG, EY** — **not Santander**. No Santander–SHU event, employer page or Hall Street Fund tie
  surfaced anywhere public.
  `https://www.shu.edu/career-center/news/exploring-pathways-seton-hall-spring-2025-career-expos.html`
- **This is "no public evidence," not "verified no."** SHU Handshake sits behind PirateNet and
  was not accessed. **That is the one surface a Santander posting could hide on, and it is a
  60-second check Kenneth can run himself:** search "Santander" inside SHU Handshake.
- **The most-cited "Santander recruits here" artifact does not say that.** Bentley's CareerEdge
  post states in its own words that the posting *"wasn't posted by the employer on Handshake —
  one of our career coaches found it"*, and links out to Simplify. That is a coach-sourced repost
  of a public req. Several other .edu listings (Harvard FAS, Kelley, MIT, Cornell, UCLA, Duke,
  USF, Pepperdine — most now 410/404) are auto-ingesting boards with the same mechanism.
- **Three info-session pages (Villanova, Lafayette, U. Michigan) all carry the identical date,
  2025-01-22.** `inferred`: one virtual employer session syndicated through Handshake to many
  schools, not a campus visit. All three pages 410/403 — could not confirm attendee scoping.
- **The apply path is open online, not school-gated.** `verified` for the path, `inferred` for
  non-gating. Public Workday reqs, broad syndication, RippleMatch Campus Forward awards 2023–25,
  Handshake Early Talent Award 2023.

**Read this as good news.** The binding constraints are the **GPA screen** and a **two-week
calendar window** — not the name on the degree. A non-target applicant is not structurally
excluded here the way he would be at a bank running a closed campus list.

---

## 5. Diversity / early-insight feeder

**None in the US.** `verified` on Santander's own surfaces / `inferred` on the partner orgs'

- No insight day, Discovery Day, Explore programme or early-insight event on any first-party US
  Santander page. Four pages read, including `santandercareers.com/early-talent`.
- Santander is **not** named as a corporate partner by SEO, Girls Who Invest, MLT, Forté,
  Jumpstart, Out for Undergrad, ALPFA, Prospanica, NABA or Toigo. **Caveat honestly:** three of
  those rosters render client-side, so the negative is inferred on their side. What is *verified*
  is the more telling half — **Santander's own early-talent page names none of them either.**
- **The UK has what the US does not:** a CIB Spring Insight Week and a Female Insight Programme
  that fast-tracks past initial screening. **UK-scoped, third-party sourced. Do not read across.**
- **The sophomore programme is not a diversity programme.** No diversity framing on the page; the
  prior-cycle req carried only boilerplate DE&I support language.
- **Santander Universities is philanthropy, not a pipeline.** $13M to 30+ US colleges for 2025–26.
  The fullest partner write-up available (Mount Saint Vincent) describes internships **at local
  businesses, not at Santander**, plus field trips, a pitch contest and scholarships — it
  explicitly does not include Santander recruiting. Seton Hall is not a named recipient.

### One adjacent find worth a separate look — not a job

**Santander Open Scholarships** — up to **$20,000**, US citizens/eligible non-citizens at **any
accredited 2- or 4-year US institution** (so Seton Hall's non-partner status does not block it),
open to rising sophomores. Merit **and** financial need. The 2025 window ran **Aug 1 – Dec 1,
2025**; a second window was announced as "opens in 2026" with **no date published**. The live
portal (`app.santanderopenacademy.com/en/program/open-scholarships`) is a client-rendered SPA and
returned no content to a fetcher — **inconclusive, per the standing rule that a render wall is not
evidence a thing is closed.** Needs one look in a real browser. `unknown`
`https://www.santanderus.com/news_press_article/santander-us-launches-new-scholarship-initiative-to-expand-access-to-higher-education-nationwide/`

---

## 6. Application quirks — answered, and the answer is "there aren't any"

**First-party, verified** (`https://www.santandercareers.com/how-to-apply`): the entire process is
**online application → phone screen → interviews**, and *"Applications usually take about ten to
fifteen minutes to complete."*

**No HireVue. No recorded video. No timed assessment — no Suited, no Pymetrics, no HackerRank. No
essay bank. No transcript requirement.** Not on the process page, and not in any of the four
complete requisition bodies recovered this pass. A ten-to-fifteen-minute application is
inconsistent with an essay-gated flow, which corroborates the absence rather than merely failing
to find one. **Resubmission / multi-application policy: not published** — though IB-NY, IB-LA,
IB-SF, Markets and Corporate Banking are each a *separate* requisition, so multi-applying is at
minimum mechanically possible. `verified` for the absence of assessments; `unknown` for
resubmission policy.

**This is a good finding for Kenneth specifically.** The thing that stops him applying is the
short-answer tax, and on this employer there isn't one. The cost is a Workday account and a resume
upload.

### The habit that matters more than the window

> **Santander posts requisitions before its own published window opens.**
> The **2027 junior IB Summer Analyst** req carried a published window of **January 4 – March 13,
> 2026**. Bentley's CareerEdge blogged the *live* posting on **2025-12-01** — about **five weeks
> early** — with the coach's own warning that *"it might not stay up long."*

So **"September 2026 – October 2026" is a hint, not a starting gun.** The monitoring changes
accordingly: `revisit` pulled in from **2026-09-21 → 2026-09-18**, and the poll is one
unauthenticated request that needs no browser and hits no render wall:

```
POST santander.wd3.myworkdayjobs.com/wday/cxs/santander/SantanderCareers/jobs
{"appliedFacets":{},"limit":20,"offset":0,"searchText":"Sophomore"}
```

**That single poll is the entire monitoring solution for this role.**

### One unconfirmed deadline — recorded, not trusted

A search snippet for the **2027 Markets (S&T)** req carried *"Applications must be submitted
directly in Workday by Monday, February 2nd at 5:00pm ET"* — which would mean the S&T lane closed
**~6 weeks before** santander.com's published March 13 date. **Snippet only. No retrievable page
carries the sentence; an exact-phrase search returned nothing.** `unverified`, **not boarded as a
date.** It earns its place here only as a warning: a Santander lane can shut well before the
published window ends.

## 6b. What the prior-cycle requisition said

The **2026** sophomore req (`Req1493623`) could **not** be recovered — archive.org returned
"Temporarily Offline" for the entire pass and every .edu mirror (Cornell, MIT, Harvard, Kelley) is
now 404/410. **That lane should be retried when the Internet Archive is back.**

The **2025** sophomore req was recovered in full from an aggregator mirror — verbatim Santander
boilerplate, aggregator host, so **`inferred`, prior cycle, not this cycle's rule**:

- *"An undergraduate student in a four-year program with an expected graduation date between
  either December 2026 or May 2027."*
- *"Cumulative GPA is 3.5 or above."*
- *"The base hourly pay range for this position is $52.88/hr."* · no relocation assistance.
- *"During our 10-week Sophomore Summer Internship Program, beginning in June 2025…"*
- **Coverage groups — the sophomore reqs publish this and the junior reqs don't:** *"Consumer &
  Retail, Industrials, Energy and Energy Transition, Equity Capital Markets, Financial
  Institutions, Financial Sponsors, Healthcare, Leveraged Finance, Technology, Media &
  Telecommunications, Mergers & Acquisitions, and Real Estate, Gaming & Lodging."*
- **Conversion: NOT PUBLISHED.** Two complete sophomore bodies and one complete junior body
  contain **no** return-offer, conversion or priority sentence. The nearest language is marketing
  — *"designed to get you on the right path to the next level."* **Unpublished, not denied** — and
  no packet or outreach line may imply the sophomore seat feeds the junior class.

**The class-year projection.** 2025 sophomore targeted Dec 2026 / May 2027 grads; the 2027 junior
req targets May/June 2028. The two programmes recruit the same class one year apart. **A Summer
2027 sophomore req should therefore target Dec 2028 / May–June 2029 — Kenneth's class exactly.**
`inferred` from two verified cycles. A strong pattern, still an inference; it does not enter a
packet as a quoted requirement.

---

## Referral path

**None in CRM.** 248 contact files searched for Santander. The only Iberian-bank adjacency is
`areas/network/contacts/christopher-hannon.md` — a fixed-income S&T MD at Roberts & Ryan whose
prior seats include **BBVA Securities**, not Santander. **That is not a Santander path and must
not be presented as one.**

**Nothing handed to extro this pass, deliberately.** There is no requisition, no named recruiter
on any public Santander page, and extro's queue is already deep in unsent drafts. When the req
posts and names a campus contact, that name goes to extro then — hunter does not draft outreach.

---

## What changed on the board

`areas/career/roles/santander-cib-sophomore-summer-analyst.md`

- `date_confidence`: **estimated → stated** (month granularity; `opens`/`closes` still blank)
- `lane`: **s-and-t → corp-dev** — the sophomore programme is IB Division only; S&T sits in the
  *junior* programme
- `score`: **62 → 66** — a stated live window is worth real points; capped below the 70 packet bar
  because there is no req, no apply URL and no class-year rule, so no packet is constructible
- `role`: dropped the "US" prefix to match the hub's verbatim title
- `source_urls`: hub page added as the primary source; Bentley and Huzzle correctly held in
  `lead_urls`
- `revisit`: **held at 2026-09-21**, with the note that the check must be **daily** from that date
- `queue_query.py --check`: **PASS**, 0 overdue revisits

## Log
- 2026-09-17 | verified 1 programme / packets 0 / submitted 0 | slug: santander-the-hub-was-fresh-the-page-was-not
