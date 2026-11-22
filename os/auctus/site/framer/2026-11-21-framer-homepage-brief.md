# Build the Auctus homepage in Framer (brief for a fresh TORQUE window)

Kenneth, 2026-11-21:
- "use framer for the website"
- "make sure this lines up with the midmarket things, make sure everything else is a 10 for the grading etc and add a 3 color to make the website pop and be eye catching"

**Why a fresh window:** the Framer tools (`mcp__framer__*`) load only at window start, and the window that wrote this opened before the connector was added. Open `torque`, then paste this path.

## Rules (CLAUDE.md section 6 + the seat's Framer section)

- **Kenneth's go before the first `exec` of the session** (interim, until Ultron's tool-list review in `inbox/routed/2026-11-21-framer-ultron-review.md` lands). Read every `exec` program before running it.
- **Build as a DRAFT page/project.** Publishing, unpublishing, deleting a page or CMS item, connecting a domain, or adding custom code each need Kenneth's go on the plan. The calculator is custom code (a code component), so it needs his go.
- **Nothing changes on the live site** (auctussystemsops.com, Vercel, repo `Downloads/Auctus Website New`) until Kenneth approves a switch. The Tuesday newsletter pipeline (`bin/newsletter/ship-tuesday.ps1`) pushes to that repo; it keeps working until a migration plan exists for /newsletter.
- **No PII on public pages.** The contact address stays as on the live site (lionelke@shu.edu, Kenneth's 11-14 call).

## Scope: the homepage first

Source of truth for every section not changed below: the live `index.html` in `Downloads/Auctus Website New` (main, commit 2e93c03 or later). Carry over its meta title and description, OG tags and JSON-LD.

Section order:
1. Promo bar
2. Nav (What I do / How it works / Course / Newsletter / Book a call)
3. Hero + facts strip
4. Calculator
5. What I do
6. How it works (4 steps)
7. Tri-State first
8. The Bottleneck (latest 3 issues)
9. Pick a time (Calendly inline)
10. One consultant
11. FAQ
12. Closing CTA (cream band)
13. Footer

## Changes to make while building

### 1. Speak to mid-market companies (Kenneth chose option 2: the site stays mid-market, bmw sources 50-999-person firms)

**Hero sub:** keep "Auctus is an AI consultancy for mid-market companies...". Add a size cue to the facts strip as one of its four cells: "50 to 999 people" with the caption "Mid-market teams".

**What I do** (this replaces the 11-21 services copy; card titles fit one line):

> **Three kinds of work I take off your operation, and the number each one moves.**
> You hire Auctus to get work done, not to buy software. I take on the repeat work that eats your teams' week across locations and departments, and do it with AI, with a person on your side approving what matters. Every engagement is tied to a number your leadership already tracks: hours, cost per job or revenue per lead. If it won't move one of them, I won't take it on.
>
> *Moves time.* **Inquiries and follow-up.** I take over the writing your teams do by hand: answering new inquiries, drafting follow-ups and preparing documents, to the same standard at every location. AI does the first pass and someone on your team approves what matters. The routine stops eating the week. *(Inquiries answered in minutes, at every location. Documents ready for your review.)*
>
> *Moves cost.* **Back-office hand-offs.** I find the steps where your people copy, chase and re-key between systems, such as the CRM, the job or practice system and accounting, and take that work off them: records updated, documents requested, reports assembled. Fewer errors and less overhead on every job. *(The Monday report is done before Monday, for every location. Nobody chases paperwork.)*
>
> *Moves revenue.* **Custom tools.** When off-the-shelf doesn't fit how your company runs, I build it, such as lead scoring, pricing, a pipeline or a client portal, and I keep it running. You own it outright. *(The right leads first. Faster quotes. A process competitors can't buy.)*
>
> **I do the work myself.** Most consultants hand you a strategy deck and leave. I start from one number your leadership tracks, such as hours per week or revenue per lead, do the work that moves it inside the systems you already run, and measure that same number again once it's running. Any industry qualifies. If the same work repeats every week across your teams, or leads go cold before anyone answers, there is work I can take off your plate.

**FAQ, "What industries do you work with?":** "Mid-market companies, roughly 50 to 999 people, in any industry where the same work repeats every week or leads go cold before anyone answers. The industry matters less than the repetition."

**Calculator:** keep the live cautious 60-person defaults (60 inquiries x $12,000, 10% / 20% / 30%; 6 people x 5 h x $45 x 30% = $71,280 upside) and every formula shown.

### 2. A third color that makes it pop

The palette is Ink `#0D0D0B` (ground), Cream `#ECE7DA` (type) and Signal Green `#16B36A` (actions). Add **Amber `#F2A93B`**: contrast on Ink is about 9.6:1. Make it a Framer color style named "Amber".

The color rule: **green = act** (every CTA and link), **amber = notice** (outcomes and numbers). Use amber on:
- the hero kicker;
- the three "Moves time / cost / revenue" labels;
- the calculator's "Upside a year" figure;
- the four "How it works" step values (Free / One to four weeks / Fixed fee / Optional);
- newsletter issue numbers;
- the promo bar's "FREE" tag;
- one hairline under the hero.

Never use amber as text on the cream band (it fails contrast there), and never on a CTA.

### 3. Grade it to 10 (rubric: `os/auctus/site/2026-11-21-site-rating.md`)

| Dimension | Was | To reach 10 |
|---|---|---|
| First impression | 8 | The H1 and sub, plus the "50 to 999 people" fact; amber kicker and hairline |
| Offer and positioning | 6 | Every line says "work done", nothing says install, and size cues are consistent (done in the copy above) |
| Trust and credibility | 6 | Founder photo and line (exists); newsletter with citations (exists); the process shown step by step. Strongest honest addition: **"The Four Leaks at Scale" playbook as a free download**, which needs Kenneth's OK to publish it publicly. **A real 10 needs a client result Auctus doesn't have yet. Say so in the grade; never fake it.** |
| Path to the call | 9 | Sticky "Book a call" on phones; Calendly inline |
| Voice | 9 | Slop score at or under 0.3 on all page text (live is 0.0) |
| Design | 8 | Third color as above; one idea per section; desktop page under ~7,500 px (live 9,577) |
| Mobile | 8 | 0 px overflow at 390 px; calculator extras collapsed on phones; page under ~10,000 px (live 13,669) |
| Technical | 9 | Alt on every image, meta, OG and JSON-LD carried over, fonts preloaded, 0 console errors |

Re-grade with screenshots at 1440 / 768 / 390 px and write `os/auctus/site/<date>-framer-rating.md`.

## Added 2026-11-22 (Kenneth)

**"run the design skills on the whole website for everything"**

Before building, run the design skills over every live page, read as screenshots at 1440 / 768 / 390 px:
- `frontend-design`;
- `apple-design` plus its family: foundations, materials, motion, web, tactics;
- `ui-libraries`;
- `a11y`;
- `webview-ui` for phone width.

The pages: /, /diagnostic, /course, /insights (3 articles), /newsletter plus issues, /tuesday-test, /jarvis, /contact, /subscribe. Write per-page findings to `os/auctus/site/framer/<date>-design-audit.md` and build from them. This needs at least 2 GB free, so it wasn't run from the 11-21 window (it was at 0.5-1 GB).

**"un aislop everything"**

Done, 11-22:
- homepage, /diagnostic, /course, /jarvis, /tuesday-test, /contact and /subscribe all score 0.0;
- issues 11-13 are clean.

Still owed:
- about 150 em dashes in newsletter issues 01-10 (`bin/newsletter/bodies/`) and their ISSUES strings in build.py;
- the 3 insights pages;
- a few flagged words ("genuinely", "leverage", "landscape").

A worker launch for this was refused by the RAM floor at 834 MB. Run `site/slop_all.py` (TORQUE scratch) or `bin/slop/score.py` per page before and after. Numbers and verbatim quotes never change.

**Email**

- The SHU address is gone from the site (c0ff56a).
- Contact and subscribe are `/contact` and `/subscribe`, posting to `/api/contact` and `/api/subscribe` (Resend). In Framer, point the forms at the same endpoints and add the Framer domain to `ALLOWED_ORIGINS` on Vercel.
- Setup and the Ultron gate: `os/auctus/site/2026-11-22-resend-setup.md`.

## Done when

- The Framer draft homepage exists (unpublished), with the copy, colors and fixes above.
- It's graded against the same rubric, with screenshots.
- Kenneth has a link to review it.
- A one-page switch plan lists what moves (homepage, then the rest), what stays (newsletter pipeline, /diagnostic, /course, /insights, /jarvis, /portal redirects), the domain step (Kenneth's) and the rollback.
