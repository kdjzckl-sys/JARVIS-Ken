# Unity LA Summit — The Journey (Nov 19–20, 2026)

> **HOLD 2026-10-29 (OUTCRY): Lionsgate DECLINED the Nov 20 Soho House event.** Tami Quintero (SVP, Talent
> Acquisition, Lionsgate) to Gaiters, cc Kenneth and Ricardo Sanchez, 14:19 ET, subject "Re: Reconnecting: John Gaiters
> x Tami": "Given our existing budget and resource commitments for the remainder of the year, however, we won't be able
> to participate this time around." She also put a 2027 Lionsgate site visit on hold until there's a defined plan
> (she wants RSVP visibility and a resume book; their last event drew about half the expected attendance). Both decks
> still advertise a "Netflix, Lionsgate & Amazon" recruiter panel (deck.tpl.html lines 105 and 207). Don't send or
> print either PDF until Gaiters confirms the panel lineup. The copy is Unity's, so the fix is his call, then a re-render.
> No SHU draft names Lionsgate (checked 10-29).

Built 2026-10-11 from copy supplied for Ken. One template, two US Letter decks (sponsor 3 pp, student 2 pp):

| Variant | For | PDF (also copied to `Downloads/`) |
|---|---|---|
| `sponsor` | sponsors | `Unity-LA-Summit-The-Journey-Sponsorship.pdf` |
| `student` | students | `Unity-LA-Summit-The-Journey-Students.pdf` |

Page 1 is the cover (a widescreen still with a title card) over two compact schedule columns.
Page 2 is "Sponsor the Next Chapter" with the five tiers (sponsor deck), or "Your journey starts
here" with the takeaways and a photo strip (student deck).

**Sponsor page 3, "Sponsorship in Detail"** (Kenneth, 2026-10-16: more detail on what each tier entails),
is a proposed benefits-by-level matrix: both days, Thursday's dinner, Friday's summit, and after. The
supplied copy gives one line per tier, so **every cell is a proposal, not Unity copy**. That covers the dinner
seats (10/8/6/4/2), the recruiting tables, the At the Table host counts, the named segments (Executive
Conversation for Leadership, Pathway to Greatness Workshop for Career Pathways) and the report. The page is
labelled "Proposed" and keeps the keynote and the Netflix/Lionsgate/Amazon recruiter panel out of the
benefits. The closing end card moved from p2 to p3, and p2's still grew into the space. Photo: the real Unity
Soho House panel frame. There's no corner eyebrow, because it collided with the projector text. `build.py`
`PAGES` sets the count per variant.

## Rebuild

`py build.py` (or `py build.py student`). Edit `deck.tpl.html` / `deck.css`, never the generated
`deck-*.html`. Variant-only markup sits in `<!--@sponsor-->` / `<!--@student-->` blocks. To change
photography, edit `PHOTOS` in `prep_photos.py` and run `py prep_photos.py <raw-dir>` first.
Sources are listed in `photos/SOURCES.md`.

The build copies to Downloads only when all of these pass:
- zero overflow on every page,
- every photo still and the student filler stay at or above their `data-min` heights,
- no sibling overlap, no text wider than its box,
- exactly 2 pages,
- no Type 3 fonts.

**Use static fonts only.** Chrome embeds a variable font (like the shared `../fonts/inter-var.woff2`)
as unnamed Type 3 outlines. Cormorant Garamond and Inter are static TTFs in `fonts/`.

The probe cannot see a title crossing a face. The cover crops were tuned by eye, so look at the
`_preview-*.png` files after any photo or copy change.

## How the copy maps

The supplied copy is used verbatim. Only case and list punctuation were restyled.

- **Sponsor cover** = the first "PAGE ONE" block (*Talent deserves a way forward*, *Behind every
  breakthrough…*, *Your support can help…*).
- **Student cover** = the second "PAGE ONE" block (*One introduction can change a young person's
  future*, *Unity brings students…*). It has no sponsor ask.
- **The schedule is identical in both decks.** The student deck drops only *Thursday's goal*
  (turning the evening into financial support), which is written for sponsors.
- **Logo = Unity Trendsetters** (Kenneth, 2026-10-11), not Unity national's `unity.` wordmark. It's
  BRAND.md's selected route-04 lockup, reversed cut, derived by `make_lockup.py` into
  `assets/ut-lockup-reversed.svg` (background rect dropped, viewBox cropped to the mark). It renders at
  the brand floor of 1.75in (168px), and the build fails if any `.lockup` comes in narrower. At that size
  it's 98px tall, so it appears twice: top-left on each cover, and as the sign-off on page 2's closing
  band, which became a plain ink end card (the graduate silhouette photo was dropped to make room).
  Page 2's top photo carries only the eyebrow, since the lockup there would cover faces or the headline.
  On the covers, a feathered ink scrim sits under the lockup: a generated alpha PNG, `scrim_png()` in
  build.py. Without it the gold script measured 1.1:1 (student) and 2.0:1 (sponsor) against the
  photo. The build now prints a copy with the lockup hidden, rasterises that PDF, and fails below
  4.5:1. It reads ~10–11:1 on the covers and 13.5:1 on the end cards. **Don't swap the PNG for CSS.**
  Chrome's PDF drops `mask-image` (it printed a hard box), and tiled gradients print hairline seams.
  The screenshot-based check passed the hard box, which is why the check now reads the PDF.
- **What students take with them = 01–03 only.** Kenneth cut 04–06 on 2026-10-11 (the 30-second
  introduction, the 30-day plan, Unity follow-up).
- **The Unity Advisory Board** (12 names, page 2 of both decks) is read at build time from `BOARD` in
  `../build.py`, the list every Unity deck shares. Change it there, never here.
- **The career fields are in title case** ("Talent Management"), set by Kenneth on 2026-10-11 because
  they stand alone as a list.
- **Student page 2** reuses lines from the copy and writes nothing new. The headline and eyebrow
  are Friday's own session titles (*Your Journey Starts Here*, *Make the Journey Yours*). The lede
  is the opening's *Behind every breakthrough…*, and the closer is *Talent deserves a way forward*.

## Open before sending

- [ ] **John signs off on every p3 cell** before a sponsor sees it. Check especially whether Soho House can
      fit four or more sponsor recruiting tables beside Netflix, Lionsgate and Amazon, and whether Amazon
      Studios, as dinner host, will allow a table of 10 for another Presenting brand.

- [ ] The student photos are Unsplash stock, not Unity students. Real Unity student photos would
      beat them; swap them in `prep_photos.py`.
- [ ] Every tier description says "proposed … recognition". That's verbatim, but it reads like a
      draft. Confirm Unity wants "proposed" in front of sponsors.
- [ ] Thursday's venue is still "Location TBD".
- [ ] Neither deck has a contact, RSVP or registration line, because the copy doesn't include one.
      The student deck in particular may need a way to sign up.
