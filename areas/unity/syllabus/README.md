# Unity: Leadership in Action: syllabus, Unity house style

Built 2026-10-21. Current source: `~/Downloads/Unity_Leadership_Syllabus-2.pdf` (Unity Institute, University
Review Draft, 11 pp). This is the two-session version: twice weekly for 75 minutes, Session 1 Explore & Challenge
plus Session 2 Apply & Build, Week 8 "The Unity Reset" graded at 5%, and the schedule grouped in threes. It
superseded the first draft (`Unity_Leadership_Syllabus.pdf`, a single 150-minute block) the same day.
Same words, new design: 21 pages, US Letter, front and back covers. Sized for legibility: body 11pt, no label under 8pt (Kenneth, 2026-10-21: "make it more visible"). Do not shrink type to cut pages.

When a new source version arrives, point `SOURCE_PDF` in `build.py` at it, update the copy, and rebuild.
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
