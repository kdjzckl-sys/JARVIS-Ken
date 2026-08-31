# School

## Current state

Fall 2026, Seton Hall. Semester **Mon 2026-08-31 → Mon 2026-12-14**, finals **Wed Dec 16 → Tue Dec 22**.
**Five courses, 144 class meetings.**

| Course | Meets | Room | Instructor | Syllabus |
|---|---|---|---|---|
| ECON1403-AF Principles of Economics II | TR 12:30–1:45 | FH-2 | Bataille | yes |
| BITM2701-AM Intro to IT Management | TR 2:00–3:15 | JH-141 | Shim | yes |
| **MATH1511?** Calculus (level unconfirmed) | MWF 11:00–12:15 | CH-62 | Kahl | **no** |
| PHIL1125-NC Business Ethics | T 5:00–7:30 pm | FH-108 | Wagnon | **no** |
| PHYS1001-BB Intro to Physical Science | MW 2:00–3:15 | CH-65 | Wang | **no** |

```
Mon   11:00 MATH(CH-62)    14:00 PHYS(CH-65)
Tue   12:30 ECON(FH-2)     14:00 BITM(JH-141)    17:00–19:30 PHIL(FH-108)
Wed   11:00 MATH(CH-62)    14:00 PHYS(CH-65)
Thu   12:30 ECON(FH-2)     14:00 BITM(JH-141)
Fri   11:00 MATH(CH-62)
```

No time collisions anywhere. Tue is the long day (12:30 → 7:30 pm).

Calendar built and importable: `areas/school/fall-2026/` (`courses.json` → `build-calendar.mjs`
→ `fall-2026.ics`, 37 events). Deterministic, no model, no keys. README has the full gap list.

## Open threads

- [ ] **Calculus: two problems, one deadline.** (a) The enrollment is not on file with the registrar —
      Kenneth is swapping out MATH2511 and has the section details but not the seat. (b) The course
      code is contradictory: he said "1511 instead of 2511" and also called it "Calc 2," and at SHU
      1511 is Calculus I. He has to register under the right number. **Add/Drop closes Tue Sep 8.**
      Neither half is fixable after that date. Everything else on this list is smaller than this.
- [ ] **Get the three missing syllabi** — Calculus, PHIL1125, PHYS1001. Three of five courses have
      zero graded dates, so the calendar reads far emptier than the semester is.
- [ ] **Confirm the final exam slots — five of six are unpinned.** SHU assigns by start-time band ×
      weekday and publishes no daytime tie-breaker, so MW/TR courses have two live slots and the MWF
      Calculus has three. Kahl's answer matters most: it decides whether Dec 22 holds three exams.
- [ ] **Email Shim in week 1 for a standing appointment.** His office hours (TR 12:50–1:50) overlap
      Econ on both days, every week; his own class starts at 2:00. Walking in is never possible.
- [ ] **Confirm BITM Exams 1 and 2 on Canvas** — week-of-Oct-5 and week-of-Nov-2 spans, placed by
      calendar week; the syllabus calls its own pace "temporary."
- [ ] Import `fall-2026.ics` into the calendar Kenneth actually looks at.

## Recent context

- 2026-08-30 — Built the Fall 2026 calendar layer. Registrar dates and the full final-exam grid from
  shu.edu; all 17 weekday claims in the ECON syllabus verify against the real 2026 calendar.
- **Earliest possible December departure is Dec 22**, settled regardless of how the exam ambiguity
  resolves — PHIL1125's final is confirmed Tue Dec 22, 5:00–7:00 pm by SHU's once-a-week rule.
  Dec 22 can carry three finals (BITM + MATH + PHIL): 8–10, 10:10–12:10, then 5–7 pm.
- **A syllabus is not a reliable source for when a class meets.** The BITM PDF contains exactly two
  clock times — 12:50 pm and 1:50 pm — and both are office hours. No meeting time, no room.
- **The portal is not a reliable source for what he's enrolled in, either.** It showed MATH2511 while
  he was already planning a different Calculus. Each source is authoritative for a different field:
  the portal for time/room, Kenneth for which course he's actually taking.
- Two premises got corrected mid-build this session: BITM was reported as Tue 5:00–7:30 (that's
  PHIL1125), and the Calculus swap arrived after a full pass had been built on the 2511 row. Both
  times a whole derivation had to be thrown out. Confirm the roster before deriving from it.
- ECON1403 bans AI in any form on any graded work; penalty is an F in the course. JARVIS stays on
  the planning side of that course.
- Load shape: 625 of ECON's 1,000 points land between Nov 8 and Dec 13, 300 of them in finals week.
  Three Tuesdays stack graded Econ work on a three-class day — Oct 27, Nov 17, Dec 8.
