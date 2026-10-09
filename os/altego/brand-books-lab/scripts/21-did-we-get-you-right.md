# 21. I ask everyone one question after the test

| | |
|---|---|
| World | Astra (the fit check after the reveal) |
| Series | Building Alt. Ego (SERIES.md, S1) |
| Episode type | B: what N people got (the real aggregate) |
| Account | Kenneth personal |
| Length | 30-35s |
| Funnel | mid (trust) |
| Filmable now? | Only if the gate below clears that morning. Written 2026-10-09 by PRISM for the three-lane cadence. |

## Hook (0-1.5s)

- **First frame:** Kenneth, face to camera, phone in hand showing nothing yet.
- **Spoken:** "Everyone who finishes my personality test gets one question: did we get you right?"
- **On-screen text:** "everyone who finishes my personality test gets asked one question after: did we get you right?" (16 words, native text)

## Beats

| Time | Spoken / action | On screen |
|---|---|---|
| 0-1.5s | Hook. | Hook text. |
| 1.5-8s | "Three answers: fits, sort of, or not me." | "fits / sort of / not me" |
| 8-18s | "[N] people answered. [F] said their main type fits. [M] said not me." | the three numbers |
| 18-26s | One honest line on the miss: "[REAL: what you're changing because of the not-me answers, or 'I don't know why yet, so I'm reading every one']." | none |
| 26-31s | CTA. | "take it, then tell it it's wrong: link in bio" |

## CTA

"Take it, and if it's wrong about you, say so. Link's in my bio."

## Caption

"[F] of [N] said it fits. Here's what I'm doing about the rest."

## Shot notes

- **Framing:** front camera, one take, desk or window light.
- **B-roll:** none. Never show the readout screen: it lists people's own "call yourself instead" words, which are user data and never go on camera.
- **Audio:** original voice.

## Fill before shooting

- Same morning: `ALTEGO_ADMIN_TOKEN=... node os/altego/beta-launch/fitcheck-readout.mjs --days 30`. Use the **signed-in** primary-slot counts only (the script refuses anonymous labels by default; keep it that way).
- **Gate:** at least 10 signed-in submits. Under 10, don't shoot this: swap in script 20 and move this one a week. A fit rate on 6 people is an anecdote, and saying it on camera as a rate would be a promise we haven't measured.
- Say the numbers exactly as the readout prints them. No percentages unless N is at least 20.

## Grounding

- The fit check is the engine's only ground truth (fitcheck-readout.mjs header). SERIES S2's rule applies here too: post the "no, that's not me" takes, because top-1 accuracy on synthetic users is 51.1%.
- Mom Test, past specifics over opinions (BOOKS 14.2).
