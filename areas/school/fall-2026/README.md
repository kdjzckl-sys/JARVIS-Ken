# Fall 2026 course calendar

Deterministic builder. `courses.json` is the source of truth; `fall-2026.ics` is generated and
should never be hand-edited. No model, no keys, no network — Class C.

```
node build-calendar.mjs           # rebuild fall-2026.ics + print the report
node build-calendar.mjs --check   # report only, write nothing
```

Import `fall-2026.ics` into Google/Outlook/Apple directly. It deliberately does **not** go through
the calendar MCP: writes there are double-gated (`CALENDAR_ALLOW_WRITE=1` + `writable:true`) and
zero accounts are connected, so a file import is the only path that actually works today.

## The five courses

Meeting times, rooms and sections are from the **PirateNet detailed schedule** (read 2026-08-30),
which outranks the syllabi — the BITM syllabus prints no meeting time or room at all.

| Course | Meets | Room | Instructor | Syllabus |
|---|---|---|---|---|
| ECON1403-AF Principles of Economics II | TR 12:30–1:45 | FH-2 | Bataille | ✅ |
| BITM2701-AM Intro to IT Management | TR 2:00–3:15 | JH-141 | Shim | ✅ |
| **MATH1511?** Calculus (level unconfirmed) | MWF 11:00–12:15 | CH-62 | Kahl | ❌ |
| PHIL1125-NC Business Ethics | T 5:00–7:30 pm | FH-108 | Wagnon | ❌ |
| PHYS1001-BB Intro to Physical Science | MW 2:00–3:15 | CH-65 | Wang | ❌ |

144 class meetings. **Three syllabi are missing** and **the Calculus enrollment is not on file with
the registrar**, so the calendar is still materially incomplete on the graded side.

## ⚠ Two open problems on the Calculus seat

**1. The enrollment isn't processed.** Kenneth is swapping out MATH2511 Calculus III. The meeting
blocks below are on the calendar from his own section listing — but showing up is not the same as
being registered. **Add/Drop closes Tue 2026-09-08**, eight days after classes start. Past that date,
the schedule on file is the schedule he keeps.

**2. The course code is contradictory and nobody has resolved it.** He first said "MATH 1511 instead
of 2511," then called this section "the Calc 2 times." At Seton Hall 1511 is Calculus I; Calculus II
is a different number. Both cannot be true, and *the number is what he has to register under.*
Registering for the wrong course is not fixable after Sep 8. The calendar deliberately reads
`MATH1511 — Calculus (code/level UNCONFIRMED)` so the question stays visible three times a week
until it's settled.

The meeting data itself is not in doubt: Kahl, MWF 11:00–12:15, Corrigan Hall 62. Note this is a
genuinely different section from the old 2511 row — different instructor (Kahl vs Luttrell), different
room (CH-62 vs CH-64) — that merely happens to sit in the same MWF 11:00 slot. The old row is kept in
`courses.json` under `_superseded` for audit and is not emitted.

## Weekly shape

```
Mon   11:00–12:15 MATH(CH-62)   14:00–15:15 PHYS1001 (CH-65)
Tue   12:30–13:45 ECON1403(FH-2)   14:00–15:15 BITM2701(JH-141)   17:00–19:30 PHIL1125(FH-108)
Wed   11:00–12:15 MATH(CH-62)   14:00–15:15 PHYS1001 (CH-65)
Thu   12:30–13:45 ECON1403(FH-2)   14:00–15:15 BITM2701(JH-141)
Fri   11:00–12:15 MATH(CH-62)
```

**No time collisions anywhere.** Mon/Wed have a 1h45 gap between Calculus and Physics. Tuesday is the
long day: 12:30 straight through 7:30 pm, with a 15-minute Fahy→Jubilee hop at 1:45 and a 1h45 gap
before Business Ethics. Friday is a single 11:00 class.

## Registrar frame (confirmed)

| | |
|---|---|
| Classes begin | Mon 2026-08-31 |
| Add/drop deadline | Tue 2026-09-08 |
| Fall Break | Mon–Tue 2026-10-12 → 10-13 |
| Thanksgiving recess | Thu–Fri 2026-11-26 → 11-27 |
| Last day of classes | Mon 2026-12-14 |
| Reading day | Tue 2026-12-15 |
| Final exams | Wed 2026-12-16 → Tue 2026-12-22 |

Source: [SHU academic calendar](https://www.shu.edu/academics/academic-calendar.html) and the
[Fall final examination schedule](https://www.shu.edu/academics/fall-exam-schedule.html).

Breaks cost: Fall Break kills a Monday (MATH + PHYS) and a Tuesday (ECON, BITM, PHIL — five
sessions gone in two days). Thanksgiving kills a Thursday (ECON, BITM) and a Friday (MATH).

Every dated item in the ECON syllabus was checked against the real 2026 calendar — all 17 weekday
claims verify, so it is genuinely a 2026 document, not a recycled prior-year file.

## Finals week — read this part twice

SHU assigns a final slot by **start-time band × meeting weekday**. A twice-weekly daytime course
(MW or TR) appears in *both* weekday grids with different answers, and SHU publishes **no daytime
tie-breaker** — the only twice-weekly rule on the page covers 4:30 pm-or-later starts. An MWF course
appears in all three. So most of these finals have more than one live slot.

| Course | Slot(s) | Status |
|---|---|---|
| **PHIL1125** | **Tue Dec 22, 5:00–7:00 pm** | **Confirmed** — once-a-week rule, unambiguous |
| BITM2701 | Tue Dec 22, 8:00–10:00 am **or** 2:30–4:30 pm | Date certain, period open |
| ECON1403 | Wed Dec 16 12:20–2:20 **or** Fri Dec 18 8:00–10:00 | Two live |
| PHYS1001 | Thu Dec 17 8:00–10:00 **or** Fri Dec 18 2:30–4:30 | Two live |
| MATH (Kahl) | Tue Dec 22 10:10–12:10 (Mon row, primary) **or** Mon Dec 21 8:00–10:00 (Wed row) **or** Thu Dec 17 2:30–4:30 (Fri row) | Three live — MWF sits in all three grids |

**Tue Dec 22 can carry three of your five finals** — BITM, MATH and PHIL. Worst arrangement:
8:00–10:00, 10:10–12:10, then 5:00–7:00 pm. Nothing overlaps in any combination, but that is a
14-hour day with three exams in it. Fri Dec 18 can carry two (ECON + PHYS), and Thu Dec 17 two
(PHYS + MATH).

Your earliest possible departure is **Dec 22** regardless of how anything else resolves, because
PHIL is confirmed on that date. That settles travel planning now — the remaining uncertainty only
changes how crowded the week before it is, not when you can leave.

## Open gaps

1. **The Calculus course code is unconfirmed (1511 vs "Calc 2") and the enrollment is not on file.**
   Add/Drop closes Tue Sep 8. Both halves have to be right before that date. Top of the list.
2. **Three syllabi missing** — Calculus, PHIL1125, PHYS1001. No graded dates, weights, or policies.
   Drop them in `Downloads/` and they slot into `courses.json` the same way the other two did.
3. **Five of six final slots are unconfirmed.** Ask each instructor in week 1; it's a one-line email
   and it's cheap leverage. Kahl's answer matters most — it decides whether Dec 22 holds three exams.
4. **BITM Exams 1 and 2** are week-6 and week-10 all-day spans (weeks of Oct 5 and Nov 2), placed by
   calendar week. The syllabus prints no dates and calls its own pace "temporary." Confirm on Canvas.
5. **No due *time* is printed anywhere.** "Due Sunday Nov 8" gets 23:59 local as an assumption.
6. **PHYS1001 lab** — the portal row shows no separate lab component. Verify that's right.
7. **ECON's topic table is not one row per week** (rows 8+9 land in week 9, rows 12+13 in week 12,
   proven by their printed dates). Only date-backed week hints are filled in; topics aren't emitted.

## Two things worth knowing before the semester starts

**ECON1403 bans AI outright.** "Artificial Intelligence (AI) is not permitted in any form in this
class. Its use in performing any assignments or tests/exams or any other task for grade for this
class will be a violation of the codes of conduct." Penalty is an F in the course. That text rides
on every ECON event in the .ics. JARVIS stays on the planning side of this course.

**Shim's office hours are structurally unreachable.** He holds them TR 12:50–1:50; ECON meets TR
12:30–1:45. They overlap on both days, every week, all semester — and his own class starts at 2:00,
so the window is genuinely his only one. Email him in week 1 for a standing appointment, not in
November when Access is going badly.
