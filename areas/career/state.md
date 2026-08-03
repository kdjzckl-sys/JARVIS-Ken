---
area: career
owner: hunter
last_pass: 2026-08-01
next_pass: 2026-08-02
board_status: live
roles_total: 8
queue_live: 1
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

## ⚠ READ FIRST — one thing closes in 8 days

**Pear VC Fellows closes Sunday 2026-08-09.** Complete packet is in
`areas/career/apply-queue.md`, ready to paste. ~15 minutes. Fit score 88 — the highest on
the board, no class-year gate, and the angle is that nobody scouts New Jersey.

Two things only you can supply: **download the CV** (it's an iCloud stub and has never been
readable), and **name an investment pick** for the standard scout question.

## The clock that governs everything — class of 2029

| Summer | Your year | What it is | Opens |
|---|---|---|---|
| **2027** | after sophomore | Sophomore programs, early-ID, off-cycle, startups | **Aug 2026 – Jan 2027 — LIVE NOW** |
| **2028** | after junior | **The flagship SA cycle** (JPM S&T lives here) | ~early–mid 2027 |
| 2029 | after senior | Full-time analyst | 2028, mostly via return offer |

**A "Summer 2027 Summer Analyst" posting at a bulge bracket is class of 2028 — not yours.**
Watch for the language *"approaching their final year"* / *"penultimate year"*: all of it
means watch, not apply.

**Your live window is open right now.** Sophomore early-insight programs come out the
summer before sophomore year and run into the fall — the Aug–Nov 2026 wave is yours, and it
is the closest thing to an on-ramp the S&T lane has before the flagship cycle in 2027.

## Board — 8 roles

| Status | Employer / role | Lane | Score | Close |
|---|---|---|---|---|
| 🔴 **open** | **Pear VC — Pear Fellows** | pe-vc | **88** | **2026-08-09** |
| ⚠ unverified | Morgan Stanley — Early Insights | s-and-t | 72* | — |
| ⚠ unverified | Battery Ventures — Fellowship | pe-vc | 65* | — |
| 👁 watch | General Catalyst — GC Venture Fellows | pe-vc | 62 | revisit 2027-01-05 |
| 👁 watch | Houlihan Lokey — Corp Dev Intern S27 | corp-dev | 38 | revisit 2027-04-01 |
| 👁 watch | D. E. Shaw — Strategy & BD Intern S27 | corp-dev | 35 | revisit 2027-04-01 |
| ☠ killed | Jane Street — FOCUS | s-and-t | 10 | first-year only |
| ☠ killed | Bessemer — Fellowship Program | pe-vc | 0 | paused by firm |

\* provisional — an unverified role cannot enter the apply queue regardless of score.

### By lane

| Lane | Tracked | Live | Note |
|---|---|---|---|
| `pe-vc` | 4 | 1 | **Strongest lane.** Fellowships select for founders and ignore class year |
| `s-and-t` | 2 | 0 | Early-insight window open but unverified. Hardest lane, longest game |
| `corp-dev` | 2 | 0 | Both class-year blocked until 2027 |
| `ai` | 0 | 0 | **Not yet swept — biggest gap on the board** |
| `sales` | 0 | 0 | Not yet swept |
| `founder-edge` | 0 | 0 | Not yet swept |

## Open threads

1. **The CV is still an un-hydrated iCloud stub.** Open since 2026-07-13. Every packet is
   built from `compass.md` + `memory.md` instead of his actual resume. This is the single
   blocker that degrades every application on the board. **Download it locally.**
2. **Morgan Stanley Early Insights — P0 verification.** First-party fetch failed
   (ECONNRESET) 2026-08-01. It is described as the *first stage of SA recruiting*, not a
   workshop, and sophomore year is the window. Confirm class-year eligibility, whether the
   underrepresented-groups language is a gate or an emphasis, dates, and division coverage.
3. **Three lanes never swept** — `ai`, `sales`, `founder-edge`. These are where his edge is
   strongest and competition thinnest, and the board has zero coverage. `ai` first: it is
   class-agnostic, hires on shipped work, and he does it commercially today.
4. **The sophomore early-insight wave is one firm deep.** Morgan Stanley is a single
   posting; the finding underneath it is that the whole peer set opens Aug–Nov 2026. Sweep
   the peer programs on that clock — this is the lane that should grow over the next 90 days.
5. **"Loki" — one word from Kenneth closes it.** The 2026-07-13 monitor logged an
   unidentified corp-dev role called "Loki," best-guessed as Houlihan Lokey. A live HL
   posting titled "Corporate Development Intern" strengthens the guess and answers the old
   objection that HL had no internal corp-dev function. **Was "Loki" Houlihan Lokey?**
6. **"Unlocked" and "Haiku" still unresolved** from 2026-07-13. "Unlocked — Market
   Intelligence Analyst" never surfaced at all; "Haiku" was best-guessed as HYCU, Inc. A
   link or full company name resolves either instantly.
7. **VC fellowship calendars are uncorrelated and unforgiving.** Pear closes 08-09, GC
   closed 03-01, Bessemer paused, Battery unknown. There is no shared cycle to anchor to,
   so missing one costs a full year. This lane needs standing calendar coverage more than
   any other.
8. **Jane Street's early lane is likely closed to him entirely.** FOCUS is first-year-only
   (killed), AMP is incoming-first-years-only. **FTTP** — literally "First-Year Trading &
   Technology Program" — is unverified and probably the same. Confirm and kill if so; the
   old monitor had all three in Tier 1.

## Corrections to the prior monitor

`areas/network/internship-monitor.md` (2026-07-13) is **superseded by this board.** It ran
once and never again — three weeks stale by 2026-08-01, with four open questions unanswered.
Two of its Tier-1 entries were wrong on eligibility:

| Prior claim | First-party reality |
|---|---|
| Jane Street FOCUS = "freshman/sophomore pipeline program", **Tier 1** | **First-year students only**, plus stated access-barrier criteria. Kenneth enters year two — permanently ineligible |
| Jane Street AMP = "only if you're class of 2030" | Correct, and now moot — memory confirms **class of 2029** |
| Class year "2029 vs 2030 — confirm" | **Closed: class of 2029.** Flagship SA = Summer 2028 |

The root cause was structural, not analytical: the monitor was bolted onto extro's daily
networking pass, which is already saturated, so it lost every scheduling race. Hunter is a
separate agent identity with a separate trigger for exactly that reason — the runner's
per-agent mutex (`bin/agents/_runner.ps1:235`) **skips** a second task under the same agent
name rather than queuing it, so a second `extro` task would have been silently dropped.

## Rules that govern this area

- **Nothing is ever submitted by an agent.** Hunter builds complete packets; Kenneth clicks
  submit. An application is a claim made under his name, and a signature he has not read is
  a misrepresentation that cannot be retracted.
- **No portal automation, no account creation, no LinkedIn automation** (`CLAUDE.md` §6).
- **Five-field gate** — employer · verbatim title · stated eligibility · stated dates ·
  retrieved first-party URL. Aggregators are leads, never sources.
- **Fewer, better.** Apply queue capped at 5. A pass that adds two high-fit packets and
  kills six low-fit postings beats one that adds eight.
- **Killed stays killed.** The reason is recorded so no future pass re-sources it.
- **No inflation in a packet.** Rising sophomore, not "sophomore" before the term starts.
  Never a metric he didn't produce.
- **Not a task manager.** Hunter records that Pear closes 08-09. It does not nag.

## Recent context

- **2026-08-01 — Board stood up. 8 roles: 1 open with a complete packet, 2 unverified,
  3 watch, 2 killed.** Caught a live 8-day deadline (Pear, fit 88) that nothing in the
  system was watching. Corrected two Tier-1 eligibility errors in the superseded monitor.
  Closed the class-year question (2029). Three lanes (`ai`, `sales`, `founder-edge`) not yet
  swept — the biggest known gap.
