# School

## Current state

Fall 2026, Seton Hall. Semester **Mon 2026-08-31 → Mon 2026-12-14**, finals **Wed Dec 16 → Tue Dec 22**.
**Five courses, 144 class meetings.** Meeting data is from the PirateNet detailed schedule, which
outranks the syllabi.

| Course | Meets | Room | Instructor | Syllabus |
|---|---|---|---|---|
| ECON1403-AF Principles of Economics II | TR 12:30–1:45 | FH-2 | Bataille | yes |
| BITM2701-AM Intro to IT Management | TR 2:00–3:15 | JH-141 | Shim | yes |
| MATH2511-AA Calculus III | MWF 11:00–12:15 | CH-64 | Luttrell | **no** |
| PHIL1125-NC Business Ethics | T 5:00–7:30 pm | FH-108 | Wagnon | **no** |
| PHYS1001-BB Intro to Physical Science | MW 2:00–3:15 | CH-65 | Wang | **no** |

Weekly shape: Tue is the long day (12:30 → 7:30 pm, three classes). Thu is two. Mon/Wed are two.
Fri is one 11:00 class. No time collisions anywhere.

Calendar built and importable: `areas/school/fall-2026/` (`courses.json` → `build-calendar.mjs`
→ `fall-2026.ics`, 35 events). Deterministic, no model, no keys. README has the full gap list.

## Open threads

- [ ] **Get the three missing syllabi** — MATH2511, PHIL1125, PHYS1001. Three of five courses have
      zero graded dates on the calendar, so it reads emptier than the semester is. Biggest hole.
- [ ] **Confirm the final exam slots — five of six are unpinned.** SHU assigns by start-time band ×
      weekday and publishes no daytime tie-breaker for MW/TR courses, so most have 2–3 live slots.
      One-line email to each instructor in week 1.
- [ ] **Tue Dec 22 could carry three finals** (BITM + MATH + PHIL). PHIL 5:00–7:00 pm is confirmed;
      BITM and MATH are the two that decide whether that day is survivable. Settle those first —
      they outrank the ECON question and set the earliest possible departure date.
- [ ] **Email Shim in week 1 for a standing appointment.** His office hours (TR 12:50–1:50) overlap
      Econ on both days, every week. There is no week where walking in is possible.
- [ ] **Confirm BITM Exams 1 and 2 on Canvas** — currently week-of-Oct-5 and week-of-Nov-2 spans,
      placed by calendar week; the syllabus calls its own pace "temporary."
- [ ] Import `fall-2026.ics` into the calendar Kenneth actually looks at.

## Recent context

- 2026-08-30 — Built the Fall 2026 calendar layer. Registrar dates and the full final-exam grid
  pulled from shu.edu; all 17 weekday claims in the ECON syllabus verify against the real 2026
  calendar, so it is a genuine Fall 2026 document.
- **A syllabus is not a reliable source for when a class meets.** The BITM PDF contains exactly two
  clock times — 12:50 pm and 1:50 pm — and both are office hours. No meeting time, no room. The
  portal is the source of record; check it first, not last.
- Kenneth initially reported BITM as Tue 5:00–7:30. That block is actually PHIL1125 Business Ethics.
  A whole build ran on the wrong premise (once-a-week course, 14 sessions, Dec 22 5pm final) before
  the portal corrected it. Verify the schedule against the portal before deriving anything from it.
- ECON1403 bans AI in any form on any graded work; penalty is an F in the course. JARVIS stays on
  the planning side of that course.
- Load shape: 625 of ECON's 1,000 points land between Nov 8 and Dec 13, 300 of them in finals week.
  Three Tuesdays stack graded Econ work on top of a three-class day — Oct 27, Nov 17, and Dec 8.
