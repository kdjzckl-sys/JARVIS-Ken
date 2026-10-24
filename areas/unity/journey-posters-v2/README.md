# The Journey (Mon Nov 9): posters v2, five print-process directions

Built 2026-10-23. Kenneth's note on v1 (`../journey-posters/`): "way too AI'd", with "no actual
physical connection". Every v1 poster used the same move: a floating cut-out headshot on a digital
gradient with a glow, fake candles and a ticker. So each v2 poster starts from a real print process or
a real object instead. Same 1080x1350 (Instagram 4:5) frame, same facts, same brand (navy `#0E1526`,
gold `#FFC426`, route-03 lockup, Anton / Kaushan / Instrument Serif / Source Sans 3).

| # | Direction | What makes it physical |
|---|---|---|
| 06 | Riso | Two-ink riso: navy halftone over a gold plate (multiply, so the overlap darkens the way real ink does), 5px misregistration, ink dropout, registration mark, colour chips |
| 07 | Broadsheet | Newsprint front page: AM-screened photo, gold spot ink on the stamp and highlighter, fold creases, edge yellowing. Copy is all real facts, no invented quotes |
| 08 | The Packet | Objects on a desk: the real photo as a bordered print, gold tape, a ruled index card with the run of show, a date sticker |
| 09 | The Certificate | An engraved admission certificate on a navy desk: line-engraved portrait, guilloche borders and oval, gold foil seal |
| 10 | The Crop | Swiss editorial: a tight full-bleed duotone crop, a paper sheet laid over it, a gold tab across the seam |

## Build

    py prep.py      # once: makes assets/ from Downloads/Unity-Journey-Posters/_source (seeded, deterministic)
    py build.py     # all five -> out/, contact sheet, posters.pdf, ships to Downloads/Unity-Journey-Posters/v2/
    py build.py --only 9 --no-ship      # one poster, for iteration
    py build.py --rsvp https://forms.office.com/r/XXXX   # needs segno installed

`build.py` imports FACTS, fonts, the QR block and the Chrome runner from `../journey-posters/build.py`,
so the date, time and title come from one place. **Change FACTS there.** Edit `posters.tpl.html`,
never `posters.html`.

Gotcha: CSS `mask-image` is fetched in CORS mode, so a `file://` mask silently hides the whole
element (06 rendered blank the first time). The riso dropout mask is inlined as a data URI for that
reason. Plain `background-image` from `assets/` is fine.

## Assets (all derived from Nasdaq's official headshot)

`prep.py` produces the halftone (`jeff-riso-navy.png`, `jeff-news.png`), the line engraving
(`jeff-engraved.png`), the duotone (`jeff-duo.jpg`), the photo print (`jeff-print.jpg`), and paper grain
(`grain.png` for soft-light, `grain-mult.png` for multiply) plus the riso ink dropout. The guilloche,
rosettes and registration marks are generated geometry in `build.py`.

## Open before anything posts (same list as v1)

- [ ] **RSVP link.** Every poster shows "RSVP link pending". Re-run with `--rsvp`.
- [ ] **Title.** Uses Nasdaq's bio: "Chief Revenue Officer & Global Head of Listings".
- [ ] **University name (G4).** Seton Hall appears as a location only. 07's headline says "comes to South
      Orange" for that reason, and 09 says "at Seton Hall's South Orange campus".
- [ ] **Room.** 07 and 08 say "Room to be announced".
- [ ] **No Nasdaq logo, wordmark or brand colour.** "Nasdaq" is text only.
- [ ] **Moderator.** It isn't named anywhere, because John Gaiters is unconfirmed.
