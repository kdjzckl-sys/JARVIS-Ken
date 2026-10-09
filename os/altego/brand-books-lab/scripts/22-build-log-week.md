# 22. Build log: what shipped, what broke, what's next

| | |
|---|---|
| World | All three (whatever changed this week) |
| Series | Building Alt. Ego (SERIES.md, S1), weekly |
| Episode type | C: build log |
| Account | Kenneth personal |
| Length | 30-40s |
| Funnel | mid (trust) |
| Filmable now? | Yes, any week. Written 2026-10-09 by PRISM for the three-lane cadence. Reuse it weekly, but give each week's episode a new script number so its `?via=` tag stays unique. |

## Hook (0-1.5s)

- **First frame:** Kenneth at his desk, laptop open behind him, face to camera.
- **Spoken:** "[N] people started my personality test this week. Here's what I shipped and what broke."
- **On-screen text:** "[N] people started my personality test this week. here's what I shipped and what broke" (15 words, native text)

If you can't pull N that morning, open with the identity version instead: "if you're building something with no users yet, this is what week [W] looks like" (15 words).

## Beats

| Time | Spoken / action | On screen |
|---|---|---|
| 0-1.5s | Hook. | Hook text. |
| 1.5-12s | "Shipped: [ONE REAL THING THAT IS LIVE ON www.alt-ego.org TODAY]." | the thing, 3-5 words |
| 12-22s | "Broke: [ONE REAL THING THAT BROKE OR DIDN'T WORK]." | the thing, 3-5 words |
| 22-30s | "Next week: [ONE THING]. Next episode opens with whether it shipped." | "next: ..." |
| 30-35s | CTA. | "link in bio" |

## CTA

"Try it and tell me what breaks for you. Link's in my bio."

## Caption

"Build log, week [W]. Shipped, broke, next."

## Shot notes

- **Framing:** front camera, one take, desk, daylight.
- **B-roll (optional, after 10s, 3s max):** a 1x screen recording of the shipped thing on your phone. Never open on UI (H06), and no real user data on screen.
- **Audio:** original voice.

## Fill before shooting

- N comes from `node os/altego/dashboard/snapshot.mjs` that morning (intake starts, 7 days). Real or absent: if the snapshot fails, use the fallback hook and say no number.
- "Shipped" means live on the site, not merged on a branch. As of 2026-10-09 the GTM build (birth step optional, Origin Card, `?via=` counting) is **not** live; it ships when you fast-forward `beta/friends-2026-10-05` and run the Render Manual Deploy. Until then it goes under "next", not "shipped".
- Shooting time: about 10 minutes (one setup, three beats, one take each).

## Grounding

- SERIES S1 recurring element: close on what ships next, open the next episode on whether it did.
- Kleon, process not product (BOOKS 17.1). Episodic numbering is a test (H13 open, 4.22x, n=8), not a rule.
