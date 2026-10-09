# Origin Card build (routed to ANVIL)

**Routed by JARVIS on Kenneth's instruction, 2026-10-08:** "route the Origin Card build to anvil"

## What Kenneth said
He chose the golden GTM strategy ferrari picked: the Instafest share-card loop, replicated as an Alt. Ego "Origin Card". Full spec, evidence and 30-day plan: `os/altego/GOLDEN-GTM-STRATEGY.md` (sections 3a, 3b, 3e). The readable version is at https://claude.ai/artifact/WEypxTJsXfJq85sk1xTvLY.

## What the seat should do (Week 1, Oct 8–14)
Repo: `C:\Users\lionelke\Downloads\Alt.-Ego-`, file `alt-ego-app.html`, branch `beta/friends-2026-10-05` (local, unpushed; confirm the branch state before building).

1. **P1: Origin Card + share.** On the reveal screen (`.reveal-cta`, about line 5081), add "Share your Origin Card" above "Enter Your Worlds". Draw a 1080x1920 card client-side on a canvas: brand mark, primary archetype as headline, the essence line, Secondary · Shadow · Pathway, the chart-plate sigil, and the footer "What's yours? · @altdotego". Use `navigator.share({files:[png]})` on mobile, with a download fallback. Three themes (paper, ink, glow) from `os/altego/brand-lab/kit`. **No birth date, time, place, name or free-text answer on the card. No URL in the art.**
2. **P3: attribution.** Add a `?c=<archetype>` ref param plus the events `share_card_generated`, `share_card_shared` and `landing_view{ref:card}`. When the visitor arrives from a card, the landing hero reads "Your friend is The X. Which one are you?" The ref param is user input reflected into the page, so escape or allow-list it. **This one gets an ultron review.**
3. **P2: birth step optional, on a branch only.** New order: prompts → dilemmas → reveal and card, then birth data offered as "Unlock your full Origin Report." This changes scoring inputs, so re-run `benchmark.mjs` with the chart off at the current scoring version and `compare` before committing. Ship only if the benchmark holds.
4. **P4:** do not change the landing's time promise until time-to-card is measured.

Gate: verified increment per item, with no P0/P1 escapes. A dry run on a real iPhone (Safari) and on Android Chrome happens with Kenneth plus 5 friends. Note that Render needs a **Manual Deploy** for root files.

## Known / unknown
- Known: the reveal screen has no share action today. 7-day funnel: 15 intake starts, 6 abandons at the birth step, 6 completes. Archetype top-1 is 51.1% on the synthetic benchmark; with the chart off on the 10-04 pre-fix benchmark it was 79.4% for clear users (MEMORY 2026-10-04). The landing says about 10 minutes, but the intake measured about 25.
- Unknown: whether the card renders reliably via Web Share on iOS Safari with files; current benchmark numbers with the chart off.
- Boundaries: no push, no deploy and no merge without Kenneth's yes. Nothing is posted or sent. The kill check is 2026-11-06 (share rate under 15%, or k under 0.1, at 40+ completes).

Report back to Kenneth: what shipped per item, the benchmark result for P2, the ultron verdict on P3, and what's blocked on him.
