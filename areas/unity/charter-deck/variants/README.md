# Charter deck: four design variants (2026-10-22)

Kenneth asked for four variations of the Dean Roberts charter deck. They're design variations only. Every
word, fact and [CONFIRM] marker comes from the master `../deck.tpl.html`, so a content edit there
reaches all four on the next build. Each folder holds one hand-written file, `theme.css`. Everything else
in it is generated.

| Variant | Folder | Direction |
|---|---|---|
| **A · Ledger** | `ledger/` | Editorial proposal. Cormorant display type, warm paper, double rules, no cards. The cover is centred with the lockup above the title. Section numbers read "No. 02". |
| **B · Ink** | `ink/` | Every slide is dark and cinematic. Instrument Serif, with gold numerals and labels and one gold field per slide. The cover lockup sits large on the left. |
| **C · Split** | `split/` | An ink rail on the left of each content slide carries the title (Poppins) and a large gold slide number. Content sits on paper to the right. |
| **D · Grid** | `grid/` | Swiss. Inter only, square corners and flat colour fields, with the Nov 9 row on solid gold. The runhead is a full-bleed ink bar, and the cover has a gold base band. |

PDFs: `<folder>/Unity-Trendsetters-Charter-Proposal-<A-Ledger|B-Ink|C-Split|D-Grid>.pdf`, with
`_preview-NN.png` per page.

## Build

    cd areas/unity/charter-deck/variants
    py build_variants.py            # all four
    py build_variants.py ink grid   # some

This runs the master `../build.py` pipeline once per variant, with the same gates: zero bottom and right
overflow, no `.box` overlaps, no over-wide text, the right page count, and no Type 3 fonts.

C · Split is 7 pages: it drops master slide 6 (governance and application packet), per Kenneth on
2026-10-23. `DROP` in `build_variants.py` sets that, and the build renumbers C's footers and its
"slide N" cross-references to match. The master and A, B and D keep all 8. Fonts are the
master's Instrument Serif and Inter, plus Cormorant (static TTF) and Poppins (static woff2) from
`../../sponsor-decks/`.

## Brand rules kept from the master README

- Route 03 lockup only, reversed cut, on ink only (the cover and close in A, C and D, and the cover
  and close in B). Route 04 stays off this document.
- No Seton Hall mark combined with the lockup.
- The [CONFIRM] list in `../README.md` applies to every variant. Clear it in the master and rebuild.
