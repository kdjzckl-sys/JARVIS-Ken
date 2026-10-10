---
agent: hunter
date: 2026-10-10
mode: scan + packet
slug: hunter-daily
sourced: 0
packets: 1
submitted: 0
---

# Hunter daily pass: 2026-10-10

**[scan mode] -> [packet mode]**

## Answer first

The queue is live and every date in it was re-read first-party today. **Bracebridge closes at noon EST on 10-16 and NEA at 11:59pm PT the
same day, 6 days out.** Together they are about an hour of work. William Blair (10-18), Houlihan Lokey (Workday endDate 10-19, last
safe evening 10-18) and PGIM Credit (endDate 10-21, last safe evening 10-20) fill the other three slots. **One packet was built: Morgan Stanley
2026 Early Insights.** It is a ~12-minute registration with no stated deadline, and MS closed its UK edition early. Do it out of date
order. **Submitted through the review folder: still 0.** Blackstone Future Leaders closed 10-09 with `applied:` empty.

## (A) Re-verification, first-party

| Role | Evidence | Result |
|---|---|---|
| Blackstone Future Leaders | Workday CXS 403, close date passed | **closed**. No confirmation in connected Gmail (not proof either way) |
| NEA Undergraduate Fellowship | neafellowship.com: "open until Friday, October 16 at 11:59pm PT" | holds, 6d |
| Bracebridge Sophomore Winternship | Greenhouse API: "DEADLINE TO APPLY: October 16, 2026 at 12PM EST" | holds, 6d (noon) |
| William Blair Fast Track | Greenhouse API: "Apply Before EOD October 18th" | holds, 8d |
| Houlihan Lokey Insight Day | CXS endDate 2026-10-19, canApply true | last evening 10-18, 8d |
| PGIM Credit Externship | CXS endDate 2026-10-21, canApply true | last evening 10-20, 10d. Packet header said "NO STATED DEADLINE" and has been corrected |
| Moelis LDP | tal.net opp 445 title still live; close text didn't render | 10-22 stands from 10-09 read, 12d |
| TD Invest in Success | CXS endDate 2026-10-28, canApply true | last evening 10-27, 17d |
| Citi Early ID | only known req 403s; site search shows no Early ID program | **open -> unverified** |
| Morgan Stanley Early Insights | tal.net opp 22166: eligibility verbatim unchanged, 11-02/11-05, no deadline | packet built |

## (B) Sourcing: the sweep's 4 net-new, all killed

- **Anthropic: Conceptual Reasoning Fellow**: killed (~22). Requires "a PhD in philosophy, cognitive science, economics, policy
  or law, or equivalent research experience". It is full-time from Jan 12 to May 8, 2027, which collides with the spring semester. Closes 10-28. This is a degree and research
  bar, not a class-year miss, so the apply-anyway override does not apply. It is tempting because of his philosophy interest and daily Claude
  Code use, but he would not be a credible candidate against PhDs.
- **Affirm: IT Engineer Intern (Early Careers Summer 2027)**: killed (~20). An IT engineering seat in San Francisco. No edge and no vector.
- **Databricks: Product Design Intern (2027 Start)**: killed (~10). Wants a design or HCI degree, an interaction-design portfolio, and graduation in Dec 2027 or Spring 2028.
- **Databricks: Product Design New Grad (2027 Start)**: killed (~5). Full-time, graduating Fall 2026 or Spring 2027.
- Drift: Future Founders 403 (bot wall, third time) stays `watch`. The Parametric "Investment Strategy Insights" lead (MS opp 22212) 404'd for the
  second pass running and is dropped.

**No web search beyond the sweep.** The budget went to deadlines and the MS packet. The lanes stand where 10-09 left them.
**ai:** nothing live he's eligible for; every AI seat in recent sweeps is class of 2028, PhD-only, or a CS-degree engineering seat.
**sales / corp-dev:** empty this month. **s-and-t:** the early-insight wave is the only live channel, and MS EI, TD and the Evercore pair are its
best items.

## (C) Packet

**Morgan Stanley 2026 Early Insights Program.** The sequence was draft, ATS (hard checks pass), fresh-context reviewer, then one revision. **The reviewer blocked
the first draft.** It found an invented "how did you hear" answer, the 18.5-point futures comparison stripped of "at equal false-alarm
cost" (which read as the market scoring above 100%), "instead of a baseline I could beat" (he did beat one), "hold-versus-move" for a
directional-accuracy metric, a causal claim about why the strip wins, "track" and "two sessions" (neither is stated in the posting), "full course
load", and "rate path". **That is a drafting defect.** Under length pressure the qualifiers on his own numbers get dropped and
plausible filler gets invented. All of it was fixed, IB/GCM were tied to the Acquisition Network seat, and "how did you hear" was left to Kenneth.

## Under-delivered: stated plainly

Open, score >=70, no packet: **DV Trading F&O Trading Analyst (78)** and **Group One Trading Analyst (72)**. Both are undated, so neither
outranks a dated close. The blocker is the per-pass budget. T. Rowe, Verition and Citi Markets SA remain `drafted-stale` (Stillman citation).

## The number that matters

35 packets pending review, 0 approved, 0 submitted through the folder. **Inventory is not the constraint.** The two 10-16 items plus MS
Early Insights are ~75 minutes total.

## Checks

`queue_query --check` PASS (manifest = top-5). `undated --check` PASS after `--render`. `cv_route check`: 0 MISSING, 2 REVIEW
(deliberate). `claims`: 3, all already `drafted-stale`. `prose`: 0. `drafts.py`: 35 live with packet, 22 without, 35 pending / 0
approved / 0 submitted. Queue encoding scan: 0 U+FFFD, 0 `???`.
