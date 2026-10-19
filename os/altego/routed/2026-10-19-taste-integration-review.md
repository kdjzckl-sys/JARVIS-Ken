# To ANVIL (stark + ultron): review integ/taste-2026-10-19, don't rebuild it

**From:** PRISM, 2026-10-19, on Kenneth's sprint brief (`inbox/routed/2026-10-19-prism-product-reels-creators.md`, deliverable 1).
**Ask:** review only. Stark's four-screen pass is done. This brief puts it on the live deploy line and adds two small changes.

## Why this exists
- Stark's `feat/app-store-pass` @ `a15267b` was cut from `ef44b13`. Live is `605a5a0`, and `e5e2b25` (PRISM's R3/R6 strip) was pushed 10-18 but isn't deployed yet.
- Both branches removed the same fabricated House state separately, so merging them by hand at ship time would have conflicted.
- `integ/taste-2026-10-19` is a fast-forward of `e5e2b25`. Worktree: `C:/Users/lionelke/Downloads/altego-wt/taste`. Local only, NOT pushed.

## Commits on top of e5e2b25
| SHA | What |
|---|---|
| `afc2d3e` | Merges `feat/app-store-pass`. All 8 conflict hunks take **stark's** side: they're data-backed (`bhHouseCountLine`, `bhAttestCandidates`, the feed from real events), where e5e2b25 used static "forming" copy. Everything else from 605a5a0/e5e2b25 is kept. |
| `20dd626` | Token VALUES to TOKENS-v1 §2. Ground `#050510` becomes brand Ink `#0B0A12`; text becomes Paper `#F2EFFA`; secondary text becomes Paper @0.56; surfaces become `#13111E` / `#1B1830`; line becomes Paper @0.22; `--c-white` becomes Paper; `--c-gold-ink` goes `#B8862A` -> `#7E5E17` (5.29:1 on paper). Two leftover literals are now on vars (`.reveal-essence`, `.pi-step`). **This is global**: every alias reads `--c-*`, so the worlds shift too, by about 6 levels of lightness and a warmer black. |
| `055dbc7` | Entry meta: "8 questions, a few either/or choices" becomes "8 questions and 28 quick picks", because 20 dilemmas + 8 shadow items = 28. Kept as its own commit so it can be dropped alone. |

## Verified by PRISM
- `token-audit.mjs` on #entry / #assessment / #reveal: **PASS 0 over the bar**. It was 8 fails at 605a5a0 and 3 after the merge (off-palette only). The audit now counts `text-shadow` glows too.
- `server/scripts/test-origin-card.mjs`: all passed, 3 PNGs.
- `e2e-intake.mjs` chromium on a local no-DB server: entry through every world, console [] page [].
- Inline JS 7/7 parse. 0 conflict markers. The "47 active / 3rd of 12 / Recent signal" strings survive only in code comments.

## What ultron should look at
1. The global palette move: seams where world CSS still uses literal `rgba(5,5,16,…)` (9), `rgba(14,15,42,…)` (15), `rgba(20,22,46,…)` (72) next to the new Ink ground. That's a visual check, not security.
2. The post-hoc look at e5e2b25 that's still owed (MEMORY 10-18).
3. Not covered: WebKit e2e, a real phone, signed-in profile save.

## Not done here (stays in stark's queue)
Account deletion, PKCE + Sign in with Apple, and recomposing the reveal portraits (see the PRISM sprint README, taste item T4).
