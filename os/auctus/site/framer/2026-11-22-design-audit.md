# Design audit, 2026-11-22 (TORQUE)

Brief: `2026-11-21-framer-homepage-brief.md`, the "run the design skills on the whole website" addendum.

## What ran, and what didn't (read this first)

- **Homepage:** a visual audit from full-page screenshots of the live site at 1440 and 390 px. Framer's remote `api.screenshot` took them, so no local browser was needed. The draft was then built from these findings.
- **Every other page:** a deterministic source audit (`scratchpad/framer/src_audit.py`): headings, alt text, labels, em dashes, viewport and lang. It took no screenshots.
- **The design skills were NOT loaded as skills this session.** The box sat at 0.8-1.5 GB free, under the 1.5 GB floor, so I applied their rules from memory instead:
  - frontend-design;
  - apple-design (foundations, web, tactics);
  - a11y;
  - webview-ui;
  - ui-libraries.

  **Owed:** a per-page screenshot pass with those skills loaded. It no longer needs local RAM, because the remote screenshot covers any URL at any viewport.

## Homepage (live), with what the Framer draft does about each finding

| # | Finding on the live page | Skill lens | Draft |
|---|---|---|---|
| 1 | Height: 9,944 px on desktop and 14,446 px on phone. Visitors scroll a long way to reach the booking slot | apple-web (one idea per section) | 7,994 desktop, 8,856 tablet, about 10,150 phone |
| 2 | On phones the calculator shows two long input forms before any result (about 2,400 px) | webview-ui, apple-interaction | Phones open on the result ($71,280) with "Put in your own numbers". Extra lines sit behind one toggle at every width |
| 3 | Green carries both actions and emphasis, and there is no "notice" color | frontend-design (one dominant color, sharp accents) | Amber `#F2A93B` (about 9.7:1 on Ink) goes on the kicker, the Moves labels, the upside figure, step values, issue numbers, the FREE tag and the hero hairline. Never on a CTA, never on cream |
| 4 | The facts strip repeats the call days that Pick a time already gives | apple-tactics (each fact earns its spot) | That cell is now "50 to 999 people / Mid-market teams" |
| 5 | No face on the homepage: trust rests on copy alone | apple-tactics (proof) | Founder photo (`principal.jpg`, alt text set) added to "One consultant" |
| 6 | The inline Calendly on a phone is a scroll inside a scroll | webview-ui | On phones the embed is hidden and the "Open the calendar" button takes over. Desktop and tablet keep the inline embed |
| 7 | The Tri-State band spends a full section on two cards | apple-web | One row on desktop (heading left, cards right). Phones drop the chips |
| 8 | Headlines leave orphans at 390 px ("line.") | typography | Balanced wraps on every h1 and h2 |
| 9 | The Bottleneck band can go stale whenever the build skips the homepage | maintenance | CMS "Bottleneck Issues", showing the 3 newest by number. A new issue is one row |
| 10 | The tablet range began at 810, so a 768 px screen got the stretched phone layout | breakpoints | Tablet now starts at 768 |

The draft kept these from the live page:
- the 44 px promo and nav targets;
- the sticky Book a call on every width;
- text contrast on every text color, all at AA or better (lowest: Cream Faint at 5.4:1 on Ink);
- 16 px inputs (no iOS zoom);
- `tabular-nums` on figures.

## Every other page: source audit

| page | heading skips | img without alt | em dashes | note |
|---|---|---|---|---|
| /diagnostic | 0 | 0/2 | 0 | clean |
| /course | 0 | 0/2 | 0 | clean |
| /tuesday-test | 0 | 0/1 | 0 | clean |
| /jarvis | 1 | 0/1 | 0 | one heading skips a level |
| /contact | 0 | 0/1 | 0 | 5 inputs with no `for`/aria label. They may be wrapped in `<label>`; check by hand |
| /subscribe | 0 | 0/1 | 0 | 4 inputs, same check |
| /insights (index) | 0 | 0/2 | 1 | |
| /insights/response-time | 0 | 0/2 | 10 | slop owed |
| /insights/public-records-deal-flow | 0 | 0/2 | 14 | slop owed |
| /newsletter (hub) | 0 | 0/3 | 0 | |
| issues 01-10 | 0 | 0 | 8-16 each | the known em-dash debt (bodies + build.py strings) |
| issues 11, 12 | 0 | 0 | 0 | clean |
| issue 13 (preview, ships 11-24) | 0 | 0 | 1 | one em dash, NOT fixed (it's ANVIL's freeze window for newsletter surfaces) |
| /overview.html | 7 | 0/3 | 65 | redirected and unreachable. Ignore it or delete it in the repo |

Every page has viewport and lang set, and none is missing alt text.
