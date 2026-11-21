"""pirate 2026-11-21: append this pass's blocks to the alumni CRM files, the state log and MEMORY.md.
Verifies weekdays and the LinkedIn character count before writing. Run: py -3 -I append.py"""
import datetime as dt
import pathlib

ROOT = pathlib.Path(r"C:\Users\lionelke\Downloads\JARVIS")
NOW = dt.datetime.now().strftime("%Y-%m-%d %H:%M")

DY2 = ("Kevin, thanks for connecting. Following up on Tue Mar 2 at 6pm ET: 30 min on Zoom with two "
       "Hall Street Fund analysts on the trading-desk-to-Merrill path. A 15-min call works too, and a "
       "no is fine. Kenneth Lionel, PM, Hall Street Fund")
N = len(DY2)
assert N <= 300, N

for d, wd in [("2027-01-08", "Fri"), ("2027-01-12", "Tue"), ("2027-01-26", "Tue"), ("2027-02-12", "Fri"),
              ("2027-02-19", "Fri"), ("2027-03-02", "Tue"), ("2027-03-16", "Tue"), ("2027-01-05", "Tue")]:
    got = dt.date.fromisoformat(d).strftime("%a")
    assert got == wd, (d, got, wd)

PIPE = f"""

## 2026-11-21: ZERO VERIFIED NET-NEW. YEAR-PHRASED SEARCHES, HIRE RELEASES AND AWARD LISTS (NJBIZ, INVESTMENTNEWS, ROI-NJ) RETURN NO NAME THAT PASSES THE GATE. DRAFTS DZ (WARD, VIA ADVANCEMENT) AND DY2 (CULLEN NUDGE)

**Verdict on sourcing: 0 net-new verified against a 5-10 target. The sourcing half failed, and it isn't padded.** Two near-misses go to `unverified.md` (Stephen Ward, David Puccia). No row is added to this table.

**The doors (direct, no workers: the box sat at 3.7 GB free, 90% commit).** About 13 searches and 13 fetches. Script: `runtime/pirate/s1121/fetch.py`.

| Door | Calls | Result |
|---|---|---|
| Year-phrased searches ("graduated from Seton Hall University in", "from Seton Hall University in 2018-2021", "class of 2021-2023" + bulge brackets, "earned his bachelor" + trading MD hires 2026, "B.S. in Finance" + PM/analyst) | 6 searches | Only names already in this file (O'Brien, Glory, Malgieri, Galan, Sumereau, Youngberg, Kelly) |
| Raymond James + Stifel, site-restricted | 2 searches | 0 Seton Hall bios on either domain. One off-domain hit (Puccia, citybiz, 403 to fetch) |
| Hire releases (B. Riley NY institutional S&T desk, ThinkEquity/Terranova, Meraki/Savitz, Markets Media) | 4 fetches | 0 Seton Hall mentions (abfjournal refused the connection) |
| NJBIZ Forty Under 40 (2023, 2025, 2026) + 2025 Leaders in Finance | 4 fetches | All four return **403** to a fetch. The list pages can't be read from this box |
| InvestmentNews Rising Stars under 40 (two editions) | 2 fetches | 0 Seton Hall mentions in 69,689 characters |
| ROI-NJ Influencers (finance, banking, higher ed) | 1 search | 0 Seton Hall markets names |
| Many Are One gala honorees | 2 searches | One new name, **Stephen Ward '98**. Every source is a search summary, and his current seat conflicts → `unverified.md` |

**Binding constraint, unchanged:** 0 `sent` statuses. No dated event is short on asks. **Warm sends still go first:** CV (Advancement), DE (Glory), DF (Gaudenzi).

### DRAFTS WRITTEN: DZ, DY2

**Why these two.** DY2 is the nudge DY's own trigger left "not yet written". DZ is the one new name this pass found. He's also the only name in weeks that Seton Hall itself has honored, so the cheapest channel is the office that honored him: Advancement, the same route as CV. No email gets guessed, and Advancement decides whether to forward.

### DRAFT DZ: Stephen Ward · venture investor in cybersecurity (Brightmind Partners per TechCrunch + Crunchbase; Insight Partners MD per older profiles, CONFLICT) · Seton Hall B.A. 1998 per a Crunchbase snippet (UNVERIFIED row) · WARM-INSTITUTIONAL, via Seton Hall Advancement · email to the same Advancement address Draft CV uses · send **Tue 2027-01-12** (Advancement is closed over winter break)

- **Ask:** Operator-to-investor Zoom, **Tue 2027-03-16, 6:00pm ET, 30 min, two Hall Street Fund analysts, Kenneth hosting.** **Fallback:** a 15-min call that week. **Out:** "one line back and I'll close the loop."
- **Why him:** he moved from the operating side of cybersecurity to investing in it. Every tech name the analysts pitch carries cyber risk they have to underwrite, and no spring guest has sat on both sides.
- **Guardrails:** no class year, no award, no firm name in the text, since all three are unread or conflicting. No "fellow Pirate", no Auctus, no Alt. Ego. Before sending, Kenneth confirms with CV's Advancement contact (or one page-read of shu.edu/many-are-one/honorees.html) that this is the 2025 Many Are One honoree.
- **Gate:** Kenneth confirms two analysts for Mar 16 by **Fri 2027-01-08**, and checks Mar 16 against Seton Hall's spring-break week. Unconfirmed → hold DZ and re-date once.
- **Follow-up trigger:** no reply by **Tue 2027-01-26** → one in-thread follow-up (not yet written). Quiet by **Fri 2027-02-19** → `quiet`, next touch fall 2027.

> **Subject:** Hall Street Fund: a 30-minute Zoom with Stephen Ward, Tue Mar 16?
>
> Hello,
>
> I'm a Portfolio Manager at Hall Street Fund, the student-managed investment fund in the Stillman School. We'd like to invite Stephen Ward to a 30-minute Zoom with two of our analysts on Tuesday, March 16 at 6:00pm ET. There's nothing to prepare. He talks about his seat for ten minutes and takes questions.
>
> Why him: he moved from the operating side of cybersecurity to investing in it. Our analysts have to underwrite cyber risk in every tech name they pitch, and nobody on our spring calendar has sat on both sides of it.
>
> If you're able to pass this along, a 15-minute call any day that week works too if the evening doesn't. If it isn't a fit, one line back and I'll close the loop.
>
> Kenneth Lionel
> Portfolio Manager, Hall Street Fund
> Seton Hall University, Stillman School of Business

### DRAFT DY2: Kevin Cullen nudge · LinkedIn message to a 1st-degree connection ({N}/300) · send **Fri 2027-01-08** ONLY IF DY went out on 12-18, he accepted, and he hasn't replied. **Void otherwise.**

- **Ask / fallback / out:** unchanged from DY: Desk-to-wealth Zoom, Tue 2027-03-02, 6:00pm ET, 30 min, two analysts / 15-min call / a no is fine.
- **Guardrails:** unchanged from DY. No class year, and Kenneth has already confirmed the profile match before DY.
- **Trigger:** quiet by **Fri 2027-02-12** → `quiet` (DY's date), next touch fall 2027. There is no third touch.

> {DY2}

**Long-horizon observation:** none. Ward's lane (cyber venture) is not an Auctus or Alt. Ego fit, and nothing goes near a draft anyway. **Handoffs to extro:** none.
"""

EVENTS = f"""

## 2026-11-21: THE BINDING CONSTRAINT, IN ONE LINE

**Still the send verb (0 `sent` statuses).** No dated event is short on asks. This pass opens one evening for the one new name it found. It sits two weeks after Mar 2, so the Kenneth-hosted Tuesdays never run more than three in a row.

```
### Operator-to-investor Zoom (Kenneth-hosted, 2 analysts) — 2027-03-16 (Tue), 6pm ET   [NEW 2026-11-21]
format: speaker, 30-min Zoom · not a fund-calendar evening, no room, no fund sign-off
duration: 30 min
audience: two Hall Street Fund analysts
need: 1 guest
confirmed: none
gate: Kenneth confirms two analysts for Mar 16 by Fri 2027-01-08 and checks it against SHU spring break; unconfirmed → hold DZ, re-date once
6:00pm ET: Stephen Ward, cyber venture investor (Brightmind / Insight conflict), Seton Hall B.A. '98 per Crunchbase snippet (UNVERIFIED)    DZ, email via Advancement, send Tue 2027-01-12
at risk: (1) the send verb; (2) Ward is an unverified row, so Advancement or one page-read confirms identity before send; (3) spring-break overlap

### Desk-to-wealth Zoom (3-02)   [UPDATED 2026-11-21: nudge written]
DY2 Cullen nudge, LinkedIn message {N}/300, send Fri 2027-01-08 only if DY went out 12-18 + he accepted + no reply

### Every other evening   [UNCHANGED]
```

Weekdays checked with Python datetime: Fri 2027-01-08, Tue 2027-01-12, Tue 2027-01-26, Fri 2027-02-12, Fri 2027-02-19, Tue 2027-03-02, Tue 2027-03-16.
"""

UNVER = """

## 2026-11-21: two near-misses from award lists and a site-restricted search. Both fail on a page-read, and one also fails on the current seat

| Name | Firm / seat (as printed) | Seton Hall tie (as printed) | Missing | Source | Note |
|---|---|---|---|---|---|
| **Stephen Ward** | **CONFLICT:** Founder & Managing Partner, Brightmind Partners (TechCrunch author page; Crunchbase says he co-founded it Aug 2024 after three years at Insight) vs. Managing Director, cybersecurity, Insight Partners (mergr, theorg, abnormal.ai speaker pages). Earlier: CISO, The Home Depot (one profile) | Crunchbase snippet: "Seton Hall University, B.A. Criminal Justice/Police Science, 1995-1998". TechCrunch: "graduate of Seton Hall University". A search summary of shu.edu Many Are One coverage names "Stephen Ward '98", 2025 Most Distinguished Alumnus | a page-read of any source (all search-summary only) + which seat is current | https://www.crunchbase.com/person/stephen-ward-a8ec · https://techcrunch.com/author/stephen-ward/ · https://www.shu.edu/many-are-one/honorees.html | Venture (cyber), seat tier 4. Drafted as **DZ** via Advancement. Promote on one page-read of the SHU honorees page plus a current-firm confirmation. |
| **David Puccia** | Ramapo Wealth Advisors (article boilerplate: a Raymond James Financial Services affiliate), title not captured | "earned his MBA from Seton Hall University with a concentration in Finance" (search summary of the citybiz article) | title, class year, page-read (citybiz returns **403** to a fetch) | https://www.citybiz.co/?p=228189 | Wealth. Not drafted. |
"""

STATE = (f"\n- {NOW} | sourced 0 / drafted 2 (DZ Ward email via Advancement Tue 2027-01-12, new Operator-to-investor Zoom "
         f"Tue 2027-03-16, gated on 2 analysts by Fri 01-08; DY2 Cullen nudge LinkedIn {N}/300 Fri 2027-01-08, void if DY unsent); "
         "door = year-phrased searches + RJ/Stifel site search + hire releases + award lists (NJBIZ 403 x4, InvestmentNews 0, ROI-NJ 0) "
         "+ Many Are One, ~13 searches + 13 fetches, 2 to unverified (Ward, Puccia); UNDER-DELIVERED on sourcing, not padded | slug: pirate-alumni\n"
         "<!-- draft-count: 2 -->\n")

MEM = ("- 2026-11-21: Award-list and hire-release doors are dry. NJBIZ (Forty Under 40 2023/25/26, Leaders in Finance) returns 403 to "
       "every fetch. InvestmentNews Rising Stars: 0 Seton Hall in 2 editions. ROI-NJ: 0. Raymond James/Stifel site search: 0 on-domain. "
       "Crunchbase/TechCrunch person pages DO print SHU degree + years for tech/VC people (Ward '98), but only as search snippets here. "
       "Untested next door: Seton Hall Magazine class-notes issues on issuu (2024-2026), each name re-confirmed on a current firm page. "
       "Script runtime/pirate/s1121/fetch.py.\n")

BRIEF = ROOT / "JARVIS/wiki/raw/agents/pirate/2026-11-21-pirate-alumni.md"
targets = [
    (ROOT / "areas/network/alumni/pipeline.md", PIPE),
    (ROOT / "areas/network/alumni/events.md", EVENTS),
    (ROOT / "areas/network/alumni/unverified.md", UNVER),
    (ROOT / "areas/network/pirate/state.md", STATE),
    (ROOT / "os/career/agents/pirate/MEMORY.md", MEM),
]
for path, block in targets:
    before = path.stat().st_size
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(block)
    print(f"{path.name}: {before} -> {path.stat().st_size} bytes")

b = BRIEF.read_text(encoding="utf-8").replace("{DY2_LEN}", str(N)).replace("{NOW}", NOW)
BRIEF.write_text(b, encoding="utf-8", newline="\n")
print("brief:", BRIEF.stat().st_size, "bytes; placeholders left:", b.count("{DY2_LEN}") + b.count("{NOW}"))
print("DY2 chars:", N, "| run time:", NOW)
