# Chasing Greatness: final beat sheet (v1)

12.0s at 30fps = **360 frames**, 1080x1920, 9:16. Refines the v0 table in `../BRIEF.md`.

## Grid this is built on

- Music at **120 BPM**: one beat = 0.5s = **15 frames**, one bar = 2.0s = 60 frames. Every cut below lands on a beat. If the chosen track isn't 120, see `music.md` for the retime.
- Stop-motion = **5-frame holds (6 images per second)**, which divides the 15-frame beat exactly (3 holds per beat). v0 said 8fps; 8fps on a 30fps timeline gives an uneven 4/4/4/3 hold pattern that drifts off the beat. If Pagani's treatment spec already says 8fps, this is the one number to change in it.
- Duotone + grain per Pagani's treatment spec. Brand bg `#06070b`; accents violet / cyan / gold per the kit, gold once per composition.

## The hook fix (first second)

v0 opened on 0.5s of black. On a muted autoplay feed, a black frame is the most scrollable frame there is. v1 has **motion and the title on frame 0**: the first basketball still is already up under CHASING GREATNESS, and the first stop-motion advance happens at F5. The viewer sees a title, an athlete, and movement inside 0.2s. The hook is the stutter of the stop-motion itself; nothing else on the feed moves like that.

## Beats

| # | Frames | Time (s) | Picture | Text (all inside safe zone) | Audio |
|---|---|---|---|---|---|
| 1 | F0 to F59 (60f) | 0.00 to 2.00 | **Basketball.** 12 holds x 5f. Build the motion so the win moment (ball through rim or the player's celebration) lands on hold 9 to 10, F40 to F49. Start mid-action, never on a static wide. | CHASING GREATNESS, locked dead centre from F0. White, Michroma, max width 760px, centred at x540 y960. | Low pulse / kick on every beat. No melody yet. |
| 2 | F60 to F119 (60f) | 2.00 to 4.00 | **Tennis.** Hard cut on the downbeat at F60. 12 holds. Winning shot early (holds 1 to 4), reaction (fist or drop to the court) on holds 8 to 12. | Title unchanged. It must not move a pixel across the cut; the locked title over changing sports is the whole visual idea. | Same pulse, a layer added (hat or snare). |
| 3 | F120 to F179 (60f) | 4.00 to 6.00 | **Sprint.** Hard cut at F120. 12 holds. Tape break on hold 10, F165. | Title unchanged. | Riser starts at F150. |
| 4 | F180 to F209 (30f) | 6.00 to 7.00 | **Freeze.** At F180 the sprinter freezes mid-stride (one held still, no more advances). F180 to F194: the image desaturates toward the bg colour. F195 to F209: the athlete drops out to `#06070b`; title fades to 0 over F200 to F209. | CHASING GREATNESS out by F209. | Riser peaks at F194, then **near-silence F195 to F209**. The gap makes the drop. |
| 5 | F210 to F284 (75f) | 7.00 to 9.50 | Black (#06070b). Optional single-frame cyan flash at F210. | **CHASE YOUR OWN GREATNESS** hits on F210, full, no type-on. Two lines: CHASE YOUR OWN / GREATNESS. At F225 (one beat later) OWN switches to violet. Max width 760px. | **Drop on F210.** |
| 6 | F285 to F299 (15f) | 9.50 to 10.00 | **Stride to leap.** Kenneth's leap clip (if shot) or the brand leap figure scales up from the bottom. Text clears F285 to F290. | None. | On beat. |
| 7 | F300 to F359 (60f) | 10.00 to 12.00 | **End card.** Logo (stacked lockup, figure + Alt. Ego wordmark + gold tagline) settles by F310, holds. | www.alt-ego.org under the lockup from F315, Inter Tight, white at 80%. Lockup never under 160px wide. | Track rides out; a final hit at F300. |

Totals: 60 + 60 + 60 + 30 + 75 + 15 + 60 = 360. Loop: F359 back to F0 is end card into title over basketball, which reads as the start of a new chase. Don't add a fade-out at the end; it breaks the loop.

## Safe zone

Avoid top 250px, bottom 400px, right 150px. Usable box is x 0 to 930, y 250 to 1520. A 760px-wide title centred at x540 spans x160 to x920: inside. CHASE YOUR OWN GREATNESS sits at y 840 to 1080. The URL on the end card stays above y 1520.

## Shot list with production path

- `<INSERT: basketball win sequence, 12 stills or a 2s source clip at 6fps, win moment at F40 to F49 | stock: pagani (licensed, model-released)>`
- `<INSERT: tennis winner + reaction, 12 holds | stock: pagani>`
- `<INSERT: sprinter breaking the tape, 12 holds, a mid-stride frame usable as the freeze still | stock: pagani>`
- `<INSERT: 3s leap, side-on, body not face, against plain sky or wall | raw: founder>` (optional)
- `<INSERT: brand leap figure scale-up, fallback for beat 6 | canva>` (render on-box from the brand kit SVGs, per Pagani)
- `<INSERT: title cards CHASING GREATNESS, CHASE YOUR OWN GREATNESS (OWN in violet) | canva>`
- `<INSERT: end card, stacked lockup + www.alt-ego.org | canva>`

Generation plan: no `gen` shots in this reel. The brief requires model-released licensed stock for anything showing an athlete, which an AI start frame can't provide, and an AI athlete risks drifting toward a real person's likeness. Stock comes from Pagani's shortlist; cards and the end card are rendered on-box from the brand kit; the leap is founder-captured and optional. Assembly in CapCut is manual.

## Clip selection rules (for Pagani's shortlist)

These follow from the hard constraints, and a shortlisted clip fails if it breaks any of them:
- No identifiable famous athlete, and no clip where a viewer would guess one. That includes jersey numbers people associate with someone, a recognisable signature celebration or victory pose, and shots framed like a famous moment.
- No league, team, tournament or brand logos readable on screen. The duotone won't hide a logo; crop or reject.
- No broadcast graphics, scoreboards or arena signage.
- Face legibility after duotone at 6fps is fine (model-released), but prefer three-quarter or back angles. They read as "anyone," which is the point of beat 5.
