# Unity in Action: syllabus, Unity house style

## 2026-11-15: Classic edition merged and renamed "Unity in Action"

Kenneth pasted John's new review draft ("Unity: Professional Development in Action", saved verbatim as
`source-2026-11-15-professional-development.txt`) and said: merge it with the old one, keep the old format, and the
course name is **Unity in Action**. The "old one" is `~/Downloads/Unity Draft Syllabus.pdf`, which is byte-identical to the
10-22 Classic PDF. Only the **classic** edition was merged; the designed edition is still the 10-21 Leadership in Action copy.

- **The new draft wins on conflicts:** 2 credits, Thursdays 10:00–12:00, Tuesday virtual office hours, Professional
  Development classification, Seton Hall as the proposed partner, new LO1–LO7, the one-day Corporate Business
  Challenge at 60% (no semester project, paper, or Unity Reset), the combined Week 13 luncheon + workshop, the new 15-week
  schedule, national delivery, and the pending-approval list.
- **Old copy kept where nothing contradicts it:** the course-purpose line, the four-part Unity model, Student Competencies,
  the grading scale, John's 10-22 policies word for word, class norms, DSS, integrity/citations/AI, the six pilot targets,
  the Unity Summit line, and the old Bring/Prepare lines for weeks 1, 3, 5 and 9.
- **Dropped as superseded:** the "proposed evolution of Unity and Trendsetters Foundation" line (the new draft calls the
  Institute Unity's arm), the 50-minute weekly project time, the "seven days at 5:00 p.m." deadline, the final-paper,
  presentation and midpoint rubrics, and the per-week LO/focus tags (the new draft maps no outcomes to weeks).
- **Wording added on our side, KEPT by Kenneth 11-15:** "subject to university review **and corporate host permission**" on
  the Summit line, "Strong **student work**" (was "projects"), and "DSS contact details, to be verified" in the pending list.
- **"Everything should be Unity in Action" (Kenneth 11-15).** The designed edition is renamed too (title, h1, runhead;
  output `Unity-in-Action-Syllabus-Designed.pdf`), but its body is still the 10-21 Leadership in Action copy, not the merge.
  The two old-name PDFs (`Unity-Leadership-in-Action-Syllabus*.pdf`) were deleted on 11-16 once the new ones passed
  (git history has them).
- Output is now `Unity-in-Action-Syllabus.pdf`. The merge ran 12 pages against the 9-page ceiling, and
  Kenneth (11-16): "12 is fine". Later the same day: "push the 12 page syllabus to 9 page". It is now **9 pages** by
  layout only (the "9-page sizing" block at the end of `classic.css`: margins .58/.7/.6in, body 9.3pt, tighter
  tables and spacing; the schedule no longer forces a new page). No copy was cut. Kenneth's copy edits, 11-16 (classic):
  Classification reads just "Professional Development" (the "not a leadership-theory course" aside is gone); "Unity
  Institute" is removed from the About heading (now "About Unity & the Course Model") and from John's Teaching team line
  (now "Founder, Unity (Unity Management, Fayetteville, AR)"). Other "Unity Institute" mentions (title, About body, the
  national delivery section, runhead) were not part of the ask and stay. `MAX_CLASSIC` is back to 9. The facts
  check runs against the new source text (50 numbers), and John's copy is still checked word for word.

Built 2026-10-21. Current source: `~/Downloads/Unity_Leadership_Syllabus-2.pdf` (Unity Institute, University
Review Draft, 11 pp). This is the two-session version: twice weekly for 75 minutes, Session 1 Explore & Challenge
plus Session 2 Apply & Build, Week 8 "The Unity Reset" graded at 5%, and the schedule grouped in threes. It
superseded the first draft (`Unity_Leadership_Syllabus.pdf`, a single 150-minute block) the same day.
Same words, new design: **9 pages**, US Letter (Kenneth, 2026-10-21: "condense to 7 pages", then "make it 9
pages"). `build.py` fails on any other page count (`PAGES`). The two pages over the 7-page edition went to
legibility: body 9.3pt, week-card text 8.7pt (the 7-page edition ran 8.5/8pt). The sizes live in the
"9-page sizing" block at the end of `syllabus.css`; the 7-page values above it are what that block
overrides. Page 9 is about three-quarters full. Earlier the same day it ran 21 pages at 11pt ("make it
more visible"); the page-count calls superseded that.

The space came from layout, never copy: a cover band instead of full-page covers; no glance grid, rubric bars,
stage boxes or minute-split bar (they only restated numbers in the text); outcomes in two columns; week cards
in two columns with run-in labels and the outcomes/focus line in the header; run-in labels on the
scorecard and policies; the four experiences in flowing columns so they can start in a page's leftover space.

## Two editions, one copy source

`py build.py` builds both; `py build.py classic` or `py build.py designed` builds one.

| Edition | Files | Output | Pages |
|---|---|---|---|
| designed | `syllabus.tpl.html` + `syllabus.css` | `Unity-in-Action-Syllabus-Designed.pdf` | 9 (enforced) |
| classic | `classic.tpl.html` + `classic.css` + `CLASSIC_WEEKS` | `Unity-in-Action-Syllabus.pdf` | 9 (ceiling 9, enforced) |

**The classic copy is CONDENSED, not verbatim** (Kenneth 2026-10-21: "keep it to 9 pages, remove the unnecessary
fluff"). It was 14 pages verbatim. The cuts are repetition ("No graded upload" each week, "no extra paper" asides,
the stages restated in three places), soft framing, and overlap. Inside the Room and the Unity model merged into
Course Overview; Manageable, Hybrid and Routine merged into Course Structure and Workload; Classroom and Policies
merged into Class Norms & Policies. The schedule table lost its group-label rows. The guard is a FACTS check:
every number in the source (41 tokens: weights, weeks, word counts, times, targets, the course number) must
appear, or the build fails. Wording changes are John Gaiters' to approve before this goes to the university.

**Classic** (Kenneth 2026-10-21: "keep the format like this", pointing at Professor Kansal's BMGT 4545 Spring 2026
syllabus, "and Unity brand included"). It uses that document's structure: logo masthead over an italic line and a
rule, a centred title, Class Info / Instructor Info label-value blocks, ALL-CAPS ruled headings in its order,
bulleted assessment and policy items, and the schedule last as a bordered Week / Topic and sessions / Notes table,
one three-week group per page (`tbody.g`, kept whole). It's dressed in Unity's brand: the ink `unity.` logo,
Poppins/Inter, ink and yellow. Kansal's syllabus itself was NOT rebranded: it carries his name and Seton Hall
contacts, and no Seton Hall or Stillman mark appears here. Both editions share `WEEKS` and the copy check.

**John Gaiters' feedback, 2026-10-22 (classic only).** It's now 9 pages, at the ceiling. Added word for word:
the Assessment of Learning intro, the standard Seton Hall grading scale (a table), Student Competencies (a new
section after Learning Outcomes), the attendance/lateness/recording policies, late work at 10% per day, extra
credit, grading questions, DSS, academic integrity, citations and generative AI, plus his title, website and
location in Instructor Info. The record is `john-feedback-2026-10-22.md`; `build.py` fails on any word between
its ADOPTED markers that's missing from the output. John's copy replaced the condensed "Attendance" and
"Integrity and AI" norms. **Not adopted:** his two exam policies (make-up exams, early exams), because the course
has no exams. They're quoted at the bottom of the record for John to decide. The designed edition doesn't have
any of this yet. Any further addition has to cut something, or `max_pages` goes to 10.

`--low-disk` lowers the free-space floor from 2 GB to 0.1 GB for one run. Kenneth OK'd it on 2026-10-21 when
page-file growth left C: at 0.22 GB. It is not a default.

When a new source version arrives, point `SOURCE_PDF` in `build.py` at it, update the copy in BOTH templates
and `WEEKS`, and rebuild both.
The build fails on any source word that's missing from the output. It also prints an "extra words"
line, which is where leftover copy from the previous version shows up.

| File | What |
|---|---|
| `syllabus.tpl.html` | **Edit this.** All copy except the week cards |
| `build.py` | Week card copy lives in `WEEKS`; splices fonts and the Unity logo, renders the PDF, runs the checks |
| `syllabus.css` | Tokens and layout. The type overrides for Poppins are the last block |
| `syllabus.html` | Generated. Never hand-edit |
| `Unity-in-Action-Syllabus.pdf`, `-Designed.pdf` | The outputs. Built here; the build does not copy them anywhere. Kenneth asked for copies in `~/Downloads` on 2026-11-16 ("download them on to my computer"), so after a rebuild, copy both there again, named by page count (Kenneth, same day): classic → `Unity-in-Action-Syllabus-12-Pages.pdf`, designed → `Unity-in-Action-Syllabus-9-Pages.pdf`. Superseded later on 11-16 ("push the 12 page syllabus to 9 page and title it as the current"): the 9-page classic is copied as `Unity-in-Action-Syllabus-9-Pages.pdf`; the designed edition is no longer copied |
| `_preview-NN.png`, `_contact.png` | Pages rasterised from the PDF itself |

## Build

    cd areas/unity/syllabus
    py build.py

It reuses `../charter-deck/build.py`'s Chrome plumbing. The layout flows (Chrome paged media,
`@page` margin boxes for the runhead and folio), so content breaks to the next page and never clips.
The build fails if there's any Type 3 font, if any week card splits across pages, or if any word of the
source PDF is missing from the output. The copy check is a word-level multiset diff against the
source, with runheads excluded.

## Design calls

- **Unity national's house style, no Unity Trendsetters branding** (Kenneth, 2026-10-21: "no unity
  trendsetters branding on it, just unity themed"). The first build carried the Trendsetters route-03
  lockup and club palette; both are gone. What's here instead is what Unity uses on its own pieces,
  taken from `../sponsor-decks/` (itself lifted from Unity's PepsiCo/Bentonville template):
  - the `unity.` logo (`../sponsor-decks/assets/unity-reversed.png`) on the dark front and back covers
  - ink `#2B2B2B`, yellow `#FFC629`, gold `#C98F00` for yellow on white, cream `#FDF3D5`, white pages
  - Poppins display + Inter body (static faces only)
  - the yellow pill dash rule
  Don't reintroduce the Trendsetters lockup, the Kaushan script, Instrument Serif or the `#FFC426` Signal gold.
- **Copy is verbatim.** "Unity Institute" stays the institution throughout. The source's own line "Unity and
  Trendsetters Foundation" is course copy, not branding, so it stays. Additions are navigation only: section
  numbers, the 15-week glance grid, the per-week chips (taken from each week's own "Leave with" line),
  and five short labels on the policies paragraphs. The weight bar, Business Challenge stages,
  masterclass minute split and rubric bars restate numbers already in the text.
- The source's inconsistent bolding (some labels bold, some not) is normalised. Line-break artifacts
  in the source text ("Sixminute", "followup") are rendered as the printed words ("Six-minute", "follow-up").
