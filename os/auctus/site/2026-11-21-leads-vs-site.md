# Do the leads match what the website aims for? (2026-11-21)

Kenneth: "do my leads match what my website aims for". Read-only over `areas/auctus/lambo/deals.json` (1,684 deals), using cohort counts only. Industry comes from the playbook's own matcher (`render.match_sector`). State comes from hq_state, or ", ST" in the subtitle or notes. Size is any stated headcount in the notes. Scripts: scratchpad `site/leadfit.py` and `dollars.py`.

## The short answer

- **Geography: yes.**
- **Industry: yes.**
- **Size: no.** The site speaks to "mid-market companies". Of the leads whose size is known, about 3 in 4 are owner-run firms with fewer than 50 people.

## Geography: matches

The site says "Tri-State first, then anywhere in the US".

| | All deals (state known: 860) | Contacted or further (120) |
|---|---|---|
| Tri-State (NJ, NY, CT) | 753 (88%): NJ 617, NY 136 | 92 (77%) |
| California | 101 (12%) | 26 (22%) |
| Elsewhere | 6 | 2 |

California is a focus market since 11-16 and is now a fifth of contacted leads. The site doesn't name it, but "anywhere in the US" covers it.

## Industry: matches

The site says "any industry where the same work repeats".

| | All deals | Contacted or further (338) |
|---|---|---|
| Real estate | 472 (28%) | 113 (33%) |
| Title and escrow | 136 (8%) | 45 (13%) |
| Property management | 116 (7%) | 7 |
| Wealth advisory | 102 (6%) | 32 (9%) |
| Construction, law, accounting, home services, distribution | 175 (10%) | 19 |
| No playbook industry (insurance, finance, healthcare, other) | 683 (41%) | 122 (36%) |

Real estate leads, and the newsletter is "The Bottleneck: Real Estate", so that fits.

## Size: does not match

The site says "mid-market companies" in the page title, meta description, hero, FAQ and the /diagnostic kicker. The playbook defines mid-market as $10M to $1B.

| Stated headcount | All deals (135 with a figure, 8%) | Contacted or further (52) |
|---|---|---|
| 1-9 | 26 (19%) | 10 |
| 10-49 | 72 (53%) | 30 |
| 50-249 | 27 (20%) | 10 |
| 250+ | 10 (7%) | 2 |
| **Under 50** | **98 (73%)** | **40 (77%)** |

Revenue can't settle it. Only 47 deals carry a real revenue figure; the other dollar figures in notes are sales volume (29), AUM (24), raises (41) or other (110). And 37 of those 47 are $250M+, mostly the separate 67-record enterprise lane.

Caveat: size is known for only 8% of deals, so this is the best available read, not a census.

## What already fits the small firms

- The calculator now defaults to a 10-person firm (2026-11-21).
- The Focused diagnostic tier ($2,500, under $75M or up to 10 locations) is the one these firms buy.
- The sales school is written for "owners of small and mid-sized firms".

## Options (Kenneth's call)

1. **Aim the site at who you email.** Say "owner-run and mid-market firms" in the page title, meta description, hero, FAQ and /diagnostic kicker: 6 lines, the same kind of edit as today's. This fits 3 in 4 of the leads you can size, and the pricing and calculator already match them.
2. **Aim the leads at the site.** Have bmw source firms with 50-999 people or $10M+ revenue. That changes the whole outbound mix; "The Four Leaks at Scale" playbook is already written for them.
3. **Two doors.** Keep the mid-market homepage, and point the small-firm cold emails at a page written for them (the industry playbook or a /book page).
