# Third-party logos (LA Gathering deck + program)

## In use (Kenneth 11-15)

- `lionsgate-2019.png`: the 3D blue LIONSGATE mark Kenneth linked, deadline.com
  `wp-content/uploads/2019/11/lionsgate-logo-2019.jpg` (752x422 JPEG, kept as `lionsgate-2019-source.jpg`). Cut off
  its white ground by `cut_logo.py`: border-connected white, plus enclosed counters (O, A), go transparent; the thin
  white bevel highlights stay opaque; a 2px edge band is unmixed from white so the anti-aliasing holds on any ground.
  Result is 726x98 RGBA. Used beside Adam Fogelson's keynote (Chairman, Lionsgate Motion Picture Group).
- `soho-house-west-hollywood-ink.svg` / `-reversed.svg`: built by `make_soho_lockup.py` from Soho House's own parts,
  taken from sohohouse.com/houses/soho-house-west-hollywood on 11-15:
  - `soho-house-wordmark.svg`: the SOHO HOUSE wordmark, their inline header SVG (118x14, paths only), unchanged.
  - `soho-house-mark.png`: their 3x3 grid mark (media.fastly.sohohousedigital.com/.../soho-logo.png), the
    proportions reference. The lockup draws it as paths at the header icon's rule weight.
  - "WEST HOLLYWOOD" is Poppins 500 converted to outlines, tracked to the wordmark's width. Soho House publishes no
    per-house lockup file, so this is our setting of the house name, not an official asset.
  Both downloads were checked for scripts, links and foreign objects (none).

- `lionsgate-2025-reversed.svg` (11-16): the deck's keynote slide. `lionsgate-2025.svg` below with the Inkscape
  metadata stripped and the one path refilled cream #EFE8DC (path data unchanged), so it sits on the ink ground with
  no plate (Kenneth 11-16: the white box had to go; "the main one" Lionsgate logo). Superseded on the deck later the same
  day by `lionsgate-official-cision.png`; kept, unused.
- `lionsgate-official-cision.png` (11-16, the deck's keynote slide): the "Lionsgate Official Logo" image Kenneth linked,
  news.cision.com/mtg/i/lionsgate-official-logo,c1967957 (MTG press room). Original file
  mb.cision.com/Public/56/2079414/a92f566655ff4be2_org.png, 9459x1220 RGBA with real transparency. Trimmed to its alpha
  bounds and scaled to 1600x206. Blue 3D horizontal wordmark with the (R); it reads on the ink ground with no plate.

## Source files

- `lionsgate-2025.svg`: Wikimedia Commons, File:Lionsgate_2025.svg (4,502 B, 400x210), public domain on Commons.
  Lionsgate's current stacked mark (July 2025). Was on the program until Kenneth chose the 3D mark on 11-15; the
  source of the reversed deck mark since 11-16.
- `lionsgate-wordmark.svg`: Wikimedia Commons, File:Lionsgate_Logo.svg (2,130 B), the pre-2025 single-line wordmark.

- `netflix-wordmark.svg`: Netflix 2015 wordmark, Wikimedia Commons `File:Netflix_2015_logo.svg` (upload.wikimedia.org/wikipedia/commons/0/08/Netflix_2015_logo.svg), fetched 2026-11-19, unmodified (red #D81F26 on transparent). Used on the Lab slide and the program's Lab row (Kenneth 11-19: Wade Davis, Netflix).
