

---

## 2026-09-19 — THE STOP RULE HELD A SEVENTH RUN, AND THE SEND QUEUE WAS BUILT ON THE WRONG DAY OF THE WEEK

**Both forms re-tested on this file before anything was written.** `grep -c 'status:[ ]se[n]t'` → **0** (exit 1).
Column-form `awk` tally → **52 drafted / 25 sourced / 0 sent**. **The judge lane stays CLOSED. The Nov 4 panel lane
stays SUSPENDED. Bethany Hall 118 is still not booked.** No judged-pitch invitation and no Oct 7 / Oct 14 / Nov 4 /
Nov 11 invitation was written this run.

### THE CORRECTION THAT MATTERS MOST — every date in the ten-deep send queue is labelled with the wrong weekday

**Checked with a real calendar call, not by eye.** `2026-09-16` is a **Wednesday**. `2026-09-17` is a **THURSDAY**.
The queue advanced from the correct Wed 09-16 by **one day instead of seven**, and then added 7 days repeatedly, so
**every send date from BH through BQ is a Thursday wearing a Wednesday label**:

| Draft | Date in the file | Label in the file | Actual weekday |
|---|---|---|---|
| BH | 2026-09-17 | "Wed" | **Thursday** |
| BI | 2026-09-24 | "Wed" | **Thursday** |
| BJ | 2026-10-01 | "Wed" | **Thursday** |
| BL | 2026-10-08 | "Wed" | **Thursday** |
| BK | 2026-10-15 | "Wed" | **Thursday** |
| BM | 2026-10-22 | "Wed" | **Thursday** |
| BN | 2026-10-29 | "Wed" | **Thursday** |
| BO | 2026-11-05 | "Wed" | **Thursday** |
| BP | 2026-11-12 | "Wed" | **Thursday** |
| BQ | 2026-11-19 | "Wed" | **Thursday** |

**The older drafts are fine** — BG and X carry Wed 2026-09-16 and BE carries Wed 2026-09-23, and both of those
genuinely are Wednesdays. **The drift begins at BH and is inherited by everything behind it.**

**The fix is a LABEL fix, not a re-dating, and the distinction is deliberate.** Re-dating is barred by the
2026-09-03 stop rule. **No date moves. The day-names are corrected to match the dates that are already written.**
The queue is a Thursday queue; it has been one since BH; it should say so.

**Second calendar defect, found by the same check: `BO2` is scheduled for 2026-11-26, which is THANKSGIVING DAY 2026.**
It is not re-dated here — that is Kenneth's call — but a follow-up landing on Thanksgiving is a wasted touch and it is
flagged rather than left to fire.

### TWO MORE DESYNCS, AND THE 09-18 PASS MISSED BOTH

The 09-18 run corrected six rows and wrote a standing rule: *when a draft is written, the row moves in the same pass.*
**Two rows still disagreed with the queue and with this file's own arithmetic:**

- **Prachi Makkar** — status `sourced`, cell reading *"NOT drafted this run, deliberately"*, while **Draft BL** has
  been written since 2026-09-14 and in the send queue since 2026-09-16.
- **Sarah Hart** — status `sourced`, cell reading *"NOT drafted this run"* **in the same sentence that points at
  Draft BG**, which is written. **Line 239 of this file already lists both of them under `Already drafted (11)`.**

**Both are corrected in place.** The lesson is sharper than the 09-18 one: *this file contains a bench count that
contradicts its own status column, and the bench count was right both times.* **When the prose and the table
disagree, re-derive from the drafts, not from either.**

### THE COLD BENCH IS CONFIRMED EMPTY — independently, not inherited

All 25 `sourced` rows were re-read this run rather than taken on trust. **Advancement-only, never cold** (4):
O'Brien, D'Alessandro, Christie, Cullen. **Explicitly not a speaker ask** (3): Martinez, Christian-Burgess, DeVito.
**Wealth/retail band, Barakat handling** (5): Barakat, McKenna, Roselle, Torcivia, Tangarife. **`lane: recruiting-2027`,
extro's** (7): Steck, Walier, Kihuguru, Istambouli, Zanzalari, Carswell, Waldron. **Blocked on a field** (1): Rocha.
**Deferred by a dated instruction** (2): Della Volpe, Nicoletti. **Spring judge name** (1): Jakovcic.
**Already drafted, mis-statused** (2): Makkar, Hart — corrected above.

**That is 25 with nothing left over. The 09-18 report that the cold-first-touch bench is empty is confirmed.**

### SO THIS RUN DRAFTED THE THING THE PIPELINE ACTUALLY NEEDED: two stranded-lane conversions

**A structural gap nobody had named: thirteen rows in this file carry status `drafted` while their ONLY written ask
belongs to a lane that is closed or suspended.** Those people are not drafted in any useful sense — **they are
unaskable.** Potter, Kruse, Ferraro, Guevara, Harkin, Roche, Raghavan, Catalano, Kitaigorovski, Kohler and Kelly sit
in the closed judge lane; Belfatto and Grier are HELD in the suspended panel lane.

**The file already solved this once and did not generalise it.** On 2026-09-16, Cannone — the best-documented
volunteer judge in the CRM — was deliberately written a **30-minute Zoom (BO)** instead of a judge ask, precisely
because the judge lane was closed. **BR and BS apply that same precedent to the two best markets seats stranded
behind it.**

- **Draft BR — Eric Guevara, Seix Investment Advisors (Park Ridge, NJ).** **Tier 1 and the best-matched seat in the
  stranded lane by a distance:** Portfolio Manager and Head of Leveraged Loan Trading — a buy-side trading desk head
  35 minutes from South Orange. His only written ask was **BE, a judge ask carrying Wed 2026-09-23, which cannot be
  sent.**
- **Draft BS — Aidan Kelly '24, Goldman Sachs Asset Management XIG.** His only written ask was **Draft X, a judge ask
  whose Wed 2026-09-16 send date LAPSED UNSENT.** He is warm — he sat on Seton Hall's Buccino in-person alumni panel,
  unpaid — and two years out, which is the cheapest yes in the file.

**Neither BR nor BS is a judge ask. Neither is an event invitation. Neither revives a closed lane** — both do the
opposite, by moving a person OFF a dead lane onto the only live one. **BE and X stay written and unsent and are NOT
re-dated. Kenneth sends BR or BE, never both; BS or X, never both.**

**Both are dated to REAL Wednesdays** — Wed 2026-12-02 and Wed 2026-12-09, verified by calendar call — and both
deliberately **skip Thanksgiving week entirely.** Two first touches still never share a week.

### What neither draft does

**Neither states an AUM figure** — the $155,000-vs-$630,000 conflict is unresolved for an **eighth** run. *(New
corroboration found and deliberately NOT spent: a Stillman news article quotes a visiting exchange student saying the
Student Managed Investment Fund manages "a real $630,000 portfolio." That is a THIRD Seton Hall source attaching
$630k to the SMIF, which strengthens the reading that $155k is the Hall Street Fund's own sleeve — **but it does not
settle which pool Kenneth's analysts actually run, so the figure still appears in no draft.**)*
**Neither states a terminal count. Neither states an analyst headcount** — both say "two of us," which is a promise
the fund can keep. **BR asserts no class year** (Guevara's is derived from a birth year, never printed). **BS says
'24, which Seton Hall prints.**

---

## Draft BR — Eric Guevara, Seix Investment Advisors — 30-MINUTE ZOOM, two analysts. NOT a judge ask, NOT an event (send Wed 2026-12-02)

**Channel:** LinkedIn connection note, **300-character limit. Draft is 281 characters** — counted with a real
`len()` call, not estimated. **No email exists for him on any public source and none was constructed.** Seix
publishes a firm switchboard only; that is not a door for a student fund's first touch.

**Why him, and why this ask.** He is the only buy-side trading-desk head in this CRM, he is in New Jersey, and his
career arc is the one a student fund actually needs to hear: **he joined Seix as a trade flow administrator in 2000
and worked up to running leveraged loan trading.** The fund's analysts run a long-only equity book and never see a
loan desk price risk — so the ask is for something the room genuinely cannot get anywhere else, rather than generic
career advice.

**Evidence — every claim is checkable and none is inferred:**

- seat — "Portfolio Manager and Head of Leveraged Loan Trading," the firm's own team page — https://www.seixadvisors.com/about
- arc — *"Mr. Guevara joined Seix Investment Advisors as a trade flow administrator in 2000 and gained experience as a junior trader on the investment grade team from 2001 to 2006 before moving to the leveraged loan team."* — firm-published Form ADV Part 2B — https://www.seixadvisors.com/assets/files/1w/bl-2b-supplement-may-2025-update-clean.pdf
- tie — *"B.S. Computer Operations, Seton Hall University"*, printed in the same Part 2B
- **no class year is asserted.** The 2B prints a birth year, not a graduation year. **A derived year never enters a draft.**

> Eric - Kenneth Lionel, Hall Street Fund, Seton Hall's student-managed fund. You joined Seix as a trade flow administrator in 2000 and now run leveraged loan trading. Two of us want 30 minutes on how a loan desk prices risk our equity book never sees. Wed Dec 2, Zoom. A no is fine.

**The cheaper fallback, if 30 minutes is too much:** ten minutes on the phone, or he answers the one question by
message and the call never happens. **The out is in the note and it is one word.**

**Follow-up trigger — no acceptance by Wed 2027-01-13 → send Draft BR2. One follow-up only, then stop.**
**No reply by Wed 2027-02-03 → log `quiet`, next touch a semester out. No third touch.**

## Draft BR2 — Guevara follow-up (send Wed 2027-01-13 if no acceptance. 137/300)

> Eric - following up once. Still 30 minutes on Zoom, still two of us, any evening. If loan trading is the wrong ask, say so and I'll stop.

---

## Draft BS — Aidan Kelly '24, Goldman Sachs Asset Management XIG — 30-MINUTE ZOOM, two analysts. NOT a judge ask, NOT an event (send Wed 2026-12-09)

**Channel:** LinkedIn connection note, **300-character limit. Draft is 277 characters** — counted with a real
`len()` call. **No email is used and none was guessed.**

**Why him, and why this ask.** Two things make him the cheapest yes among the stranded names. **He has already said
yes to Seton Hall students once, unpaid** — he sat on the annual Buccino in-person alumni panel on Fri Apr 4. And his
seat is an unusually good fit that no other row covers: **GSAM's External Investing Group underwrites outside
managers**, which is the mirror image of what the fund's analysts do when they underwrite their own picks. The note
asks him the inverse question — what makes him pass — which is a question he answers for a living and which no
student has ever asked him.

**Evidence:**

- warmth — sat on the annual Buccino in-person alumni panel, Fri Apr 4 — https://www.shu.edu/continuing-education/news/buccino-panel-discussion-hosts-leadership-alumni.html
- tie — **Class of 2024**, Seton Hall / Buccino Leadership Institute — **printed by Seton Hall, so the draft may and does say '24**
- seat — Analyst, Goldman Sachs Asset Management, External Investing Group (XIG)

> Aidan - Kenneth Lionel, Hall Street Fund, Seton Hall's student-managed equity fund. You sat on the Buccino alumni panel in April. At XIG you underwrite outside managers; we underwrite our own picks. Two of us want 30 min on what makes you pass. Wed Dec 9, Zoom. A no closes it.

**The cheaper fallback:** a 15-minute call, or he answers by message. **The out is one line and the note says so.**

**Follow-up trigger — no acceptance by Wed 2027-01-20 → send Draft BS2. One follow-up only.**
**No reply by Wed 2027-02-10 → log `quiet`. No third touch.**

## Draft BS2 — Kelly follow-up (send Wed 2027-01-20 if no acceptance. 128/300)

> Aidan - one follow-up, then I'll stop. 30 minutes, Zoom, two analysts, any evening that works. If it's a no, one line is enough.

**NOTHING IN THIS BLOCK HAS BEEN SENT. Kenneth sends every one of them.**
