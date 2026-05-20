---
agent: bugatti
query: Research brief on angel + VC capital, term sheet anatomy, and the 2025-2026 consumer AI fundraising market — framed for a college-freshman first-time founder running Alt. Ego (consumer AI persona app, beta H2 2026).
date: 2026-05-20
mode: default
scope: Mechanics of angel/VC capital (check sizes, stage definitions, SAFE vs priced, dilution math, term sheet anatomy) + current consumer AI funding market (active funds, named recent rounds) + student-founder programs + cap-table pitfalls + practical Alt. Ego raise plan.
top_finding: Consumer AI is barbelled and brutal in 2026 — AI seed median post-money is ~$24M (up from $18M a year prior), but consumer apps inside that are trading at $10-11M pre-money. Alt. Ego raises at the wrong moment if it goes out before showing D30 retention >30% and a session-length signal that puts it in Character.ai's neighborhood.
---

# Angel and VC, framed for a college-freshman founder

## Restate
Kenneth needs the actual mechanics of how angel and VC capital works — check sizes, stage definitions, term sheet anatomy, dilution math, current market — so he can plan Alt. Ego's raise (consumer AI persona app, beta H2 2026, biggest bet). He has finance math but no VC insider context. Default mode: findings sorted into threat / fundraising / product, with Alt. Ego implications. Fundraising is the dominant bucket here.

## TL;DR
1. **The market is bifurcated and tightening.** Median U.S. seed post-money hit a record $24M in Q4 2025 (up from $18M a year earlier and $16M two years prior). AI premium is 1.3-1.4x, but consumer apps inside that bucket trade closer to $10-11M pre-money — the AI premium does not fully translate to consumer chat/persona. (Carta State of Seed; Speedrun summary.)
2. **1x non-participating liquidation preference is the standard floor — accept nothing worse.** 98% of Q2 2025 rounds were 1x; 95% non-participating. Participating preferred or >1x are off-market signals — treat as red flag, not negotiation.
3. **The post-money SAFE is the default pre-seed instrument; it concentrates dilution on founders.** Every SAFE dollar dilutes Kenneth, not other SAFE holders. Stacked SAFEs at different caps are the single most common way first-time founders blow up their cap table — model every SAFE with all prior SAFEs at conversion.
4. **For Alt. Ego specifically, the live funds in this category in 2025-2026 are: a16z speedrun, a16z Games Fund One, Lightspeed (now AI-native consumer-realigned), USV (Mignano hire), BoxGroup, Lerer Hippeau, Soma, Founder Collective.** Character.ai's down-round (from $2.5B peak to ~$1B) and operating-cost pressure is reshaping how this category is underwritten — "engagement without unit economics" no longer clears.
5. **The student-founder ladder is real and unusually capital-efficient.** Z Fellows ($10K at $1B cap — effectively free money), Soma Fellowship ($100K uncapped, 0% equity), Dorm Room Fund ($90K-$250K uncapped SAFE), Neo ($750K uncapped, ~0.75-5% effective), Thiel Fellowship ($250K grant — doubled in 2026, no equity). The combination of Z + Soma + Dorm Room Fund alone can put $440K on Alt. Ego's cap table with effectively zero priced-round dilution before a real pre-seed.
6. **Beta launch in H2 2026 means raise window opens roughly Q1 2027.** Kenneth should not raise pre-seed in 2026. He should pre-position (warm intros, Z Fellows / Soma applications) now, ship beta, and raise off a 30-60 day post-launch retention curve. A pre-seed without engagement data in this market gets pattern-matched to the 2023 cohort that blew up — wrong tape.
7. **The terms to refuse on sight:** participating preferred, >1x liquidation pref, full-ratchet anti-dilution, pre-money option pool >15% with no hiring plan justification, side letters granting MFN to small angels, super pro-rata, board control before Series A.
8. **Auctus is not VC-fundable — and that is a feature, not a bug.** Cashflow-funded consulting becomes the discretionary capital that lets Kenneth angel-invest, write conviction checks into his own SAFE later, or extend Alt. Ego's runway without dilution. Keep them separate legally and financially.

---

## Findings (sorted by bucket)

### Competitive threats

1. **Character.ai's down-round resets category math.** Peak valuation $2.5B (2024), now ~$1B in 2025 with reported sale/refinance exploration driven by inference costs and free-user reliance. The original $150M Series A (a16z, March 2023) was the category-defining check; Google's $2.7B "licensing" deal effectively functioned as a soft acquihire/secondary that left the company de-risked but capital-starved. Implication: investors underwriting Alt. Ego will price in inference cost-per-DAU and conversion-to-paid, not raw engagement. The "Character with better mechanics" pitch is now a tougher sell than it was 18 months ago.

2. **MiniMax's Talkie is the global benchmark to beat.** $300M Series B extension July 2025 at $4B post (Shanghai STVC Group lead, state-affiliated capital). Talkie went from 3.1M MAU (2023) to 27.6M MAU (Sept 2025) and contributed 35% of MiniMax revenue (~$53M total over 9M 2025). But the company posted a $512M net loss with 23.3% gross margin — i.e., it scales engagement but not economics. Implication: Western capital is now wary of the Talkie shape (huge MAU, brutal unit economics) and will probe Alt. Ego's monetization design before usage growth.

3. **Friend AI shows the "consumer AI as art project" trap.** Avi Schiffmann raised $2.5M at $50M post in July 2024, then $8.5M total by Jan 2025 (Caffeinated Capital, Z Fellows' Cory Levy, Perplexity's Srinivas, Solana founders). $1.8M paid for friend.com domain; $1M ad campaign in NYC subway became a graffiti meme. Shipments delayed Jan 2025. Implication: capital exists for "viral founder energy" in this category, but the post-raise execution bar is brutal and the meme cycle turns predatory fast.

4. **a16z, Lightspeed, USV have all reorganized around consumer AI in the last 12 months.** Lightspeed announced AI-native consumer realignment around media/health/financial services/gaming. USV poached Michael Mignano (Suno, Granola) from Lightspeed to lead consumer AI. a16z's "State of Consumer AI 2025" thesis post explicitly calls out persona/companion as remaining white space despite big-lab pressure. Implication: this is a hot category from the top of the market — meaning competition for Alt. Ego's specific seat is rising, and capital is concentrated at named firms rather than diffuse.

### Fundraising data points

1. **Seed-stage benchmarks (Carta State of Seed Q4 2025 / Winter 2025 report):**
   - Median U.S. seed post-money: **$24M** (vs $18M a year prior, $16M two years prior — all-time high).
   - Median U.S. seed round size: **$3.1M** across industries.
   - AI premium: **~1.3x** broader market on deal size, **~1.4x** on pre-money valuation.
   - Consumer apps inside AI: **$10-11M pre-money median** — materially below the AI mean.
   - Median seed dilution: **19%** in 2025, drifting down from 20%.

2. **Series A benchmarks (PitchBook Q1 2026 / NVCA Venture Monitor):**
   - Median AI Series A: **~$51.9M post-money**, ~30% above non-AI.
   - Median dilution at A: ~16-17%.
   - **40%+** of seed and Series A capital in 2026 is going to rounds $100M+ — i.e., capital concentration in mega-rounds at the top, drought below the median.

3. **Founder ownership trajectory (industry-standard "clean" path):**
   - Post-seed (after ~19% dilution): founders ~56%, ESOP 15%, investors ~7.5-20%.
   - Post-Series A (additional ~17%): founders ~36%.
   - Post-Series B (additional ~15%): founders ~23%.
   - This is the clean path. Stacked SAFEs at low caps can drop founders 10-20 points below this trajectory.

4. **Liquidation preference market (multiple sources triangulated):**
   - **98%** of Q2 2025 venture rounds: 1x liquidation preference.
   - **95%**: non-participating.
   - Participating preferred and >1x are "off-market" in early stages — they appeared in some 2022-2023 down rounds but are not standard for healthy 2025-2026 deals.

5. **Anti-dilution market:** Broad-based weighted average is dominant. Full ratchet is dead outside distressed deals. Pay-to-play (investors must participate in down rounds to keep anti-dilution protection) is founder-protective and increasingly standard.

6. **SAFE market structure 2025-2026:**
   - Post-money SAFE is dominant (vs pre-money). Post-money concentrates dilution on founders, not other SAFE holders — this is a meaningful change from pre-2018 SAFEs.
   - **72%** of 2025 SAFEs used valuation cap with no discount.
   - YC's standard deal: $125K post-money SAFE for 7% ($1.79M post cap implied) + $375K uncapped SAFE with MFN.
   - MFN clause: earlier SAFE picks up better terms if later SAFEs are issued at lower caps. Limits founder flexibility in subsequent SAFE rounds.

7. **Student-founder programs (check size + terms, triangulated):**
   - **Z Fellows:** $10K at $1B cap (functionally a grant — equity converts at $1B post-money, so dilution is rounding error). 1-week sabbatical format. Mentors: Naval, Dylan Field, Stanley Tang, Keith Rabois, Marc Randolph.
   - **Soma Fellowship:** $100K uncapped SAFE, 0% equity ("0% dilution" — uncapped means it only converts at next priced round terms, with no cap floor).
   - **Dorm Room Fund:** $90K-$250K uncapped SAFE for U.S. university/recent-alumni founders.
   - **Contrary Capital:** $25K to $2M, broader range, post-graduation focus.
   - **Thiel Fellowship:** $250K (doubled in 2026 from $100K), grant — no equity, but requires Kenneth to drop out (he hasn't, doesn't have to, and the optionality of finishing the math degree is worth more than $250K).
   - **Neo:** $750K uncapped SAFE, 0.75-5% effective dilution depending on next round price. Cohort accelerator.
   - **South Park Commons:** $400K for 7% + $600K guaranteed follow-on = $1M effective at ~$5.7M post initial. Pre-formation friendly.
   - **YC:** $125K for 7% + $375K MFN-uncapped = $500K headline, effective dilution ~7-9% blended depending on conversion.

8. **Active funds for consumer AI / persona in 2025-2026 (named, with evidence of recent activity):**
   - **a16z** — Character.ai Series A lead (~$150M, 2023), state-of-consumer-AI thesis explicitly names persona/companion.
   - **a16z Games Fund One** — explicit AI + games + persona thesis.
   - **a16z speedrun** — consumer accelerator track.
   - **Lightspeed** — closed $9B in Dec 2025 across new funds; consumer team realigned around AI.
   - **USV** — Mignano joined as GP for consumer AI bets.
   - **Lerer Hippeau** — 19 investments in 2025, ~230 seeds historically, average ~$3M; backed Magic and others in consumer AI.
   - **BoxGroup** — NY-local consumer specialist.
   - **Founder Collective** — local-leaning, fast-decision early-stage consumer.
   - **Caffeinated Capital** — backed Friend, persona-curious.
   - **Soma Capital** — $1B AUM, deliberately student/young-founder-friendly via fellowship.
   - **Solo capitalists relevant to consumer AI:** Elad Gil ($1B+ third fund; Character.ai, Perplexity), Lachy Groom ($250M third fund 2021, hasn't announced since), Naval (via AngelList scout deal flow), Cory Levy (Z Fellows + direct), Sahil Lavingia (SHL).

### Product / positioning insights

1. **Engagement-not-revenue is the load-bearing pre-seed signal for consumer AI.** Investors explicitly want D1/D7/D30 retention curves, session length, and organic growth, not ARR. ChatGPT DAU/MAU is 36-45%, Grok hit 9.5M DAU / 38M MAU in roughly a year, Character.ai sustains 20+ minute average sessions. D30 above 30% is the "you're alive" line for top consumer apps. Alt. Ego's pre-seed pitch is a retention curve and a session-length distribution, not a revenue forecast.

2. **The post-money SAFE is the dominant pre-seed instrument and concentrates dilution on founders.** Pre-money SAFE: SAFE holders dilute each other plus founders. Post-money SAFE: only founders dilute. Every SAFE Kenneth signs at a lower cap = real ownership transfer from him, not from other SAFE holders. This is why stacked SAFEs are the #1 first-time-founder cap-table catastrophe.

3. **The option pool shuffle is the most common pre-money trick.** "Pre-money valuation $10M, 15% post-close option pool" means the pool is carved out of pre-money — i.e., founders eat the dilution before the new investor's check lands. Counter: ask for a hiring-plan-justified pool (12-18 month plan, market-rate equity benchmarks, 10-20% buffer). Pool size you can justify is often 8-12%, not 15%.

4. **The MFN clause is a hidden bomb on early SAFEs.** Sign a $5M cap SAFE with MFN, then sign a $3M cap SAFE later with a more desperate angel, the MFN SAFE automatically converts at $3M too. Caps compound downward. Either avoid MFN or limit it to a specific time window.

5. **Side letters are how good cap tables go bad quietly.** Random small angel gets pro-rata via side letter → blocks future lead's super pro-rata → meaningful seed funds walk. Refuse pro-rata to anyone writing <$100K. Refuse MFN side letters to anyone post-pricing.

6. **The "raise at the right time" rule for consumer apps.** Don't raise during build. Raise off a launch-curve. Investors discount roadmap pitches; they pay up for two weeks of post-launch retention data that's actually flat-not-declining at D30. Beta launch H2 2026 → first real data Q4 2026 / Q1 2027 → pre-seed window opens Jan-March 2027.

7. **Y Combinator is a tax, not a sacrament.** YC is the right answer for unknown founders without warm intros. The 7% on $500K is expensive relative to Neo ($750K uncapped, ~2% effective) or SPC ($1M for ~7% but with formation-stage flexibility). For a founder who can warm-intro into a16z speedrun or Soma + Dorm Room Fund + angels, YC is overpriced. Decide based on Kenneth's actual network, not the prestige reflex.

---

## Structured data

```json
{
  "rounds": [
    {"company": "Character.ai", "round": "Series A", "amount_usd": 150000000, "lead": "Andreessen Horowitz", "participants": ["a16z"], "valuation_post_usd": 1000000000, "date": "2023-03-23", "terms": "Followed by 2024 Google licensing deal at ~$2.7B; valuation has since reset to ~$1B as of 2025 amid sale/funding exploration", "dilution_pct": 15},
    {"company": "MiniMax (parent of Talkie)", "round": "Series B extension", "amount_usd": 300000000, "lead": "Shanghai STVC Group (state-affiliated)", "participants": ["Shanghai STVC Group"], "valuation_post_usd": 4000000000, "date": "2025-07-01", "terms": "State-affiliated lead; company reportedly burning ~$10 per $1 of revenue", "dilution_pct": 7.5},
    {"company": "Friend", "round": "Pre-seed", "amount_usd": 2500000, "lead": "Caffeinated Capital (Raymond Tonsing)", "participants": ["Cory Levy (Z Fellows)", "Aravind Srinivas (Perplexity)", "Anatoly Yakovenko (Solana)", "Raj Gokal (Solana)", "Austin Rief", "Jordan Singer", "Logan Kilpatrick"], "valuation_post_usd": 50000000, "date": "2024-07-30", "terms": "SAFE; followed by extension to $8.5M total by Jan 2025", "dilution_pct": 5},
    {"company": "Replika (Luka)", "round": "Multiple rounds (cumulative)", "amount_usd": 11000000, "lead": "Various", "participants": ["Trifork (recent, 2025)"], "valuation_post_usd": null, "date": "2025-11-01", "terms": "Cumulative across 4 rounds, 10 investors; modest by AI-companion standards", "dilution_pct": null}
  ],
  "investor_moves": [
    {"investor": "Michael Mignano", "action": "left Lightspeed to join USV as GP for consumer AI", "company": "USV", "date": "2025-Q4"},
    {"investor": "Lightspeed", "action": "closed >$9B across new funds; realigned consumer team to AI-native (media/health/financial services/gaming)", "company": "Lightspeed Venture Partners", "date": "2025-12-15"},
    {"investor": "Elad Gil", "action": "closed third fund >$1B; explicit consumer AI exposure (Character.ai, Perplexity, Decagon)", "company": "Elad Gil Capital", "date": "2025"},
    {"investor": "Thiel Foundation", "action": "doubled Thiel Fellowship grant to $250K per fellow", "company": "Thiel Foundation", "date": "2026-04-20"}
  ],
  "category_benchmarks": {
    "median_seed_post_money_usd": 24000000,
    "median_seed_round_size_usd": 3100000,
    "ai_premium_vs_market": 1.3,
    "consumer_ai_pre_money_median_usd": 10500000,
    "median_seed_dilution_pct": 19,
    "median_series_a_post_money_ai_usd": 51900000,
    "founder_ownership_post_seed_pct": 56,
    "founder_ownership_post_series_a_pct": 36,
    "founder_ownership_post_series_b_pct": 23,
    "share_capital_in_100m_plus_rounds_2026_pct": 40,
    "share_q2_2025_rounds_1x_liq_pref_pct": 98,
    "share_q2_2025_rounds_non_participating_pct": 95,
    "share_2025_safes_with_cap_no_discount_pct": 72
  },
  "student_founder_programs": [
    {"program": "Z Fellows", "check_usd": 10000, "cap_usd": 1000000000, "equity_pct": 0.001, "format": "1-week sabbatical, optional equity", "best_for": "Idea-stage exploration"},
    {"program": "Soma Fellowship", "check_usd": 100000, "cap_usd": null, "equity_pct": 0, "format": "Uncapped SAFE, remote", "best_for": "Student/early-20s founders"},
    {"program": "Dorm Room Fund", "check_usd_low": 90000, "check_usd_high": 250000, "cap_usd": null, "equity_pct": 0, "format": "Uncapped SAFE", "best_for": "U.S. university + recent alumni"},
    {"program": "Contrary Capital", "check_usd_low": 25000, "check_usd_high": 2000000, "format": "Flexible, post-graduation focus"},
    {"program": "Thiel Fellowship", "check_usd": 250000, "cap_usd": null, "equity_pct": 0, "format": "Grant, no equity", "best_for": "Drop-out founders (requires leaving school)", "note": "Doubled from $100K in 2026"},
    {"program": "Neo", "check_usd": 750000, "cap_usd": null, "equity_pct_low": 0.75, "equity_pct_high": 5, "format": "Uncapped SAFE, cohort accelerator"},
    {"program": "South Park Commons", "check_usd": 1000000, "equity_pct": 7, "format": "$400K for 7% + $600K follow-on guarantee", "best_for": "Pre-formation"},
    {"program": "Y Combinator", "check_usd": 500000, "equity_pct": 7, "format": "$125K post-money SAFE @ 7% + $375K uncapped MFN", "best_for": "Generalist, no warm intros"}
  ],
  "terms_to_refuse_on_sight": [
    "Participating preferred stock",
    ">1x liquidation preference",
    "Full ratchet anti-dilution",
    "Pre-money option pool >15% without justified hiring plan",
    "MFN granted to small angels via side letter",
    "Super pro-rata rights (>100% pro-rata)",
    "Board control before Series A",
    "Investor veto on key hires before Series A",
    "Drag-along that triggers below 1x return"
  ]
}
```

---

## Implications for Alt. Ego

**Threat:**
- Character.ai's down-round means the "Character but for [X]" pitch is harder to land than 18 months ago. Differentiation needs to be on retention mechanics or wedge, not just persona quality.
- a16z, Lightspeed, USV all just reorganized around this category — the right firms are paying attention, but they're also seeing more deals than ever. Wedge clarity matters more than ever.
- Talkie's MAU growth without unit-economic discipline is the cautionary tale every investor pattern-matches against. Alt. Ego needs a credible monetization story baked into the wedge, not bolted on at Series A.

**Fundraising:**
- **Don't raise pre-seed in 2026.** Use 2026 to ship beta, capture engagement data, and accumulate non-dilutive student-founder capital. Z Fellows ($10K at $1B cap) is a no-brainer apply-now move. Soma Fellowship ($100K uncapped, 0% effective) and Dorm Room Fund ($90-250K uncapped) are the next layer. Combined: up to ~$440K with effectively zero priced-round dilution by the time the real pre-seed opens.
- **Real pre-seed window: Q1 2027.** Beta launch H2 2026, 30-60 days of retention data, then go out warm.
- **Target pre-seed: $1.5-2.5M at $10-12M post-money.** That's ~17-20% dilution — at the bottom of market because consumer apps trade below the AI mean. Don't try to price like a vertical AI infra deal; you won't get it and the attempt signals naivety.
- **Lead candidates by warmth (not size):** a16z speedrun (consumer accelerator, persona-curious), BoxGroup, Lerer Hippeau, Founder Collective, Caffeinated Capital, Soma graduating to lead. Solo capitalists worth pursuing: Naval (via AngelList scout chain), Cory Levy (if Z Fellows hits), Sahil Lavingia.
- **Decline by default:** participating preferred, >1x liquidation pref, full-ratchet anti-dilution, pre-money pool >15%, MFN on side letters to small angels.
- **Cap-table discipline:** model every SAFE against the full SAFE stack at conversion before signing. The single mistake first-time founders make is signing SAFE #2 without re-running the math on SAFE #1's conversion. Use Carta or a spreadsheet — do it before signing, not after.

**Product:**
- The retention curve IS the pitch. Build instrumentation for D1/D7/D30, session length, sessions/day, and a clean view of organic vs paid acquisition from day one of beta. If beta doesn't show D30 > 30%, fix the product, don't raise.
- Cohort the engagement data. "30% D30 across all users" is fine; "55% D30 for users who completed the persona-setup flow" is a pitch.
- Borrow from Talkie/Character on session-length depth; reject Talkie's monetization shape (model usage burns gross margin). Bake monetization into the wedge — gamified self-dev should monetize like Duolingo (subscription + cosmetic + streak-driven), not like Character.ai (per-message inference burn).
- Friend is the negative case study for "viral founder energy without product execution." Build to ship, not to meme.

---

## Where I'm uncertain
- **Kenneth's exact age and minor status.** College freshman could be 17, 18, or 19. If 17, the Clerky and SAFE-signing angles get genuinely complex; Delaware permits minors to serve as officers but state-of-residence contract law varies. If 18+, ignore the minor issue.
- **Whether Auctus revenue history matters to consumer AI VCs.** Operator credibility helps with some funds (BoxGroup, Founder Collective) and is invisible to others (a16z consumer). Worth testing in conversations, not worth optimizing around.
- **Whether Alt. Ego is positioned as gaming, social, productivity, or self-dev** changes the right fund mix significantly. a16z Games Fund One vs a16z consumer vs Lerer Hippeau vs a YC consumer cohort lead to different decks, different valuations, different comparables. This needs a positioning decision before fundraise prep.
- **The 2026 market direction.** Q1 2026 PitchBook data is up; if the broader correction in late-stage tech filters down to consumer AI seed in H2 2026, the $10-11M consumer pre-money median could compress further. Mark for re-check at start of Q4 2026.

## Next pass
1. **Build a target investor list** — 15-20 named partners (not firms), with their last 3 relevant investments, mutual connections, and warm-intro path. Bugatti can do this as a follow-up brief.
2. **Cap-table modeling exercise** — run the Alt. Ego cap table through: Z Fellows + Soma + Dorm Room Fund + $2M pre-seed at $12M post → Series A at $40M post-money. Show founder ownership at each step. Decision-quality output.
3. **Term-sheet checklist** — pull a clean NVCA model term sheet and annotate every clause Kenneth must read line-by-line. Pair with one or two predatory term sheets from public sources for contrast.
4. **Verify Pitchwise consumer AI median pre-money $10-11M** — single-source claim, needs second corroboration before Kenneth uses it in conversations.

---

## Sources

Accessed 2026-05-20. Tiers: **primary** (company posts, fund posts, founder statements), **trade** (industry press), **scraped** (third-party aggregator data).

1. **Carta — State of Seed Q4 2025 / Winter 2025 + State of Pre-Seed 2025 in Review.** https://carta.com/data/record-setting-valuations/ ; https://carta.com/data/state-of-pre-seed-2025/ ; https://carta.com/data/resources/state-of-seed-2025/ — Primary source for seed median post-money ($24M), seed round size ($3.1M), dilution %, AI premium. Tier: **primary** (Carta is the cap-table platform, data is from actual rounds).
2. **a16z — State of Consumer AI 2025.** https://a16z.com/state-of-consumer-ai-2025-product-hits-misses-and-whats-next/ ; https://www.a16z.news/p/state-of-consumer-ai-2025 — Primary source for Grok/ChatGPT/Meta AI engagement numbers, category thesis, white-space framing. Tier: **primary**.
3. **a16z speedrun — Carta seed report summary.** https://speedrun.substack.com/p/8-takeaways-from-cartas-state-of — Investor-side commentary on Carta data; useful for triangulation on consumer ($10-11M) vs AI mean. Tier: **primary** (a16z) + **scraped** (Carta data).
4. **PitchBook Q1 2026 / NVCA Venture Monitor.** https://pitchbook.com/news/reports/q1-2026-pitchbook-analyst-note-vc-investment-in-consumer-ai ; https://nvca.org/wp-content/uploads/2026/04/Q1-2026-PitchBook-NVCA-Venture-Monitor.pdf — Source for AI Series A median ($51.9M) and capital concentration (40%+ in mega-rounds). Tier: **primary**.
5. **TechCrunch — Character.AI exploring sale or new funding.** https://www.pymnts.com/news/artificial-intelligence/2025/character-ai-explores-sale-or-new-funding-amid-rising-costs/ — Down-round trajectory and operating-cost pressure. Tier: **trade**.
6. **Sacra — Character.AI / MiniMax profiles.** https://sacra.com/c/character-ai/ ; https://sacra.com/c/minimax/ — Triangulation on valuation history and revenue. Tier: **trade**.
7. **Oreate AI Blog / Pandaily / CIW — MiniMax Series B extension at $4B.** https://www.oreateai.com/blog/the-ai-unicorn-behind-the-virtual-lover-app-talkie-minimaxs-journey-to-ipo-and-business-challenges/c153c4c539c15df1c84197b6298dae9b ; https://www.ciw.news/p/zhipu-ai-minimax-ipo — Talkie revenue split (35%), MAU growth, unit economics. Tier: **trade**.
8. **TechCrunch — Friend AI funding and category context.** https://techcrunch.com/2024/07/30/friend-is-an-ai-companion-backed-by-founders-of-solana-perplexity-and-zfellows/ ; https://techcrunch.com/2025/01/20/friend-delays-shipments-of-its-ai-companion-pendant/ — Round details, follow-on extension, founder narrative. Tier: **trade**.
9. **Y Combinator — Standard Deal documents.** https://www.ycombinator.com/deal ; https://www.ycombinator.com/documents — Primary source for YC SAFE structure ($125K @ 7% + $375K MFN-uncapped). Tier: **primary**.
10. **NVCA Model Term Sheet.** https://nvca.org/wp-content/uploads/2019/06/NVCA-Model-Term-Sheet-1.doc ; https://www.glencoyne.com/guides/us-term-sheet-nvca-standards — Standard term sheet baseline (1x non-participating default). Tier: **primary**.
11. **Pillar Legal / Glencoyne / MoFo on liquidation preference Q2 2025 prevalence.** https://www.pillarlegalpc.com/series-a-term-sheet-liquidation-preference/ ; https://scaleup.mofo.com/guidance/ask-a-mofo-common-provisions-in-venture-capital-term-sheets-liquidation-preference — 98% 1x, 95% non-participating. Tier: **trade**.
12. **Carta — Pre-money vs post-money SAFEs.** https://carta.com/learn/startups/fundraising/convertible-securities/pre-money-vs-post-money-safes/ — SAFE mechanics, dilution concentration. Tier: **primary**.
13. **CRV — SAFE Agreements for Startups 2026 Guide.** https://www.crv.com/content/safe-agreements-for-startups — Market structure for SAFEs in 2025-2026. Tier: **primary** (VC publication).
14. **SeedLegals — YC post-money SAFEs.** https://seedlegals.com/us/resources/yc-post-money-safes-avoiding-expensive-dilution-mistakes/ — SAFE-stack cautionary modeling. Tier: **trade**.
15. **Futureproof / Kruze Consulting — Stacked SAFE dilution.** https://www.runfutureproof.com/blog/safe-stack-multiple-safes-cap-table-dilution ; https://kruzeconsulting.com/blog/how-safe-notes-impact-dilution/ — Real-world stacked-SAFE worked examples. Tier: **trade**.
16. **Rebel Fund — Founder dilution benchmarks at seed 2025.** https://www.rebelfund.vc/blog-posts/founder-dilution-benchmarks-seed-2025-stay-under-18-percent — Industry benchmark for dilution at seed (~19%). Tier: **primary** (Rebel is a YC-focused fund publishing portfolio data).
17. **Venture Hacks — Option Pool Shuffle.** https://venturehacks.com/option-pool-shuffle ; https://kruzeconsulting.com/blog/option-pool-shuffle/ — Canonical reference on the pre-money option pool tactic. Tier: **trade**.
18. **TechCrunch / Z Fellows founder posts — Z Fellows program.** https://techcrunch.com/2020/12/29/zfellows-offers-10k-to-stop-what-youre-doing-for-a-week-and-work-on-a-side-project/ ; https://corylevy.com/ — $10K at $1B cap, 1-week structure. Tier: **trade** + **primary**.
19. **Soma Capital Fellowship.** https://programs.somacap.com/fellows ; https://superscout.co/program/soma-capital-fellowship — $100K uncapped, 0% equity. Tier: **primary**.
20. **Dorm Room Fund + Contrary Capital + Thiel Fellowship.** https://thielfellowship.org/ ; https://www.businesswire.com/news/home/20260420984007/en/Thiel-Foundation-Announces-2026-Class-of-Thiel-Fellows ; https://www.peony.ink/blog/startup-accelerators-san-francisco — Check sizes and structure for each. Tier: **primary** + **trade**.
21. **Peony / Techbuzz — Neo and South Park Commons terms.** https://www.peony.ink/blog/startup-accelerators-san-francisco ; https://www.techbuzz.ai/articles/neo-disrupts-accelerators-with-750k-uncapped-safe-terms ; https://www.vcsheet.com/fund/south-park-commons — Neo $750K uncapped, SPC $400K for 7% + $600K follow-on. Tier: **trade**.
22. **Lightspeed $9B close + AI-native consumer realignment.** https://www.businesswire.com/news/home/20251215319417/en/Lightspeed-Closes-Over-$9B-in-New-Funds-Aimed-at-Backing-Category-Definers-Worldwide ; https://lsvp.com/stories/consumer-building-blocks-in-the-age-of-ai/ — Fund close, thesis publication. Tier: **primary**.
23. **USV / Mignano hire.** https://www.msn.com/en-us/money/other/lightspeed-s-mignano-joins-union-square-ventures-to-make-ai-bets/ar-AA20RpBY — Mignano joins USV as GP for consumer AI. Tier: **trade**.
24. **The Information / Yahoo Finance — Elad Gil third fund.** https://finance.yahoo.com/news/exclusive-prominent-solo-vc-elad-060000502.html ; https://pitchbook.com/news/articles/exclusive-prominent-solo-vc-elad-gil-raises-1b-for-3rd-fund — $1B third fund, AI portfolio. Tier: **trade**.
25. **Lerer Hippeau / Tracxn portfolio data.** https://www.lererhippeau.com/portfolio ; https://tracxn.com/d/venture-capital/lerer-hippeau/__2XS7OxXcw0XAvncPVgCQaxGJMiMFmfSj8TuRZjWSngM — 2025 investment count, average check size, consumer AI exposure. Tier: **primary** + **scraped**.
26. **Hustle Fund Angel Squad.** https://www.hustlefund.vc/squad ; https://www.hustlefund.vc/post/angel-squad-syndicate-investing-explained-how-angel-communities-pool-1k--100k-checks — Angel syndicate mechanics, SPV structure, minimum checks. Tier: **primary**.
27. **arcade.dev / a16z — Consumer AI retention benchmarks.** https://www.arcade.dev/blog/user-retention-in-ai-platforms-metrics/ ; https://a16z.com/do-you-have-lightning-in-a-bottle-how-to-benchmark-your-social-app/ — D30 retention bar, DAU/MAU benchmarks for top consumer AI. Tier: **trade** + **primary**.
28. **Hacker News + Founders Law — Minor incorporating Delaware C-Corp.** https://news.ycombinator.com/item?id=45714043 ; https://www.founderslaw.com/insights/delaware-c-corporations-the-first-choice-for-founders-and-investors — Delaware permits minor officers; state-of-residence contract law matters. Tier: **trade**.

### Triangulation notes

- **Median seed post-money $24M (Q4 2025):** Triangulated across Carta (primary data), a16z speedrun (independent commentary on same data), PitchBook (separate dataset confirming AI premium). Convergent.
- **Consumer AI sub-segment ~$10-11M pre-money:** Single source (Pitchwise summary citing Carta breakouts) — flagged for re-verification.
- **1x non-participating dominance (98%):** Triangulated across Pillar Legal, MoFo ScaleUp, Glencoyne — all referencing NVCA + Carta term-sheet data. Convergent.
- **Character.ai valuation reset $2.5B → $1B:** Triangulated across PYMNTS, Sacra, CB Insights, Crunchbase. Convergent on direction; exact current valuation varies between $1B (recent) and $2.5B (peak) depending on date of source.
- **MiniMax Series B extension $300M at $4B post:** Sacra + PitchBook + Wikipedia + CIW + Pandaily. Convergent.
- **Z Fellows $10K at $1B cap:** TechCrunch (2020 original), founder's own posts (Cory Levy), V1Network interview. Convergent.
- **Soma Fellowship $100K uncapped:** Soma's own program page + Superscout independent review. Convergent.
