---
agent: hunter
date: 2026-10-09
mode: scan
tags: [career, hunter, apply-queue]
---

# Hunter daily - 2026-10-09

[scan mode]

## Blackstone closes tonight. It is still live.
**Blackstone 2026 US Future Leaders Program (86) closes 2026-10-09 at 11:59PM EST: 0 days.** At ~10:30 ET the
public Workday CXS JSON for req 45140 read canApply true, with no endDate set and eligibility unchanged ("current
sophomores graduating between Fall 2028 – Spring 2029"). The application is not complete until the Pymetrics games
and the digital interview are done. Do those first.

**Piper Sandler Equity S&T (83), the other 10-09 close, is gone.** It is absent from Piper's Workday index (15
Summer Internship postings, R-100702 not among them), and the direct req returns 403. It came down at the start of its
endDate. `applied:` is empty.

## The queue (5, ordered by close, days from 10-09)
1. Blackstone Future Leaders: 10-09, **0**
2. NEA Undergraduate Fellowship: 10-16 11:59pm PT, **7** (first-party re-read today, static page)
3. Bracebridge Sophomore Winternship: 10-16 **12:00 PM EST**, **7**
4. William Blair Fast Track to IB: 10-18 EOD, **9**
5. Houlihan Lokey IB Insight Day: 10-19, **10**. The Workday endDate is 10-19, so treat **10-18** as the last evening.

**The Workday rule, learned from Piper:** when a req's endDate equals the stated close day, the posting can disappear
at the start of that day. HL's real last evening is 10-18, PGIM's 10-20, TD's 10-27.

Above the cap: PGIM Credit (87, 10-21), Moelis LDP (82, 10-22), Citi Early ID (79, 10-23, no packet), TD Invest in
Success (88, 10-28), **Morgan Stanley Early Insights (87, ~10-30 est, new)**, Evercore x2 (11-15), KP (01-31).

## New: Morgan Stanley's US 2026 Early Insights Program is posted first-party
The revisit was due 10-10. A scan of MS's tal.net board found opp 22166, "Morgan Stanley 2026 Early Insights
Program". It is US, sophomore-only: *"open to second-year undergraduate students graduating between December 2028 and
June 2029"*. Sales & Trading is a named track. It runs virtually on Nov 2 and Nov 5 at 5:30pm ET. Promoted watch ->
open, score 87. **The page states no registration deadline.** 10-30 is an aggregator figure and is labelled
estimated. MS closed its UK edition early "due to exceptionally high demand." This is a registration, not an essay,
so it is the cheapest S&T action on the board. No packet yet (les-00015, and the form fields are unread).

## The S&T lane, honestly
After Blackstone, the compass-line items on the board are MS Early Insights (registration), TD Invest in Success (IB +
S&T, 10-28), Evercore ISI Equities S&T (11-15) and Citi Early ID (blocked). Citi is the weak one. Today's Workday search
could not re-find **any** Early ID req, including the Corporate Banking NY req found yesterday, and the Markets track
has still not posted. The 10-23 close rests on yesterday's read. If search keeps failing through ~10-16, Kenneth checks
jobs.citi.com in a real browser.

## Sweep: 49 net-new -> 1 entered, 46 killed
The 49 came almost entirely from newly added small-firm boards (DV, Old Mission, Five Rings, Geneva, PDT, Belvedere,
Aquatic, Voleon, TransMarket). Eligibility lines were batch-read through the Greenhouse and Lever public APIs. The
kills: 13 class-of-2028 windows, 12 full-time or graduate programmes, 6 PhD-only, 3 staff or restricted postings, and
12 CS/IT engineering seats. Two were already tracked (TransMarket). One entered as `watch`: Bracebridge Summer 2027
Investment Operations Intern (61). It is eligible as written but is an operations seat in Boston. The AI lane got
nothing: every AI or engineering seat was class of 2028 or PhD.

**A rule conflict, flagged:** the dispatch says class-blocked means watch, never apply. Kenneth's 2026-09-03
instruction says apply regardless of the stated window. This pass left the existing apply-anyway files alone and
recorded the new class-blocked windows verbatim in `state.md`. Three are NY trading seats (DV Equities QT, DV Equities
QR, DV Commodities Trading). He decides which rule stands.

## Built this pass: nothing, on purpose
les-00015 says no new packets while the top item closes within 24 hours unsubmitted. 35 packets are pending review, 0
approved and 0 submitted through the review folder. `applied:` is set on two files (Goldman Emerging Leaders 10-04,
Jane Street Bridge signup). The board is not short of inventory.

Open roles scoring >=70 with no packet: MS Early Insights (87; les-00015, form unread), Citi Early ID (79; Markets req
not posted), DV Trading F&O Analyst (78) and Group One Trading Analyst (72) (les-00015, undated). T. Rowe and Verition
(82) are `drafted-stale` for the Stillman citation.

## Gates
- `cv_route.py check`: ok 56 / 0 MISSING / 2 REVIEW (deliberate). `claims`: 3, all already `drafted-stale`. `prose`: 0.
- `drafts.py`: 35 live with packet (1 written, 34 unchanged), 23 no packet, 26 retired. Review 35 pending / 0 approved
  / 0 submitted.
- `queue_query --check` PASS. `undated --check` PASS (24). les-00016 encoding scan: 0 hits.
- `cv_route.py claims` fails ("could not load bin/resume") under the hermes venv python. Use the documented
  `C:/Users/lionelke/AppData/Local/Python/bin/python.exe`.

## Could not verify
- The Citi Early ID reqs (both tracks) this pass.
- MS Early Insights' registration deadline (none is stated first-party) and its form fields.
- NEA's Airtable form questions (JS-rendered).
- Future Founders (403 bot wall).
- Parametric 2027 Investment Strategy Insights Internship NY (MS opp 22212: listed on the board, 404 on the candidate
  page).
- Voleon postings (Ashby; triaged by title only).
- Kleiner Perkins (the Ashby posting API returned 403; not re-read, closes 01-31).
