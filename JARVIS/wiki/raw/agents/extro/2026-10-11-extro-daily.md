---
agent: extro
date: 2026-10-11
mode: daily networking pass (late re-fire; autoresearch revision 2026-10-12)
sourced: 4
drafted: 4 gate-cleared, all send-as-is (2 rewritten from the source articles, 1 edited, 1 carried)
sent: 0
---

# Extro daily pass: 2026-10-11

**Bottom line:** This pass added 4 net-new `s-and-t` people, all in junior seats on desks where the CRM held only the head. **All 4 notes now clear the gate and can be sent as written.** The full text is below, each next to the source fact it rests on, so every hook can be checked before sending. The schedule is one per send day: **Costabile Fri 10-16, Sagal Mon 10-19, Noei Fri 10-23, Torskiy Mon 10-26.** Three of the four also settle a door question, and the decision is simply whether Kenneth sends them. In each of those houses the MD's draft is either unsendable as written or has no channel at all, so the junior note is the only one that can go this month.

## Send sheet: copy, check, paste

All four are LinkedIn connection requests with a note, all under 300 characters, and every one is hand-sent. None has a profile URL on file and none was constructed. Search the name plus the firm, and send only if the profile shows the firm named here.

### 1. Audrey Costabile · Fri 2026-10-16
Senior Analyst, Market Structure and Technology, Crisil Coalition Greenwich · tier analyst · down Kevin McPartland's desk · search "Audrey Costabile Coalition Greenwich"

> Hey Audrey, you wrote Greenwich's July study on how OMS providers stand out in fixed income. I'm a Math Finance sophomore at Seton Hall aiming for S&T. What separates the OMS a credit desk keeps from the one it rips out?

**Hook check:** she is the sole author of "How OMS providers stand out in fixed income" (2026-07-14, 57 buy-side respondents), per greenwich.com/market-structure-technology/how-oms-providers-stand-out-fixed-income. The note says she *wrote* it, not that Kenneth read it, because the report is paywalled. **220 characters, gate MASS 5 / SIGNAL 74, SEND.** **If she accepts and doesn't reply in 10 business days:** one followup-t1 naming a takeaway from the public summary, then stop. McPartland's own note (12-15) can cite her only with her OK.

### 2. Alex Sagal · Mon 2026-10-19
Global Equity Analyst, Wells Fargo Investment Institute · tier analyst · down Sameer Samana's desk · search "Alex Sagal Wells Fargo"

> Hey Alex, your Oct 6 Chart of the Week showed Real Estate trailing the S&P 500 by 6.5% since the June downgrade, while FFO and occupancy held up. Seton Hall Math Finance sophomore here. What would move Wells Fargo Investment Institute off unfavorable first: the 10-year or the fundamentals?

**Hook check (re-read 2026-10-12 on wellsfargoadvisors.com/research-analysis/strategy/chart-of-week.htm, byline "Alex Sagal, Global Equity Analyst", dated October 6, 2026):** "The Real Estate sector underperformed the S&P 500 Index by 6.5% from June 15" (the date WFII downgraded it to unfavorable) through 09-22. "Underlying fundamentals remain more resilient than recent sector performance suggests" (FFO and NOI growth, healthy occupancy). "We maintain our unfavorable view on Real Estate." The piece is excerpted from WFII's 09-28 Investment Strategy Report. The page rotates weekly and has no permalink, so the dated chart image `chart-of-the-week-100626.gif` is filed as the artifact. **290 characters, gate MASS 0 / SIGNAL 84, SEND.** Hook goes soft 11-06. **If he accepts and doesn't reply in 10 business days:** one followup-t1 on his newest chart, then stop.

### 3. Behnood Noei, CFA · Fri 2026-10-23
Director, Fixed Income, WisdomTree Asset Management · tier vp · down Kevin Flanagan's desk · search "Behnood Noei WisdomTree"

> Hey Behnood, your September piece showed M&A financing fell to 11% of jumbo IG issuance from 83% in 2023, so the big tech deals now arrive with less warning. I'm studying Mathematical Finance at Seton Hall with S&T as the goal. At WisdomTree, what do you watch to see the next jumbo coming?

**Hook check (article read in full 2026-10-12: wisdomtree.com/us/insights/blog/ai-s-growing-debt-appetite-why-this-time-may-be-different, "Published September 11, 2026", byline "Behnood Noei, CFA, Director, Fixed Income"):** acquisition financing is "just 11% of jumbo issuance, down from 24% in 2025, 62% in 2024 and 83% in 2023". With less M&A, "investors have had less advance warning about when large deals may come to market". Technology is about 60% of jumbo USD IG issuance across 2025 and YTD 2026. **290 characters, gate MASS 5 / SIGNAL 84, SEND.** **If he accepts and doesn't reply in 10 business days:** one followup-t1 on the piece's other number, the 14.2-year weighted maturity of tech issuance (the duration side of the same story), then stop.

### 4. Nicole Torskiy · Mon 2026-10-26
Director, Economic Research, Nasdaq · tier vp · down Phil Mackintosh's desk · search "Nicole Torskiy Nasdaq"

> Hey Nicole, you and Phil Mackintosh wrote in June about new index fast tracks for older-company IPOs. I study Math Finance at Seton Hall and built a public model that calls FOMC decisions. What pulled you into economic research at an exchange instead of a bank?

**Hook check:** "New Fast Tracks Account for Older Company IPOs", 2026-06-04, "Written by Phil Mackintosh and Nicole Torskiy" (nasdaq.com/articles/new-fast-tracks-account-older-company-ipos). The give is the public FOMC dashboard, live since 09-30. **261 characters, gate MASS 3 / SIGNAL 74, SEND.** **If she accepts and doesn't reply in 10 business days:** one followup-t1, then stop.

**Batch check:** all four were scored together with `cli.py score --level vp`, and the mean boilerplate share is **0%**. That share was 10% before 10-12, because Torskiy's note repeated Costabile's "I'm a Math Finance sophomore at Seton Hall" stem. Her second sentence was reworded.

**Dates:** these sit on the lightest `s-and-t` days in the CRM's `next_touch` load (10-19: 4, 10-23: 2, 10-26: 2, against 7 on 10-22 and 8 on 10-27). That keeps them one per day and well clear of this week, which already carries 10 queued sends from `connect/drafts/2026-10-11.md`.

## Door calls: decide by sending

| House | MD on file | Why the MD can't go first | Junior note | Sending the junior note means |
|---|---|---|---|---|
| WFII | Sameer Samana | No retrieved channel; `blocked_by: retrieved-channel`, review 12-10 | Sagal, 10-19 | Sagal is the door. Samana is reached through him later, never in parallel. |
| Nasdaq | Phil Mackintosh | 09-08 note is 34 days overdue and opens "Phil — cold note, no mutual. Stillman '29", the pre-10-01 format kenneth-t1 retired. Its email twin uses an unverified `phil.` vs `philip.` address. | Torskiy, 10-26 | Torskiy is the door. Mackintosh parks to 12-01. |
| WisdomTree | Kevin Flanagan | 09-17 note is overdue, also in the retired format, and says he "leaned toward floating-rate and hedged duration". No evidence line in his file supports that phrase; the file quotes only "historical normalcy" and "less forward guidance". | Noei, 10-23 | Noei is the door. Flanagan parks to 12-01. |

The README's junior-first rule (2026-09-15) already points this way. The new fact is that the MD route costs a rewrite in all three houses, and in Flanagan's case the rewrite also has to remove an unsourced claim. **If Kenneth wants the MDs first instead, don't send the junior notes;** tell extro and it will rewrite Mackintosh and Flanagan to kenneth-t1. No MD file was edited this pass. Each junior file now says `blocked_by: kenneth-door-call`, with the send date as the decision point.

## (0) Connect queue

The 10-11 queue (generated 17:05, 8 moves plus 1 follow-up) is drafted in full in `areas/network/connect/drafts/2026-10-11.md`, one `## <id>` section per move with the text. This revision did not redraft it. Combined with the four notes above, the calendar for the next two weeks is:

| Date | Send | Channel |
|---|---|---|
| Mon 10-12 | `aadi-thayyar` followup-t1 (FOMC dashboard update) | email, reply in Sent thread `1a0a628299d9d68f` |
| Tue 10-13 | `li:daniel-cunha` · `gabe-russell` · `part-b:anthony-rizzo` | LinkedIn msg · email grussell@roberts-ryan.com · LinkedIn thread |
| Wed 10-14 | `li:diana-rios` · `michael-radin` | LinkedIn msg · email radinmi@montclair.edu |
| Thu 10-15 | `li:gabe-levine` · `samuel-kihuguru` (Stillman Exchange feature ask) | LinkedIn msg · LinkedIn (check Message / Pending / Connect first) |
| Fri 10-16 | **Costabile** | LinkedIn note |
| Mon 10-19 | **Sagal** | LinkedIn note |
| Wed 10-21 | `part-b:ryan-mcneilly` | LinkedIn thread |
| Fri 10-23 | **Noei** | LinkedIn note |
| Mon 10-26 | **Torskiy** | LinkedIn note |

Held: `ashok-kumar-muthusamy` (intro ask to Al Savastano) waits until Savastano answers the report-back. `james-calechman` has no draft: the queue routes him as office hours, but he is Director of Residence Life with no published hours, and his one door is the forge email in `os/forge/hult-campus/outreach/2026-10-07-recruit-drafts.md` §O3.

## (A) Sourced: down the desk, 0 MD

| Person | Seat (verbatim) | Tier | Under | Source |
|---|---|---|---|---|
| Audrey Costabile | senior analyst, Market Structure and Technology, Coalition Greenwich | analyst (by title; 20+ yrs tenure) | Kevin McPartland | greenwich.com/node/134886 |
| Alex Sagal | Global Equity Analyst, Wells Fargo Investment Institute | analyst | Sameer Samana | wellsfargoadvisors.com chart-of-week (10-06 issue) |
| Nicole Torskiy | Director of Economic Research, Nasdaq | vp | Phil Mackintosh | nasdaq.com/about/our-people/nicole-torskiy |
| Behnood Noei, CFA | Director of Fixed Income, WisdomTree | vp | Kevin Flanagan | wisdomtree.com/us/insights/contributors/behnood-noei |

The split is 2 analyst and 2 vp, with 0 MD and 0 recruiter, so the quota is met. All four are recruiting lane; Auctus, Alt. Ego and college got none this pass. The lane still has no `recruiter` file, and 3 passes on 10-10 dead-ended on that (les-00039).

**Rejected:** David Easthope and Jesse Forster at Greenwich run teams, so they fail the junior test. Four other Greenwich MS&T members are named without a printed title. Rosenblatt's analysts were already ruled out in `justin-schack.md`. Academy Securities' site names only MDs. Two WFII names had no readable byline. No 2025–26 SHU alumni page names an analyst or associate who isn't already in the CRM. Michael Normyle at Nasdaq is already named in `phil-mackintosh.md`.

## Gate finding (corrects the 10-11 version of this brief)

The 10-11 brief said file-mode `score` builds anchors from `source_urls`. **That was wrong.** `score.py:anchors_for` builds them from the contact's `role` and `firm` fields plus any `## Why them` / `## Talking point` section, filtered by how rare each token is in the lane. Sagal's old note failed because it said "WFII", which matches nothing in his role ("Wells Fargo Investment Institute"). Noei's old note failed because it never named WisdomTree. Retrieving the permalinks made the hooks sharper and checkable, but naming the firm is what cleared the anchor. **Rule:** a draft must name the recipient's firm as it is written in the `firm:` or `role:` field, or the gate hard-fails it no matter how specific the hook is.

## Still open

1. Title drift, flagged and not fixed. Flanagan is now "Head of Investment and Fixed Income Strategy"; Samana is now "Head of Global Equity and Real Asset Strategy". Neither note above states an MD title, so neither is affected.
2. `recruiter` tier: still 0 files.

Nothing was sent, scheduled or automated. No LinkedIn action of any kind. Pages were read headless and only on public firm sites: WisdomTree's article and wellsfargoadvisors.com.
