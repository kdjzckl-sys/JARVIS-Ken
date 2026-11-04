# Unity Trendsetters x Nasdaq - save-the-date flyer

> **MOVED 2026-11-03: the event is now Wed Dec 2, 2:30 PM** (Kenneth + Gaiters). This flyer says Nov 9, so don't use it. See `../journey-campaign/CAMPAIGN.md`.
>
> **HOLD 2026-10-29 (OUTCRY): Jeff Thomas (Nasdaq) is OUT for Nov 9.** Nasdaq's EA told Gaiters at 13:36 ET. Don't use this flyer until the replacement is settled. See `../journey-campaign/CAMPAIGN.md`. 14:23 ET: Gaiters asked Nasdaq (cc Jeff) for another Nov 9 slot or Thu 11-05 / Fri 11-06 / later that week. No answer yet.

Built 2026-09-20. A4 portrait, date/place/time all TBA by instruction.

## Files

| File | What |
|---|---|
| `_flyer.tpl.html` | **Edit this.** Layout + copy, with `/*FONTS*/` and `<!--LOGO-->` placeholders |
| `_fonts.css` | Instrument Serif + Source Sans 3, embedded woff2, lifted verbatim from `club-events/journey-flyer.html` |
| `_logo.svg.html` | Route 03 THE SET reversed lockup (two gold dots), with AntonUT + KaushanUT embedded |
| `nasdaq-flyer.html` | **Generated. Never hand-edit.** Template with both spliced in |
| `nasdaq-flyer.png` | 1588x2246 @2x |
| `Unity-Trendsetters-x-Nasdaq-Save-the-Date.pdf` | A4, 1 page, fully vector (0 rasters) |
| `render-nasdaq.sh` | PNG + PDF + copies to `Downloads/` |

Rebuild: edit `_flyer.tpl.html`, re-splice (see the python one-liner in the session log or
re-run the same replace of `/*FONTS*/` and `<!--LOGO-->`), then `bash render-nasdaq.sh`.

## Decisions baked in

- **The blanks are the content.** Three ruled form-line slots reading TBA, not a date hidden
  behind "coming soon". A save-the-date with no date reads as a mistake unless the sheet
  visibly shows a field waiting to be filled.
- **Same system as The Journey flyer** - navy `#0E1526`, Signal `#FFC426`, paper `#EDEAE1`,
  muted `#9AA3B8`, single gold wash, hairline gold frame. A second visual language for the
  second event would throw away the only brand recognition the club has.
- **Fonts are embedded, not fetched.** Same reason recorded in `journey-flyer.html`: a flaky
  Google Fonts fetch once fell back to Georgia and shipped a wrong flyer.
- **Route 03 lockup, not route 04.** Matches the Journey flyer. BRAND.md still records route 04
  as the *selected* lockup - the flyer using 03 is an open brand decision, not settled.

## Open before this is posted

- [ ] Nasdaq is not confirmed. This is a draft artifact, not an announcement.
- [ ] **No Nasdaq logo, wordmark or brand colour is used, deliberately** - the event name is set
      in the club's own typeface. Do not add their mark without written permission; a student org
      using an exchange's trademark on a promotional flyer is the surface that gets found.
- [ ] Date / place / time, then re-render.
