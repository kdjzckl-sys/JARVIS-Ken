# Unity: Leadership in Action: syllabus, Unity Trendsetters theme

Built 2026-10-21. Current source: `~/Downloads/Unity_Leadership_Syllabus-2.pdf` (Unity Institute, University
Review Draft, 11 pp). This is the two-session version: twice weekly for 75 minutes, Session 1 Explore & Challenge
plus Session 2 Apply & Build, Week 8 "The Unity Reset" graded at 5%, and the schedule grouped in threes. It
superseded the first draft (`Unity_Leadership_Syllabus.pdf`, a single 150-minute block) the same day.
Same words, new design: 17 pages, US Letter.

When a new source version arrives, point `SOURCE_PDF` in `build.py` at it, update the copy, and rebuild.
The build fails on any source word that's missing from the output. It also prints an "extra words"
line, which is where leftover copy from the previous version shows up.

| File | What |
|---|---|
| `syllabus.tpl.html` | **Edit this.** All copy except the week cards |
| `build.py` | Week card copy lives in `WEEKS`; splices fonts and lockup, renders the PDF, runs the checks |
| `syllabus.css` | Tokens and layout |
| `syllabus.html` | Generated. Never hand-edit |
| `Unity-Leadership-in-Action-Syllabus.pdf` | The output. It lives here only; Kenneth wants it kept under unity, not copied to Downloads |
| `_preview-NN.png`, `_contact.png` | Pages rasterised from the PDF itself |

## Build

    cd areas/unity/syllabus
    py build.py

It reuses `../charter-deck/build.py`'s Chrome plumbing and fonts. The layout flows (Chrome paged media,
`@page` margin boxes for the runhead and folio), so content breaks to the next page and never clips.
The build fails if there's any Type 3 font, if any week card splits across pages, or if any word of the
source PDF is missing from the output. The copy check is a word-level multiset diff against the
source, with runheads excluded.

## Design calls

- **Route 03 lockup** (reversed, cover and closing band only), not route 04. This is a document for
  university review, the same surface where BRAND.md says the route-04 `unity.` trademark exposure
  matters. The charter deck made the same call for the same reason.
- Palette: Ink / Paper / Signal / Signal Deep. Type: Instrument Serif + Inter, matching the charter deck.
- **Copy is verbatim.** "Unity Institute" stays the institution throughout. The document is John
  Gaiters' proposal, and the Trendsetters theme is visual only. Additions are navigation only: section
  numbers, the 15-week glance grid, the per-week chips (taken from each week's own "Leave with" line),
  and five short labels on the policies paragraphs. The weight bar, Business Challenge stages,
  masterclass minute split and rubric bars restate numbers already in the text.
- The source's inconsistent bolding (some labels bold, some not) is normalised. Line-break artifacts
  in the source text ("Sixminute", "followup") are rendered as the printed words ("Six-minute", "follow-up").
