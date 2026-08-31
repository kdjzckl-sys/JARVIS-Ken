# School

## Current state

Fall 2026, Seton Hall / Stillman. Semester runs **Mon 2026-08-31 → Mon 2026-12-14**, finals
**Dec 16–22**. Two courses have syllabi on file:

- **ECON1403-AF** — Principles of Economics II (Macro), Bataille. TR 12:30–1:45, Fahy Hall 2.
  28 meetings. 1,000 pts. **AI banned in any form; penalty is an F in the course.**
- **BITM2701** — Management Information Systems, Shim. Meeting time/room **unknown**. 100 pts.
  A `C` gates BQUA2811; **Finance majors need a `B`**.

Calendar built and importable: `areas/school/fall-2026/` (`courses.json` → `build-calendar.mjs`
→ `fall-2026.ics`, 26 events). Deterministic, no model, no keys. See that folder's README for the
full gap list.

## Open threads

- [ ] **BITM2701 meeting time + room** — not printed in the syllabus. Get it from Canvas/PirateNet,
      put it in `courses.json → BITM2701.meeting`, re-run the builder.
- [ ] **ECON final slot** — two live candidates (Thu Dec 16 12:20–2:20 pm vs Tue Dec 18 8:00–10:00 am).
      The SHU grid has no daytime rule for TR courses. Ask Bataille. No travel booked until settled.
- [ ] **BITM week grid → real dates** — syllabus is week-numbered and self-described as "temporary";
      Fall Break (week 7) will push the three exams later than the anchored grid shows.
- [ ] Import `fall-2026.ics` into the calendar Kenneth actually looks at.

## Recent context

- 2026-08-30 — Both syllabi dropped into Downloads. Extracted, cross-checked, and built into the
  calendar layer. All 17 weekday claims in the ECON syllabus verify against the real 2026 calendar,
  so it is a genuine Fall 2026 document. Registrar dates pulled from shu.edu, not inferred.
- Load shape worth remembering: 625 of ECON's 1,000 points land between Nov 8 and Dec 13, and 300
  of those are in finals week. The first eight weeks are worth 225.
