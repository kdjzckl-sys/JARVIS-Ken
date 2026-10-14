# Unity Trendsetters: charter deck for Dean Winston Roberts

Built 2026-10-14. The "finished packet" that `../winston-roberts-brief-2026-10-12.md` calls for: eight
16:9 slides to hand Dean Roberts (Assistant Vice President and Dean of Student Engagement, the charter
approver) in the 15-minute meeting. Programme register, not marketing.

| File | What |
|---|---|
| `deck.tpl.html` | **Edit this.** All copy and structure |
| `deck.css` | Tokens and layout |
| `build.py` | Splices fonts + lockup, renders the PDF, runs the checks, rasterises previews |
| `deck.html` | Generated. Never hand-edit |
| `Unity-Trendsetters-Charter-Proposal.pdf` | 8 pages, 13.333 × 7.5 in |
| `_preview-01.png` … `_preview-08.png` | Each page, rasterised from the PDF itself (96 dpi) |

## Build

    cd areas/unity/charter-deck
    py build.py

It waits (up to 10 minutes) for 1.2 GB free RAM and 2 GB free on C:, then refuses to pass unless every
slide has zero bottom and right overflow, no `.box` siblings overlap, no text box is wider than itself, the
PDF has exactly 8 pages, and no font is embedded as Type 3. It also prints the space above and below each
slide's content block, which is how page fill was judged. Chrome runs on a throwaway `--user-data-dir`,
writes stdout to a file (a pipe let an orphaned renderer hang the first build for 7 minutes), is killed as
a process tree on timeout, and prints to a temp path so a failed print can't leave last build's PDF
looking current.

Fonts: Instrument Serif (from `../nasdaq/_fonts.css`, the club site's display face) and Inter static
TTFs (from `../sponsor-decks/la-summit/fonts/`). Static only, because Chrome embeds variable fonts as
Type 3.

## Why route 03, not route 04

BRAND.md records route 04 (the lowercase `unity.` wordmark over the Trendsetters script) as the selected
lockup, and BRAND.md itself says why it's the wrong mark for this document: the `unity.` letterforms are
a near-copy of the Unity Technologies registered wordmark (same case, same geometric grotesque, same
trailing dot), and "the charter packet and the licensed-vendor merch run are the two surfaces where it
surfaces." A deck handed to the administrator who approves the charter is that surface. Route 03 (Anton
caps over the Kaushan script) keeps the black-and-gold equity and drops the borrowed letterforms. It's
already the mark on the live site, the Nasdaq save-the-date and the September Journey flyer, so it's not
new to anyone. It appears only on the two ink slides, in its reversed cut (gold script on ink, the
accessible pairing); the six paper slides carry a type-only runhead. No Seton Hall mark is combined with
it (BRAND.md rule 6). This doesn't settle the route-04 question for merch. It just keeps it off the form.

## [CONFIRM] list (11 markers in the deck)

Clear each one, or cut the line it sits on, before printing. Then flip the matching status chip on
slide 6 from Pending to Ready.

| # | Slide | Marker | What would clear it |
|---|---|---|---|
| 1 | 3 | No recognized organization runs one-to-one executive pairings | Brief item 5: check the 135 RSOs on Campus Groups for career, diversity, entertainment and networking clubs. Not done. |
| 2 | 4 | The Journey opens with Unity's founder and Seton Hall's Associate Dean for Student Success | Mark Schild confirms he's speaking Nov 4. It comes from Unity national's copy only. |
| 3 | 5 | Jeff Thomas, Nasdaq | Written confirmation from Unity national. The 10-07 sponsor-targets file still called Nasdaq unconfirmed; the name comes from Unity national's copy. |
| 4 | 5 | Welcome from John Gaiters and Mark Schild | Same as #2. |
| 5 | 5 | Room on campus | The Nov 4 room booking. Brief item 6: his office runs 25Live, and recognized-org status is what grants room reservations. Know who booked it and under which office before he asks. |
| 6–8 | 6 | Vice President, Secretary, Treasurer names | Only Kenneth = President is recorded anywhere on disk. SOAC needs four named officers; the six-seat board merged Secretary + Treasurer, so the filing splits it. Decide which officer takes Treasurer. |
| 9 | 6 | Advisor | No advisor is named on disk. `../advisor-letter-2026-10-12.md` has the letter draft and suggests asking Mark Schild (already Hall Street Fund's advisor) or using the Advisor Interest Form via Jasmine Drew. |
| 10 | 6 | Letter from Unity national | Not on disk. Brief item 4. |
| 11 | 6 | Nov 4 room booking | Same as #5. |

To find them: `grep -n 'class="cf"' deck.tpl.html` (the first hit is the comment at the top).

Deliberately absent: any Sept 14 turnout figure (never recorded; "thirty seats" was an allocation), and
anything about Dean Roberts beyond his office's published goals. Slide 4 quotes the Division of Student
Services Annual Report 2025–26 and the Department of Student Engagement's 2022 Engage article, attributed
to the institution, not to him. The 2022 line is from the Engage article, not the 2025–26 report.

Also not on the deck but worth knowing before the meeting: Seton Hall lists five events or meetings per
semester as the minimum for recognized groups (shu.edu, Manage Your Organization, checked 2026-10-14).
Slide 7 commits to it, so the spring calendar needs general body meetings around each gathering.

One tension to be ready for: slide 2 pitches "a pairing, not a panel", but Unity national's Nov 4 program
is an executive panel, a moderated student dialogue and a featured conversation. Slide 5's note says so
plainly. If he asks, the honest answer is that Nov 4 is the campus-wide format and the pairing is the
chapter's core program.

## Talk track (the brief's 15-minute room plan)

1. **(30 s)** "I'm Kenneth Lionel, president of Unity Trendsetters. We missed the October 6 deadline, and that's on me." (slide 1)
2. **(2 min)** "Unity pairs each student with a specific executive and every student leaves with one named next step. Seton Hall is its first student chapter, and the second Journey is on campus November 4." (slides 2, 3, 5)
3. **(1 min)** Hand over the printed deck, open to slide 6: "Here's where the packet stands, and slide 7 is how we keep this alive after we graduate." (slides 6, 7)
4. **(1 min)** "My question: is there a path to one of the later December SOAC slots, with the same Spring 2027 start as everyone else?" (slide 8)
5. Then stop talking. If it's no for this cycle: "What would put us first in line for the next one?"

## Before it's handed over

- [ ] Every [CONFIRM] cleared or cut; status chips on slide 6 match reality.
- [ ] Rebuild and look at all eight previews again. The build checks overflow; it can't check meaning.
- [ ] Print in colour on letter paper, landscape, "fit to page". One copy for him, one for Jasmine Drew if she's in the room.
- [ ] Don't send it into the SGA thread. It goes in person, per the brief.
