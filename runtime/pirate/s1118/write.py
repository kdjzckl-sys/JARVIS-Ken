import datetime as dt, os
os.chdir('C:/Users/lionelke/Downloads/JARVIS')
D = dt.date
for d, w in [(D(2026,12,17),'Thu'),(D(2026,12,18),'Fri'),(D(2026,12,30),'Wed'),(D(2027,1,4),'Mon'),(D(2027,1,8),'Fri'),(D(2027,1,29),'Fri'),(D(2027,2,9),'Tue'),(D(2027,2,12),'Fri'),(D(2027,3,2),'Tue')]:
    assert d.strftime('%a') == w, (d, w)
now = dt.datetime.now().strftime('%Y-%m-%d %H:%M')
DY = "Kevin: I'm a PM at Hall Street Fund, Seton Hall's student-run fund. You went from Stillman to a special situations trading desk to Merrill. Would you do 30 min on Zoom with two of our analysts, Tue Mar 2 at 6pm ET? A 15-min call works too; a no is fine. Kenneth Lionel"
DW2 = "Jenny, thanks for connecting. Following up on Tue Feb 9 at 6pm ET: 30 min on Zoom with two Hall Street Fund analysts, on the advisor path you've already walked Seton Hall students through twice. A 15-min call works too, and a no is fine. Kenneth Lionel, PM, Hall Street Fund"
a, b = len(DY), len(DW2)
assert a <= 300 and b <= 300
print('DY', a, 'DW2', b)

P = f"""

## 2026-11-19: ZERO VERIFIED NET-NEW. MERRILL `c_education` RUN OUT OF REGION (PA, FL, MA, DC, MD): 2,119 PAGES, 2 SETON HALL HITS, 0 CLASS YEARS. DRAFTS DY (CULLEN, TRADING-DESK START), DW2 (DALY NUDGE), DX2 (MCCARTHY FOLLOW-UP)

**Verdict on sourcing: 0 net-new verified against a 5-10 target. The sourcing half failed, and it isn't padded.** Two Seton Hall-tied names surfaced. Neither has a class year on any page read, so both go to `unverified.md`. No row is added to this table.

**The door.** Merrill's `c_education` is the only advisor door that has ever printed a class year (MEMORY 11-17). It had been run for NJ, NY and CT only. This pass took it out of region. State pages (`/sites/<st>`) return the same JS fallback as guessed slugs (190,028 bytes, 0 links), so office slugs were harvested from 6 web searches restricted to advisor.ml.com. Then `runtime/pirate/s1118/crawl3.py` crawled them (href + JSON-slug follow, depth 3).

| Wave | Seeds | Pages | Errors | Seton Hall hits | Verified |
|---|---|---|---|---|---|
| PA | 11 (Pittsburgh x2, Sewickley, Williamsport, Wayne, Allentown, Greensburg, Doylestown, Reading, Chambersburg, a Philadelphia team) | 398 | 1 | 0 | 0 |
| FL | 12 (Orlando, Ft Lauderdale, Tampa, Gainesville, St Pete, Sarasota, Clearwater, Ocala, Jacksonville, Lakeland, Bradenton, Pensacola) | 561 | 1 | 1 | 0 |
| MA | 9 (Boston x2, Hingham, Andover, Worcester, Beverly, Springfield, Wellesley, Cambridge) | 531 | 2 | 1 | 0 |
| DC | 1 (1800 K St) | 235 | 3 | 0 | 0 |
| MD | 1 (Towson) | 45 | 0 | 0 | 0 |
| FL wave 2 | Boca Raton office + 9 team pages | 127 | 1 | 0 | 0 |
| PA wave 2 | Yardley, Lancaster, Scranton, Jenkintown, Blue Bell | 222 | 0 | 0 | 0 |
| **Total** | **49 seeds** | **2,119** | **8** | **2** | **0** |

**The two hits.** (1) **Kevin Cullen**, listed on the Cafaro Group team page (Wellesley MA), though his own record's slug points to Merrill **Red Bank NJ** (The Cullen Wealth Management Group). Merrill prints "Bachelor's Degree, Seton Hall University" in `c_educationDisplay`, and the bio says Stillman. There's no `endDate`, and his individual slug returns the fallback page, so no year can be read. The bio: career start in 2000, Assistant Trader on a firm's Special Situations Desk, at Merrill since 2007. He isn't in this file. The Cullen already banked is James P. (Schafer Cullen), a different person. (2) **Mary Ann (surname not captured)**, Cohen Wealth Management Group, Merrill Bradenton FL: "attended several courses at Seton Hall University's Institute of Banking". That's coursework, not a degree, so she's a standing exclusion under the same rule as Hayek.

**Yield read.** NJ: 390 profiles, 9 verified. NY: ~1,000 profiles, 4 verified. CT: 481 pages, 0. Out of region: 2,119 pages, 0. Seton Hall density on Merrill collapses outside NJ/NY. **The Merrill door is closed. Do not rerun it for another state.**

**Binding constraint, unchanged:** 0 `sent` statuses. No dated event is short on asks.

### DRAFTS WRITTEN: DY, DW2, DX2

**Why these three.** Cullen is the first name in weeks whose career started on a trading desk, and S&T is the fund's own interest. Every spring seat is a wealth story. He gets his own date three weeks after Feb 9, so the Kenneth-hosted Tuesdays never run four in a row. DW2 and DX2 are the two follow-ups the 11-17 re-fire left "not yet written". Warm before cold: Daly has already spoken to Seton Hall students twice. **Warm sends still go first:** CV (Advancement), DE (Glory), DF (Gaudenzi).

### DRAFT DY: Kevin Cullen · Merrill Wealth Management, Wealth Management Advisor (CPFA, CRPC), The Cullen Wealth Management Group, Red Bank NJ · Seton Hall bachelor's per Merrill, year unprinted (UNVERIFIED row) · COLD FIRST TOUCH · LinkedIn connection note ({a}/300) to the profile Merrill's own page links (linkedin.com/in/kevincullen) · send **Fri 2026-12-18**

- **Ask:** Desk-to-wealth Zoom, **Tue 2027-03-02, 6:00pm ET, 30 min, two Hall Street Fund analysts.** **Fallback:** a 15-min call. **Out:** "a no is fine."
- **Why him:** he started in 2000 as an assistant trader on a special situations desk, then built a Merrill wealth practice from 2007. Analysts keep asking about the S&T-to-wealth path, and no other spring guest has walked it.
- **Guardrails:** no class year, no "fellow Pirate", no Forbes ranking, no AUM, no Auctus, no Alt. Ego. Before sending, Kenneth confirms the linked LinkedIn profile is this Kevin Cullen (Merrill, Red Bank). If it isn't him, the same text goes in the contact form on his Merrill page. The firm phone on the page is not used.
- **Gate:** Kenneth confirms two analysts for Mar 2 by **Thu 12-17**. Unconfirmed → hold DY and re-date once.
- **Follow-up trigger:** accepted, no reply by **Fri 2027-01-08** → one nudge (not yet written). Quiet by **Fri 2027-02-12** → `quiet`, next touch fall 2027.

> {DY}

### DRAFT DW2: Jenny Daly follow-up · LinkedIn message to a 1st-degree connection ({b} chars, under 300) · send **Wed 2026-12-30** ONLY IF DW went out on 12-16, she accepted, and she hasn't replied. **Void otherwise.**

- **Ask / fallback / out:** unchanged from DW: Advisor Zoom 3, Tue 2027-02-09, 6:00pm ET, 30 min, two analysts / 15-min call / a no is fine.
- **Why her:** the talk she's already given twice to this school's students. Still no alumni claim, since her Seton Hall degree is unconfirmed.
- **Trigger:** quiet by **Fri 2027-01-29** → `quiet`, next touch fall 2027. There is no third touch.

> {DW2}

### DRAFT DX2: John McCarthy follow-up · in-thread email reply to DX (johnmccarthy@janney.com, printed on both Janney team pages) · send **Mon 2027-01-04** ONLY IF DX went out on 12-17 with no reply. **Void otherwise.** (DX's trigger date, Thu 12-31, is New Year's Eve, so this moves to the first business Monday.)

- **Ask / fallback / out:** unchanged from DX: Advisor Zoom 3, Tue 2027-02-09, 6:45pm ET, 30 min, two analysts / 15-min call that week / one line back.
- **Trigger:** quiet by **Fri 2027-01-29** → `quiet`, next touch fall 2027.

> **Subject:** Re: Hall Street Fund: 30 min on Zoom, Tue Feb 9?
>
> John,
>
> Following up on the note below. Tuesday, February 9 at 6:45pm ET, 30 minutes on Zoom with two Hall Street Fund analysts, nothing to prepare. You're in the client seat on a wealth team, the seat our analysts can reach straight from the fund. That's why we asked you.
>
> If the evening doesn't work, a 15-minute call any day that week does. If it's a no, one line back and I'll close the loop.
>
> Kenneth Lionel
> Portfolio Manager, Hall Street Fund
> Seton Hall University, Stillman School of Business

**Long-horizon observation:** none. **Handoffs to extro:** none.
"""

E = f"""

## 2026-11-19: THE BINDING CONSTRAINT, IN ONE LINE

**Still the send verb (0 `sent` statuses).** No dated event is short on asks. This pass opens one evening for the only trading-desk story in the file. It sits three weeks after Feb 9 so the Kenneth-hosted Tuesdays don't run four in a row. It isn't a fund evening, so the Thursday hold rule doesn't apply.

```
### Desk-to-wealth Zoom (Kenneth-hosted, 2 analysts) — 2027-03-02 (Tue), 6pm ET   [NEW 2026-11-19]
format: speaker, 30-min Zoom · not a fund-calendar evening, no room, no fund sign-off
duration: 30 min
audience: two Hall Street Fund analysts
need: 1 guest (a 6:45 seat opens only after Cullen says yes)
confirmed: none
gate: Kenneth confirms two analysts for Mar 2 by Thu 12-17; unconfirmed → hold DY, re-date once
6:00pm ET: Cullen, Merrill WMA (Red Bank NJ), started as an assistant trader on a special situations desk, Seton Hall bachelor's (year unprinted)    DY, LinkedIn {a}/300, send Fri 12-18
at risk: (1) the send verb; (2) Cullen is an unverified row, so Kenneth confirms the LinkedIn match before sending

### Advisor Zoom 3 (2-09)   [UPDATED 2026-11-19: both follow-ups written]
DW2 Daly nudge, LinkedIn message {b} chars, send Wed 12-30 only if DW went out + she accepted + no reply
DX2 McCarthy in-thread follow-up, send Mon 2027-01-04 (moved off New Year's Eve) only if DX went out + no reply

### Every other evening   [UNCHANGED]
```

Weekdays checked with Python datetime: Thu 12-17, Fri 12-18, Wed 12-30, Mon 2027-01-04, Fri 2027-01-08, Fri 2027-01-29, Tue 2027-02-09, Fri 2027-02-12, Tue 2027-03-02.
"""

U = """

## 2026-11-19: two near-misses from the Merrill out-of-region crawl (PA/FL/MA/DC/MD, 2,119 pages). Both fail the class-year or degree field

| Name | Firm / seat (as printed) | Seton Hall tie (as printed) | Missing | Source | Note |
|---|---|---|---|---|---|
| **Kevin Cullen** | Merrill Wealth Management, Wealth Management Advisor (CPFA, CRPC, PIA, RAFA), The Cullen Wealth Management Group, Red Bank NJ; also listed on the Cafaro Group page (Wellesley MA) | `c_educationDisplay`: "Bachelor's Degree, Seton Hall University"; bio: "earned his bachelor's degree from the W. Paul Stillman School of Business at Seton Hall University" | class year (no `endDate`; individual slug returns the fallback page) | https://advisor.ml.com/sites/ma/wellesley-ma/cafarogroup | Career start 2000, assistant trader on a Special Situations Desk, at Merrill since 2007. **Drafted as DY** (no year in copy). Not James P. Cullen |
| **Mary Ann (surname not captured)** | Merrill, Cohen Wealth Management Group, Bradenton FL: team technology/operations and client communications | "attended several courses at Seton Hall University's Institute of Banking" | a degree (coursework only), surname, class year | https://advisor.ml.com/sites/fl/bradenton-fl/cohenwealthmanagementgroup | **Standing exclusion:** attended, no degree (same rule as Hayek) |
"""

S = f"""- {now} | sourced 0 / drafted 3 (DY Cullen LinkedIn {a}/300 Fri 12-18, new Desk-to-wealth Zoom Tue 2027-03-02, gated on 2 analysts by Thu 12-17; DW2 Daly nudge Wed 12-30; DX2 McCarthy follow-up Mon 2027-01-04; both follow-ups void if parent unsent); door = Merrill c_education out of region (PA/FL/MA/DC/MD), 49 seeds / 2,119 pages / 8 err / 2 SHU hits / 0 class years, 2 to unverified; Merrill door CLOSED; UNDER-DELIVERED on sourcing, not padded | slug: pirate-alumni
<!-- draft-count: 3 -->
"""

M = """- 2026-11-19: Merrill `c_education` out of region is dead: PA/FL/MA/DC/MD, 49 office/team seeds, 2,119 pages, 2 Seton Hall hits, 0 class years (CT was already 481/0). State pages `/sites/<st>` are the same JS fallback as guessed slugs (190,028 bytes). Real office slugs come from WebSearch with allowed_domains advisor.ml.com, about 10 per query. Team pages carry `c_educationDisplay` (degree + school, NO endDate), which is not enough for the gate. Kevin Cullen (Red Bank NJ, Seton Hall bachelor's, year unprinted, ex-assistant trader) went to unverified and was drafted as DY. Merrill door CLOSED; don't rerun it by state. Script runtime/pirate/s1118/crawl3.py.
"""

BR = f"""---
type: agent-brief
agent: pirate
date: 2026-11-19
slug: pirate-alumni
---

# Pirate alumni pass, 2026-11-19: 0 verified net-new, 3 drafts

**Mode:** source + draft. **Result:** sourced 0 / drafted 3. **Sourcing under-delivered against the 5-10 target.** Not padded.

## What ran
Merrill's `c_education` field is the only advisor door that has ever printed a class year. This pass took it out of region: 49 office/team seeds across PA, FL, MA, DC and MD, harvested by web search because the state pages are JS fallbacks. 2,119 pages, 8 errors, 2 Seton Hall hits, 0 class years. NJ yielded 9 and NY 4; CT, and now everywhere else, yields 0. **The Merrill door is closed.**

## Near-misses (to `areas/network/alumni/unverified.md`)
- **Kevin Cullen**, Merrill WMA, Red Bank NJ. Seton Hall bachelor's per Merrill, year unprinted. Started as an assistant trader on a special situations desk (2000), at Merrill since 2007. [source](https://advisor.ml.com/sites/ma/wellesley-ma/cafarogroup)
- **Mary Ann** (surname not captured), Merrill Bradenton FL. Institute of Banking courses only, so a standing exclusion.

## Drafts (in `areas/network/alumni/pipeline.md`; Kenneth sends every one)
- **DY**, Cullen, LinkedIn {a}/300, send Fri 12-18. New **Desk-to-wealth Zoom, Tue 2027-03-02 6pm ET**, 30 min, two analysts. Gate: two analysts confirmed by Thu 12-17, and Kenneth confirms the LinkedIn match first.
- **DW2**, Daly nudge, LinkedIn message ({b} chars), Wed 12-30. Void unless DW went out and she accepted.
- **DX2**, McCarthy in-thread follow-up, Mon 2027-01-04. Void unless DX went out.

## Binding constraint
0 `sent` statuses across the whole pipeline. Warm sends go first: CV (Advancement), DE (Glory), DF (Gaudenzi). Sourcing is not the bottleneck. The send verb is.

## Next door
Every wealth/advisor door is now run. The next real yield is a markets seat (S&T, research or buy-side) with a Seton Hall degree line. That's an interactive LinkedIn read Kenneth drives, not a crawl.

**Long-horizon observation:** none. **Handoffs to extro:** none.
"""


def ap(p, t):
    with open(p, 'a', encoding='utf-8', newline='') as f:
        f.write(t)


ap('areas/network/alumni/pipeline.md', P)
ap('areas/network/alumni/events.md', E)
ap('areas/network/alumni/unverified.md', U)
ap('areas/network/pirate/state.md', S)
ap('os/career/agents/pirate/MEMORY.md', M)
os.makedirs('JARVIS/wiki/raw/agents/pirate', exist_ok=True)
bp = 'JARVIS/wiki/raw/agents/pirate/2026-11-19-pirate-alumni.md'
if os.path.exists(bp):
    bp = bp.replace('.md', '-2.md')
with open(bp, 'w', encoding='utf-8', newline='') as f:
    f.write(BR)
print('brief', bp)
