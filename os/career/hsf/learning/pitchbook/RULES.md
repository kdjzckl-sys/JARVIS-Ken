# Pitch-book learning layer: what a real bank deck is made of

Opened 2026-09-30 because the NOC stock-pitch decks "looked like Claude did it."
Two inputs: a measured corpus of real bank board decks, and a sourced rulebook of
practitioner guidance. `pitchbook.py` (one level up) is the template that encodes the
result. If a rule here changes, change the template, not a single deck.

## The corpus (measured, not remembered)

`fetch_corpus.py` pulls advisor "discussion materials" that going-private deals must file
with the SEC as SC 13E-3 exhibits EX-99.(c). These are the only real bank pitch-book pages
that are public by law. `measure.py` measures each page image plus the text EDGAR files
beside it. No model in the loop.

10 decks, 8 banks, 191 pages: Goldman Sachs (Covetrus 2022, Janus Henderson 2026), Lazard
(Covetrus 2022), Morgan Stanley (Manitex 2024), J.P. Morgan (Inovalon 2021), Evercore
(Continental 2022), Centerview (Walgreens 2025, Endeavor 2024), Moelis (Astra 2024),
BofA (Sisecam 2023). Numbers are in `summary.json`; per-page rows are in `stats.json`.

| Measure | Corpus | What our NOC v1 deck did |
|---|---|---|
| Pages on a dark background | **4%** (covers and dividers only) | 1 of 7, the cover |
| Pages where photos cover >10% of the page | **1%** (1 of 191) | 5 of 7 |
| Chromatic accent colors per page (median) | **1** | up to 5 (navy, blue, amber, green, red) |
| Words per body page (median) | **219** | about 40 |
| Body pages with a `Source:` line | **60%** | 0% |
| Body pages with a `Note:` or footnote | **41%** | 0% |
| Em dashes per body page | **0.03** | about 1 per slide |

`corpus/` is gitignored (40MB, re-fetchable). `contact_sheet.jpg` shows 12 sampled pages. Read it before arguing with the table.

## Rules

Each rule is tagged with its evidence: **[C]** corpus measurement or observation,
**[S]** sourced guidance (links in the rulebook section below), **[I]** our inference.

1. **White page, every page.** The cover too. Dark fields are reserved for nothing. [C]
2. **One color.** HSF navy for title, rules and header bars. Everything else is black or
   grey. Highlight the subject company by shading its table row, not with a new hue. [C][S]
3. **Title block, the same on every page.** Title Case label, bold, top-left, about 20pt, in
   the corporate color. Put an optional one-line grey subtitle under it that states the
   takeaway, then a thin full-width rule. No letter-spaced caps anywhere. [C][S]
4. **Exhibits, not cards.** Each content block is an exhibit with a solid navy header bar
   (white bold Title Case, no tracking) and square corners. No drop shadows, rounded
   cards, pastel fills or colored side stripes. [C][S]
5. **Every exhibit carries its units and source.** Put `($ in billions)` above the table and
   a `Source:` line (with as-of date) plus a `Note:` at the bottom of the page, 8pt grey. A
   number without a source is the single biggest tell. [C][S]
6. **Tables do the work.** Use a dark header row, hairline row rules and no zebra. Numbers
   are right-aligned, negatives go in parentheses, multiples end in `x` and estimates
   carry `E`. Comps end in Mean/Median rows. [C][S]
7. **Photos only as exhibits.** 1 page in 191 had one. If a product shot is needed, it sits
   small inside a business-overview exhibit with a caption and a photo credit in the
   Source line. Never full-bleed, never on the cover, never with a caption plate over
   the image. [C][I]
8. **Density follows the corpus.** Body pages run 150 to 400 words. A page with 40 words
   and a big number is a startup deck. [C]
9. **Draft placeholders the way banks draft.** Use `[•]` for a pending number and short
   bracketed descriptors (`[Rationale to come]`) in normal ink. No colored "fill me in"
   text; the guidance goes in the notes page. [I, from banker drafting convention]
10. **Footer.** Left: `Hall Street Fund Equity Research | Preliminary draft for discussion`.
    Right: page number. No tracking. [C][S]
11. **Copy.** No em dashes, no "pillars", no "not just X but Y", no triads for their own
    sake. Use specific nouns and numbers. [C][S]
12. **Structure for a stock pitch.** Recommendation, company, thesis (what the market
    mis-prices), catalysts with dates, valuation (base/bull/bear, football field), risks
    with mitigants. Build a variant-perception page and a sensitivity table, because
    judges ask for both. [S]

Rules 1 through 11 are enforced by `pitchbook.py`: it has no dark-slide, card, photo-bleed
or tracked-label archetype. Rule 12 is the deck author's job.

## Rulebook from sourced guidance (subagent research, 2026-09-30)

- Real bank decks (SEC EX-99(c)):
  [Goldman Sachs 2024](https://www.sec.gov/Archives/edgar/data/1835681/000119312524183020/d862409dex99cvi.htm)
  and [Lincoln Partners 2005](https://www.sec.gov/Archives/edgar/data/0000081288/000095015205009065/l16563aexv99wc.htm).
  Both use Title Case label titles, a confidentiality mark, `($ in millions)`, and
  Source/Note/numbered footnotes.
- Action titles, 15 words or fewer, at most two lines:
  [slideworks](https://slideworks.io/resources/how-to-write-action-titles-like-mckinsey).
- Fixed title, logo and footer positions:
  [deckary](https://deckary.com/blog/investment-banking-pitch-book).
- One corporate color plus greys:
  [Wall Street Prep](https://www.wallstreetprep.com/knowledge/powerpoint-hacks-for-investment-banking-and-consulting/).
- Football field:
  [Wall Street Prep](https://www.wallstreetprep.com/knowledge/football-field-valuation-real-example-excel-template/).
- Stock-pitch order:
  [Mergers & Inquisitions](https://mergersandinquisitions.com/stock-pitch/).
  Style matters less than substance:
  [M&I](https://mergersandinquisitions.com/investment-banking-pitch-books/).
- CFA Research Challenge: slides are 5 of 100 rubric points; judges ask how the view
  differs from market expectations and which sensitivities could change it.
  [Judge guidelines](https://www.cfainstitute.org/-/media/documents/protected/local-host/rc-judge-guidelines.pdf),
  [rubric](https://economia.uniroma2.it/public/finance/files/CFA_RC_presentation_2024.pdf).
- AI tells: [impeccable](https://impeccable.style/slop),
  [ChatSlide](https://www.chatslide.ai/guides/how-to-make-ai-slides-not-look-ai-generated),
  [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing).

## Re-run

```
py learning/pitchbook/fetch_corpus.py    # cached; add decks to EXHIBITS to grow the sample
py learning/pitchbook/measure.py         # rewrites stats.json + summary.json
```

The corpus is M&A board books, not equity-research initiations. Research reports are
paywalled, so the sample leans toward fairness-opinion pages. That is the known gap.
