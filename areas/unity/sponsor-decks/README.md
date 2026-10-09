# Unity sponsor decks

Built 2026-10-09. Two 4-page US Letter sponsor decks in Unity national's house format, which is
the PepsiCo x Unity / Bentonville 4-pager (`Downloads/Unity-Journey-Sponsorship-Template/`).

| Deck | Source | PDF (also copied to `Downloads/`) |
|---|---|---|
| Nasdaq-themed markets half-day (SHU chapter) | `nasdaq.tpl.html` | `Unity-Trendsetters-Markets-Half-Day-Sponsorship.pdf` |
| Unity Trendsetters LA (general, all TBA) | `la.tpl.html` | `Unity-Trendsetters-LA-Sponsorship.pdf` |

## Rebuild

Edit a `*.tpl.html` (or `_deck.css`), then `python build.py` (or `python build.py la`).
`nasdaq.html` / `la.html` are generated, so never hand-edit them. The build refuses to copy to
Downloads unless all three checks pass:

1. **No page overflows.** Each `.page` is a fixed 11in box with `overflow:hidden`, so excess content
   is clipped silently rather than flowed onto a new page. The first build clipped 69-99px off the
   covers and nothing visibly failed. The probe catches this.
2. Exactly 4 pages.
3. Poppins + Inter embedded. Fonts are base64 from `fonts/`, never fetched.

`_preview-*.png` is the full-length screen render.

## Decisions baked in

- **Nasdaq is not confirmed** (Kenneth, 2026-10-09). The event is "Nasdaq-themed" and page 3's
  note says participation isn't confirmed. No Nasdaq logo, wordmark or colour
  (`../nasdaq/README.md`).
- **No prices on either deck** (Kenneth, 2026-10-09). Six tiers with what each one underwrites, plus
  "investment set with each partner." The Underwrites mapping (breakfast, student travel, recap…)
  is a proposal, not a Unity-ratified ladder.
- **LA is general, all TBA** (Kenneth, 2026-10-09). The only LA facts on disk are the line
  "Unity Trendsetters LA" and Unity's 2026-27 programming list, both from
  `../birmingham/one-pager-v3.html`, which is also where the platform line and the Unity Method
  come from. The four pillars are positioning for LA. Swap them freely.
- **No Journey numbers.** There's no post-mortem, and the seat count conflicts: 20 on the role
  page, 30 in `club-events/run-of-show.md`. Neither deck states attendance or outcomes.
- The advisory board is verbatim from Unity's own decks.

## Open before sending

- [ ] "The Other Side of the Tape" is a working title, lifted from the role page's own phrase. It's one string in the template.
- [ ] Nasdaq deck page 4 offers an **opt-in student résumé book**. That only holds if the application
      form collects consent. Cut the row if the club won't run it.
- [ ] Both decks say Unity **follows up at thirty days**. The +30 instrument is designed
      (`club-events/journey-instruments.md`) but has never run. Cut the clause if it won't.
- [ ] Who sends what: per `os/career/unity-nasdaq-sponsors/2026-10-07-sponsor-targets.md`, Lazard,
      Nasdaq and Morgan Stanley go through John, and nothing Nasdaq-side goes out before Draft G0 is answered.
- [ ] LA: date, venue, format, universities, featured executives (page 3 fields + cover + closing).
