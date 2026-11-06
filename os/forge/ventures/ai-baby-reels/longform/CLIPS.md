# Nap Time Network: the 2 launch clips (9:16, cut from L01-L05)

**Written:** 2026-11-06. **Re-picked:** 2026-11-06 by the Opus creative pass, after all 5 long-forms were rewritten. **Ask:** Kenneth, 2026-11-06, render 5 long-forms plus 2 clips and review them before anything moves forward. **Stack:** free only, `$0` in `spend.log`. Nothing here posts anything.

Each clip is a 30-45 s stretch of a long-form spec that lands a full joke arc with no setup from the rest of the episode. In the rewrite, every episode opens on a self-contained cold-open gag before the title card, and the two strongest cold opens are the two clips. Barry is in the option A look (teal cardigan, orange suspenders, booties) in both.

## Clip 1: "We are a snack company now."

| Field | Value |
|---|---|
| Source spec | `abr-20261118-L01` (Diaper & Co. Special: The Q4 Reckoning) |
| Beat range | beats 1-7 (7 beats), the cold open |
| In / out | 0.0 s to 43.8 s of the episode, 43.8 s long |
| Cast on screen | barry, lolo, gus (one character per shot, all centred) |
| Words per second | 1.53 (67 words), under the 1.8 cap |
| Hook line (on screen from frame 1, 7 words) | "CEO has one hour to explain crackers." |
| Payoff | Snack spending is up 400 percent, so Barry calls it the best number they have ever had and pivots the company into a snack company. Gus has already changed the logo to a cracker. "Was that too far?" "No. That was vision." |
| Caption | AI-generated comedy. Revenue is flat. Snack spending is up 400 percent. Barry has a pivot. Full episode on the channel. #AIgenerated #NapTimeNetwork #AIcomedy #DiaperAndCo #officehumor |

Beat read: 1 Barry "Dolores. The board arrives in one hour. How was the quarter?" / 2 Lolo "Revenue is flat. Snack spending is up four hundred percent." / 3 Barry "Four hundred percent. That is the best number we have ever had." / 4 Lolo "It is a cost, Barry." / 5 Barry "Not anymore. Gus, change the website. We are a snack company now." / 6 Gus "Done! I also changed the logo to a cracker. Was that too far?" / 7 Barry "No. That was vision."

Why it is the strongest: a clock, a bad number and a CEO who reframes it, all inside 7 s. It escalates twice (the reframe, then the pivot), and Gus overshoots for the button. The joke is about how founders spin a bad quarter, so it lands with an adult who has never seen the cast. The episode pays it off: the 400 percent turns out to be Gus buying 900 replacement crackers.

## Clip 2: "It is a highchair."

| Field | Value |
|---|---|
| Source spec | `abr-20261125-L02` (Diaper & Co. Special: Margot Visits the Office) |
| Beat range | beats 1-6 (6 beats), the cold open |
| In / out | 0.0 s to 38.2 s of the episode, 38.2 s long |
| Cast on screen | barry, margot (one character per shot, all centred) |
| Words per second | 1.52 (58 words), under the 1.8 cap |
| Hook line (on screen from frame 1, 6 words) | "It is not an executive chair." |
| Payoff | Barry calls his highchair an executive chair. Margot says it is a highchair. He says it is an executive highchair that reclines and has a premium cup holder. She says he is wearing the tray, and he calls the tray "a standing desk. For sitting." |
| Caption | AI-generated comedy. Margot came to interview the CEO. The CEO is in a highchair. Full episode on the channel. #AIgenerated #NapTimeNetwork #AIcomedy #DiaperAndCo #podcast |

Beat read: 1 Barry "Margot. Welcome to the boardroom. Please excuse the chair. It is an executive chair." / 2 Margot "It is a highchair." / 3 Barry "It is an executive highchair. It reclines. It has a premium cup holder." / 4 Margot "It has a tray, Barry. You are wearing the tray." / 5 Barry "The tray is a standing desk. For sitting." / 6 Margot "Respectfully? This is going to be a long episode."

Why it is the strongest: the crossover. The pod host and the Diaper & Co. CEO share one scene, so it works for both audiences. The visual (a CEO in a highchair) is the joke, and it gets three escalations in 38 s. It calls back to the highchair line in reel `abr-20261116-01` without reusing that reel's line, and it is the old clip 2 bit rebuilt as the episode's cold open with a sharper third and fourth turn.

## Runners-up (not cut)
- `abr-20261209-L04` beats 27-33, about 44 s: the stare-down negotiation, from "Do not blink" to "Now the money part." It is strong, but it needs Gus's promotion setup and includes one two-shot.
- `abr-20261118-L01` beats 52-58, about 47.5 s: the "Seven" bit. It runs over 45 s, and its last turn depends on the 900 crackers from act 3.

## Production notes (both clips)
- **Source of truth is the long-form spec.** A clip is a beat range of the same spec, rendered with `pipeline/make.mjs <spec> --clip=N:A-B` (`--clip=1:1-7` and `--clip=2:1-6`). Stills and audio are shared with the long-form's `renders/<spec-id>/` cache. A clip is never a new scene and is never reused inside another long-form.
- **Framing.** `make.mjs` fits the 1024x1024 stills into 9:16 over a blurred backdrop, so nothing is cropped. Every beat in both ranges is a single, centred character, so the clip reads as cleanly as the 16:9 episode.
- **Captions.** Burned in, `nap-bold`, 4 words per line, lower third. Hook text is on screen from frame 1, since it is beat 1's `onscreen_text` and is also in `clips.json`.
- **Disclosure.** `#AIgenerated` in hashtags, the caption opens "AI-generated comedy", platform synthetic-media flags are on, and `made_for_kids` is false. Same rules as the reels.
- **Gate.** Each clip needs its own spec before it can post. The beat range would be copied into a `diaper-and-co` clip spec, but the 20-30 s series limit doesn't fit 38-44 s, so the clip series needs a limit entry. That is a gate change for Kenneth to approve. Until then these are review cuts only. Both source episodes are `scripted` and need the judge again before they render or post.
