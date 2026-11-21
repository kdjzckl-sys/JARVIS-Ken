# Keel brand v2: redesign proposal (ANVIL, 2026-11-21)

Kenneth, 2026-11-21: "do a redesign of keel". He chose "Both, brand first" and "Design mockups first". Nothing in `v1/` or `brand/` changed. v1 adopts this only after he picks it.

Canvas: https://claude.ai/artifact/BnBuBZo6QkfZ3QkcSfqXNa
- Brand page (5 boards): identity, mark, color, type, components.
- App page (7 phone screens): sign in, queue, decision, assistants (v1.4, proposed), charter (v1.4, proposed), permissions, weekly receipt (night).
- Interactive: the queue tabs, queue to decision, the fill-in that unlocks Approve, assistants to charter.

## Kept from v1 (the ideas, not the look)
- One decision color, one fill per screen.
- Two voices: sans for Keel, serif for people and for drafts that go out under your name. v2 also puts the founder's charter lines in the serif.
- Counts on the lock screen, never names.
- Claims are limited to BRAND.md §1's table. The voice rules and the product nouns are unchanged.

## Changed
| | v1 (2026-11-06) | v2 proposal |
|---|---|---|
| Mark | waterline, raked fin, brass torpedo bulb | waterline 28×2, fin 4→2 and 11 deep, round ballast ⌀9, on a 32 grid. 16 px pixel-fit version. |
| Decision color | brass `#b27617` / `#e4bb65` | signal orange `#FF5B1F` day / `#FF6B33` night, label in ink. On paper it takes a 1 px `#B23A0B` edge (fill on paper is 2.81:1). |
| Focus ring | brass | ink, 2 px at 2 px offset |
| Kill | coral | graphite `#4A5559` / `#A8B3B6`. Errors get their own red `#9C2B2B` / `#F08A84`. |
| Ground | harbor teal, dark as home | fog paper `#F3F4F1` / sea-black `#0A1215`. Both themes are first-class and the device picks. |
| Type | system stacks, zero font bytes | Instrument Sans (Keel), Newsreader (people), IBM Plex Mono (times, counts). All three are OFL. |

Contrast, WCAG 2.2, from the hex in scratchpad `contrast.py`:
- Day: ink/paper 16.86, ink-3/sunk 4.76 (the lowest text pair), Approve label on signal 6.00, signal on surface 3.10, control edge 3.54.
- Night: ink-3/raised 5.29, Approve label 6.67, signal on surface 6.17, control edge 3.29.

## Open for Kenneth (each overturns a 11-06 call in BRAND.md "Decisions")
1. **Webfonts vs system fonts.** v1 chose zero font bytes so the queue draws offline. v2 needs three self-hosted faces cached by the service worker, with the system stack as fallback. The byte cost hasn't been measured.
2. **Dark as home, or the device decides.**
3. **Signal orange instead of brass, and graphite Kill instead of coral.**
4. **The wordmark.** It is set in Instrument Sans 600 at −3% for now and is outlined once picked. The v1 rule against retyping it still stands.

## If picked
- stark: `tokens.json` v2 and a re-run of `build-tokens.mjs --check`.
- Redraw `logo/*.svg` and the icon route geometry pinned by `tests/pwa.test.ts`.
- `globals.css` mapping, then the screens.
- No new scopes. No ultron gate needed for a visual pass, unless the font hosting touches the CSP.
