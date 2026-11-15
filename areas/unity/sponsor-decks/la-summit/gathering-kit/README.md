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
- There are no third-party logos. The NY deck carried speaker company logos, but no Lionsgate or Soho House logo
  file is on disk, so they're set as text.
