---
agent: hunter
date: 2026-09-07
mode: scan + packet
queue_live: 5
nearest_deadline: 2026-09-07 (tonight, 11:59pm EST)
roles_total: 87
sourced: 4
packets_revised: 2
kills: 0
---

# Hunter — 2026-09-07

## The finding

**Three roles scoring 84–86, with deadlines inside 21 days, were on the board and not on the
action page.**

| Role | Score | Closes | Days | On the queue? |
|---|---|---|---|---|
| JPMorganChase — Career.edYOU Academy | 84 | 2026-09-18 *(est.)* | 11 | **No** |
| Churchill Asset Mgmt (Nuveen/TIAA) — Portfolio Analytics | 84 | 2026-09-23 | 16 | **No** |
| Federal Reserve Bank of New York — Sophomore Career Exploration | 86 | 2026-09-28 | 21 | **No** |

The queue's #4 and #5 were Point72 (24 days) and Blackstone (32 days) — both closing later than
all three — on a page whose header reads *"ordered by close date."* All three role files were
written at the end of yesterday's pass, **after** the queue had been saved.

**Worse than a missed source:** a posting never found costs nothing visible; a posting found,
verified, scored 86 and left off the one page Kenneth reads is work already paid for and thrown
away, on a page that still renders as complete.

**Fix is mechanical, not a resolution to try harder:** rebuild the queue from a query over role
files (`status: open` AND dated `closes:` AND `score >= 70`, sorted by `closes`). Five lines, Class
C, and it should run inside `bin/career/sweep.py` so "queue disagrees with board" reports as a FAIL
beside URL drift.

## The nearest deadline is tonight, and it was untracked until today

**Deutsche Bank Early Careers Recruitment Info Session — registration closes 2026-09-07,
11:59pm EST.** Yesterday's queue carried this exact URL in a link table labelled only with its
*session* date. **A link inside a packet without its own deadline is an untracked deadline.**

It repeats 2026-10-08 / 11-10 / 12-10, so **missing tonight costs a month, not a cycle.** Both
halves stated — manufactured urgency costs as much as a missed date.

## Re-verification came first

All five live apply URLs return HTTP 200. **No deadline moved.** Both of the sweep's FAILs were
false alarms: `REFUSED_SSRF` was the checker refusing to follow plain `http://` (DB's links are
HTTP and return 200); the Future Founders `403` was a transient bot wall (les-00003 held, second
consecutive pass).

**A summarizer tried to kill the highest-edge-fit role on the board.** It reported Anthropic's
application *"deadline has passed"* and called the page *"historical"* — in the same response in
which it quoted the programme running *"September 2026 to June 2027."* The form is live. **Trust
the retrieved quote, never the summarizer's inference about it.**

Evercore's 2028 Summer Analyst requisition is **checked and not yet posted** — consistent with its
stated 09-08 open date, i.e. tomorrow.

## The drafting defect moved to a side nobody was checking

The pre-queue disclosure audit ran deliberately for the first time and **caught one fabrication
before the reviewer did**: Churchill's answer disclosed *"my own company hasn't closed a client …
the number is still zero"* then claimed, one sentence later, *"I spent **a year** optimising."*
Auctus is Jan 2026–present — **eight months.** Fourth consecutive pass, same structural position.

**Then the reviewers found something new: two fabrications about the EMPLOYER, not about Kenneth.**
The JPMorgan packet attributed a quotation to JPMorganChase it never wrote (*"marked for early
consideration"*), and its provenance box refuted itself in two sentences (*"the form could not be
retrieved"* → *"the answer sheet covers every field the form asks"*). Every prior instance of this
defect inflated *him*. **The disclosure audit has to cover claims about the employer too.**

**Two Churchill reviewer findings were false positives, and the cause was hunter's brief.** It
blocked the Python and self-sourced-leads claims; both are supported — `content.py`'s tech block
states the evidence gate and intent layer verbatim, `bin/intent/score.py` *is* that layer in
Python, and the self-sourced line is `content.py:53` inside the Auctus block. **Second false
positive of this shape in two passes, same cause: the reviewer gets a hand-written fact list
instead of the resume source.** Fix is on hunter's side.

## Sourced — 4, all first-party

| Employer | Role | Closes | Score | Status |
|---|---|---|---|---|
| Deutsche Bank AG | Early Careers Recruitment Info Session | **tonight**, then monthly | **74** | open |
| Deutsche Bank AG (UK) | FIC + IBCM Virtual Spotlight | 2026-09-15 | 58 | watch |
| Stifel Financial Corp. | Sophomore Explorers Program | none current | 52 | watch |
| Evercore Group L.L.C. | 2027 Summer Internship WM Panel | 2026-09-17 | 45 | watch |

The FIC Spotlight is the closest thing to S&T this board has found as a dated, eligible event —
**capped at 58 because DB's own feed tags it `region: UK`.** It feeds the UK pipeline, not the US
Summer 2028 process.

**A weekday cross-check caught a stale year in DB's own copy:** the FIC body says *"Tuesday 15
September 2025"* while the structured field says 2026-09-15. 15 Sept 2026 is a Tuesday; 2025 was a
Monday. Same failure class as the May-2022 incident, this time in an employer's text.

## Peer set — the honest answer is that Evercore is early and nobody else is open

Stifel: **not open**, only the 2024 edition exists. Alvarez & Marsal: **open and not his** — a hard
Sept 16 deadline on 12 postings all reading *"December 2027 … June 2028"*, class of 2028. Ducera
and Solomon Partners: both *"no current openings."* PJT and Rothschild: nothing live.

**The boutique wave lands Dec 2026 – Feb 2027.** The S&T lane's next real action is Evercore
tomorrow, then the NY Fed.

## Blockers that are Kenneth's, not hunter's

1. **A personal non-SHU email.** Hard stop on the Anthropic form, **5 days**. Highest-value thirty
   seconds available this week.
2. **One real attendance/headcount figure from a Hall Street Fund event.** Anthropic's only
   question that asks for a *result*. Hunter will not invent one.
3. **The DRF investment pick.** 10 days. Research parked; no answer written and none will be.
