# Industry playbook spec (2026-11-20)

Kenneth, 2026-11-20: "i feel like the playbooks information are the same regardless of industry so create each playbook tailored to that industry besides the one at scale and the one at scale should be a generalist playbook". Same day: "study the playbook pdfs on business on the internet, how they present it, show it etc and replicate the methodiologies".

**What changes.** Until now, each sector edition was the 7,057-word core with about 1,500 sector words dropped in, so roughly 85% of every edition was identical. From now on:
- `2026-11-17-playbook.md` is **The Four Leaks at Scale**, the generalist edition, with no sector inserts.
- Each industry gets its **own standalone playbook** at `editions/<slug>.md`, written from scratch in that industry's language.
- The old `sectors/*.md` files stay as source material and evidence. They are no longer rendered.

## The methods we're copying (and where they come from)

| Method | Seen in | How we use it |
|---|---|---|
| Answer first, then the support (Pyramid Principle); every heading states its point as a full sentence | McKinsey/BCG/Bain practice, per [Management Consulted](https://managementconsulted.com/pyramid-principle/), [Deckary](https://deckary.com/blog/pyramid-principle-consulting) | Page 2 is "The short version". Every H2 is an action title ("Most missed leads die on Saturday night", not "Leak 1"). |
| MECE: chapters don't overlap and cover the ground | same | Four leaks, one chapter each, then score, cost, plan, prerequisites, offer |
| Self-graded scorecard against a benchmark, which shows the gap the seller can close | [Rework lead-magnet library](https://resources.rework.com/libraries/lead-management/lead-magnet), [Vida](https://vida.io/blog/best-b2b-lead-magnets) | One-page Four Leaks scorecard, 0-2 per question, with score bands that say what to do |
| Calculators and worksheets beat static reading (a vendor claim, unverified, so not quoted as a number) | [Tomba](https://tomba.io/blog/lead-magnet-examples), [Vida](https://vida.io/blog/best-b2b-lead-magnets) | A "what each leak costs you" worksheet with blank fields and the arithmetic, plus a labeled invented example |
| A step-by-step workflow walkthrough that marks where software helps and where a person stays in charge, plus a readiness checklist | [Buildium leasing-workflows playbook](https://www.buildium.com/resource/building-tech-enabled-ai-leasing-workflows-playbook/) | "Where AI helps, where a person decides" box in every leak chapter; a "before you automate" checklist |
| Concrete targets and reusable templates the reader can use the same day | [Buildium lead management guide](https://www.buildium.com/blog/multifamily-lead-management-guide/) (5 minutes in business hours, 1-minute auto-reply after hours, stated as Buildium's recommendation) | Each leak chapter ends with a "Quick win" the reader can do this week, and the templates appendix gives 3-4 ready-to-use messages |
| Keep it short and usable; long ebooks go unread | [Snov.io](https://snov.io/blog/how-to-create-lead-magnets/), [Tomba](https://tomba.io/blog/lead-magnet-examples) | 3,000-3,800 words, about 12-14 printed pages, every page doing a job |

## Page order (every industry edition)

1. **Cover** (rendered from frontmatter): industry-native title, one-line promise, who it's for, "Prepared for <Company>" on per-lead renders.
2. **The short version** (under 220 words): the answer in two sentences, then the four leaks *named in this industry's words*, one line each with where it hides. End with what the reader will have after 90 minutes with this playbook.
3. **How to use this** (under 120 words): who should read it (by role), time needed, what to pull before starting (named systems).
4. **Four chapters, one per leak**, each with the same anatomy and an action-title H2:
   - *What it sounds like*: 2-3 composite review or complaint lines, labelled as composites (never presented as real quotes).
   - *Where it hides in your workflow*: the actual step-by-step of this industry, naming the real systems people use. For example: real estate = portal lead -> CRM (Follow Up Boss, kvCORE, Lofty) -> agent; property management = AppFolio, Buildium, Yardi, RentManager; title = SoftPro, Qualia, RamQuest, ResWare; construction = ServiceTitan, JobNimbus, Buildertrend, Procore; wealth = Redtail, Wealthbox, Salesforce FSC, the custodian portals; law and accounting = Clio, Practice Panther, Karbon, Canopy.
   - *The number to pull* (callout): the one metric, where it lives in their system, and what "good" looks like. Use a benchmark only if it is sourced, and label it as a target we suggest rather than an industry fact.
   - *The fix*: what to change, in order.
   - *Where AI helps, where a person decides* (callout).
   - *Quick win this week* (callout).
   - *Watch out* (callout): the industry's own rule that bites here, e.g. TCPA for texting, RESPA Section 8 for referrals, Fair Housing in leasing messages, the FTC Safeguards Rule (16 CFR 314) and ALTA Pillar 3 for title, SEC/FINRA recordkeeping for wealth, state licensing, HIPAA. Cite the primary source; if it isn't verified, leave it out.
5. **Score yourself**: a 12-16 question scorecard table (Question | Leak | Score 0-2), all industry-specific, then bands for what to do at each score.
6. **What the leaks cost you**: a worksheet table with industry inputs (e.g. leads per month, lead-to-appointment rate, average commission or fee, missed-call share) and blank `____` fields, the arithmetic written out, then an **Invented example** callout that runs the arithmetic on invented, labelled inputs.
7. **Your first 30 days**: week 1 measure, week 2 fix the biggest leak, week 3 the second, week 4 review. Named owners by role.
8. **Before you automate anything**: a 6-8 item readiness checklist (data, access, consent, compliance, an owner).
9. **What a diagnostic looks like for a <industry> firm**: what we read, who we interview, what you get, how long it takes by size. **No price in writing**: the fee is quoted on the call and credited to the build.
10. **Templates appendix**: 3-4 short, ready-to-use messages, e.g. a missed-call text-back, a running-late text, a change approval, a status update. Compliant: opt-out language on texts and no promises.
11. **Sources**: every number and every rule, with its URL. Nothing unsourced.
12. **Back page CTA** (rendered from the frontmatter `cta` line): book the free 20-minute call.

## Markdown the renderer understands

- Frontmatter keys: `name`, `title`, `subtitle`, `kicker`, `audience`, `match`, `title_suffix`, `icp`.
  - `match` keeps --lead routing working: a pipe-separated list, same format as `sectors/*.md`.
- `<!-- pagebreak -->` on its own line starts a new page.
- Callouts are a blockquote whose first words are a bold label from this list:
  - `**Quick win this week.**`
  - `**Watch out.**`
  - `**The number to pull.**`
  - `**Where AI helps, where a person decides.**`
  - `**Invented example.**`
  - `**Rule of thumb.**`
- Stat box: a line `!! <number> | <what it means> | <source short name>`. Only sourced numbers; the full URL goes in Sources.
- A scorecard is a table whose last header is `Score (0-2)`. A worksheet is a table with `____` in the cells.

## Hard rules

- **No fabricated stats, clients, quotes, results or testimonials.** Auctus has no case studies. Every example is labelled invented. Every number is sourced or left out.
- **No price.** The diagnostic fee is quoted on the call and credited to the build.
- **Voice:** Kenneth's. Plain, direct, short sentences. No em dashes. No AI stock words (seamless, leverage, robust, unlock, empower, game-changer, landscape, delve). Run `py -3 -I bin/slop/score.py <file>` and fix what it flags.
- **Wealth edition:** keep every compliance line from `sectors/wealth-advisory.md`, which was approved 11-20 with the SEC (e)(17) wording, FINRA 2210, books-and-records and Reg S-P. It stays behind a compliance read before any send.
- **Reuse before research.** The evidence in `sectors/<slug>.md`, the core and `os/auctus/research/2026-11-18-four-leaks-evidence.md` is already verified. New facts need a primary source. Don't retry a 403 or 429 with another client.
