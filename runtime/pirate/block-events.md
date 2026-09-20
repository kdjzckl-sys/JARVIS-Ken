## 2026-09-19 — THE BINDING CONSTRAINT, IN ONE LINE

**Eighth consecutive week unchanged, and it is still not a sourcing problem: the CRM now holds 59 written drafts
against `54 drafted / 23 sourced / 0 sent`. Every event on this page is short of speakers for exactly one reason —
no invitation has ever left Kenneth's outbox.**

### What changed on the roster this run

**No event gained a confirmed speaker. No event was re-dated. No event was created. No event invitation was written.**

The stop rule was re-tested in both forms before anything was drafted — `grep -c 'status:[ ]se[n]t'` → **0** (exit 1),
and the column-form `awk` tally → **0 rows with status `sent`**. **The judge lane stays closed and the Nov 4 panel
lane stays suspended.** The two new drafts are **BR (Guevara)** and **BS (Kelly)**, and **neither is a judge ask and
neither is an event invitation.**

**Bethany Hall 118 is still not booked.** Wed Oct 7, Oct 14, Nov 4 and Nov 11 have been open since 2026-07-29 and
**this run wrote nothing into any of them, for the fifth consecutive run, deliberately.** The list does not get
longer while it is suspended.

### THE FINDING THIS PAGE MUST ACT ON: the send queue is a THURSDAY queue that has been calling itself Wednesday

**Checked against a real calendar, not by eye.** `2026-09-16` is a Wednesday. **`2026-09-17` is a THURSDAY.** The
queue stepped forward from the correct Wed 09-16 by **one day instead of seven**, then added 7 days repeatedly —
so **every send date from BH through BQ is a Thursday carrying a "Wed" label.**

**No date is moved. Re-dating is barred by the 2026-09-03 stop rule and that rule is not softened here.** What is
corrected is the **day-name**, so the file stops asserting something false about its own schedule. **The table below
is the same ten dates it has always been, with the weekday told truthfully.**

**Second calendar defect from the same check: `BO2` falls on 2026-11-26, which is THANKSGIVING DAY.** Not re-dated —
that is Kenneth's call — but flagged rather than left to fire into an empty inbox.

**The lesson for this page, which is about calendars and therefore owns this:** *a date and a day-name are two
different claims, and this file had been checking neither.* **Any future send date is verified against a real
calendar before it is written down.** Both of this run's new drafts were.

```
### Hall Street Fund - 30-minute alumni Zoom (no room, no date dependency) - rolling
format: 1:1 or 2-analyst Zoom
duration: 30 minutes
audience: TWO analysts, named in the note, not "our club"
need: nothing institutional - this format has no room, no catering and no calendar collision
confirmed: none
invited: Mushock (BH, Thu 09-17) - Mancini (BI, 288/300, Thu 09-24) - Agudelo (BJ, 296/300, Thu 10-01)
         - Makkar (BL, 291/300, Thu 10-08) - Muscara (BK, 288/300, Thu 10-15) - Lovelette (BM, 280/300, Thu 10-22)
         - Catudal (BN, 297/300, Thu 10-29) - Cannone (BO, email to a PUBLISHED address, Thu 11-05)
         - Maher (BP, 283/300, Thu 11-12) - Olaya (BQ, 295/300, Thu 11-19)
         - NEW: Guevara (BR, 281/300, WED 2026-12-02) - Kelly (BS, 277/300, WED 2026-12-09)
at risk: nothing structural. TWELVE weeks are now staged, one send per week, no two first touches
         opening in the same week. The only blocker is the send verb.
```

### THE SEND QUEUE IS NOW TWELVE WEEKS DEEP — 2026-09-17 through 2026-12-09, WITH TRUE WEEKDAYS

| Send | Draft | Who | Ask | Channel | Follow-up | Then |
|---|---|---|---|---|---|---|
| **Thu** 2026-09-17 | **BH** | Ronald Mushock '90, FGCU / the Eagle Fund | 30-min Zoom, fund-to-fund | email | BH2 Thu 10-08 | quiet |
| **Thu** 2026-09-24 | **BI** | Andrew Mancini '09, ATM Capital | 30-min conversation | LinkedIn 288 | BI2 on acceptance | quiet |
| **Thu** 2026-10-01 | **BJ** | Juan Sebastian Agudelo '07, Core Spaces | 30-min Zoom | LinkedIn 296 | BJ2 Thu 10-22 | quiet Thu 11-12 |
| **Thu** 2026-10-08 | **BL** | Prachi Makkar '17, TPG Capital | 30-min Zoom, two analysts | LinkedIn 291 | BL2 Thu 10-29 | quiet Thu 11-19 |
| **Thu** 2026-10-15 | **BK** | Alessio Muscara, BlackRock Princeton | Pathfinder half-day, Zoom fallback | LinkedIn 288 | BK2 Thu 11-05 | quiet Thu 11-26 |
| **Thu** 2026-10-22 | **BM** | Stephen A. Lovelette M.B.A. '85, JMB Financial | 30-min Zoom | LinkedIn 280 | BM2 Thu 11-12 | quiet Thu 12-03 |
| **Thu** 2026-10-29 | **BN** | Steven Catudal '20, Oliver Wyman | 30-min Zoom, two analysts | LinkedIn 297 | BN2 Thu 11-19 | quiet Thu 12-10 |
| **Thu** 2026-11-05 | **BO** | Frank T. Cannone J.D. '91, FBT Gibbons | 30-min Zoom, two analysts | Email, published address | BO2 Thu 11-26 **← THANKSGIVING** | quiet Thu 12-17 |
| **Thu** 2026-11-12 | **BP** | Timothy M. Maher M.A. '07, Wealth Enhancement | 30-min Zoom, two analysts | LinkedIn 283 | BP2 Thu 12-03 | quiet Thu 12-17 |
| **Thu** 2026-11-19 | **BQ** | Nicole Olaya '99, Columbia Bank | 30-min Zoom, two analysts | LinkedIn 295 | BQ2 Thu 12-10 | quiet Thu 12-24 |
| **WED 2026-12-02** | **BR** | **Eric Guevara, Seix Investment Advisors (Park Ridge NJ)** | **30-min Zoom, two analysts** | **LinkedIn 281** | **BR2 Wed 2027-01-13** | **quiet Wed 2027-02-03** |
| **WED 2026-12-09** | **BS** | **Aidan Kelly '24, Goldman Sachs Asset Management XIG** | **30-min Zoom, two analysts** | **LinkedIn 277** | **BS2 Wed 2027-01-20** | **quiet Wed 2027-02-10** |

**Collision check, run rather than assumed.** BR's week (Nov 30–Dec 4) also contains BP2 on Thu 12-03; BS's week
(Dec 7–11) also contains BQ2 on Thu 12-10 and BN's `quiet` marker. **Every collision is a follow-up or a status flip
sitting beside a first touch, which opens no second reply thread. Two first touches still never share a week.**
**Both new sends deliberately skip Thanksgiving week entirely.**

### THE NEW DRAFTS EXIST BECAUSE OF A GAP THIS PAGE HAD NEVER NAMED: "drafted" is not the same as "askable"

**Thirteen rows in `pipeline.md` carry status `drafted` while their ONLY written ask belongs to a lane that is closed
or suspended.** Potter, Kruse, Ferraro, Guevara, Harkin, Roche, Raghavan, Catalano, Kitaigorovski, Kohler and Kelly
are stranded in the **closed judge lane**; Belfatto and Grier are **HELD** in the suspended panel lane.
**Those people are not drafted in any sense that can produce an event. They are unaskable, and the status column
hides it.**

**The file solved this once, for one person, and never generalised it.** On 2026-09-16 Cannone — the best-documented
volunteer judge in the entire CRM — was deliberately given a **30-minute Zoom (BO)** rather than a judge ask,
*because the judge lane was closed.* **BR and BS apply that precedent to the two best markets seats sitting behind
it:**

- **Guevara** is **Portfolio Manager and Head of Leveraged Loan Trading at Seix Investment Advisors, Park Ridge NJ —
  a buy-side trading-desk head thirty-five minutes from campus, and Tier 1.** His only written ask was BE, a judge
  ask dated Wed 2026-09-23 that cannot be sent.
- **Kelly '24** sits at **Goldman Sachs Asset Management's External Investing Group** and **has already said yes to
  Seton Hall students once, unpaid**, on the Buccino in-person alumni panel. His only written ask was Draft X, whose
  Wed 2026-09-16 send date **lapsed unsent.**

**BE and X stay written, unsent, and NOT re-dated. Kenneth sends BR or BE, never both; BS or X, never both.**

### A NOTE FOR THE CALENDAR, FOUND IN SETON HALL'S OWN EVENTS FEED AND NOT A FUND EVENT

Two dated items surfaced this run from `events.shu.edu` that Kenneth may want and that this file does not own:

- **Prudential Panel Discussion and Networking Event — Wed 23 September 2026**, open to Seton Hall students, a panel
  plus a networking hour with Prudential representatives. Prudential is Newark-based and in the fund's target band.
  **This is a room containing markets-adjacent professionals who have already agreed to come to campus for free** —
  the same argument this page makes about the Finance Networking Forum.
  https://events.shu.edu/live/events/50938-prudential-panel-discussion-and-networking-event
- **Women in Leadership: Catherine Tantillo, global head of Social Impact at Lord Abbett — Thu 24 September 2026**,
  lunch format. **She is NOT an alumna** — no Seton Hall tie is published and none was inferred — **so she is not a
  pipeline row and not a speaker ask.** Recorded only so a future run does not mistake a markets-firm name on a
  Seton Hall event page for a find.

**The fund's own calendar remains empty. Every line in the table above is a draft. Kenneth sends every one.**

---

