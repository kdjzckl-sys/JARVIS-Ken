# ROLE-SPEC — the career board's contract

Owner: `hunter`. Parsed by `bin/loops/gates/career-pipeline.ps1` and rendered by `/roles`.

This mirrors `areas/network/CRM-SPEC.md` deliberately. Same principle: **the markdown
files are the source of truth.** Nothing else writes them, and a field invented outside
this spec renders as blank.

---

## The five-field gate

A posting enters `areas/career/roles/` only with all five present:

| # | Field | Rule |
|---|---|---|
| 1 | **Employer** | Real legal/operating name |
| 2 | **Role title** | Verbatim from the posting, not paraphrased |
| 3 | **Eligibility** | As stated. Silent posting → `stated: none`. **Never inferred.** |
| 4 | **Dates** | As the source states. Inferred → `date_confidence: estimated` |
| 5 | **Source URL** | A **first-party page actually retrieved.** Not a snippet, not an aggregator |

Missing any one → the role does not enter, or enters as `status: unverified` with the
aggregator in `lead_urls:` and an explicit note that it needs confirmation.

**Aggregators are leads, never sources.** Simplify, Leland, Extern, Adventis, Superscout,
GitHub internship lists, university career blogs, Wall Street Friends — all fine for
*finding*. None is ever a `source_url`. Go to the employer's own page.

> Standing evidence for why: on 2026-07-31 a search summarizer stated a NJ Treasury
> appointment as "May 2026" when the underlying release was **May 2022** — confident,
> plausible, four years wrong. The same error class on a deadline costs a cycle.
>
> And on 2026-08-01 first-party retrieval corrected the prior monitor's Tier-1 listing
> of Jane Street FOCUS as a "freshman/sophomore pipeline program." The program's own
> page restricts it to **first-year students** with additional access-barrier criteria.
> The aggregator description would have had Kenneth prepare for something he cannot
> apply to.

---

## Track gate - insight programs are S&T-only (standing rule, 2026-10-11)

Kenneth, verbatim: *"I only want S&T related tracks for insight programs no IB unless the S&T
track is through that."*

| `track_class` | Meaning | Surfaces? |
|---|---|---|
| `st` | The program itself is sales & trading / markets. **Prop and market-making count.** | yes |
| `markets-scoped` | Bank-wide or combined (IB + Markets). `st_track:` **must** name the Markets/S&T track. Packet, essays and every "why" answer go to that track, never IB. | yes, through `st_track` only |
| `unconfirmed` | Multi-division, and no first-party page yet names a Markets track. | **no**: `watch` until confirmed |
| `ib-only` | Advisory / M&A is the only track. | **no**: `killed` |
| `non-markets` | No markets track at all (consulting, corporate functions, wealth). | **no**: `killed` |
| `buy-side` | Investing rather than trading (credit, equity research, real estate, quant funds). Needs `track_call: keep\|drop` and `track_call_by: outcry\|kenneth`. **Kenneth's call wins.** | only with `track_call: keep` |

**This is a scope rule, not a fit score, and no score buys past it.** `bin/career/track_gate.py` runs
before score in `queue_query.py`, `undated.py` and `drafts.py`. On 2026-10-10 two IB-only insight days
(William Blair 77, Houlihan Lokey 82) held queue slots 3 and 4 because nothing checked the track.

- **Fail-closed.** A role whose title reads as an insight program (insight, discovery, early ID, explore,
  externship, sophomore series/summit, coffee chat, sneak peek ...) and carries no `track_class` is
  blocked, and `queue_query.py --check` FAILs until a pass classifies it. Exempt a false hit with
  `program: not-insight` and say why in the `## Log`.
- **A dropped program is `killed`, never deleted.** `drop_reason:` records why, the packet stays as
  history, `revisit:` is cleared, and drafts.py retires its review draft.
- **Scope:** insight / discovery / early-ID programs only. Full summer-analyst seats and VC/founder
  fellowships are not touched by this rule.

---

## Pay + work-mode split (standing rule, 2026-10-13)

Kenneth, verbatim (2026-10-13): *"do remote and that are paid as a primary, then hybrid paid as second
option and in person paid as a third option. 50%, 25%, 25% applications split for focus on volume sent."*

1. **Paid roles only.** An unpaid role is excluded from sourcing and from packets: `pay: unpaid` routes
   to `killed` with `drop_reason:` quoting the posting. **Unknown pay is `pay: unverified`**: the row stays
   on the board, but it does not count toward the split until pay is confirmed first-party. Pay is read
   from the posting or the employer's own page, never inferred from the firm, the season or last cycle.
   A stipend, an hourly rate or a salary stated first-party is `paid`. Travel, lodging or meals alone are
   expenses, not pay.
2. **Allocate packet volume 50% remote, 25% hybrid, 25% in-person** (`work_mode:`), counted over
   `pay: paid` roles only. Within each bucket, rank exactly as before: track gate, then score, then close
   date. When a bucket is short of paid candidates, say so in the brief; do not fill it with an
   unverified-pay row and call it balanced.
3. **Volume of sends is the focus.** Favor more submittable packets over polish on a few. Every packet
   still clears the five-field gate, the ATS gate and the reviewer pass. Never fabricate, never submit.
4. **Every pass reports the split**: the live queue's remote / hybrid / in-person counts (paid only, with
   unverified-pay rows listed separately) against 50 / 25 / 25.

`work_mode` is read from the posting's own words. "Virtual" is `remote`. A posting that names an office
and says nothing about remote days is `in-person`. A posting that states some remote days is `hybrid`.
Silent or contradictory is `unverified`.

**Open conflicts, stated rather than resolved silently (2026-10-13):**
- **Insight programs: RESOLVED 2026-10-16.** Kenneth: *"unpaid is fine for insights"*. Insight /
  early-ID / spring-week programs (as `track_gate.is_insight` reads them) are exempt from the paid
  rule, and they count toward the 50/25/25 split whatever their pay. Internships and summer-analyst
  seats stay paid-only. A competition is not an insight program (SIG Predictions Cup stays killed).
- **The 5-item queue cap** (Apply-queue rules below) is unchanged. Volume is served by more packets in
  `drafts/` for Kenneth to send; the action file still shows five. Raising the cap is Kenneth's call.
- **Enforcement is code as of 2026-10-16:** `bin/career/seat_gate.py` (below). `seat_gate.split()`
  computes the split; hunter still reports it every pass.

---

## Seat gate: NY only (standing rule, 2026-10-16)

Kenneth, verbatim (2026-10-16): *"ok I'm only looking at NY, unpaid is fine for insights"*.

- **An in-person or hybrid seat counts only in the NYC metro:** the five boroughs, plus Jersey City
  and Hoboken (they commute as NYC). **Remote stays eligible**, because remote isn't a location.
  On-campus roles with no commute count as remote.
- **ASK, never kill:** Stamford, Greenwich, Rowayton and Westport CT, Westchester (White Plains) and
  Long Island. Hold them at `watch` with `seat: ask` until Kenneth rules.
- **Multi-office postings** pass only if New York is a choosable office. `seat_note:` and the packet
  say "select New York".
- **Read the city from the posting itself**, never from the firm's HQ. On 10-16, DV Trading (a Chicago
  firm) and Garda (Wayzata HQ) both had New York seats and were kept. Group One's New York office was
  not its seat (CBOE floor, Chicago), so it was killed.
- **A seat outside the metro is `killed`**, with `drop_reason: "location (Kenneth 10-16, NY only): ..."`.
  The file and packet stay as history. Applied and interviewing roles are not gated.
- **Field:** `seat: nyc | remote | ask | out | unverified` plus `seat_note:` (the posting's words).
  `bin/career/seat_gate.py --check` fails on a live role with no seat, a live `out`, an `ask` or
  `unverified` at `open`, a `nyc`/`remote` tag the `location:` text contradicts, and a live unpaid
  non-insight role. `queue_query.py --check` runs it, and `undated.py` and `drafts.py` skip anything
  it blocks. Tests: `py bin/career/test_seat_gate.py`.

### Amendment: S&T can be anywhere if housing is covered (2026-10-19)

Kenneth, verbatim (2026-10-19): *"S&T can be anywhere if they giving housing stipend or I can afford
housing in that area"*.

- **Scope is S&T only:** `track_class: st | markets-scoped` (prop and market-making count, as in the
  track gate). An S&T seat outside the metro is `seat: away`, not `out`. Every other track outside
  the metro stays `out` and `killed`: SWE, quant research, equity research, buy-side, the Fed.
- **Housing covered first-party** (`housing: provided | stipend`, posting's words in `housing_note:`)
  means the seat surfaces like a NY seat. The paid-only rule for internships still applies.
- **Housing not stated or not provided** (`housing: unverified | none`) means "can I afford housing
  there" is Kenneth's call. Hold at `watch`. Never kill it, and never guess his budget.
- `seat_gate.py --check` also fails on a live S&T role still tagged `out`, an `away` seat on a
  non-S&T track, and an unhoused `away` at `open`.
- 10-19 revival: 10 trading roles killed on 10-16 for location only went back to `watch`. Old Mission
  (housing provided) clears the gate. Gelber (no housing) and 8 with housing unstated are his call.

---

## Frontmatter schema

```yaml
---
employer: <Legal/operating name>
role: <Title verbatim>
lane: ai | pe-vc | s-and-t | sales | corp-dev | founder-edge | fit-other
status: open | watch | applied | interviewing | closed | killed | unverified
term: <Summer 2027 | Fall 2026 | Academic year 2026-27 | rolling>
class_years: <as stated, or "stated: none">
eligible: yes | no | unclear      # for KENNETH, THIS cycle
location: <city / remote / hybrid>
seat: nyc | remote | ask | away | out | unverified   # Seat gate, 2026-10-16; away = S&T outside NYC, 10-19
seat_note: ""                      # the posting's own words for the city; "select New York" if multi-office
housing: provided | stipend | none | unverified   # read for seat: away only (2026-10-19)
housing_note: ""                   # the posting's own words on housing
work_mode: remote | hybrid | in-person | unverified   # Pay + work-mode split, 2026-10-13
pay: paid | unpaid | unverified    # unverified = keep the row, exclude it from the 50/25/25 count
pay_note: ""                       # the posting's own pay words, or "stated: none"
opens: YYYY-MM-DD | rolling | ""
closes: YYYY-MM-DD | rolling | ""
date_confidence: stated | estimated
score: <0-100>
score_note: <one line — what drove it, especially what capped it>
apply_url: <direct application link>
source_urls: [<first-party, retrieved>]
lead_urls: []
crm_link: ""                       # areas/network/contacts/<file>.md
packet: none | drafted
cv_variant: MASTER | FINANCE | "S&T" | IB | "BUYSIDE-SELLSIDE" | SALES | "AI FOUNDER"
                                  # 2026-09-18: FINANCE split into three niche pages. The value is
                                  # computed from employer+title by bin/resume/learn.py, not from `lane`
                                  # alone -- `s-and-t` holds four different readers. cv_route.py check
                                  # must show 0 MISSING, and cv_route.py prose must show 0 disagreeing:
                                  # the packet text has to name the SAME pdf this field does.
sourced: YYYY-MM-DD
applied: ""
revisit: ""                        # watch items — when it becomes his cycle
# insight programs only (Track gate, 2026-10-11):
program: insight | not-insight     # not-insight exempts a detector false hit
track_class: st | markets-scoped | unconfirmed | ib-only | non-markets | buy-side
st_track: ""                       # REQUIRED for markets-scoped: the Markets/S&T track applied to
track_call: keep | drop            # REQUIRED for buy-side
track_call_by: outcry | kenneth    # Kenneth's call wins
drop_reason: ""                    # set when the gate drops it (status: killed)
---
```

Body sections: `## Why this fits (or doesn't)` · `## Eligibility check` ·
`## Referral path` · `## Packet` (score ≥70 + open only) · `## Log`.

**Review drafts.** `bin/career/drafts.py` exports every live role's `## Packet` to
`areas/career/drafts/<slug>.md` with the resume path and the profile.yml form answers; Kenneth
reviews there (`review:` / `submitted:` survive regeneration). The daily `JARVIS-Career-Sweep`
(06:30, Class C) runs boards scan → URL verify → cv_route → drafts and writes
`areas/career/leads/latest.md`, which hunter reads before sourcing.

---

## Fit score — 0-100

| Dimension | Weight |
|---|---|
| Eligibility **this cycle** | 35 |
| Edge fit (founder / AI / M&A profile) | 25 |
| Career vector (moves the compass) | 20 |
| Timing (finishable before close) | 10 |
| Logistics (NJ/NY or remote, sophomore courseload) | 10 |

- **≥ 70** → packet-eligible, may enter the apply queue
- **40–69** → `watch` — tracked, deadline-monitored, no packet
- **< 40** → `killed`, reason recorded so it is never re-sourced

A class-year miss alone never routes a role to `watch` or `killed`. Record
`eligible: no` verbatim from the posting, keep the 35-point eligibility score at zero
so real-cycle seats sort first, and route the role to `open` with a packet. Never
fabricate a graduation date; the FINANCE resume says Expected May 2029.

---

## The class-year table — the board's most common failure mode

Kenneth is **class of 2029**, entering **sophomore** year Fall 2026.

| Summer | His year | What it is | Opens |
|---|---|---|---|
| **2027** | after sophomore | Sophomore programs, early-ID, off-cycle, startups | **Aug 2026 – Jan 2027 — LIVE** |
| **2028** | after junior | **Flagship SA cycle** | **⚠ CORRECTED 2026-09-06 — SOME OF IT IS OPEN NOW, NOT "~early–mid 2027"** |
| 2029 | after senior | Full-time analyst | 2028, mostly via return offer |

> ### ⚠ 2026-09-06 — THE SUMMER 2028 ROW WAS WRONG BY ABOUT SIX MONTHS.
> This table said the flagship cycle opens *"~early–mid 2027."* **Two employers contradict it in
> their own words, retrieved first-party the same day:**
>
> - **Evercore**, on its own candidate portal: *"The 2028 Summer Analyst application will open on
>   **September 8, 2026** and close on **November 15, 2026**."*
>   (`roles/evercore-summer-analyst-2028.md`)
> - **Deutsche Bank**, on its own campus events: *"We are currently seeking current sophomores
>   (**Class of 2029**) for Summer 2028 Internship opportunities"*, and for markets specifically,
>   *"Sophomores (graduating between December 2028 and July 2029) interested in our 2028 FIC
>   **Sales, Trading and Structuring** summer internship program"* — recruiting **October 2026**.
>   (`roles/deutsche-bank-virtual-insight-series.md`)
>
> **The consequence for this board:** "the S&T lane has nothing actionable until 2027" was correct
> for eleven passes and is **retired as of today**. Sophomore-year identification for the Summer
> 2028 flagship is happening now, and a pass that reasons from the old date will miss the cycle
> it was built to protect. **Check the employer's own stated open date. Do not infer the cycle
> from the season.**

A "Summer 2027 Summer Analyst" seat at a bulge bracket is **class of 2028** — not his.
Language to watch for: *"approaching their final year"*, *"penultimate year"*,
*"rising senior"*. All three mark a class-year miss, which alone never routes a role to
`watch` or `killed`; score and route it as the Fit score section above says.

---

## Apply-queue rules

`areas/career/apply-queue.md` is the action file, and it is **capped at 5 live items.**

- Ordered by close date, soonest first.
- Every packet **complete and inline**. If Kenneth has to open a second file to apply,
  the queue has failed — this is the exact defect that left extro at 23 drafts / 0 sent.
- Every item states an honest **time-to-submit** estimate.
- Anything closing **≤14 days** pins to the top with days-remaining as a number.
- A sixth candidate means something gets deferred or killed, and the pass says which.
- **Split (2026-10-13):** packet volume targets 50% remote / 25% hybrid / 25% in-person, paid roles
  only. Every pass states the queue's counts against that target (Pay + work-mode split, above).

---

## Hard rules

- **Nothing is ever submitted by an agent.** Packets only. The submit click is Kenneth's.
  An application is a claim made under his name; a signature he has not read is a
  misrepresentation, and it cannot be retracted.
- **No portal automation, no account creation, no LinkedIn automation** (`CLAUDE.md` §6).
- **No fabricated deadlines, eligibility, or salaries.** `unverified` is always allowed.
- **No CV fabrication.** `Kenneth Lionel CV FINAL.pdf` is an un-hydrated iCloud stub.
  Packets build from `compass.md` + `memory.md` + the profile table in `.claude/agents/hunter.md`.
  The gap is flagged in every brief until resolved.
- **Killed stays killed.** The reason is recorded so no future pass re-sources it.
- **Insight programs are S&T-only** (Track gate above, 2026-10-11). Never source, score up, packet or
  queue an IB-only insight program. A bank-wide one is worked only through its Markets track.
- **Paid roles only, split 50/25/25 remote/hybrid/in-person** (Pay + work-mode split above,
  2026-10-13). Never source or packet an unpaid role. Never infer pay; unstated pay is `unverified`.
