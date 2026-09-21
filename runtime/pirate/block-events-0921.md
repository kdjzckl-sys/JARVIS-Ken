## 2026-09-21 — THE BINDING CONSTRAINT, IN ONE LINE

**Ninth consecutive week unchanged, and it is still not a sourcing problem: the CRM now holds 58 written drafts
against `55 drafted / 26 sourced / 0 sent`. Every event on this page is short of speakers for exactly one reason —
no invitation has ever left Kenneth's outbox.** Both forms of the stop rule were re-tested before anything was
written: `grep -c 'status:[ ]se[n]t'` → **0** (exit 1), and the column-form `awk` tally → **0 rows with status
`sent`**.

### What changed on the roster this run

**No event gained a confirmed speaker. No event was re-dated. No event was created. No event invitation was
written.** **Bethany Hall 118 is still not booked** — sixth consecutive run — so **Wed Oct 7, Oct 14, Nov 4 and
Nov 11 stay empty, deliberately.** The judge lane stays **CLOSED**; the Nov 4 panel lane stays **SUSPENDED**.

**What did change is the ORDER of the queue, and that is this page's business because the queue is the only
calendar the fund actually has.**

### THIS PAGE OWNS CALENDARS, SO IT OWNS THIS: the launching brief got the weekday wrong

The brief that started this run said *"Today is 2026-09-21 (a Sunday)"* and, in the next breath, told the run not to
repeat the weekday bug found on 09-19. **`2026-09-21` is a MONDAY.** Checked with a calendar call, not by eye.

**The 09-19 rule said every send date is verified against a real calendar before it is written down. This run
extends it: that applies to dates arriving from upstream too.** An instruction is not a calendar. Every date on this
page below was computed: **Tue 2026-09-22 · Thu 2026-09-24 · Tue 2026-09-29 · Thu 2026-10-01 · Tue 2026-10-13 ·
Tue 2026-10-20 · Tue 2026-11-03 · Tue 2026-11-10.**

**And the first consequence is unwelcome: `BH` (Mushock) was scheduled for Thu 2026-09-17. That was four days ago.
IT LAPSED UNSENT — the first lapse in the Zoom lane.** Per the 2026-09-03 stop rule it is **not re-dated.**

### THE FINDING THIS PAGE MUST ACT ON: the queue is sorted by drafting order, not by conversion probability

Twelve weeks were staged, Thu 2026-09-17 → Wed 2026-12-09. Read as a calendar rather than as a list, it says
something nobody intended:

**The three warmest names in the CRM are scheduled in weeks 8, 10 and 12.** Cannone — Vice Chair of the Stillman CIE
Board of Advisors — is week 8. Olaya, who has already said yes to Seton Hall twice, is week 10. Kelly '24, who has
already sat on an unpaid Buccino alumni panel, is week 12. **And Vina Reddy — Alumni Board member, and a panelist on
Seton Hall's own BlackRock alumni panel at the 16th O'Brien Colloquium — is not in the queue at all.**

**The mechanism is this page's own one-first-touch-per-week collision rule.** It fills weeks in the order drafts
happen to get written, and with twelve weeks occupied it put the next free week at **Mon 2026-12-14**.

**That rule exists to stop two live reply threads opening in the same week. There are zero live reply threads. It is
throttling a pipe that has no flow in it.**

> **RULING — the one-first-touch-per-week rule is SUSPENDED until a `sent` status exists in this file, and it snaps
> back on automatically the moment one does.** Until then the queue is ordered by **conversion probability**.
> **Nothing already scheduled is re-dated — not one date moves.** Two asks are inserted *ahead* of the existing
> twelve: **BT Tue 2026-09-22** (sharing a week with BI Thu 09-24, deliberately) and **BU Tue 2026-09-29** (sharing a
> week with BJ Thu 10-01, deliberately).
>
> **The reversal condition is written so it cannot be forgotten: on the first send, the rule is back on and no two
> first touches may share a week again.**

```
### Hall Street Fund - 30-minute alumni Zoom (no room, no date dependency) - rolling
format: 1:1 or 2-analyst Zoom
duration: 30 minutes
audience: TWO analysts, named in the note, not "our club"
need: nothing institutional - this format has no room, no catering and no calendar collision
confirmed: none
lapsed unsent: Mushock (BH, Thu 09-17) - NOT re-dated
invited: NEW FRONT OF QUEUE - Reddy (BT, 290/300, TUE 2026-09-22) - Harnischfeger (BU, 286/300, TUE 2026-09-29)
         then, unchanged and not re-dated: Mancini (BI, Thu 09-24) - Agudelo (BJ, Thu 10-01) - Makkar (BL, Thu 10-08)
         - Muscara (BK, Thu 10-15) - Lovelette (BM, Thu 10-22) - Catudal (BN, Thu 10-29) - Cannone (BO, email, Thu 11-05)
         - Maher (BP, Thu 11-12) - Olaya (BQ, Thu 11-19) - Guevara (BR, Wed 12-02) - Kelly (BS, Wed 12-09)
at risk: nothing structural. FOURTEEN asks are now staged. The only blocker is the send verb,
         and it has been the only blocker for nine weeks.
```

### THE SEND QUEUE, RE-ORDERED AND NOT RE-DATED — 2026-09-22 through 2026-12-09

| Send | Draft | Who | Ask | Channel | Follow-up | Then |
|---|---|---|---|---|---|---|
| **TUE 2026-09-22** | **BT** | **Vina Reddy '17, BlackRock — Alumni Board; already sat on the BlackRock alumni panel at the 16th O'Brien Colloquium** | **30-min Zoom, two analysts** | **LinkedIn 290/300** | **BT2 Tue 2026-10-13** | **quiet Tue 2026-11-03** |
| ~~Thu 2026-09-17~~ | ~~BH~~ | Ronald Mushock '90, FGCU / the Eagle Fund | 30-min Zoom, fund-to-fund | email | **LAPSED UNSENT — not re-dated** | — |
| Thu 2026-09-24 | BI | Andrew Mancini '09, ATM Capital | 30-min conversation | LinkedIn 288 | BI2 on acceptance | quiet |
| **TUE 2026-09-29** | **BU** | **Andrew Harnischfeger, CFA — PGIM Fixed Income, Newark** | **30-min Zoom, two analysts** | **LinkedIn 286/300** | **BU2 Tue 2026-10-20** | **quiet Tue 2026-11-10** |
| Thu 2026-10-01 | BJ | Juan Sebastian Agudelo '07, Core Spaces | 30-min Zoom | LinkedIn 296 | BJ2 Thu 10-22 | quiet Thu 11-12 |
| Thu 2026-10-08 | BL | Prachi Makkar '17, TPG Capital | 30-min Zoom, two analysts | LinkedIn 291 | BL2 Thu 10-29 | quiet Thu 11-19 |
| Thu 2026-10-15 | BK | Alessio Muscara, BlackRock Princeton | Pathfinder half-day, Zoom fallback | LinkedIn 288 | BK2 Thu 11-05 | quiet Thu 11-26 |
| Thu 2026-10-22 | BM | Stephen A. Lovelette M.B.A. '85, JMB Financial | 30-min Zoom | LinkedIn 280 | BM2 Thu 11-12 | quiet Thu 12-03 |
| Thu 2026-10-29 | BN | Steven Catudal '20, Oliver Wyman | 30-min Zoom, two analysts | LinkedIn 297 | BN2 Thu 11-19 | quiet Thu 12-10 |
| Thu 2026-11-05 | BO | Frank T. Cannone J.D. '91, FBT Gibbons | 30-min Zoom, two analysts | Email, published address | BO2 Thu 11-26 **← THANKSGIVING** | quiet Thu 12-17 |
| Thu 2026-11-12 | BP | Timothy M. Maher M.A. '07, Wealth Enhancement | 30-min Zoom, two analysts | LinkedIn 283 | BP2 Thu 12-03 | quiet Thu 12-17 |
| Thu 2026-11-19 | BQ | Nicole Olaya '99, Columbia Bank | 30-min Zoom, two analysts | LinkedIn 295 | BQ2 Thu 12-10 | quiet Thu 12-24 |
| Wed 2026-12-02 | BR | Eric Guevara, Seix Investment Advisors | 30-min Zoom, two analysts | LinkedIn 281 | BR2 Wed 2027-01-13 | quiet Wed 2027-02-03 |
| Wed 2026-12-09 | BS | Aidan Kelly '24, GSAM XIG | 30-min Zoom, two analysts | LinkedIn 277 | BS2 Wed 2027-01-20 | quiet Wed 2027-02-10 |

**Supersession, so nobody gets two invitations.** **BT supersedes Draft B** (Reddy's original ask, the oldest draft
in the file, written before the no-AUM / no-terminal-count / no-headcount rules existed). **Kenneth sends BT or B,
never both.** The existing single-ask locks stand: **BR or BE, never both. BS or X, never both.**

**Collision check, run rather than assumed.** BT shares the week of Mon 09-21 with BI; BU shares the week of Mon
09-28 with BJ. **Both collisions are two first touches in one week and both are deliberate under the ruling above.**
**BO2 still falls on Thanksgiving Day 2026-11-26** — flagged for a fourth run, still not moved, because moving it is
Kenneth's call.

### A NEW STANDING FORMAT, AND IT IS THE CHEAPEST TREK THIS FILE HAS EVER BEEN ABLE TO OFFER

This run verified **three Seton Hall alumni in investment seats at one address: Prudential Tower, 655 Broad Street,
Newark, New Jersey** — Johnny Mak (EM Debt PM), Andrew Harnischfeger (Agency MBS PM), Scott Motta (Securitized
Products PM and trader). A fourth and fifth, Derek Godwin (US High Yield PM) and John Maxwell (Leveraged Finance
credit research), are in `unverified.md` blocked only on a class year.

**Newark is nearer to South Orange than any other verified seat in this CRM** — nearer than Seix in Park Ridge
(~35 min) and nearer than BlackRock in Princeton (~50 min).

```
### Hall Street Fund - Newark desk visit, PGIM Fixed Income - fall 2026 or spring 2027, date open
format: trek, routed through Seton Hall's Pathfinder's Job Shadowing Program
duration: half day (Pathfinder standard)
audience: TWO analysts
need: 1 host
confirmed: none
invited: NOBODY. Harnischfeger has Draft BU, which is a 30-MINUTE ZOOM and does NOT mention this.
at risk: nothing structural. The blocker is the same as every line on this page: the send verb.
```

**Why the trek is not in the invitation, stated so a future run does not "improve" it.** Asking a cold alumnus to
host anyone in a first touch is the mistake this file made all summer and it is what left thirteen unsent
invitations attached to one November evening. **Pathfinder is the second message, offered only after he engages.**

### AND A PANEL THAT IS ONE YES AWAY FROM EXISTING — STILL NOT OFFERED, DELIBERATELY

Three verified alumni at one firm, in three genuinely different fixed-income seats — **EM debt, agency MBS, and
securitized products/ABS** — is the same structure that made the BlackRock alumni panel worth proposing, with a
shorter commute and a roster this file verified itself rather than inheriting from a 2024 press page.

**It is not offered and will not be until Bethany Hall 118 is booked.** The 2026-08-31 escalation set exactly one
condition for reviving the panel lane and it has not been met in six runs. **Two good seats is not a panel. Three
good seats is not a panel. A booked room is.**

### SOURCING EXPECTATION FOR THIS PAGE, REVISED UP FOR THE FIRST TIME SINCE 2026-09-12

Three consecutive entries told this page to expect **zero to two** verified names a run, on the evidence of four
consecutive zeroes. **This run returned four, and the reason is a method change rather than luck: the surfaces that
were exhausted were all SCHOOL-SIDE, and a school-side page answers "who is an alumnus" but rarely "what is their
seat today." The employer's own biography page answers both, and firm sitemaps make those enumerable.** One firm
yielded eight Seton Hall names across 350 bios. **The honest expectation is now two to five verified names per run,
for as long as there are unswept NJ/NY firms with server-rendered bio pages — and there are many.**

**That changes nothing about this page.** **The fund's own calendar is still empty and every line in the table above
is a draft. Kenneth sends every one, and the first one is due tomorrow.**

---

