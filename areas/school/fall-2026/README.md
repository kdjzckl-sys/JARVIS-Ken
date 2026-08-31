# Fall 2026 course calendar

Deterministic builder. `courses.json` is the source of truth; `fall-2026.ics` is generated and
should never be hand-edited. No model, no keys, no network — Class C.

```
node build-calendar.mjs           # rebuild fall-2026.ics + print the report
node build-calendar.mjs --check   # report only, write nothing
```

Import `fall-2026.ics` into Google/Outlook/Apple directly. It deliberately does **not** go through
the calendar MCP: writes there are double-gated (`CALENDAR_ALLOW_WRITE=1` + `writable:true`) and
zero accounts are currently connected, so a file import is the only path that actually works today.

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
[Fall final examination schedule](https://www.shu.edu/academics/fall-exam-schedule.html), both fetched 2026-08-30.

Every dated item printed in the ECON syllabus was checked against the real 2026 calendar — all 17
weekday claims verify, so it is a genuinely 2026-authored document, not a recycled prior-year file.

**Exam-period weekdays, because they are counterintuitive:** Dec 16 = **Wed**, 17 = Thu, 18 = **Fri**,
19 = Sat, 20 = Sun, 21 = Mon, 22 = **Tue**. The SHU grid's "Tuesday classes" / "Thursday classes"
rows name the *class* weekday, not the exam weekday — a Thursday class can sit its final on a
Wednesday. Don't read a day name off the row label.

## Courses

**ECON1403-AF — Principles of Economics II (Macro).** Bataille. TR 12:30–1:45, Fahy Hall 2.
28 meetings, Sep 1 → Dec 10; Tue Oct 13 and Thu Nov 26 cancelled for breaks. 1,000 points.

**BITM2701 — Management Information Systems.** Shim. **Tue 5:00–7:30 pm**, room unknown.
14 meetings, Sep 1 → Dec 8; Tue Oct 13 cancelled for Fall Break. 100 points. The grade floor is
real: a C is the prerequisite for BQUA2811, and **Finance majors must earn at least a B**.

Meeting time source: Kenneth, from PirateNet registration. The syllabus PDF was checked
exhaustively — text, annotations, form fields, embedded images — and contains exactly two clock
times, `12:50 pm` and `1:50 pm`, both office hours. It prints no meeting time and no room at all.

## How BITM's 15 weeks resolve

Once-a-week Tuesday course. There are 15 Tuesdays between the first and last day of classes, but
Fall Break kills Tue Oct 13, leaving **14 in-semester sessions for a 15-week syllabus**. Week 15
lands in the final exam slot, which closes the arithmetic exactly:

| wk | date | | wk | date | | wk | date |
|---|---|---|---|---|---|---|---|
| 1 | Sep 1 | | 6 | Oct 6 — **Exam 1 (Excel)** | | 11 | Nov 17 |
| 2 | Sep 8 | | 7 | Oct 20 | | 12 | Nov 24 |
| 3 | Sep 15 | | 8 | Oct 27 | | 13 | Dec 1 |
| 4 | Sep 22 | | 9 | Nov 3 | | 14 | Dec 8 |
| 5 | Sep 29 | | 10 | Nov 10 — **Exam 2 (Access)** | | 15 | **Dec 22 — Exam 3 / FINAL** |

The builder does this itself (`schedule_mode: "sessions"`): week N resolves to the Nth *real*
meeting date, so if another cancellation appears, add it to the registrar block and everything
downstream shifts on its own.

The Dec 22 final is **confirmed**, not guessed — SHU: *"Courses meeting once a week: Final Exam
given during the regular class period from December 16 – December 22, 2026,"* and evening exams
begin at the course start time and run no longer than two hours. Dec 22 is the only Tuesday in the
window. Exams 1 and 2 stay `[TENTATIVE]` because the syllabus calls its own pace "temporary."

## Conflicts the builder found

- **BITM office hours are unreachable.** Shim holds them TR 12:50–1:50; ECON meets TR 12:30–1:45.
  They overlap on *both* days, every week. By appointment is the only route to him — worth an email
  in week 1 rather than in week 12 when Access is going badly.
- **Tue Nov 17** — ECON midterm (150 pts) at 12:30, then BITM 5:00–7:30 the same evening.
- **Tue Dec 8** — ECON Project 2 due (150 pts), ECON class at 12:30, and BITM's last regular
  session 5:00–7:30. The heaviest single day of the semester.
- **Tue Oct 27** — ECON Quiz #2 at 12:30, BITM at 5:00.

No class-vs-class time collision: ECON is midday, BITM is evening.

## Open gaps

1. **BITM room** — not in the syllabus. Pull it from PirateNet and set `BITM2701.meeting.location`.
2. **The ECON final has two live candidate slots.** The grid puts a class "beginning between 12:00
   and 12:50" on **Wed Dec 16, 12:20–2:20 pm** and on **Fri Dec 18, 8:00–10:00 am**, and publishes
   no daytime rule for twice-weekly TR courses (the only TR rule covers 4:30 pm starts). Both are on
   the calendar as `[TENTATIVE]`. Ask Bataille, delete the loser from `courses.json`, re-run. Do not
   book travel before this is settled — it is the difference between leaving Dec 16 and Dec 22.
3. **BITM Exams 1 and 2** are placed by session count, not by a printed date. Confirm on Canvas.
4. **No due *time* is printed anywhere.** "Due Sunday Nov 8" gets 23:59 local as an assumption.
5. **ECON's topic table is not one row per week.** Rows 8+9 both fall in week 9 and rows 12+13 both
   fall in week 12, proven by their own printed dates. Only week hints backed by a printed date are
   filled in; topics are not emitted to the .ics.

## Two things worth knowing before the semester starts

**ECON1403 bans AI outright.** "Artificial Intelligence (AI) is not permitted in any form in this
class. Its use in performing any assignments or tests/exams or any other task for grade for this
class will be a violation of the codes of conduct." Penalty is an F in the course. That text is
attached to every ECON event in the .ics. JARVIS stays on the planning side of this course — which
is already the standing rule.

**The back half decides the grade.** 625 of ECON's 1,000 points fall between Nov 8 and Dec 13, and
300 of those are in finals week. The first eight weeks are worth 225. BITM adds a 2.5-hour Tuesday
evening block on top of that stretch, and its attendance rule allows only four absences across a
14-session course — 29% of the contact time, with each further absence costing 0.5 pt off a 100-pt
total.
