# Unity sponsor decks

Built 2026-10-09. Two 4-page US Letter sponsor decks in Unity national's house format, which is
the PepsiCo x Unity / Bentonville 4-pager (`Downloads/Unity-Journey-Sponsorship-Template/`).

| Deck | Source | PDF (also copied to `Downloads/`) |
|---|---|---|
| Nasdaq-themed markets half-day (SHU chapter) | `nasdaq.tpl.html` | `Unity-Trendsetters-Markets-Half-Day-Sponsorship.pdf` |
| Unity Trendsetters LA (general, all TBA) | `la.tpl.html` | `Unity-Trendsetters-LA-Sponsorship.pdf` |
| The Journey, Unity x Seton Hall, Nov 4 2026: sponsor deck (4 pp) | `journey-sponsor.tpl.html` | `Unity-x-Seton-Hall-The-Journey-Sponsorship.pdf` |
| The Journey, Unity x Seton Hall, Nov 4 2026: student program (2 pp, one sheet) | `journey-students.tpl.html` | `Unity-x-Seton-Hall-The-Journey-Student-Program.pdf` |

The **Unity Los Angeles Summit, Nov 19–20** ("The Journey" LA: 2-page sponsor and student decks,
priced tiers) is a separate build with its own look, fonts and checks: see `la-summit/README.md`.
Don't confuse it with the Nov 4 Seton Hall "The Journey" above. They share a name, not an event.

## The Journey, Nov 4 (added 2026-10-11)

Both pieces are built from the event and sponsorship copy Kenneth pasted on 2026-10-11, which is Unity
national's own text. Program lines, tiers and benefits are that copy. Only the layout, the weekday
(Wednesday) and the per-segment durations, which are arithmetic on the given times, are added.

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

Open before either goes out:
- [ ] **No RSVP or registration route** in the source, so the student sheet doesn't tell anyone how to attend.
- [ ] "Watch a Unity Gathering" was dropped from both because there's no link target on disk.
- [ ] The exact room on campus is TBA. Both pieces say it will be announced.
- [x] Mark Schild carries his official title on both pieces: "Associate Dean for Student Success and Instructor
      of Finance". Checked verbatim on shu.edu/profiles/MarkSchild.html on 2026-10-11, per Kenneth's ask.
- [ ] Jeff Thomas / Nasdaq: the 10-07 sponsor-targets file still says Nasdaq is unconfirmed. These pieces name him because the source does.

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
