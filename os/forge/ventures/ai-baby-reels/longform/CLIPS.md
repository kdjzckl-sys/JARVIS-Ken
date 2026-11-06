# Nap Time Network: the 2 launch clips (9:16, cut from L01-L05)

**Written:** 2026-11-06. **Ask:** Kenneth, 2026-11-06, render 5 long-forms plus 2 clips and review them before anything moves forward. **Stack:** free only, `$0` in `spend.log`. Nothing here posts anything.

Both clips are 30-45 s stretches of a long-form spec, chosen because each one lands a full joke arc with no setup from the rest of the episode. Barry is in the option A look (teal cardigan, orange suspenders, booties) in both.

## Clip 1: "Seven. Do not ask seven what."

| Field | Value |
|---|---|
| Source spec | `abr-20261118-L01` (Diaper & Co. Special: The Q4 Reckoning) |
| Beat range | beats 41-46 (6 beats) |
| In / out | 314.7 s to 356.8 s of the episode, 42.1 s long |
| Cast on screen | lolo, barry, gus |
| Words per second | 1.31 (55 words), under the 1.8 cap |
| Hook line (on screen from frame 1, 6 words) | "The board wants a number." |
| Payoff | Barry answers with "Seven" and refuses to say seven what, then defines it as "we are still here, and still napping." |
| Caption | AI-generated comedy. The board wants a number. Barry gives them seven. Nobody asks seven what. Full episode on the channel. #AIgenerated #NapTimeNetwork #AIcomedy #DiaperAndCo #officehumor |

Beat read: 41 Lolo "The board wants a number. They cannot accept a feeling." / 42 Barry "Seven. The number is seven. Do not ask seven what." / 43 Gus "Seven what?" / 44 Barry "Seven is confident. Seven is a board number. It sounds like growth." / 45 Lolo "The board accepts seven. They have asked what seven means." / 46 Barry "Tell them it means we are still here, and still napping."

Why it is the strongest: it has the cleanest setup, escalation and button of the 255 or so beats across L01-L05, and it needs no knowledge of the cast. The deadpan "Seven what?" at 5.5 s is the beat the cut is built around.

## Clip 2: "It is a highchair."

| Field | Value |
|---|---|
| Source spec | `abr-20261125-L02` (Diaper & Co. Special: Margot Visits the Office) |
| Beat range | beats 12-17 (6 beats) |
| In / out | 87.9 s to 131.4 s of the episode, 43.5 s long |
| Cast on screen | barry, margot |
| Words per second | 1.36 (59 words), under the 1.8 cap |
| Hook line (on screen from frame 1, 5 words) | "Please excuse the executive chair." |
| Payoff | Margot: "It is a highchair." Barry: "Executive highchair. Very different." Then the mission statement, "disruptive, scalable, and fully leveraged," and Margot's "That is the headline, and also the problem." |
| Caption | AI-generated comedy. Margot interviews Barry. Barry has an executive chair. It is a highchair. #AIgenerated #NapTimeNetwork #AIcomedy #DiaperAndCo #podcast |

Beat read: 12 Barry "Margot. Welcome. Please excuse the chair. It is an executive chair." / 13 Margot "It is a highchair." / 14 Barry "Executive highchair. Very different. It has a premium cup holder." / 15 Margot "Start with the mission statement. Keep it under fifteen words if you can." / 16 Barry "We believe naps should be disruptive, scalable, and fully leveraged." / 17 Margot "Leveraged naps. Okay. That is the headline, and also the problem."

Why it is the strongest: it is the only stretch that shows Margot and Barry together, which is the crossover the pod audience and the Diaper & Co. audience both get. It also shows off the re-styled Barry in a two-shot.

## Production notes (both clips)
- **Source of truth is the long-form spec.** The clip is a beat range of the same render, so the long-form episodes must render first. A clip is a cut of its episode, never a new scene, and it is never reused inside another long-form.
- **Reframe by re-prompting, not cropping.** The long-form stills are 16:9. Crop-only would cut faces in two-shots. Re-run the 12 stills for these beats with the global style line's last clause set to `9:16 vertical framing` (the reel default), same look prompts verbatim, then Ken-Burns and the same audio. Queue them behind the long-form jobs; 12 stills is small next to a 50-beat episode.
- **Captions.** Burned in, `nap-bold`, 4 words per line, lower third. Hook text on screen from frame 1.
- **Disclosure.** `#AIgenerated` in hashtags, description opens "AI-generated comedy", platform synthetic-media flags on, `made_for_kids` false. Same rules as the reels.
- **Gate.** Each clip needs its own spec before it can post: copy the beat range into a `diaper-and-co` clip spec (20-30 s series limit in `build/gate/gate.mjs` does not fit 42-44 s, so the clip series needs a limit entry, which is a gate change for Kenneth to approve). Until then these are review cuts only. Both source episodes stay `scripted` and gated on the day-7 floor.
