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
| **MATH1511 Calculus I** | **unknown** | **unknown** | **unknown** | ❌ |
| PHIL1125-NC Business Ethics | T 5:00–7:30 pm | FH-108 | Wagnon | ❌ |
| PHYS1001-BB Intro to Physical Science | MW 2:00–3:15 | CH-65 | Wang | ❌ |

100 class meetings across the four known courses. **Three syllabi are missing** and **one course
isn't registered yet**, so the calendar is materially incomplete — it reads far emptier than the
semester actually is.

## ⚠ MATH1511 is not on this calendar

Kenneth is swapping **MATH2511 Calculus III → MATH1511 Calculus I**, and as of 2026-08-30 the
registrar hasn't processed it: PirateNet still shows the 2511 row and Canvas has no 1511 section.

Nothing from the old row carries over. A different course means a different section, so
`MWF 11:00–12:15 / CH-64 / Luttrell` is **void** — it is preserved in `courses.json` under
`_superseded` for audit only and is deliberately not emitted to the .ics. Its old final-slot
candidates are void with it.

That means **Monday, Wednesday and Friday are currently unknown territory.** As it stands, Friday
has no class at all and Mon/Wed have only Physics at 2:00 — but that will change the moment 1511
lands, and it could collide with Physics or push into a fifth evening.

**Add/Drop closes Tue 2026-09-08.** Classes start Aug 31. If the swap hasn't processed by the 8th,
the schedule on file is the schedule you keep — registered for Calculus III, attending Calculus I,
graded correctly in neither. That deadline outranks everything else in this folder.

## Weekly shape (four known courses)

```
Mon   14:00–15:15 PHYS1001                                    + MATH1511 ??
Tue   12:30–13:45 ECON1403   14:00–15:15 BITM2701   17:00–19:30 PHIL1125  + MATH1511 ??
Wed   14:00–15:15 PHYS1001                                    + MATH1511 ??
Thu   12:30–13:45 ECON1403   14:00–15:15 BITM2701             + MATH1511 ??
Fri   (nothing known)                                         + MATH1511 ??
```

No time collisions among the four known courses. Tuesday is the long day: 12:30 straight through
7:30 pm, with a 15-minute hop from Fahy to Jubilee at 1:45 and a 1h45 gap before Business Ethics.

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
| MATH1511 | — | **Underivable.** The slot depends on start time × meeting weekday, and both are unknown until the swap lands. |

**Tue Dec 22 already carries two of the four known finals** — BITM and PHIL — and MATH1511 can still
land there once it exists. PHIL 5:00–7:00 pm is nailed down; BITM's date is certain and only its
period is open. Fri Dec 18 can carry two as well (ECON + PHYS).

Your earliest possible departure is **Dec 22** regardless of how the ambiguity resolves, because
PHIL is confirmed on that date. That single fact settles travel planning — the rest of the
uncertainty only changes how crowded the preceding week is, not when you can leave.

## Open gaps

1. **MATH1511 registration is not processed** — no meeting pattern, room, instructor, syllabus or
   final slot. Add/Drop closes Tue Sep 8. This is the top item on the list.
2. **Three syllabi missing** — MATH1511, PHIL1125, PHYS1001. No graded dates, weights, or policies.
   Drop them in `Downloads/` and they slot into `courses.json` the same way the other two did.
3. **Four of five known final slots are unconfirmed.** Ask each instructor in week 1; it's a one-line
   email and it's cheap leverage.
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
