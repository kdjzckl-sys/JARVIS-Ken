# LA Gathering kit: run-of-show deck + one-page program (2026-11-15)

For the Unity Leadership Gathering (renamed from "Unity Student Leadership Gathering" 11-15, Kenneth), Thu Nov 19, 2026, 6:30-9:30 p.m., Soho House West Hollywood.
Kenneth asked for "a powerpoint and a pamphlet ... similar to what we did for soho house", meaning the Soho House NY pair
in Downloads: `Unity Sohohouse NY.pptx` (6 slides: title, then one per segment with the time, the segment and the
speaker) and `NY_ Unity Schedule.pdf` (letter: photo strip, dark band, timed program, thanks and a QR).

- `py build.py` builds both, `py build.py slides` or `py build.py pamphlet` builds one. Outputs land here and are copied
  to Downloads only when every check passes: `Unity-LA-Gathering-Run-of-Show.pptx` (+ `.pdf`) and
  `Unity-LA-Gathering-Program.pdf` (+ `.png`).
- Edit `slides.tpl.html` / `pamphlet.tpl.html`, never `slides.html`, `pamphlet.html` or `slides/` (generated).
- The deck's slides are images (2400x1350), each with its text in the speaker notes. Cormorant Garamond, Poppins and Inter
  aren't installed on this box, so live PowerPoint text would fall back to Calibri on most laptops. To change a slide,
  edit the template and rebuild.
- **Editable PDF** (Kenneth 11-15): `py editable.py` writes `Unity-LA-Gathering-Run-of-Show-Editable.pdf` (+ Downloads).
  It has two layers. Chrome prints the design layer with the text hidden, then every line goes back on top as live text
  in the FULL embedded fonts. Chrome's own PDF embeds font subsets, so Acrobat would swap fonts mid-edit. Poppins TTFs were
  converted from the woff2 with fontTools (`../fonts/poppins-500/600.ttf`). The logo's "Trendsetters" script stays as
  Chrome drew it, because it's part of the logo. Run `py build.py slides` first, because the check compares against that PDF.
- Copy is the Eventbrite program as of 11-15. **No food or dinner anywhere** (Kenneth 11-15): the build fails on
  dinner/food/meal/reception/drinks and similar words. The QR is the PayPal donate QR from `../donate/`.
- The lockup is route 04 reversed, the same as the invitation, the schedule card and the Eventbrite cover. The photos
  are Unity's own Soho House frames (`../photos/`).
- **Program, 11-16 (Kenneth: "remove the 2 pictures on the pamphlet and it should say West Hollywood Soho House").**
  The photo strip is gone; the dark band opens the page (padding raised to 44/56/30px) and the timed program spreads
  into the freed space. The kicker over the title reads "West Hollywood Soho House" (was "Los Angeles Soho House").
  `{{PHOTO_A}}`/`{{PHOTO_B}}` stay in `build.py` but the program no longer uses them.
  Then "make the font bigger for the pamphlet": the override block at the end of the template's style raises every
  size into the freed room (intro 8.9 to 10.6pt, entry titles 11.6 to 14pt, descriptions 9.5 to 11.4pt, title 25 to
  30pt, footer and logos up to match) and sets `text-wrap:pretty` on descriptions so no word sits alone on a line.
  Then "for the pamphlet remove the address": the street address is gone from both places it appeared, the footer line
  under the Soho House logo and the intro sentence (now "Join us at Soho House West Hollywood on Thursday, ...").
- **Third-party logos** (Kenneth 11-15, details in `logos/SOURCES.md`):
  - Soho House West Hollywood lockup (`logos/make_soho_lockup.py`, pure paths, ink + reversed). Deck: the cover's
    venue line, every segment footer (where "Soho House · West Hollywood" used to be), and "Hosted by" on the closing
    slide. Program: the "Hosted by" footer, replacing the set name.
  - LIONSGATE, the 3D blue mark Kenneth linked (deadline.com), cut off its white ground by `logos/cut_logo.py`.
    Program: beside the keynote entry (replaces the 2025 stacked mark).
  - **Deck keynote slide, 11-16 (Kenneth: "remove the white box out of the Lionsgate logo ... make sure it blends in
    with the background", another Lionsgate logo OK "but it should be the main one").** The cream plate is gone. The
    slide now carries Lionsgate's main mark, the 2025 stacked LIONS/GATE (`logos/lionsgate-2025-reversed.svg`, same
    path as the Commons file, filled cream #EFE8DC), straight on the ink ground, 190px wide (`{{LIONSGATE_REV}}`).
    The navy 3D mark can't go on the ink ground without a plate. The program still uses the 3D mark on its light ground.
  - **Superseded the same day (Kenneth 11-16: "add this logo to the editable pdf for the powerpoint", linking
    news.cision.com/mtg/i/lionsgate-official-logo,c1967957).** The keynote slide now carries that official Lionsgate logo,
    the blue 3D horizontal wordmark on a transparent ground (`logos/lionsgate-official-cision.png`, `{{LIONSGATE_OFFICIAL}}`,
    400px wide). Unlike the deadline.com JPEG it ships with real transparency and lit bevels, so it reads on the ink with
    no plate. `{{LIONSGATE_REV}}` stays in `build.py` but no template uses it now.
  - These flow into the .pptx, the PDF and the editable PDF. In the editable PDF the logos sit in the design layer,
    so they're not editable text.
