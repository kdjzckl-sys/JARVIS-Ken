# HSF deck system

Hall Street Fund presentation decks. Career OS (`os/career/`), per CLAUDE.md §1a —
new work lands physically inside its OS folder.

**This folder exists because the previous build source did not.** The Fall 2026 GBM
intro deck was rebuilt four times from a per-session Claude scratchpad under
`AppData\Local\Temp\claude\...`, copied forward by hand each round. A temp sweep would
have ended the ability to rebuild it. Everything needed to regenerate a deck now lives
here, in git.

---

## The two template types

| Type | File | Job | Use it for |
|---|---|---|---|
| **Intro / GBM** | `decks/gbm_intro_REFERENCE.py` | Recruit. Introduce people, structure, and the pitch. | First GBM, interest meetings, anything selling the fund |
| **Workshop** | `workshop.py` | Teach one method to a room that will be asked to go do it. | Skills sessions, teach-ins, sector training |

Both sit on `hsftheme.py` — the same navy/paper/blue palette, Arial scale, 13.333×7.5
canvas and measurement helpers. **The palette and grid are frozen.** A new template type
adds archetypes; it does not fork the design system. That is what keeps two decks
recognisably from the same fund.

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

Re-measures every run in a built `.pptx` against real Arial metrics and reports:

- `OVERFLOW` — rendered text crosses the footer rule (footered slides only; title,
  divider and closer slides have no footer)
- `BLEED` — shape or text crosses the canvas edge
- `COLLIDE` — two text blocks overlap, tested on the **ink span** (where glyphs actually
  land) rather than box geometry, so a wide right-aligned label and a wide left-aligned
  one are not reported for sharing empty box
- `TINY` — a run below the 7.5pt legibility floor

Exit code is the count of hard findings, so it gates a build. **Run it before every
handoff.** A clean audit is not a design review — it only proves nothing is broken.

---

## Decks

| Deck | Date | Type | Notes |
|---|---|---|---|
| `decks/gbm_intro_REFERENCE.py` | 2026-09-10 | Intro | "Welcome to Hall Street", 27 slides. Headshot assets are NOT in this folder — they live with the round-4 scratchpad. |
| `decks/research_101.py` | 2026-09-17 | Workshop | "How to Research a Company", 26 slides, six modules. |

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
