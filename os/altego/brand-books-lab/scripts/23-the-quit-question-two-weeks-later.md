# 23. The question people quit at, two weeks later

| | |
|---|---|
| World | Astra (the intake) |
| Series | Building Alt. Ego (SERIES.md, S1) |
| Episode type | B: what N people did (the real funnel), follow-up to script 06 |
| Account | Kenneth personal |
| Length | 30-35s |
| Funnel | mid (trust) |
| Filmable now? | After script 06 has posted. Written 2026-10-09 by PRISM for the three-lane cadence. |

## Hook (0-1.5s)

- **First frame:** Kenneth, face to camera, same spot as the 06 shoot so it reads as a sequel.
- **Spoken:** "Two weeks ago I said [THE NUMBER YOU SAID IN EP 06] people quit my app at one question. Here's what happened next."
- **On-screen text:** "two weeks ago [X] of [Y] people quit my app at the same question. here's what happened next" (16+ words, native text)

## Beats

| Time | Spoken / action | On screen |
|---|---|---|
| 0-1.5s | Hook. | Hook text. |
| 1.5-8s | "The question was your birth date and time." | none |
| 8-18s | "[WHAT YOU ACTUALLY DID: e.g. made it optional / or: I haven't shipped the fix yet, here's why]." | the change |
| 18-26s | "This week: [NEW X] of [NEW Y] stopped there." Or, if the numbers are too small to mean anything: "Too few people this week to tell. I'll say it when I can." | the new numbers |
| 26-31s | CTA. | "link in bio" |

## CTA

"Go through it yourself and tell me where you'd stop. Link's in my bio."

## Caption

"Ep. 06 follow-up. Posting the number either way."

## Shot notes

- **Framing:** front camera, one take.
- **B-roll (optional, after 10s, 3s):** the birth step at 1x from a deterministic capture (`capture.mjs`). No user data.
- **Audio:** original voice.

## Fill before shooting

- `node os/altego/dashboard/snapshot.mjs` that morning; read the birth-step abandons against intake starts for the last 7 days. Say both numbers exactly.
- If the birth-optional build still isn't deployed, the honest episode is "I haven't shipped it, here's what's in the way". Don't say "fixed".
- If Y (starts) is under 10, use the "too few to tell" line. A drop from 6 of 15 to 1 of 4 is noise, not a result.

## Grounding

- Script 06 promised a follow-up ("close every episode with one line on what ships next", SERIES S1). This is the episode that keeps the promise.
- Made to Stick, concrete beats abstract (BOOKS 10.4).
