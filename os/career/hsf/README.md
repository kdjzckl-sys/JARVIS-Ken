# HSF deck system

Hall Street Fund presentation decks. Career OS (`os/career/`), per CLAUDE.md §1a —
new work lands physically inside its OS folder.

**This folder exists because the previous build source did not.** The Fall 2026 GBM
intro deck was rebuilt four times from a per-session Claude scratchpad under
`AppData\Local\Temp\claude\...`, copied forward by hand each round. A temp sweep would
have ended the ability to rebuild it. Everything needed to regenerate a deck now lives
here, in git.

---

## The three template types

| Type | File | Job | Use it for |
|---|---|---|---|
| **Intro / GBM** | `decks/gbm_intro_REFERENCE.py` | Recruit. Introduce people, structure, and the pitch. | First GBM, interest meetings, anything selling the fund |
| **Workshop** | `workshop.py` | Teach one method to a room that will be asked to go do it. | Skills sessions, teach-ins, sector training |
| **Keynote** | `keynote.py` | Persuade. One idea per slide, carried by type and space. | Guest-facing sessions, anything that has to land rather than instruct |
| **Pitchbook** | `pitchbook.py` | Read like a bank. White pages, one color, exhibits with units and sources. | Stock pitches and checkpoints: anything judged as analyst work |

All three sit on `hsftheme.py` — the same 13.333×7.5 canvas, the same font-aware
measurement helpers, the same HSF navy. Intro and Workshop share the full navy/paper/blue
palette and Arial; **Keynote deliberately re-points the palette and the face** (see below)
while keeping navy as its ink, so it still reads as the same fund.

**The grid and the measurement layer are frozen.** A template adds archetypes; it does
not re-derive how text is measured. That is the part that keeps decks from breaking.

The intro deck is kept as a flat reference script (it predates the split and still
carries its own copy of the helpers). Leave it alone unless that deck is being rebuilt.

---

## What the Workshop template adds

Archetypes the intro deck has no equivalent of:

- **Module rail** — the signature. A progress bar under every header showing which
  module of how many. A 26-slide teaching session needs a spine the room can see.
- **Divider** — full-bleed navy section break with an oversized ghost numeral.
- **Callout** — the rule-of-thumb band. A workshop needs one place to say the one line.
- **Matrix** — a real table, with `(main, sub)` cells so a formula or source rides along
  without a column of its own.
- **Do / don't** — paired good-bad columns. The only place the `WARN` red is allowed.
- **Steps** — a numbered horizontal sequence with connectors.
- **Statrow** — big-number strip for a worked example.
- **Formula** — a centered decomposition band.
- **Workbook** — the closing assignment checklist.
- **Closer** — dark, no rail, the session is over.

---

## What the Keynote template adds

Built against the `apple-design` skill family. The point of that skill is **restraint** —
its first warning is that "make it Apple" usually fails by adding too much. So most of
this template is things it refuses to do:

- **Light by default.** `#F5F5F7`, Apple's marketing grey. The Workshop template's navy
  fields are gone. `Keynote(dark_budget=1)` enforces it in code: ask for a second dark
  slide and the build raises. A dark-by-default deck reads as generic dark-SaaS.
- **One accent.** systemBlue `#0071E3`, nothing else. The `WARN` red that Workshop uses
  for do/don't is absent on purpose.
- **No cards, no borders, no fills.** There is no `card()` here. Hierarchy is type scale
  plus whitespace. The one ruled surface (`spec`) uses hairlines and no zebra striping.
- **No glass.** Apple puts glass on *chrome* — nav bars, sheets, sidebars. A slide has no
  chrome, so a glass panel would be pure decoration. The restraint pass deletes it.
- **Tracking inverse to size.** Display type gets **negative** tracking (−0.03em); small
  labels get positive. Getting this backwards is the most common violation of Apple's
  type system.
- **One idea per slide.** The marketing reveal cadence. Same content as `research_101.py`
  runs 38 slides instead of 26 — more slides, each sayable in a breath.

Archetypes: `cover` · `statement` (the signature) · `hero_number` · `lede` · `points`
(auto-reflows to two columns rather than shrinking type into unreadability) · `spec` ·
`two_up` · `dark_moment` · `closing`.

**Every archetype fails loud.** If content will not fit at a legible size, the build
raises and names the slide instead of silently overflowing. That is how the eight-number
table became two four-number tables — the template was right and the content was too
dense for the cadence.

### The font, honestly

SF Pro is Apple's face, it is not on this machine, and it is not licensable as a drop-in.
The skill's own rule is *use the system font stack* — so Keynote uses the system font of
the platform it is presented on: **Segoe UI**, which like SF is a humanist sans with a
full display range (Light / Semilight / Regular / Semibold / Bold / Black). Faking SF
with Arial would not be faithful.

**Consequence:** a Keynote deck substitutes fonts if opened on a Mac. Present it from
Windows, or hand over the PDF. Intro and Workshop stay on Arial and travel anywhere.

`hsftheme._FILES` maps each PowerPoint family name to the file measurement loads. Segoe
UI Light is ~8% narrower than Regular at the same size, so measuring the wrong file makes
every wrap count wrong.

---

## What the Pitchbook template adds

Derived from `learning/pitchbook/RULES.md`, which measured 191 pages of real bank board
decks (Goldman, Morgan Stanley, J.P. Morgan, Evercore, Centerview, Lazard, Moelis, BofA)
filed with the SEC. Rule of thumb: if it does not appear in the corpus, the template does
not offer it. That means no dark slides, no cards, no tracked all-caps labels, no
full-bleed photos, and one color.

Archetypes: `cover` · `page` (title, grey takeaway subtitle, rule, logo, footer) ·
`exhibit` (bold navy title over a thin rule) · `table` (native, editable, hairline rows,
shaded subject-company row) · `bullets` (bold lead-ins) · `photos` (small captioned
product shots, pre-cropped) · `figure` (one contained photo with caption and credit
under it; refuses a slot outside the margins) · `source` (Source/Note block above the footer). Draft
placeholders use banker convention `[•]`; fill-in guidance lives in the notes page.

## The talk track

A deck is a file. A deck plus its talk track is a session someone else could run, and
the difference lives entirely in the notes pages — the one surface the room never sees.

`hsftheme.notes(slide, text)` writes it; `Workshop.notes(text)` and `Keynote.notes(text)`
wrap it and default to the **most recently added slide**, which is what lets the
archetypes that build their own slide (`title_slide`, `divider`, `closer` — none of them
hand a slide back) take notes the same way as everything else.

`research_101.py` keeps its whole track in one `TALK` dict at the end of the script,
keyed by **physical slide index** — 1-based, dividers and closer included, which is *not*
the printed page number in the footer. Keeping it in one block rather than sprinkled
through the build means you can run an eye down the entire hour, check the clock math,
and see where the cuts are without scrolling past layout code. The build raises if any
slide is missing a track.

Conventions that make it readable under lights:

- Every block opens `[NN] TITLE -- <budget> -- running <clock>`, so at any moment you
  know whether you are ahead or behind without doing arithmetic.
- `DO / SAY / ASK / BEAT / WATCH / NEXT` prefixes. `SAY` is sayable verbatim; `NEXT` is
  the transition line, which is where most sessions actually stumble.
- Slides that can be dropped for a shorter slot are marked `** CUT-IF-SHORT ** `. The
  research deck budgets 60:00 and cuts to ~52:00 by dropping slides 16, 19 and 24.

Notes live on a separate part from the slide, so they add nothing to the canvas and
`audit.py` does not see them.

---

## runsheet.py

The paper backup, for the lectern that mirrors your screen instead of extending it and
leaves you with no presenter view at all.

```powershell
py runsheet.py "<deck.pptx>"                    # picks up <deck>.pdf for thumbnails
py runsheet.py "<deck.pptx>" --pdf "<x.pdf>"    # or name the PDF
py runsheet.py "<deck.pptx>" --no-thumbs        # text only
```

Reads the notes back out of the **built** deck (so it can never drift from what you will
actually present), pairs each with a thumbnail rasterized from the rendered PDF, and
writes one self-contained `.html` beside the deck — print it from the browser for a PDF.
If the PDF page count does not match the slide count it drops the thumbnails rather than
pairing slide 14's picture with slide 13's notes.

**PowerPoint's own notes-pages export is not used, deliberately.**
`ExportAsFixedFormat` with `ppPrintOutputNotesPages` is the obvious path and it does not
bind from PowerShell — the COM adapter, `InvokeMember` and `CallByName` each fail
differently on its trailing optional `MsoTriState` arguments (ending at
`DISP_E_TYPEMISMATCH`). Reading the `.pptx` directly needs no Office at all and lays the
page out the way a presenter actually reads it.

---

## prep_logo.py

`logo_paper.png` and `logo_navy.png` are the mark already flattened onto their template's
background. Drop either on a different field — Keynote's `#F5F5F7` — and you get a visible
pale rectangle. `prep_logo.py` un-mattes it once into `assets/logo_alpha.png` (true alpha,
normalized so solid ink is opaque), which composites on any background. Re-run only if the
source mark changes.

---

## Build

```powershell
py decks/research_101.py                 # writes the .pptx
py audit.py                              # layout gate -- must be clean
.\topdf_safe.ps1 -Src "<pptx>" -Dst "<pdf>" -Png "<dir>"   # render to check
```

`HSF_OUT` overrides the output path. The deck script already stages to
`<out>.staging.pptx` and swaps in at the end.

### Three traps, all previously paid for

1. **PowerPoint holds an exclusive lock.** `prs.save()` raises `PermissionError` while
   the deck is open. Build to a staging path and swap — the deck scripts do this.
2. **Never call `$ppt.Quit()` unconditionally.** It closes every presentation Kenneth has
   open, not just ours. `topdf_safe.ps1` only quits PowerPoint if it was not already
   running, and only closes the presentation it opened. The old `topdf.ps1` does not —
   do not use it.
3. **Measure at the width you render at.** python-pptx will place a textbox whose content
   is taller than the box and PowerPoint renders the overflow, so a declared height proves
   nothing. Every archetype here measures with `text_h` / `text_w` at the *same* width it
   draws. `audit.py` re-measures the built file and catches what the eye misses on
   slide 19.

---

## audit.py

Re-measures every run in a built `.pptx` **in that run's own font and weight** and
reports:

- `OVERFLOW` — rendered text crosses the footer rule (footered slides only; title,
  divider and closer slides have no footer)
- `BLEED` — shape or text crosses the canvas edge
- `COLLIDE` — two text blocks overlap, tested on the **ink span** (where glyphs actually
  land) rather than box geometry, so a wide right-aligned label and a wide left-aligned
  one are not reported for sharing empty box
- `CONTAIN` — text that starts inside a card and ends below it. The card is a plain
  rectangle, so nothing else notices when its contents outgrow it
- `TINY` — a run below the 7.5pt legibility floor

Exit code is the count of hard findings, so it gates a build. **Run it before every
handoff.** A clean audit is not a design review — it only proves nothing is broken.

---

## Decks

| Deck | Date | Type | Notes |
|---|---|---|---|
| `decks/gbm_intro_REFERENCE.py` | 2026-09-10 | Intro | "Welcome to Hall Street", 27 slides. Headshot assets are NOT in this folder — they live with the round-4 scratchpad. |
| `decks/research_101.py` | 2026-09-17 | Workshop | "How to Research a Company", 26 slides, six modules. |
| `decks/noc_checkpoint_one.py` | 2026-09-30 | Pitchbook | Northrop Grumman first review (`NOC_First_Review.pptx`), 7 pages, plain-English titles, no program admin on slides. Placeholders for the team; filed numbers from the FY25 10-K and Q2'26 8-K. Photos on 3 of 7 pages (p2 Webb at Redondo Beach, p3 four programs, p5 B-21), above the corpus's 1% at Kenneth's ask; all public domain or CC BY, credits and URLs in the script docstring. |
| `decks/markets_recap_2026_10.py` | 2026-10-21 | Pitchbook | October 2026 markets recap (`HSF_October_2026_Markets_Recap.pptx`/`.pdf`), 9 pages, month to date through Oct 21. Every market number is computed from `data/markets_2026-10.json` (`py data/pull_markets.py 2026 10`: Yahoo daily closes plus Treasury par yields); macro prints are hand-entered and sourced in the docstring. **Finalize after the Oct 30 close:** re-run the pull, then the deck. Single-stock stories from agent logs were left out as unverified. **Departs from the pitchbook rules on purpose** (Kenneth: "so much open space, add more design"): split navy cover, blue-tint stat tiles, a second chart on the sector page, a timeline. Keep the strict rules for stock pitches. |
| `decks/research_101_keynote.py` | 2026-09-17 | Keynote | The same session, same numbers, 38 slides. Content held constant on purpose — a template comparison is only readable if the content does not move. |

### research_101 sourcing

Every Costco figure on the worked-example slide comes from the **FY2025 Form 10-K**
(fiscal year ended 2025-08-31, CIK 0000909832), pulled via SEC XBRL:

- Total revenue `$275,235M` · operating income `$10,383M`
- Merchandise costs `$239,886M` · SG&A `$24,966M`
- Membership fees `$5,323M`; 81.0M paid members, 145.2M cardholders, 92.3% US/Canada
  renewal (MD&A, same filing)

A web summary of that filing reported a 3.14% operating margin, which does not reconcile
against the filed statements (10,383 / 275,235 = 3.8%). **Pull from the filing, not from
a summary of it** — which is also the point the slide is teaching. Re-pull before reusing
these numbers; do not update them from memory.
