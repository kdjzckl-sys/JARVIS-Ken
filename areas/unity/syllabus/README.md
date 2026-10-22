# Unity: Leadership in Action: syllabus, Unity house style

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
| designed | `syllabus.tpl.html` + `syllabus.css` | `Unity-Leadership-in-Action-Syllabus.pdf` | 9 (enforced) |
| classic | `classic.tpl.html` + `classic.css` + `CLASSIC_WEEKS` | `Unity-Leadership-in-Action-Syllabus-Classic.pdf` | 6 (ceiling 9, enforced) |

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
| `Unity-Leadership-in-Action-Syllabus.pdf` | The output. It lives here only; Kenneth wants it kept under unity, not copied to Downloads |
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
