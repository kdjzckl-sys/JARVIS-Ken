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
