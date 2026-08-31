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
weekday claims (17 of 17) are correct, so it is a genuinely 2026-authored document, not a recycled
prior-year file.

## Courses

**ECON1403-AF — Principles of Economics II (Macro).** Bataille. TR 12:30–1:45, Fahy Hall 2.
28 meetings, Sep 1 → Dec 10; Tue Oct 13 and Thu Nov 26 are cancelled for breaks. 1,000 points.

**BITM2701 — Management Information Systems.** Shim. Meeting time and room unknown — see gaps.
100 points, and the grade floor is real: a C is the prerequisite for BQUA2811, and **Finance majors
must earn at least a B**.

## Open gaps — what this calendar cannot tell you

1. **BITM2701 has no class time and no room anywhere in its syllabus.** No class blocks are emitted.
   Put the pattern in `courses.json → BITM2701.meeting` (same shape as ECON's) and re-run; blocks
   appear automatically. Weak signal only: Shim holds office hours TR 12:50–1:50, so the section
   probably does not meet TR at that hour.
2. **BITM2701's schedule is week-numbered with no dates**, and the syllabus calls the pace
   "temporary." Weeks are anchored to the registrar's first day, so week N = Aug 31 + 7·(N−1). The
   three exam weeks ship as `[TENTATIVE]` all-day spans. Fall Break sits in week 7 and eats a
   session or two, so the true dates are probably *later* than the grid. Confirm on Canvas.
3. **The ECON final has two live candidate slots.** The SHU grid puts a class "beginning between
   12:00 and 12:50" on **Thu Dec 16, 12:20–2:20 pm** and on **Tue Dec 18, 8:00–10:00 am** — and it
   publishes no daytime rule for twice-weekly TR courses (the only TR rule covers 4:30 pm starts).
   Both are on the calendar as `[TENTATIVE]`. Ask Bataille, delete the loser from `courses.json`,
   re-run. Do not book travel before this is settled.
4. **No due *time* is printed anywhere.** "Due Sunday Nov 8" gets 23:59 local as an assumption.
5. **ECON's topic table is not one row per week.** Rows 8+9 both fall in week 9 and rows 12+13 both
   fall in week 12, proven by their own printed dates — so the back half runs about one row per
   class session. Only week hints backed by a printed date are filled in; the rest are left null
   rather than guessed. Topics are not emitted to the .ics.

## Two things worth knowing before the semester starts

**ECON1403 bans AI outright.** "Artificial Intelligence (AI) is not permitted in any form in this
class. Its use in performing any assignments or tests/exams or any other task for grade for this
class will be a violation of the codes of conduct." Penalty is an F in the course. That policy is
attached to the description of every ECON event in the .ics. It also means JARVIS stays on the
planning side of this course only — which is already the standing rule.

**The back half is where the grade is decided.** 300 of 1,000 ECON points sit in finals week, and
Nov 8 → Dec 13 carries 625 points across five weeks. The front half (Sep 1 → Oct 27) is worth 225.
