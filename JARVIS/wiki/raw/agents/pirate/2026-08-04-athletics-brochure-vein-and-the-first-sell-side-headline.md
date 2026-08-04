---
title: "Pirate — the athletics brochure vein, and the first sell-side headline for Nov 4"
date: 2026-08-04
agent: pirate
area: network/alumni
type: agent-brief
tags: [seton-hall, hall-street-fund, alumni, sourcing, outreach, sell-side, securitized-products]
---

# Pirate run — 2026-08-04

**Mode:** source + draft.
**Result:** 2 net-new verified alumni, 1 unverified, 6 exclusion rows, 4 drafts.
**Nothing was sent. Kenneth sends every touch.**

## The one line that matters

The Hall Street Fund's proposed **markets alumni panel on Wed Nov 4, 2026** is thirteen weeks
out, needs three panelists, has **zero confirmed and zero invites sent** — and until this run it
had no tier-1 markets seat among its warm names. It has one now.

## Kevin Grier — the best-matched invite in the CRM

Seton Hall Athletics' **14th Annual Patrick M. and Mary Ann Pfaff Murray Leadership Forum**,
**Tuesday Oct 22 2024, Bethany Hall, 7:00–8:30 p.m.**, seated three panelists. One was **Kevin
Grier**, then Managing Director in **Securitized Product Sales at Mizuho Americas** — 20+ years
in MBS, ABS, RMBS and CMBS, previously **UBS**, **Cantor Fitzgerald**, and five years at
**Performance Trust Capital Partners** as a top producer in structured product sales. **B.S.
Finance, Seton Hall**; BIG EAST scholar-athlete in 2003 and 2004.

Four reasons he outranks every other name for Nov 4:

1. **Tier 1, sell-side sales.** Every other warm name in the file is wealth (Richards), DCM
   (Kruse), venture (Felbinger) or legal (De Almeida). Grier is the desk itself.
2. **He has already done this exact event** — same building, same moderated-panel-plus-networking
   structure, same university, unpaid, 21 months ago.
3. **Athlete-to-Wall-Street**, like Nzei: the "reachable from here" story a freshman-heavy room
   can actually use.
4. **He complements Glory rather than duplicating her** — she structures and issues securitized
   product at Morgan Stanley, he distributes it.

**Two things a careless draft would get wrong.** He **left Mizuho in September 2025** — FINRA
BrokerCheck (CRD# 4807055) shows registration with **Bay Crest Partners, LLC** since 09/30/2025,
and Bay Crest publishes no team page, so his current *title* cannot be sourced. And **no class
year is published anywhere**. Draft W therefore names neither firm and no year, and leads with
the panel he actually sat on. An event an alum attended cannot go stale; a title can, and this
one did.

## Aidan Kelly '24 — Goldman Sachs Asset Management, XIG

Seton Hall's own article on the **annual Buccino alumni panel (Friday, April 4)** prints him as
"a 2024 business graduate, who is an Analyst with Goldman Sachs Asset Management XIG." Class
year, degree area, firm, title and a documented unpaid panel appearance in one university
sentence — the cleanest gate clearance since Richards.

XIG allocates to and diligences external managers, which is close to what the fund's analysts do
with a $155k book, one very large step up. He is two years out, so he is not the billing — he is
the third chair, the recruiting-realism voice, and the likeliest yes in the file.

## The new vein: Seton Hall Athletics event brochure PDFs

Better formatted than any colloquium agenda: full bios with firm, title, career history and
school, plus the run of show. It produced Grier in a single read.

**Handling.** `shupirates.com/documents/...` serves an **HTML wrapper, not a PDF** — `pdftotext`
fails with "may not be a PDF file." The real file sits on the SIDEARM S3 bucket and its URL is
inside the wrapper:

```
curl -sL https://shupirates.com/documents/2024/10/17/Leadership_Forum_Brochure_2024.pdf -o w.html
grep -o 'https[^"]*\.pdf' w.html
```

No 2025 or 2026 edition surfaced on any query. Worth hunting each October.

**Bonus, and it settles a design question:** the brochure's run of show is 7:00 welcome /
7:05–8:00 moderated panel / 8:00–8:15 open audience questions / 8:15 closing / 8:15–8:30
small-group networking. That is the fund's Nov 4 plan, already validated by the university.
Use it verbatim and stop justifying the format — Seton Hall now has **four** documented alumni
panel precedents, three of them in Bethany Hall.

## The strategy that is now closed

"Take a Seton-Hall-confirmed class year, find the title firm-side" looked like the clean inverse
of the class-year wall. Tested on the five un-worked alumni from the March 2026 Buccino virtual
panel: **zero pipeline rows.** Seton Hall prints years and no titles; those five have titles only
on LinkedIn and aggregators. Firms publish bios for *senior* people, whose class years Seton Hall
stopped printing decades ago. **The wall has two sides and they do not meet.**

## Drafts — written, not sent

| Draft | Person | Ask | Channel | Chars | Send | Follow-up |
|---|---|---|---|---|---|---|
| **W** | Kevin Grier | Nov 4 panel seat, 45 min, Bethany Hall | LinkedIn note | **290/300** | Wed Aug 12 | no reply by Aug 26 → W2 |
| W2 | Kevin Grier | same, with Zoom / judge-one-round fallback | LinkedIn | 248/300 | Aug 26 | no reply by Sept 9 → `quiet`, spring |
| **X** | Aidan Kelly '24 | Nov 4 panel seat, Bethany Hall or Zoom | LinkedIn note | **291/300** | Wed Aug 12 | no reply by Aug 26 → X2 |
| X2 | Aidan Kelly '24 | same, with 20-min two-analyst call fallback | LinkedIn | 226/300 | Aug 26 | no reply by Sept 9 → `quiet`, spring |

All four are LinkedIn notes because no public email exists for either man and this file does not
pattern-guess addresses. Full text in `areas/network/alumni/pipeline.md`.

## What is actually blocking this file

Not sourcing. **Six drafts (P, Q, R, T, W, X) are written and unsent, and Nov 4 is thirteen
weeks out.** A seventh draft does not fill a chair. Two asks of Kenneth, unchanged and now
overdue:

1. **Send W and X on Aug 12**, and Q and T alongside them.
2. **The analyst headcount** — `[FILL: N]` still appears in every draft, because `pirate` will
   not invent a number for the one line that makes the room feel real.

And the standing highest-leverage item: **Draft S to Dean Schild**, asking Stillman to confirm
class years from university records, written 2026-08-02 and still unsent. One reply converts up
to eleven fully-sourced senior names into pipeline rows at once.

## Files updated

- `areas/network/alumni/pipeline.md` — 2 verified rows, the 2026-08-04 analysis, Drafts W/W2/X/X2.
- `areas/network/alumni/events.md` — Nov 4 constraint stated in one line, revised invite order,
  fourth panel precedent, the brochure-vein recipe, the validated run of show.
- `areas/network/alumni/unverified.md` — Mehok '11, six exclusion rows, the closed-strategy note,
  and the 2026-08-04 dry/productive log.
- `areas/network/pirate/state.md` — run log.
