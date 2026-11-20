# The Journey (Mon Nov 9): posters v3, twenty more directions (11-30)

> **#13 r13, 2026-11-20 (Kenneth, in JARVIS): "extend the application date to wednesday and the flyers for Nasdaq till next wednesday".** The tape now ends APPLY BY WED 11.25 ▲ HEAR BACK FRI 11.27. The bottom label reads LIMITED SEATS · APPLY BY WED 11.25 / SCAN THE CODE TO APPLY · HEAR BACK FRI 11.27. JARVIS picked the hear-back date: Mon 11.23 now falls before the close, and Thu 11.26 is Thanksgiving. Nothing else changed from r12. The layout check passed with 16 px slack at the bottom. Rendered at 3x as JPG only (`py build.py --only 13 --scale 3 --no-ship [--variant tower,floor,hall]`). The QR decodes to `https://forms.cloud.microsoft/r/yhc58yDeh2` on all 8 reads. Shipped to `Downloads/Nasdaq Flyers - Apply by Wed 11.25/` (navy, tower, floor, hall, all-four). The r12 folder is STALE. **r13 is current.**

> **#13 r12, 2026-11-17 (Kenneth, in JARVIS): "change the submission date to this friday and they hear back Monday".** The tape now ends APPLY BY FRI 11.20 ▲ HEAR BACK MON 11.23. The bottom label reads LIMITED SEATS · APPLY BY FRI 11.20 / SCAN THE CODE TO APPLY · HEAR BACK MON 11.23. Nothing else changed from r11. The layout check passed with 16 px slack at the bottom. Rendered at 3x as JPG only. The QR decodes to `https://forms.cloud.microsoft/r/yhc58yDeh2` on all 8 reads (zxingcpp; pyzbar isn't installed). Shipped to `Downloads/Nasdaq Flyers - Apply by Fri 11.20/` (navy, tower, floor, hall, all-four). The r11 folder is STALE. **The live form's EndTime was still Tue 11-17 11:59 PM ET when this shipped** (see `os/career/unity-marketsite/application-form.md`). It is not changed here. r12 is superseded by r13.

> **#13 r11, 2026-11-11 (Kenneth, in JARVIS): "move it to Next Tuesday".** Both deadline spots (the tape and the bottom label) now read APPLY BY TUE 11.17. Nothing else changed from r10. Rendered at 3x (JPG only, no PNG; C: had 2.3 GB) once RAM and C: both read 2 GB or more twice. All four renders were checked by eye, and the QR decodes to `https://forms.cloud.microsoft/r/yhc58yDeh2` on all 8 reads. Shipped to `Downloads/Nasdaq Flyers - Apply by Tue 11.17/` (navy, tower, floor, hall, all-four). The r10 folder is kept and is now STALE. The live form was moved to the same close the same day (see `os/career/unity-marketsite/application-form.md`). Known nit: the layout check's logo report printed `placed 0x0 / source 0x0` for all five marks, but the render shows every mark, so it's the measure pass, not the image. **r11 is current.**

> **#13 r9, 2026-11-09 (Kenneth): "remove Brandis and put from SHU to Nasdaq on the flyer."** Brandis DeSimone is off the guest board and the tape. A split-flap route row, FROM **SHU** TO **NASDAQ** (SHU and NASDAQ in gold), sits under the time at top 760. It's four `data-flap` rows on the 38 px pitch, because the renderer colours whole rows. GUEST/FROM moved down to 824; Jeff is at 850 and John Gaiters at 914. The lockup stays "SHU × NASDAQ / × UNITY TRENDSETTERS" (his 11-05 wording). The layout check passed. Rendered at 3x with 1.95 GB RAM and 3.4 GB on C:. All 8 QR reads (4 renders, at full size and at 1080) decode `https://forms.cloud.microsoft/r/yhc58yDeh2`. Shipped as `Downloads/Unity-Journey-Posters/v3/journey-13-split-flap-r9[-tower|-floor|-hall].{jpg,png}` plus `journey-13-r9-variants-sheet.jpg`. The r8 files are kept. The bottom line still says APPLY BY TUE 11.10.
>
> **#13 r10, 2026-11-09 (Kenneth): "apply by this friday instead which is the 13th".** Both places that carried the deadline (the bottom label and the tape) now read APPLY BY FRI 11.13. Nothing else changed from r9. The layout check passed, and the QR decodes to the same form on all 8 reads. Shipped as `journey-13-split-flap-r10[-tower|-floor|-hall].{jpg,png}` plus `journey-13-r10-variants-sheet.jpg`. **r10 is current.**

> **#13 r8, 2026-11-05 (Kenneth): re-pointed at the Dec 2 Nasdaq visit. RENDERED + SHIPPED 15:05-15:09** at 3x, base + tower/floor/hall, as `Downloads/Unity-Journey-Posters/v3/journey-13-split-flap-r8[-tower|-floor|-hall].{jpg,png}` + `journey-13-r8-variants-sheet.jpg`. Kenneth said "try now", so it rendered at 1.5-1.8 GB free RAM (under the 2 GB rule), one Chrome at a time, without trouble. The layout check passed on all four. The QR was decoded off every render with zxing-cpp 2.2.0 at full size AND at 1080 px: all 8 read `https://forms.cloud.microsoft/r/yhc58yDeh2`. Known nit: hsf.png is placed 157 px wide against a MARK_BOX of 156, so it is 0.6% upscaled (invisible). Set MARK_BOX to 157 on the next re-prep.
> - Lockup "SHU × NASDAQ / × UNITY TRENDSETTERS" (top-left, two lines: one line hits the Unity logo). "THE JOURNEY" is gone.
> - Flaps WED 12.02 / 2:30-5:00 PM. Guest board: JEFF THOMAS, BRANDIS DESIMONE (NASDAQ), JOHN GAITERS (UNITY), from Erica Bartsch's 11-04 email. Her unnamed fourth executive appears in the tape as "+ SENIOR NASDAQ EXECUTIVES". Jeff's role reads "EVP & Global Head of Listings" (Erica's wording; v1 FACTS still says CRO).
> - **No location anywhere and never the word "MarketSite"** (Kenneth 11-05). The tape and the bottom label no longer name a room, campus or address. The bottom label reads LIMITED SEATS · APPLY BY TUE 11.10 / SCAN THE CODE TO APPLY.
> - QR (`make_qr.py` -> `assets/qr-apply.svg`, segno 1.6.1, v3-M) to the application form's short link `https://forms.cloud.microsoft/r/yhc58yDeh2`, on a cream plate under Jeff's photo.
> - Partners = the five co-sponsor clubs: Hall Street Fund, Entrepreneurship Club, High Finance Club, ALPFA, **Black Men of Standard** (added 11-05 from `BMSlogo.JPG`, Kenneth's save of Mazaiah Brown-Height's 11-03 attachment -> `assets/logos/bms.jpg`). New `prep_logos.ink_from_badge`: the ink inside the white disc goes cream, and the disc and the black square drop out (the 10-30 "no white block" rule). MARK_BOX is now 156 px wide (5 marks; it was 204 for 4), and all five dark marks were re-prepped. Proof: `assets/logos/dark/_preview.png`.
> - Render when RAM and C: are both >= 2 GB: `py build.py --only 13 --scale 3 --png`, then `py build.py --only 13 --scale 3 --png --variant tower,floor,hall`. Ship by hand as `Downloads/Unity-Journey-Posters/v3/journey-13-split-flap-r8[-tower|-floor|-hall].{jpg,png}`. The r7 files stay.

> **MOVED 2026-11-03: the event is now Wed Dec 2, 2:30 PM** (Kenneth to the cabinet, cc Gaiters). Every poster here hand-sets "11.09", so all 20 are dead as they stand. Re-render only after the Dec 2 speaker and room are confirmed in writing, and not while C: is under 2 GB free or RAM under 2 GB. See `../journey-campaign/CAMPAIGN.md`.
>
> **HOLD 2026-10-29 (OUTCRY): Jeff Thomas is OUT for Nov 9** (Dawn Padilla, Nasdaq, 13:36 ET: "He is no longer available to stop at Seton Hall"). Every poster here names Jeff, including #13, which was re-rendered 10-29 13:53 with no flap split, no 09:30 row and no QR placeholder. Don't post, print or re-render any of them until Kenneth and Gaiters settle the replacement. See `../journey-campaign/CAMPAIGN.md`.
>
> **#13 r3, 2026-10-29 (Kenneth asked):** Unity logo 150 to 250 px wide, top-left and bottom-left labels 15 to 25 px, Jeff's photo in colour (grayscale filter removed), and a "Nasdaq look": a MarketSite-style LED ticker band in cyan/blue above the location, NASDAQ in cyan in the title line, and a blue glow on the photo frame. **This overrides the standing "no Nasdaq colour" rule for #13 only, on Kenneth's word. There's still no Nasdaq logo mark.** That needs Nasdaq's OK. Shipped as `journey-13-split-flap-r3.jpg`. r2 (`-r2.jpg`) and the 10-23 original are kept. The hold above still applies: r3 names Jeff.
>
> **#13 r4, 2026-10-30 (Kenneth): "We have permission to put the Nasdaq logo on it."** The Nasdaq logo (current mark, vector from Wikimedia Commons `File:NASDAQ logo.svg`, reversed to a white wordmark with the `#0090BA` mark) sits top right under the Unity logo. An "IN PARTNERSHIP WITH" row of four white plates sits under the ticker: Hall Street Fund (`assets/logos/hsf.png`, from `os/career/hsf/assets/logo_alpha.png`), plus Seton Hall Entrepreneurship Club, High Finance Club and ALPFA Seton Hall. The other three came from the clubs' own pages on 10-30: Entrepreneurship Club and High Finance Club from their LinkedIn company pages, ALPFA from @alpfasetonhall on Instagram (each captured at 450 px from the 400-1080 px source). The schedule moved up 40 px so the plates could be 100 px tall. `build.py` now refuses to render any poster whose images are missing. Shipped as `journey-13-split-flap-r4.jpg`.
>
> **#13 r5, 2026-10-30 (Kenneth): crisper, logos blend in with no white block, background variants.** The plates are gone: `py prep_logos.py` writes `assets/logos/dark/*.png`, with the coloured squares removed from the Entrepreneurship Club and ALPFA marks and the single-ink Hall Street Fund and High Finance Club marks in the board's cream. Grain is cut to 0.35. Rendered at 3x (3240x4050, `--scale 3 --png`). Four backgrounds via `--variant` (adds class `v-<name>` to the section): the default navy board, `tower` (Nasdaq MarketSite blue with an LED dot field), `floor` (a graphite wall with a faint chart, no numbers) and `hall` (Seton Hall blue with raking light). Shipped as `journey-13-split-flap-r5[-tower|-floor|-hall].jpg` plus a lossless `.png` of each, and `journey-13-r5-variants-sheet.jpg`. The PNGs live in Downloads only: they're too big for the repo.
>
> **#13 r7, 2026-10-30 (Kenneth).** He asked for four changes:
> - **Time.** "It runs from 10-10:45am", so the board reads 10:00-10:45 and Close is 10:45. r6 had said 11.
> - **Entrepreneurship Club mark.** The light bulb was the old mark (now `assets/logos/eclub-old-bulb.png`). The current "EC" mark is from @setonhallentrepreneurs on Instagram: a 1000 px source captured at 900. On the board its navy is printed in cream and the blue arrow keeps its colour (`two_tone_from_white`).
> - **Jeff's title, bigger.** It's now one line at 32 px bold under a small "FROM NASDAQ", up from 15 px tracked text.
> - **Partner marks, crisper and a bit bigger.** They're 116 px tall (108 for Hall Street Fund), up from 96/84. They sit above the grain and glare. `prep_logos.py` writes each one at exactly 3x its placed size, so a 3x render draws it 1:1. ALPFA was re-captured at 900 px, so it's no longer upscaled. The faint "HFC" watermark is dropped from the High Finance Club mark.
>
> `build.py` now runs a layout check before every #13 render (`CHECKED`; it also runs alone with `--measure`). The check fails the build on any overlap between elements, on anything outside the housing, or if the title isn't exactly one line ending before x=750. It also reports each logo's source size against its placed size. Shipped as `journey-13-split-flap-r7[-tower|-floor|-hall].{jpg,png}` plus `journey-13-r7-variants-sheet.jpg`.

Built 2026-10-23, after v2 (`../journey-posters-v2/`, 06-10). Same rule as v2: each poster is a real
object or a real print process, never a cut-out floating on a gradient. Same 1080x1350 (Instagram 4:5)
frame, the same facts and the same brand tokens.

| # | Direction | # | Direction |
|---|---|---|---|
| 11 | Letterpress invitation, gold foil, reply card | 21 | Bauhaus geometry |
| 12 | Screenprint gig poster | 22 | Type only: "One guest. No panel. Your questions." |
| 13 | Split-flap arrivals board | 23 | Tear-off desk calendar, the 9 circled |
| 14 | Boarding pass, NYC to SHU | 24 | "Greetings from" postcard, front and back |
| 15 | Trading-floor order ticket (canary copy) | 25 | Record sleeve, Side A / Side B |
| 16 | 35mm film strip, grease-pencil pick | 26 | Gallery wall with a wall label |
| 17 | Magazine cover, the head breaks the masthead | 27 | Envelope with a wax seal |
| 18 | Typewritten memo, paper-clipped print, CONFIRMED stamp | 28 | Receipt: 45 min total, 0 x panel |
| 19 | Rubber-stamp page | 29 | Trading card |
| 20 | Blueprint: plan of the morning plus a title block | 30 | Swiss giant numerals 11 / 09 |

## Build

    py prep.py                 # once: assets/jeff-screen.png (coarse halftone for 12)
    py build.py                # all twenty -> out/*.jpg, contact sheets, ships to Downloads/Unity-Journey-Posters/v3/
    py build.py --only 11-15   # one batch -> out/batch.jpg, no ship
    py build.py --rsvp https://forms.office.com/r/XXXX   # needs segno

`build.py` loads FACTS, fonts, the QR block and Chrome from `../journey-posters/build.py`, and the logo,
registration-mark and guilloche generators from `../journey-posters-v2/build.py`. **Change FACTS in v1.**
Image assets come from `../journey-posters-v2/assets/` and `../journey-posters/assets/`, so keep both.

## Box gotchas, found while building this

- **Output is JPG (q93), not PNG.** C: hit 0 MB free mid-build on 2026-10-23. Chrome then writes a
  **0-byte screenshot** and exits clean, which looks like a flaky render. The build retries empty renders
  three times, then fails with "check free disk space on C:". A 6 MB PNG became a ~1.3 MB JPG.
- **RAM.** The session was killed by the RAM reaper at 381 MB free while a render ran. The build renders
  one poster per Chrome process. Check free RAM before a full run.
- **Don't use Ink Free / Courier New for anything that ships elsewhere.** 15, 18, 23, 24 and 28 use those
  Windows system fonts for handwriting and typewriter text. They render on this box only.

## Status 2026-10-26 (OUTCRY)

All twenty rendered 2026-10-23 21:04-21:10 and shipped to `Downloads/Unity-Journey-Posters/v3/` with the
contact sheet. That transcript cuts off mid-build because the disk filled, but the build finished. Nothing is left to render.

**HOLD: the date is not confirmed by Nasdaq.** Dawn Padilla (Jeff's EA), 2026-10-23: Jeff "is waiting for
confirmation from our Nasdaq Purpose team before I'm able to schedule this speaking event on the calendar."
The Gaiters/Nasdaq thread is still titled "November 4th - Seton Hall University x Jeff Thomas Student Program",
and every poster here says Mon 11/9. On 10-26 Gaiters sent Nasdaq the session brief: "Capital, Growth & Leadership",
a fireside chat with Jeff and "most likely" John as the second chair. No date is written down on either side.
Until Nasdaq puts it on Jeff's calendar:
- **Poster 18 (memo) carries a CONFIRMED stamp.** Don't use it until the date is booked.
- If the date moves, v3 does NOT follow FACTS: no v3 poster uses `{{DAY_LONG}}`. The date is hand-set in
  `posters.tpl.html` (13 x "11.09", the calendar's big 9, plus prose such as "Monday, November 9" and "09 NOV").
  Grep the template for 11.09, Nov, November and 09, edit every hit, then re-run in batches of 5.
- "One guest. No panel." (22) still holds: John moderating isn't a panel.

**2026-10-26 later:** the room is the Trading Room (Kenneth). The templates are patched in v1/v2/v3, but the JPGs in
out/ and Downloads still say TBA, because C: was at 0.25 GB free, so no re-render. Next: `py build.py` here, and the
v2 build, once C: is above 2 GB.

## Open before anything posts (same as v1/v2)

- [ ] **RSVP link.** Every poster says "RSVP link pending". Re-run with `--rsvp`.
- [ ] **Title.** Uses Nasdaq's bio: "Chief Revenue Officer & Global Head of Listings".
- [ ] **University name (G4).** Seton Hall appears only as a place (the postcard address was changed from
      "Seton Hall University" to "Seton Hall" for this reason).
- [ ] **Room.** TBA wherever it appears.
- [ ] **No Nasdaq logo or brand colour.** "Nasdaq" is text only. 14 says "Nasdaq, Times Square" as
      Jeff's point of departure.
- [ ] **Moderator.** It isn't named anywhere.

**2026-10-27 00:30 (OUTCRY):** re-render started at C: 4.7 GB, RAM ~0.8-1.0 GB free. Only 11 and 12 rendered
(out/poster-11.png, poster-12.png; not converted, not shipped). Chrome hit its 120 s cap on 12, then on 13: each poster
took ~120 s against ~20 s on 10-23, with 5 Claude sessions open. Re-run `py build.py` (full, ships) with RAM above
~2 GB, then v2. 13-30 in out/ and everything in Downloads/.../v3 are still the 10-23 renders ("TBA" room).
