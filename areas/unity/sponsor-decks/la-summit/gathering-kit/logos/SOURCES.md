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

## Kept, not used

- `lionsgate-2025.svg`: Wikimedia Commons, File:Lionsgate_2025.svg (4,502 B, 400x210), public domain on Commons.
  Lionsgate's current stacked mark (July 2025). Was on the program until Kenneth chose the 3D mark on 11-15.
- `lionsgate-wordmark.svg`: Wikimedia Commons, File:Lionsgate_Logo.svg (2,130 B), the pre-2025 single-line wordmark.
