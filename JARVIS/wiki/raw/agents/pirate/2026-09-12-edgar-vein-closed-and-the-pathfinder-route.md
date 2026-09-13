# pirate — 2026-09-12 — the EDGAR vein closed, and the desk trek found a route that isn't an internal email

**Mode:** source + draft.
**Lane:** Hall Street Fund alumni relations.
**Sends:** zero. Kenneth sends every draft. No LinkedIn automation, no scraping, no logged-in session.

---

## The stop rule, third run, both forms

| Test | Result |
|---|---|
| `grep -c 'status:[ ]se[n]t' pipeline.md` | **0** |
| `awk -F'\|' '{print $6}' pipeline.md \| sort \| uniq -c` | **44 `drafted` · 33 `sourced` · 0 `sent`** |

The pattern is written as a character class so the file cannot match its own record — that trap fired on
2026-09-11 and flipped the count from 0 to 1 on prose alone.

**The second test is the one that matters and it had never been run.** This file's statuses live in a
**table column**, not in a `status:` key. Every prior run reported `grep -c 'status: sent'` → 0, which is
true but vacuous: the file has never used that syntax anywhere. The column-form count is the real
instrument, and it agrees — **zero sent**.

**Judge lane stays closed. Nothing re-dated. BB, AE, AU and AP keep Wed 2026-09-09, in the past, unsent.**
Neither new draft is a judge ask.

---

## Counts

**2 verified · 3 unverified · 4 drafts (2 primaries + 2 follow-ups) · 5 corrections · 4 surfaces closed · 2 opened.**

---

## The two verified names, and why neither got a draft

| Name | Seat | Tie | Drafted? |
|---|---|---|---|
| **William P. Nicoletti '67** | Director + **Audit Committee Chairman**, Kestrel Heat LLC (GP of Star Group, L.P., NYSE: SGU). Retired MD, Parkman Whaling LLC, 15 Feb 2023. Formerly *"a senior officer and head of Energy Investment Banking for investment banks in New York City."* | **'67** printed in *Seton Hall Magazine*, Winter 2001 donor list. Independently corroborated: the FY2025 10-K prints his **age as 80** as of 2025-09-23 → born ~1945 → a 1967 degree at 22 closes exactly. Degree subject not published — not asserted. | **No** |
| **Vincent Della Volpe (~'64, DERIVED)** | Director, **Uranium Energy Corp** (NYSE American: UEC) since July 2007. 35+ years a money manager: **senior PM of pension funds at Honeywell**, **SVP of the YMCA Retirement Fund, New York**, energy and utility equity books, plus VC. | **B.A. Accounting AND M.B.A. Finance, both Seton Hall — PRINTED.** Year **derived and shown**: age 83 as of 2025-09-23 → born ~1942 → four-year B.A. ~1964. The M.B.A. year is not derivable and is not stated. | **No** |

**Both are retired from the desk, and the rows say that in the first clause.** They are logged because they
pass the gate. Drafting to an 80-year-old audit-committee chair and an 83-year-old ex-pension-PM to make the
draft count look better is padding, and the file's own standard forbids it.

---

## The finding: the EDGAR full-text vein is mined out

`efts.sec.gov` full-text search, literal phrase **"Seton Hall University"**, across **485BPOS · 497 ·
N-CSR · N-CSRS · 485APOS · N-2 · POS 8C · S-1 · 424B4 · 10-K**, filed **2019-01-01 → 2026-09-12**:

- **562 filings fetched and parsed**
- **185 unique Seton Hall biography sentences extracted**
- **Every markets-seat name except two was already in the CRM** — Cummings, Lithgow, Salzillo, Donelan,
  Michael Gonnella, John Gonnella, Shaun Nicholson, Disbrow, James M. Murphy, Mak, Gerges, Lencki, Ferguson.

**Ruling: mined out, same as the wirehouse-ADV vein on 2026-09-11. Do not re-walk it.**

What survives is a **different query against the same surface**: the vein has only ever been worked on the
*school* name. It has never been worked on **firm names** — enumerating the SHU-dense advisers already found
(SLC Management, PGIM Quantitative Solutions, Segall Bryant & Hamill / CI SBH) for the *colleagues* of
alumni already banked.

**Two of the highest-volume automated veins this lane ever had are now both closed.** The honest consequence
is on the record in `events.md`: this lane should stop expecting large net-new batches and start expecting
two-to-four well-matched names a run.

---

## The trap that was available and was refused

`Matthew Salzillo` (Managing Director and Portfolio Manager, **SLC Management**, fixed income) has been
blocked on one field — the class year — for several runs. The 43-issue *Seton Hall Magazine* sweep returned
exactly one hit on that surname:

> *"**Michael Salzillo '02**, of Summit, N.J., was promoted to assistant vice president at **Coyne Public
> Relations**."* — Fall 2010 class notes.

**Different first name, different industry, different firm.** Under pressure to close a blocked field,
*"Salzillo '02, Summit NJ"* is close enough to be tempting. It is not close enough. The row stays blocked,
and the refusal is written into `unverified.md` so no future run reaches for it. Second recorded instance
after the Aidan Charles Kelly refusal on 2026-09-10.

**A second, thinner close was also refused:** deriving his year from *"joined SLC in 2004, no prior employer
printed."* His bio carries an **undated Rutgers M.B.A.** between the degree and the desk, so the arithmetic
chain is open at both ends. A derived year needs a closed chain — Muscara's printed birth year, Nicoletti's
printed age. This one isn't.

---

## Draft BK is the first Pathfinder-routed ask, and it routes *around* the AU amendment rather than reversing it

The 2026-09-11 run found the institutional door for the desk trek — **Seton Hall's Pathfinder Job Shadowing
Program** — and correctly declined to draft, because the obvious next move was a sixth internal email to
Advancement and the AU amendment forbids that. **That reasoning is not reversed here.**

**Draft BK is alumni-facing, not internal.** It asks **Alessio Muscara** (BlackRock, Princeton NJ — the only
BlackRock seat this CRM has ever verified) whether *he* would host two analysts for a half day through a
program Seton Hall already runs and alumni already opt into. Kenneth does not need Advancement's permission
to ask an alumnus a question.

**This also fixes the format's actual problem.** The desk trek has been unbooked since 2026-08-06 because
the ask is expensive — fifteen students on a live floor, absorbed by a cold alum for nothing.
**Pathfinder inverts the cost: two students, half a day, university-administered.**

What BK deliberately does **not** do: it does not name the prior Hall Street Fund member who shadowed at that
exact BlackRock office. That fact exists but traces only to a LinkedIn profile, and this file does not put an
unverifiable claim about a named third party into a cold note to their employer's colleague. The "why them"
carries on the seat (ADV supplement, 22 Jan 2026) and the program (shu.edu), both verified.

---

## The four drafts — all LinkedIn, all counted with a real `len()`

| ID | Person | Ask | Chars | Send | Follow-up trigger |
|---|---|---|---|---|---|
| **BJ** | Juan Sebastian Agudelo '07, Core Spaces | 30-min Zoom, cold first touch | **296 / 300** | Wed 2026-10-01 | no reply by Wed 10-22 → BJ2 |
| **BJ2** | — | one follow-up, then stop | **251 / 300** | Wed 2026-10-22 | no reply by Wed 11-12 → `quiet`, spring |
| **BK** | Alessio Muscara, BlackRock Princeton | Pathfinder half-day desk visit, Zoom fallback | **288 / 300** | Wed 2026-10-15 | no reply by Wed 11-05 → BK2 |
| **BK2** | — | one follow-up, then stop | **243 / 300** | Wed 2026-11-05 | no reply by Wed 11-26 → `quiet`, spring |

**BK first came in at 316 and was trimmed through two rejected variants (309, 311) before landing at 288.**
The count is a `len()` call, not an assertion — the 2026-09-11 run caught a draft sitting at exactly 300
because that count had never really been run.

**Why Agudelo is a real "why them" and not flattery:** he is **Managing Director, Institutional Capital
Raising** after Bridge Investment Group and PGIM Private Alternatives. He spends his working life on the
receiving end of an investment case — the exact activity the fund's analysts perform, and the one part of it
no student has seen from the other side of the table.

---

## Constraints honoured in every line of copy

- **No AUM figure.** The $155,000 (the fund's own site, HSF as the *research arm* of the SMIF) vs $630,000
  (SHU's 2025-26 Stillman page, the SMIF) conflict is unresolved and both numbers are Seton Hall's own. Both
  drafts use the **Regents-governance line** instead: *S&P 500-benchmarked, invested out of the endowment,
  reported to the Board of Regents twice a year.* It is the better sentence regardless.
- **No terminal count.** 12 vs 14 contested. Copy says "thirty-seat trading room" or nothing.
- **No analyst headcount.** Retired 2026-08-19 — and **independently re-confirmed unreachable this run**:
  the fund's blog does carry a `/staff/` path, it 404s live, and its single Wayback capture (2025-04-10) is
  also a 404. The roster page has never existed in retrievable form.
- **No sixth internal email.**
- **No class year in any message body**, including the verified ones.

---

## Surfaces

**CLOSED**

1. **SEC EDGAR full-text search on "Seton Hall University"** — ten form types, 2019→present, 562 filings. Mined out.
2. **`shu.edu/career-center/news/`** — enumerated to **97 unique slugs** (Wayback CDX + live index), every
   finance-adjacent article fetched. **Markets yield: zero.** The only class years it prints are Ashley
   Turner '18 (CNBC, social media) and Jakovcic '09 / Sumereau '21 (Fusion Health, healthcare software).
   The surface is real; it is the wrong surface.
3. **`hallstreetfund.club`** — dead. Connection refused on both schemes, zero Wayback captures. Not a source.
4. **`blogs.shu.edu/hallstreetfund/staff/`** — 404 live *and* 404 in its only archived capture.

**OPENED, not closed**

1. **`blogs.shu.edu/stillmanexchange/tag/alumni/`** — the alumni tag on **the publication Kenneth writes
   for**. Cloudflare 403 on curl with full browser headers *and* 403 on WebFetch; the Internet Archive was
   returning **503 Temporarily Offline** through the back half of the run, so the usual workaround did not
   exist. **This is a one-minute logged-out browser job for Kenneth and should not cost another agent run.**
2. **Security Traders Association national conference speaker archive** (`securitytraders.org/all-conferences/`).
   STANY is already in the file; the national STA lists are not. Markets-native, prints seats, and sits in the
   under-asked exchange/market-structure tier.
3. Two magazine issues (**Spring 2020, Fall 2023**) failed to download in the same Wayback outage. Fall 2023
   is the most recent issue in the set and therefore the likeliest to carry a recent-graduate class note.

---

## Mechanic worth keeping

**The 43-issue *Seton Hall Magazine* PDF archive is this lane's best class-year instrument, and it is cheap.**
Wayback CDX over `blogs.shu.edu/magazine/files/*` returns the whole set; `pdftotext` reads them; a surname
sweep across all 43 costs one pass. It closed **Nicoletti '67** and **Herbst '85** this run — and it correctly
returned **nothing** for Salzillo, Nashed, John Gonnella, Disbrow, Familetti and Lencki, which is itself
signal: a clean miss means the year is not in the magazines and the next run should search a different
document family, not the same one harder.

Pairs with the 2026-09-11 rule: **when a row blocks on "where is he now," search the person; when it blocks
on "what year," search the document.**

---

## Corrections logged (each names its filing)

1. **Shaun Nicholson** — *"began his investment career in 2002"* (Columbia Funds VST II, 485BPOS 2026-04-27)
   is **consistent** with the Fall 2005 magazine hit *"Shaun Nicholson '00"*. **NOT promoted** — a
   career-start date is not a graduation date and the 2026-08-19 ruling stands. Separately, his firm is now
   printed as **"Segall Bryant & Hamill, LLC, d/b/a CI SBH Asset Management."**
2. **Michael Gonnella '02** — **CFO of Pershing Square Holdco, L.P. since September 2024** and a **Rutgers
   M.Acc. in Taxation** (Pershing Square Inc. 424B4, 2026-04-30). Seat now current as of April 2026.
3. **Rory Cummings, CFA '05** — re-confirmed **Managing Director** and Portfolio Manager, PGIM QS Multi-Asset
   (2026-04-16, two filings). Older filings in the same family say "Principal"; PGIM published both. His
   row's "seat dated 10 November" note is superseded.
4. **Michael P. Donelan, CFA '88** — gains a prior seat, **Principal Investment Officer, New York State
   Insurance Fund** (ETF Series Solutions, 2024-11-26). Draft AX unaffected.
5. **Peter J. Lencki** — seat re-confirmed a tenth time and **the class year is still the blocked field**.
   Standing instruction added: stop re-verifying the seat; it is not what's blocking.

---

## Not closed, and honestly so

- **John Rohe** (Jefferies, fund predecessor in Kenneth's exact seat) — **still doubly blocked.** No printed
  class year exists anywhere public, and every fact about him still traces to a LinkedIn profile and a
  ZoomInfo aggregator page. The magazine sweep returned nothing. Not drafted.
- **Cheryl Glory** (Morgan Stanley MD) — the magazine sweep's only "Glory" hit was the title of a novel by an
  unrelated alumnus. Blocked on degree + year as before.

---

## Long-horizon observation (not a draft, not an ask)

Several firms touched this run run exactly the kind of operational-AI problems Auctus solves. Noting it and
stopping, per the separation rule. The fund relationship is the fund's.
