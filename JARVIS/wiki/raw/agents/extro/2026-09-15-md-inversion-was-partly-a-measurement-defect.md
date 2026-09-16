---
agent: extro
mode: campaign
date: 2026-09-15
network: s-and-t
people_count: 9
top_priority: Anselmo Reyes — Trading Analyst, U.S. Treasuries and Algorithmic Trading, AmeriVet Securities
---

# Daily networking pass — 2026-09-15

**9 sourced · 5 drafted · 7 `tier:` fields corrected · 4 blocked with dated reviews.**
Recruiting-weighted as instructed: all 9 are `s-and-t`. Pass tier split **analyst 5 /
associate 1 / vp 3 / md ZERO**, against a quota of "at least half junior-or-VP, `md`
capped at one."

Separate from the two goal-run passes already logged earlier today
(`juan-sebastian-agudelo`, `gail-friedberg-rottenstrich`); neither is re-credited here.

---

## 1. The headline finding: the MD inversion was partly a MEASUREMENT defect

The lane was handed to this pass as **77 `md` of 131 `s-and-t` files — 58.8%**, described
as a sourcing bias. The arithmetic was right. The diagnosis was not.

Re-reading the `role:` field on every `md`-tiered file found **six seats whose already-verified
title is a plain VP or SVP band**, carrying no Head-of, Chief, Partner, CIO or desk-head
component — the four things `contacts/README.md` actually defines the `md` tier by:

| File | Verified title (unchanged, re-read not re-fetched) | Was | Now |
|---|---|---|---|
| `mayank-saxena.md` | "Vice President - Hybrid Derivatives Trader (QIS)" | `md` | `vp` |
| `michael-chizmar.md` | "Vice President, Convertible Strategies" | `md` | `vp` |
| `reid-noch.md` | "Vice President, Sales & Trading — TD Securities" | `md` | `vp` |
| `toby-shea.md` | "Vice President, Global Project and Infrastructure Finance" | `md` | `vp` |
| `michael-distenfeld.md` | "Senior Vice-President, RMBS Sales & Trading" | `md` | `vp` |
| `paul-duffy.md` | "Trader and Senior Vice President" | `md` | `vp` |

Plus a seventh, worse case: **`amrita-tiwari.md`**, whose own `role:` field states in
writing that her employer's page **prints no title at all** ("Investment Analytics" is a
function, not a rank) — and which was nonetheless tiered `md`. Now `tier: ""`, untierable.

Deliberately **left as genuinely `md`**, because each carries a real Head-of or C-suite
component: `kimberly-russell` (VP **and Head of** Market Structure Strategy),
`phil-mackintosh` (**Chief Economist** and SVP), `shelly-brown` (EVP, **Chief Strategy
Officer**, also CEO of MIAX Futures).

**This is the README's sanctioned backfill, not a re-guess** — "backfill `tier:` only from
the title already verified in the file." No new source was fetched, no title was changed,
and each corrected file carries a dated in-file note stating what moved and why.

### The number, and its denominator

```
BEFORE   md 77 / 131 s-and-t                          = 58.8%
AFTER    md 70 / 140 s-and-t (incl. entry: directed)  = 50.0%
AFTER    md 62 / 130 sourced only                     = 47.7%
AFTER    md 62 / 115 TIERABLE sourced files           = 53.9%
```

**Seven of the nine points came from re-reading disk. Two came from sourcing nine people
and taking zero MDs.** The reusable form of that: *before treating a distribution as
evidence of bad intake, re-derive it from the raw field — a rollup can be wrong in the
derivation step, not just the collection step.* This is `les-00008` ("the aggregate is a
separate failure point from the per-record fields") extended one level down: here the
per-record field was **also** wrong, in a way six weeks of passes read straight past
because `tier:` was present and well-formed.

### The parser hazard — the most reusable claim in this brief

Writing the untierable case as a bare key with no value:

```yaml
tier:
entry: sourced
```

...means a reader using `^tier:\s*(.*)$` returns **`entry: sourced`** as the tier. `\s`
matches `\n`, so `\s*` walks off the end of the line and `(.*)` captures the *next* line.
The field looks empty to a human and returns a confident, wrong, non-empty string to a
parser.

Fixed here by writing `tier: ""` explicitly. **Any downstream parser that uses `\s*`
after a key name has this bug for every empty-valued field in the CRM — `/network`
included**, and the CRM currently has 76 files with an undated `next_touch` and 15 with
an empty `tier`, all of which are candidate trigger sites. The safe form is `[ \t]*`.

---

## 2. The open question: tail placement now lands first touches AFTER the window they exist to influence

The 09-14 finding (strict 14-days-clear spacing vs. an `s-and-t` calendar continuously
occupied 2026-11-03 → 2026-12-16) was **not resolved here, per instruction.** Tail
placement was used again. What it now costs, stated plainly:

- Last staged `s-and-t` send before this pass: **2027-01-20**.
- This pass's five drafts therefore land **2027-02-03, 2027-03-03, 2027-03-17,
  2027-03-31 and 2027-04-14**. The four blocked files review out to **2027-04-21**.
- **Summer 2028 S&T applications open ~early 2027.**

So a relationship opened on 2027-04-14 has its **first** touch land *after* the
application window it exists to influence. The lane's stated objective in
`contacts/README.md` — "when Kenneth's application hits the pile in early 2027, there are
people inside the firm who know him well enough to speak up for him unprompted" — is not
reachable from a cold first contact sent in April 2027.

**Under tail placement the recruiting lane can no longer serve its own deadline.** On
09-14 this was a scheduling annoyance; one pass later it is a structural contradiction
between the spacing rule and the purpose of the lane.

**This is Kenneth's call and is deliberately left open.** The three exits are all his:
relax spacing for `s-and-t` specifically (18 faculty at one institution and 140 strangers
across ~100 firms do not carry the same campaign-signature risk), cut the sourcing rate to
the send rate, or start sending — which collapses the calendar by itself. Extro does not
pick one.

---

## 3. An undocumented third entry path is live on disk

`state.md` reported `contacts_total: 222`. Disk held **232** before this pass wrote
anything. The gap: an **unlogged `bin/network/sheet_sync.py` run imported 10 JPMorgan
targets from `S&T Networking.xlsx` on 2026-09-15**, under `entry: directed` /
`source: kenneth-sheet`.

`contacts/README.md` describes **exactly two entry paths** — `sourced` (five-field gate,
retrieved URL required) and `known` (three fields, source is Kenneth). **`directed` is
neither**, and nothing documents what gate it clears.

Four things about that batch worth carrying:

1. **It is 8 `md` + 2 `vp`, all at one house.** It alone moved the lane's MD share
   materially in the wrong direction while the rest of the system was working to reduce it.
2. **It puts 10 people at JPMorgan**, and the **one-door-per-house** rule has no recorded
   send order for any of them.
3. **`micheal-brown.md`** carries a constructed `email_pattern: micheal.brown@jpmorgan.com`
   *and* `gmail_draft_at: 2026-09-15`. The discipline held — it is labelled a HYPOTHESIS and
   never promoted to `email:`, and the file flags that the spelling is probably wrong — but
   **drafts were materialised against a guessed address.**
4. **`andrea-t.md` has no surname.** It cannot pass any gate and should not be counted as a
   contact.

Nothing in that batch was edited. Whether `directed` becomes a documented third gate or
those files get reworked is Kenneth's decision, not extro's.

This is the **second occurrence** of `les-00012` — a run that writes records without
updating the counter makes every downstream "N + delta" wrong, and only a write-time
re-count of the directory catches it.

---

## 4. This is a send problem, not a draft problem

Re-derived from disk at write time:

| | |
|---|---|
| Overdue (`next_touch` ≤ today) | **40** |
| ...of which blocked | **1** (`hannah-figueroa`, insufficient-public-record) |
| ...**unblocked and actionable** | **39** |
| ...of the 39, how many already carry a written `## Draft` | **39. All of them.** |
| Files with a non-empty `first_touch:` | **0 of 241** |
| Passes to date | **51** |

**Every one of the 39 is a first touch, not a follow-up.** That makes the "re-engage
anyone past their cadence" half of a daily pass *structurally impossible* — there is
nothing to follow up on, because nothing has ever been sent.

Consequence for how this pass was run: all five drafts went to net-new sourced people, and
the four blocked contacts were left **deliberately undrafted**, each with the reason
recorded in its own file. Adding drafts to a 44-deep unsent queue is inventory, not
progress (`les-00003`, `les-00007`).

Second-order constraint behind it: **`channel_verified: none` on 45 of 140 `s-and-t`
files**, up from 26. None of this pass's nine has a retrieved personal URL — all resolve
by name search at send time, and **none was marked `verified` on the strength of a
search-result URL**, which is the distinction the gate actually turns on.

---

## Durable surface intelligence

**The single most budget-saving finding of the pass:**

> **University "young alumni / rising stars / under-30" award pages are the only reliable
> public surface for a printed JUNIOR title.**
>
> Firm team pages start at PM/MD and stop. University pages print titles only for donors
> and board members, who are senior by construction. The award page is the exception —
> it exists *specifically* to celebrate people 2–8 years out, it prints name + firm +
> exact title + graduation year together, and **it carries a date**, which is what the
> gate's field 3 actually needs.

`shreya-panisetty` came from exactly this shape (Rutgers Business School, published
**2026-03-16** — the freshest title evidence anywhere in the CRM). Next targets on the
same play: **Fordham Gabelli, St. John's Tobin, Villanova, NJIT.**

Best junior-tier *firm* surface found to date: **AmeriVet Securities `/about/our-team/`**
— 28 people from intern through Co-CEO, ranked titles, working individual bio pages with
education, FINRA licences and career path on each. Start there next time.

Two URL-shape traps worth keeping: **Royce bio URLs (`/people/<slug>`) 404 on a trailing
slash.** **Third Avenue's roster is `/thirdave-team` while bios are `/our-team/<slug>`;
`/our-team/` alone 404s.**

### Dead surfaces — do not re-spend

| Surface | Failure |
|---|---|
| `cfany.org/board-of-directors/` | **403.** All CFA Society NY governance closed to fetch. |
| `cohenandsteers.com/about-us/our-people/` | **403.** |
| `blogs.shu.edu/*` | **403 host-wide.** The Stillman Exchange is a genuinely good surface and is invisible to this toolchain — it needs a browser lane, not WebFetch. |
| LinkedIn profile fetch | **HTTP 999, always.** Snippets carry name+firm+title but a snippet is not a retrieved URL. |
| `academysecurities.com` | Publishes **no individual bio pages at all**; leadership page is 20 people, all Founder/Chief/MD/Head-of. |
| `nj.gov/treasury/doinvest` | **No staff directory.** Only civil-service job specs — titles without names. |
| `lordabbett.com` leadership | 200 OK, renders **zero names** (client-side JS). |
| `blaylockvan.com/team`, `cabreracapital.com/team/` | **404.** |
| `palisadecapital.com` team index | Unreachable at every path tried; individual `/people/<slug>` works only if the slug is already known. |
| The TRADE, "Rising Stars of Trading and Execution 2026" | Looked ideal, is not: 25 names, overwhelmingly EMEA, titles are bare "trader"/"dealer" with **no rank** → unmappable to a tier. |

### Gate rejections worth exactly one retry each

| Person | Seat claimed | Missing field |
|---|---|---|
| **Lauren Galan** | Seton Hall '20 — *"Global Market Associate at Goldman Sachs"* | **Field 3, current seat.** Title printed as of **November 2023**, un-reverifiable. Same ground as the 09-14 Zdorovtsov rejection. **Highest-value name surfaced all pass** — the only documented SHU alum on a Goldman Global Markets desk, publicly quoted saying she deliberately returns to campus for the Finance Networking Forum. A pre-warmed S&T contact *if* she is still in seat. |
| **Max Goddard** | Palisade Capital — *"Analyst, Convertible Securities"* | **Field 5, retrieved URL.** Would have been a clean mine-down onto `michael-chizmar`'s own convertibles desk, but his only indexed bio path **404s**. A search snippet is all that exists. |
| **Dhawal Mehta** | Goldman Sachs — *"Interest Rate Trader"* | **Tier.** Perfect seat, but "Trader" carries no rank and maps to no tier. One rank-bearing source would make him a first-choice entry. |

Also rank-ambiguous and excluded, recorded so no pass re-litigates them: Alexa Koike,
Franklin Maldonado, Obi Nwaigwe, Chris Hempstead, Andrew Oppenheimer, Alexandra Reisinger
(STANY roster); Royce's five bare-"Trader" desk seats; Sridivya Raghavan, Akshay Joshi,
Jordan Torres (AVP band).

---

## Roster — 9 sourced

| # | Name | Tier | Firm / seat (verbatim) | Status |
|---|---|---|---|---|
| 1 | **Anselmo Reyes** | `analyst` | AmeriVet Securities — *"Trading Analyst, U.S. Treasuries and Algorithmic Trading"* | Drafted, **2027-03-03** |
| 2 | **Emir Erkenkalkan** | `analyst` | Royce Investment Partners — *"Analyst"*, Small-Cap Quality Value Team | Drafted, **2027-03-17** |
| 3 | **Adam Dukoff** | `analyst` | Third Avenue Management — *"Research Analyst"*, Real Estate team | Drafted, **2027-03-31** |
| 4 | **Shreya Panisetty** | `analyst` | Citi ICG — *"ICG analyst NAM Fixed Income Credit"* | Drafted, **2027-04-14** |
| 5 | **Aisling Ryan** | `vp` | StoneX Group Inc — *"Director, Broker Dealer Sales"* | Drafted, **2027-02-03** |
| 6 | **William M. Collopy** | `analyst` | Royce Investment Partners — *"Analyst"* | **BLOCKED** `one-door-per-house` · review **2027-04-21** |
| 7 | **Ankit Srivastava** | `associate` | LoanCore Capital — *"Associate on the Structuring and Trading desk"* | **BLOCKED** `undated-source` · review **2026-12-08** |
| 8 | **Jason Wong** | `vp` | AmeriVet Securities — *"Vice President Municipal Sales"* | **BLOCKED** `one-door-per-house` · review **2027-04-07** |
| 9 | **Amy Elizabeth Reichard** | `vp` | Broadridge Financial Solutions — *"Vice President, N.A. Buyside Account Management"* | **BLOCKED** `campaign-signature` · review **2027-03-10** |

**All nine pass all five gate fields**, and **every one was independently re-fetched from
its first-party page** rather than trusted from the sourcing sweep. The four blocks are
downstream of the gate — a closed door, a same-board recipient circuit, an undated
source — not identity or seat doubt.

**Three clean MD-tier gate passes were declined** to hold the cap at zero: Patricia
Koetzner and Lisa Utasi (STANY roster), and **Gregory Faranello** — AmeriVet, *"Executive
Director Head of U.S. Rates"*, West Point, 25 years rates, ex-Credit Suisse / Merrill /
Goldman / RBC. He is the most senior **reachable** rates person found anywhere this pass
and is worth entering the moment MD share is under 25%.

### Drafts — 5, all character counts `len()`-derived from the literal string

| Person | Channel | Chars | Send | Hook expiry |
|---|---|---|---|---|
| Aisling Ryan | LinkedIn note (name search) | **244** | 2027-02-03 | NONE |
| Anselmo Reyes | LinkedIn note (name search) | **286** | 2027-03-03 | NONE — but "two years out" must become "three" if it slips past 2027-06 |
| Emir Erkenkalkan | LinkedIn note (name search) | **268** | 2027-03-17 | NONE |
| Adam Dukoff | LinkedIn note (name search) | **280** | 2027-03-31 | NONE |
| Shreya Panisetty | LinkedIn note (name search) | **263** | 2027-04-14 | **SOFT — 2027-06** |

Each carries a written follow-up trigger in the same file, a five-week window, and an
explicit stop after one follow-up. Two carry send prerequisites that are not scheduling:
**Erkenkalkan's surname spelling is contested on Royce's own site** (heading renders
"Erkrenkalkan", body renders "Erkenkalkan") and must be confirmed before send — the same
failure mode already flagged on `micheal-brown.md`; and **Dukoff's draft opens on
Kenneth's Acquisition Network deal-sourcing role**, which is the same unresolved
"what may he say publicly" question that has `mark-kuehn.md` blocked.

---

## What did not happen, and why

- **No MD was sourced.** Not one, by design — the cap allowed one and the lane did not need it.
- **No `entry: known` contact.** Still **0 after 51 passes** (`les-00002`). Inventing a
  classmate to move that number would be the worse failure. It is not this pass's to close.
- **No `work` or `personal` file.** Those lanes have never held one; neither gets a cadence.
- **No pirate collision.** None of the nine holds a Seton Hall degree, so no Hall Street
  Fund alumni-ask overlaps this batch.
- **Nothing was sent, queued, scheduled or automated on any channel.** No LinkedIn action
  of any kind. Kenneth sends every one of these by hand.
- `compass.md`, `memory.md` and `decisions/` untouched.

---

## Connections

- [[finance-career]] — the S&T recruiting lane this entire pass serves; Summer 2028 SA is
  the flagship objective the spacing conflict in §2 now threatens.
- [[seton-hall-university]] — Kenneth's institution; the "non-target school" problem is the
  explicit why-them on three of the nine (Panisetty, Wong, Collopy). *Stub — worth writing.*
- [[jarvis]] — the parser hazard in §1 is a JARVIS-wide claim, not a CRM-local one; it
  applies to any `\s*`-after-key reader, `/network` included.
