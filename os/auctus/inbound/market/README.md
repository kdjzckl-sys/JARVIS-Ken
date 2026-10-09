# Market-learning layer (TORQUE)

Built 2026-10-07. This is the external half of the inbound layer. `../inbound.py` measures what Auctus's own posts pull in. This folder measures how AI consulting firms get buyers to come to *them*, ranks what they do, and shows where Auctus has a gap. The learner is Class C: no model, no key. The research is one spotter run a week.

Kenneth's ask: "how AI consulting [firms] market themselves so people come to them, then AI qualifies them … apply it to Auctus … Instagram & LinkedIn, founder-led."

## Files

| file | what |
|---|---|
| `market.py` | `ingest` (validates; no source link, no row), `learn` (ranking + gaps → `reports/`), `check` (exit 1 = stale > 21d) |
| `patterns.jsonl` | the corpus. One tactic observation per row, each with a source link and an evidence grade |
| `lane-prompt.md` | standing weekly prompt for spotter (compressed via prompt-optimizer, constraints verbatim) |
| `queue.md` | next firm to study, one per run |
| `staging/` | raw agent output before ingest |
| `reports/` | ranked output. Seed: `reports/2026-10-07.md` |

Briefs behind the seed: `JARVIS/wiki/raw/agents/spotter/2026-10-07-marketing-motion-decode.md` (12 firms) and `JARVIS/wiki/raw/agents/aston/2026-10-07-founder-led-inbound-playbook.md` (evidence on what works).

## How the scoring works

- **Prevalence** counts how many *buyer-audience* firms (ones selling AI ops to operators) run a tactic. 3 or more firms = proven; fewer = thin.
- **Builder-audience gurus** count at 0.25. Ottley, Saraev, Purvis and Platten sell courses to would-be agency owners, so their funnel (Skool, YouTube, keyword DMs) is aimed at someone who isn't our buyer.
- **Research sources** say whether a tactic *works*, not how common it is. They're kept in their own column.
- **Evidence weight:** observed 1.0, claimed 0.6, inferred 0.3. A number without a source is stripped on ingest.
- **Rule-bound tactics** (auto-DM, live chatbot, AI voice) are flagged as Kenneth's decision, never recommended outright.

## What the seed says (88 rows, 8 buyer firms, 4 builder, 23 research sources)

1. **Buyer firms qualify on a free founder call, not with AI.** 5 of 8 open with a free audit or consult call, and 6 of 8 send people straight to a calendar with no form. Only 2 of 8 gate first: Tenex asks revenue, and Enterprise DNA sends anyone under $1k/mo budget to a free guide. **Auctus is the only firm in the set whose first step is a paid $2,500 Diagnostic.** Endeavors AI sells the same $2,500 audit, but it sits *behind* a free call.
2. **The keyword-DM / chatbot machinery is a guru pattern.** 0 of 8 buyer firms showed comment-keyword DMs, DM automation or an AI chat qualifier. (Caveat: IG and most LinkedIn pages were unreadable to the agent.) Aston's read agrees: ManyChat-style auto-DM wins for big B2C audiences, which Auctus doesn't have.
3. **The proven gaps** (market runs them, Auctus runs nothing): free-audit-offer, founder-personal-posting, booking-routing, case-study-number, lead-magnet-download. Every readiness asset is framed as *diagnosis/leakage*, which fits a firm that sells a Diagnostic.
4. **The strongest effectiveness evidence is speed, not cleverness.** HBR's audit of 2,241 firms found a reply within 1 hour made qualifying ~7x as likely.

## Applying it to Auctus

The free call and Calendly reminders were **ratified 2026-10-07** (`../../2026-10-07-free-call-and-reminders.md`); setup steps are in `2026-10-07-free-call-rollout.md`, and the qualifier is `bin/auctus/qualify.py`. Everything else below is still staged.

**Attract: founder-led, LinkedIn first.**
- Post 3 times a week from Kenneth's personal LinkedIn, by hand. The 6 Bottleneck posts are already drafted for 10-08 to 10-20.
- Format: a vertical story with a number in the first line (title/mortgage/RE), plus one document carousel a week.
- With no client, there's no case study. Instead, post **build receipts**: a real workflow, the minutes it took before, and what the install does, using public or anonymized data. Never invent a client result.
- Spend 15 minutes a day commenting on NJ/NY title and mortgage operators' posts, by hand. Comment-first is the one research-backed reach lever that costs nothing.
- **Instagram reposts the LinkedIn material only.** No buyer firm runs IG as a primary channel, and it isn't worth new production.

**Capture: put a free door in front of the paid one.**
- (a) Add a **free 20-minute "where AI fits in your closing workflow" call** as the site's front door. The $2,500 Diagnostic becomes the first thing sold *on* that call. This changes the live offer, so it's Kenneth's call: reversible in a day, so `/decide`, not `/board`.
- (b) Build a **"closing leak" calculator** (files/month × days-to-close × hours spent chasing). It shows the result on the page; it doesn't email it, because an automatic email is an auto-send. mercedes supplies the inputs, aston the page copy. The site repo is outside JARVIS.

**Qualify: AI qualification inside the hard rules.**
- Calendly with three **required** questions:
  1. What made you book? (post / newsletter / referral / search / other). This is the attribution field the inbound layer is blind without.
  2. Firm type + headcount.
  3. The one workflow that eats the most hours.
- **lambo scores the answers** (fit / maybe / no) and drafts within the hour:
  - fit → a confirmation with one prep question
  - maybe → the confirmation plus a qualifying question
  - no → a polite redirect to the newsletter (Enterprise DNA's under-budget-to-free-guide move)
- **Kenneth sends every reply.** lambo owns it, and nothing auto-sends. The 60-minute target is the speed-to-lead finding, met by a human pressing send.
- Not adopted: IG keyword auto-DM, a live site chatbot, AI voice. All three are rule-bound, and none was observed at a buyer firm. Revisit IG auto-DM only if a single post gets 20+ keyword comments.
- Open decision: Calendly reminder emails cut no-shows ~25% (healthcare meta-analysis) but send automatically. Aston left them off, and Kenneth decides. Note that Calendly reminders go to someone who opted in by booking, which is a different situation from a cold auto-send.

**Referrals:** Stanton was lost, so there's no client to ask. The first paying client gets the intro ask in week 2 of delivery. Until then, test partners who already sit with the buyer: title-closer associations, mortgage-broker groups, MSPs serving NJ/NY firms (Hinge: buyers find firms by asking someone 71% of the time, a sponsored survey).

**What we won't copy:** Skool communities, long-form YouTube, revenue-claim posts, and outcome guarantees we can't back. These are guru-audience moves.

## Kill condition

This is the same bet as `../README.md`: through 2026-12-01, fewer than 3 inbound conversations means the content angle is wrong. The market layer adds one check of its own. If the free call goes live and the free-to-Diagnostic conversion is under 1 in 5 after 10 calls, the free door only adds calls that don't convert. Revert it.
**Kill check:** 2026-12-01

## Cadence (needs ANVIL)

The lane is weekly: spotter takes one firm from `queue.md` via `lane-prompt.md`, then `ingest` + `learn`. Loop configs live in `bin/loops/`, which is forge's. The install brief is at `os/auctus/routed/2026-10-07-market-lane-schedule.md`.

Cost: one headless Sonnet research call a week (~$0.30 floor + research) and $0 for ranking. Run it from a neutral cwd only if the prompt stops needing repo files; today it reads and writes them.
