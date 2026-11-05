# Unity sponsor decks

Built 2026-10-09. Two 4-page US Letter sponsor decks in Unity national's house format, which is
the PepsiCo x Unity / Bentonville 4-pager (`Downloads/Unity-Journey-Sponsorship-Template/`).

| Deck | Source | PDF (also copied to `Downloads/`) |
|---|---|---|
| Nasdaq-themed markets half-day (SHU chapter) | `nasdaq.tpl.html` | `Unity-Trendsetters-Markets-Half-Day-Sponsorship.pdf` |
| Unity Trendsetters LA (general, all TBA) | `la.tpl.html` | `Unity-Trendsetters-LA-Sponsorship.pdf` |
| The Journey, Unity x Seton Hall, Mon Nov 9 2026: sponsor deck (5 pp) | `journey-sponsor.tpl.html` | `Unity-x-Seton-Hall-The-Journey-Sponsorship.pdf` |
| The Journey, Unity x Seton Hall, Mon Nov 9 2026: student program (2 pp, one sheet) | `journey-students.tpl.html` | `Unity-x-Seton-Hall-The-Journey-Student-Program.pdf` |

The **Unity Los Angeles Summit, Thu Nov 19, 6–9 p.m., Soho House WeHo** (one evening since 2026-11-05; "The Journey" LA: sponsor and student decks,
priced tiers) is a separate build with its own look, fonts and checks: see `la-summit/README.md`.
Don't confuse it with the Nov 9 Seton Hall "The Journey" above. They share a name, not an event.

## The Journey, Nov 9 (added 2026-10-11; date moved from Nov 4 on 2026-10-19)

Both pieces are built from the event and sponsorship copy Kenneth pasted on 2026-10-11, which is Unity
national's own text. Program lines, tiers and benefits are that copy. Only the layout, the weekday
(Monday) and the per-segment durations, which are arithmetic on the given times, are added.

- **Prices are on the sponsor deck** ($25k / $15k / $10k / $5k) because the source states them. The
  10-09 "no prices" call covered the Markets and LA decks only.
- **Nasdaq is named in text only** (Jeff Thomas, as the source gives him). There's still no Nasdaq
  logo, wordmark or colour.
- The student sheet carries no sponsorship, tiers or prices.
- **The advisory board is on the student front page** (Kenneth, 2026-10-11). It runs four across under About
  Unity Trendsetters (`.j-board4`). To make room, the When/Where band folded into the cover's date line, and
  "About Seton Hall University" came off the student sheet, since it describes the school to its own students.
  The sponsor deck still has it. Page 1 has about 13px of slack, so measure before adding anything.
- **The advisory board is a full section on sponsor page 2** (Kenneth, 2026-10-11: "more visible"). It
  sits on a cream band with 10.5pt names (`.j-boardwrap`), and the cover carries an "Advised by leaders
  from" line. "Who Is In The Room" was cut to make room.
- **Both pieces carry the Unity Trendsetters logo, not Unity national's** (Kenneth, 2026-10-11). That's the
  route-04 lockup from `Downloads/unity-trendsetters-brand/` (BRAND.md is the authority), copied into
  `assets/ut-*.svg` by `python prep_ut_logos.py`, which crops the viewBox and strips the reversed cut's
  background rect. Re-run it if the brand is re-cut. The ink-script lockup sits on the cover masthead and the
  reversed lockup on the dark closing band, both at 100px tall = 1.79in wide, just above BRAND.md's 1.75in
  floor. The page runheads take the **wordmark-only cut**, because BRAND.md drops the script below 1.75in.
  That's why pages 2-4 still read `unity.` at the top.
- **John's cell is on neither piece** (Kenneth, 2026-10-11). The sponsor deck names him as the contact,
  with no number.
- The `j-` classes at the bottom of `_deck.css` are used only by these two. `build.py` now takes a
  page count per deck and runs Chrome on a throwaway profile. On the default profile the probe hung
  for 120 s while desktop Chrome was open.
- **Page 5, "What Each Level Includes"** (Kenneth, 2026-10-16: more detail on what each tier entails). It's a
  benefit-by-level matrix plus a "Which Level Fits" row. The closing band moved from p4 to p5, and p4's freed
  space holds a four-step "How Sponsorship Works" strip. The matrix restates p4's benefits, with two
  **proposals that aren't in Unity's copy**: the representative counts (up to 4 / 3 / 2 / 1) and giving
  Presenting the same "dedicated acknowledgment" in event communications as Premier. Styles are
  `.j-steps` / `.j-matrix` / `.j-fit` at the bottom of `_deck.css`. build.py now expects 5 pages.

Open before either goes out:
- [ ] **John signs off on the p5 proposals** (representative counts, Presenting comms recognition). They're
      Unity national's commitments to keep, not ours.
- [x] Date is **Mon Nov 9** (Kenneth, 2026-10-19, final; supersedes the 10-16 revert to Wed Nov 4). Switched
      everywhere: these decks, `../web/journey/`, `../journey-campaign/`, `../charter-deck/`,
      `../winston-roberts-brief-2026-10-12.md`. Vercel preview `qdpy7bmei` shows the stale Nov 4; `jigkg0d7v`
      (Nov 9) predates later edits. Neither is current; nothing was redeployed on 10-19.
- [x] **Program is Jeff only, 10:00&ndash;10:45 a.m.** (Kenneth, 2026-10-22; Jeff confirmed for 10&ndash;10:45 with a 10:45
      departure). 9:30 arrival and seating (students come from 9:30 class), 10:00&ndash;10:30 moderated fireside chat,
      10:30&ndash;10:45 student Q&A, 10:45 close. **The executive panel is gone**, and so are Ken's intro, closing
      reflections and Connections &amp; Departure. **Schild stays on the agenda** (Kenneth, 10-22): he opens the 10:00
      segment, with no separate slot. **John Gaiters moderates** (Kenneth: "I believe", so confirm with John). The student
      cover column is "Welcome &amp; Moderator". The student p2 got a Jeff feature band and sponsor p3 a "Forty-Five Minutes, One Leader" block
      to fill the space the cut segments left.
- [ ] **The 9:00&ndash;9:30 meeting with Kenneth and university leadership** is a request to Nasdaq ("Could Jeff arrive at
      9:00?"), not confirmed. It's private, so it's on neither piece.
- [ ] **Sponsor tier benefits now promise segments that don't exist.** p4/p5 still offer "recognition during opening and
      closing remarks" (Presenting), "opening remarks" (Premier) and a "brief sponsor welcome", which is Unity's copy, and
      the 45-minute program has no opening or closing segment. John has to decide: fold them into the fireside chat's
      intro, or rewrite the tiers. p3's "Where Sponsors Appear" box and p5's representatives row were reworded to drop
      Connections &amp; Departure. **Kenneth 10-22: on hold, he'll come back to it.**
- [ ] **No RSVP or registration route** in the source, so the student sheet doesn't tell anyone how to attend.
- [ ] "Watch a Unity Gathering" was dropped from both because there's no link target on disk.
- [x] Room: the Trading Room (Kenneth, 10-26). Both pieces carried "will be announced" until 10-30, when
      Kenneth asked that the agenda match the #13 flyer. Jeff's title was aligned the same day to Nasdaq's
      own page (nasdaq.com/about/our-people/jeff-thomas): "Chief Revenue Officer and Global Head of Listings",
      replacing "Global Head of Revenue". Times were already 10:00-10:45 and match the flyer.
- [x] Mark Schild carries his official title on both pieces: "Associate Dean for Student Success and Instructor
      of Finance". Checked verbatim on shu.edu/profiles/MarkSchild.html on 2026-10-11, per Kenneth's ask.
- [x] Jeff Thomas / Nasdaq: **confirmed** for Nov 9 (Kenneth, 2026-10-19). The 10-07 sponsor-targets file's "unconfirmed" is superseded.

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
