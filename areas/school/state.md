# School

## Current state

Fall 2026, Seton Hall / Stillman. Semester runs **Mon 2026-08-31 → Mon 2026-12-14**, finals
**Wed Dec 16 → Tue Dec 22**. Two courses on file:

- **ECON1403-AF** — Principles of Economics II (Macro), Bataille. TR 12:30–1:45, Fahy Hall 2.
  28 meetings. 1,000 pts. **AI banned in any form; penalty is an F in the course.**
- **BITM2701** — Management Information Systems, Shim. **Tue 5:00–7:30 pm**, room unknown.
  14 meetings (Fall Break kills Tue Oct 13). 100 pts. A `C` gates BQUA2811; **Finance majors need a `B`**.

Weekly shape: Tue is the long day — Econ 12:30–1:45, then BITM 5:00–7:30. Thu is Econ only.
Mon/Wed/Fri are clear of class entirely.

Calendar built and importable: `areas/school/fall-2026/` (`courses.json` → `build-calendar.mjs`
→ `fall-2026.ics`, 27 events). Deterministic, no model, no keys. README carries the full gap list.

## Open threads

- [ ] **BITM2701 room** — not printed in the syllabus. Get it from PirateNet, set
      `courses.json → BITM2701.meeting.location`, re-run.
- [ ] **ECON final slot** — two live candidates: Wed Dec 16 12:20–2:20 pm vs Fri Dec 18 8:00–10:00 am.
      The SHU grid has no daytime rule for TR courses. Ask Bataille. This is the difference between
      leaving campus Dec 16 and Dec 22 — no travel booked until it's settled.
- [ ] **Email Shim in week 1 to set a standing appointment.** His posted office hours (TR 12:50–1:50)
      overlap Econ on both days, every week. There is no week where walking in is possible.
- [ ] **Confirm BITM Exams 1 and 2 on Canvas** — placed on Oct 6 and Nov 10 by session count, not by
      a printed date; the syllabus calls its own pace "temporary."
- [ ] Import `fall-2026.ics` into the calendar Kenneth actually looks at.

## Recent context

- 2026-08-30 — Both syllabi dropped into Downloads. Extracted, cross-checked, and built into the
  calendar layer. All 17 weekday claims in the ECON syllabus verify against the real 2026 calendar,
  so it is a genuine Fall 2026 document. Registrar dates pulled from shu.edu, not inferred.
- BITM's meeting time came from Kenneth via PirateNet, not from the syllabus — the PDF was checked
  exhaustively (text, annotations, form fields, images) and contains no meeting time and no room.
  Worth remembering: a Stillman syllabus is not a reliable source for when the class meets.
- The BITM week grid resolves by *session count*, not calendar week: 14 real Tuesdays + the Dec 22
  final = the 15 weeks the syllabus lists. Dec 22 is confirmed by SHU's once-a-week exam rule.
- Load shape: 625 of ECON's 1,000 points land between Nov 8 and Dec 13, 300 of them in finals week.
  The first eight weeks are worth 225. Three Tuesdays stack graded Econ work on top of a 2.5-hour
  BITM evening — Oct 27, Nov 17, and Dec 8, with Dec 8 the heaviest day of the semester.
