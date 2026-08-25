# Alt. Ego UI — source list

> The durable places this lane sweeps. Not a bookmark dump — each entry says
> what it is *for*, because a source that doesn't answer a live question is
> token burn. Verified reachable 2026-08-22 unless marked otherwise.

---

## Tier 1 — the three that actually match the brief

**Game UI Database** — `gameuidatabase.com`
The single best-fit source in the list, and it is not a web-design site. ~1,300
games, 55,000+ screens, filterable by *aesthetic*, screen type, HUD element,
and **hex colour**. Games are the only medium that has solved "three distinct
worlds under one brand" at scale, because every RPG ships exactly that problem.
The Inspector tool exposes per-screen colour, type size, and an exportable grid.
**Use it for:** the three registers (lock 2), diegetic framing, how a world
signals *which* world you're in without a label.

**Interface In Game** — `interfaceingame.com`
Curated and annotated where Game UI Database is exhaustive. Better for reading
*why* a screen works. Death Stranding's entry is the reference case for
diegetic UI — the menus exist because Sam looks at his cuff links; the camera
flies to the object. Nothing is "opened."
**Use it for:** the Astra reveal moment, and the argument that an interface can
feel like a place without a single polygon of custom 3D.

**Mobbin** — `mobbin.com`
Largest real-product UI/UX library; the differentiator is **Flows** — video-style
walkthroughs of whole sequences (onboarding, result reveal, paywall) rather than
isolated screens. Alt. Ego's hardest UI problems are all *sequences*, not screens.
**Use it for:** the Astra intake → reveal sequence, Higher-Self commitment loop,
Brotherhood invite flow. Paid.

## Tier 2 — supporting

- **Refero** (`refero.design`) — heavy filtering by page type / UX pattern / UI
  element; explicitly built to be queried as a research corpus. Good when you
  need "every dark result screen" fast rather than serendipity.
- **Page Flows** (`pageflows.com`, ex-Screenlane) — video recordings of user
  journeys with annotations. Motion in context, which static galleries lose.
- **Awwwards** (`awwwards.com/websites/sites_of_the_day/`) — read with a filter:
  61% of Q1-2026 SOTD winners were immersive 3D, which is exactly the budget
  Kenneth ruled out. Mine it for *composition, pacing, and type*, and discard the
  technique. Its "Storytelling" and "immersive" collections are the useful slices.
- **recent.design** (ex-`godly.website`, 301s there now) — curated web work.
  Blocks WebFetch (403); browse manually or via the browser lane.
- **ArtStation / Behance** — search "UI concept" + a game title. Where game UI
  artists post the unshipped, more expressive versions of their work.

## Tier 3 — technique, not inspiration

- **CSS-Tricks "Grainy Gradients"** + **Frontend Masters' follow-up** — the
  canonical `feTurbulence` + `feColorMatrix` grain-over-gradient recipe.
- **fffuel `gggrain`** (`fffuel.co/gggrain/`) — generates the SVG directly.
  Faster than hand-tuning baseFrequency.
- **MDN — View Transitions API** — cross-document and same-document transitions,
  compositor-run, zero JS. Shipped cross-browser through 2025–26 (Safari 18+;
  Firefox cross-document arrived v130, verify the flag state before relying on it).
- **MDN / spec — CSS scroll-driven animations** — `scroll-timeline` and
  `view-timeline`. Ties animation to scroll position with no IntersectionObserver
  and no scroll listeners; runs off the main thread.

> These last two are the technical core of lock 3. One reported production case:
> replacing framer-motion with native View Transitions + scroll-driven animations
> dropped 38KB of JS and improved LCP ~320ms. Treat the numbers as one data point,
> not a benchmark — but the direction is right, and it is free performance on the
> exact constraint (Capacitor, any phone) that shaped the lock.

## Deliberately not on this list

- **Dribbble** — aspirational shots that never shipped and mostly can't. It
  teaches you to design a JPEG.
- **"Web design trends 2026" listicles** — swept them; every one returned the
  same four bullets (dark glassmorphism, grain, scrollytelling, bento). Zero
  named references, zero mechanism. Not swept again.
