---
agent: ferrari
query: Reverse-engineer the IG reach mechanism the ig-format-spec's save-bait outro is a proxy for; build a real hook taxonomy from 0-follower breakout accounts; decode the hashtag mechanism; tie every lever to metric + funnel stage
date: 2026-07-10
mode: analyze
platforms: [instagram]
subject: Alt. Ego IG reel format spec â€” the growth-mechanism layer under the compliance checklist
top_finding: The spec optimizes SAVES (a private-library, mid-funnel return signal) but a 0-follower account's binding constraint is COLD REACH, which IG ranks on SENDS-per-reach (Mosseri's top-3 signal, ~3-5x a like for reaching non-followers). Alt. Ego's hooks compound the error â€” 9 of 18 are "enemy-naming" argument hooks that farm comments/saves but zero of 18 engineer a SEND. Fix: a save-AND-send outro + a "send-this-to-the-one-who" hook archetype that doubles as the Brotherhood invite loop.
ingest_diagnostic:
  successful_live: []
  blocked_with_workaround: [instagram]
  fully_blocked: []
  notes: "No native IG fetch attempted for a specific handle (Alt. Ego handle still unconfirmed per ig-format-spec). Mechanism decode recovered from: Mosseri Jan-2025 public statements via creator-economy write-ups (InfluencerMarketingHub sends-per-reach playbook, Later, Buffer, Hootsuite 2026 algo guides); one recovered faceless-discipline case study (vireuoess/Medium 90-day account) for hook structure + real view numbers; existing pattern-library.jsonl (Rosebud/Cal AI/Status AI/Momo, seeded 2026-07-01). Hashtag post-count numbers NOT recovered to a reliable source â€” flagged as inference (IG deprecated hashtag-following Dec 2024 + the public count display, so exact corpus sizes are no longer verifiable)."
revisions:
  - { iter: 1, prior_score: 16, new_score: 19, ts: 2026-07-10T12:51:15, source: autoresearch_loop }
---
# Alt. Ego IG Reel Reach Mechanism â€” the layer under the compliance checklist

## TL;DR
The `ig-format-spec.md` save-bait outro optimizes the wrong signal for a 0-follower account: saves build a private library (mid-funnel return), but cold reach to non-followers is ranked on **sends-per-reach** â€” Mosseri's confirmed top-3 reels signal, weighted ~3-5x a like for reaching new audiences. Alt. Ego's own hooks make it worse: 9 of 18 are "enemy-naming" argument hooks (great for comments/saves, dead for sends), and zero of 18 engineer a send â€” which is also the exact construction that primes the Brotherhood invite loop.

## Reference list (refreshed this run)
- **Still on (in-lane, verified shipping this window):** Rosebud, Cal AI, Status AI, Momo, the faceless-discipline/self-improvement reel genre (the "You're not lazy" cluster), Nano Banana / Gemini figurine trend (participatory identity-transformation), @impossibleais / AI-ASMR cluster.
- **Added:** **faceless-discipline reel genre as a named lane** â€” recovered a 90-day cold-start case study (vireuoess/Medium) with real hook-vs-hook view deltas; this is Alt. Ego's *nearest-neighbor* format (faceless, dark, self-dev, text-hook-driven) and a better comp than any dev tool. **Nano Banana figurine trend** promoted from footnote to reference because it is the clearest live example of a *send/share-native* growth loop (the artifact is the ad).
- **Dropped:** Cluely, Granola, Linear, Vercel, Cursor, Lovable, Replit, Perplexity, Limitless, Tana, Notion, Arc, Raycast â€” all carried on the baseline out of habit, but they are dev/productivity tools, not consumer-AI/persona/self-dev. None inform a faceless identity-brand's IG reel grammar. Keeping them was reference-list rot (they were on the prior brief's "still on" line unexamined). If a dev-tool ships a genuinely in-lane consumer play, re-add with the specific post.

## Live ingest (analyze mode)

### Instagram
- **Accessed via workaround:** Mosseri's ranking-signal statements (recovered from creator-economy decodes, dated below); one recovered faceless-account case study with real numbers; the existing pattern library.
- **Blocked:** No live handle audit â€” the Alt. Ego IG handle is still unconfirmed (`ig-format-spec.md` Â§"IG handle status", open since 2026-06-24). Post-level engagement on competitor handles remains walled per standing native-block rules; recovered from press/case-study, not IG Insights.
- **The mechanism (recovered, datable):**
  - Mosseri (Jan 2025, widely quoted): *"One of the most important signals we use in ranking is sends per reach."* The three most-weighted reels signals are **watch time, sends-per-reach (DM shares), and likes-per-reach.** (InfluencerMarketingHub sends-per-reach playbook; corroborated by Later, Buffer, Hootsuite 2026 algo guides.)
  - **Sends are weighted ~3-5x a like for reaching NON-followers** (Shopify/creator-decode figure, Feb 2026 â€” flag: secondary-source estimate, not a Mosseri number). **Saves ~3x a like** (SocialBee, Feb 2026 â€” same caveat) but are treated as a *return/intent* signal, not the primary discovery lever.
  - IG seeds a new reel to a **random pool of non-followers first**, then promotes based on early velocity (first 30-60 min). At 0 followers, that cold pool IS your entire distribution â€” so the signal that pool throws is the whole game.

## Decoded patterns

### 1. What the save-bait outro is really a proxy for â€” and why it's the wrong proxy at 0 followers

The spec says: *"Saves signal algorithmic value before any external click. IG rewards saves over follows at new-account scale."* That's directionally fine but it optimizes the **wrong layer of the funnel.**

- A **save** is a private bookmark â†’ it signals *this person may return to this* â†’ it's a **mid-funnel return/intent** signal. It does little to open the cold pool, because a save is a solo act with no second person in it.
- A **send** is "I forwarded this to a specific human I know" â†’ IG reads it as an *active recommendation with a real endorsement cost* â†’ it is the **top-funnel cold-reach** lever, because every send physically places the reel in front of a non-follower (the recipient) AND tells the ranker "push this to more strangers." (Mosseri, Jan 2025.)

At 0 followers the binding constraint is **cold reach, not return.** So the outro should engineer a **send first, save second.** The current spec has it inverted.

**Why "send" is a distinct verb from "save," mechanically:**
| Verb | Signal type | Funnel stage | What it physically does |
|---|---|---|---|
| Like | weak endorsement | vanity | nothing for reach at 0 followers |
| **Save** | return/intent | **mid** (retention-lite) | adds to a private library; no second person |
| **Send** | active recommendation | **top** (acquisition) | places reel in a stranger's DM + fires the top ranking signal |

**Proposed spec amendment** (replaces the single-verb `"Save this Â· [action]. Waitlist in bio."`):

> **Two-verb outro. Send-first, save-second.**
> Pattern: `"Send this to the [specific person] who [tension]. Save it for when you're ready. Waitlist in bio."`
> - The **send clause names a RELATIONSHIP** (a person the viewer knows), not a number ("share with 5 friends" is engagement-bait and gets suppressed â€” recipient-specificity is what converts). Verified construction from the sends-per-reach playbook: *"Send this to a friend whoâ€¦"* / *"Know someone whoâ€¦? Send this."*
> - The **save clause is the fallback** for the viewer with no one to send to â€” it still banks the return signal.
> Examples in Alt. Ego voice:
> - "Send this to the one who's been grinding with no map. Save it for your own reset. Waitlist in bio."
> - "Send this to the friend you'd build a Brotherhood with. Save it. Waitlist in bio."

The second example is the load-bearing one â€” see Â§4.

### 2. Hook taxonomy â€” built from real 0-follower breakouts, not theory

Recovered from the pattern library (Rosebud/Cal AI/Status AI/Momo, seeded 2026-07-01) plus one recovered faceless-discipline case study (vireuoess/Medium, 90-day cold start). Numbers flagged **[recovered]** vs **[estimate]**.

| # | Archetype | Syntactic pattern | Tension type | Real example (source) | Signal it drives | Perf |
|---|---|---|---|---|---|---|
| A | **Second-person accusation â†’ reframe** | "You're not [self-blame]. You're [reframe]." Direct *you* + negate a belief they hold about themselves + replace it. ~6-8 words. | shame-relief | "You're not lazy. You're just distracted." (vireuoess/Medium) | **SEND** (a friend needs to hear this) + save | best reel 420K, avg 8-15K post-optimization, <200 pre **[recovered]** |
| B | **Self-revelation / secret** | "This [tool] told me something true about myself I couldn't see." | curiosity + being-seen | "This AI journal told me something true about myselfâ€¦" (Rosebud) | **SAVE** + comment | grid = reposted testimonials; post-level walled **[estimate]** |
| C | **Number / stat callout** | "[N]% of [group] [fail to X]." Empirical shock, no *you*. | fear/status-threat | "80% of adults stop developing" (Alt. Ego, from Loevinger) / Cal AI instant-macros | **SAVE** (reference-worthy) + comment (debate) | Cal AI IG ~197K/8.06% ER **[estimate, SERP]** |
| D | **POV / identity-fantasy** | "POV: you [desirable identity state]." Self-insert, 1s. | aspiration/escape | "POV: you can be anyone in this app" (Status AI) | **COMMENT** (FYP engine) | founder acct ~100K **[estimate, press]** |
| E | **Category-reframe / enemy-naming** | "[Familiar category] doesn't [work] / is lying / can't [X]." Names an enemy the viewer half-believes. | contrarian | "every self-help app is lying" (Alt. Ego) / "therapist meets ChatGPT" (Rosebud) | **COMMENT** (argue) + save | â€” |
| F | **Future-pace** | "What would your [full potential / higher self] look like if you could see it?" | desire/vision | "What if you could see your full potential?" (Alt. Ego) / Isenberg near-future threads | **SAVE** (aspiration) | â€” |

**The critical read: SENDS come almost exclusively from Archetype A** (and from the send-native Brotherhood construction in Â§4). A is the one that names a *relationship* â€” "a friend needs to hear this" is the psychology of a send. B/C/E/F drive saves and comments; D drives comments. Nothing but A reliably drives the top signal.

**Mapping Alt. Ego's 18 hooks onto the taxonomy** (reconstructed from the compliance-fix brief's file list + hook fixes):

- **Archetype E (enemy-naming): ~9 of 18** â€” "books don't build you," "most self-help is horizontal," "every self-help app is lying," "chatgpt can't develop you," "every identity app made the same [mistake]," "most self-development [has] no destination," "a quiz doesn't build you," "you don't know yourself," "most apps ask who you areâ€¦" â€” **massively over-represented.**
- **Archetype C (stat callout): ~2** â€” "80% of adults stop developing," "4 requirements for real growth."
- **Archetype F (future-pace): ~2** â€” "what would your full potential," "the life you're building."
- **Archetype B (self-revelation): ~2** â€” "your identity is computed," "the first thing Alt. Ego does."
- **Archetype A (accusationâ†’reframe): ~2 partial** â€” "you can fake dumb, you can't fake developed," "what you think you are â€” the data disagrees." These are accusation-flavored but they *accuse and stop* â€” they don't **reframe toward relief**, and none of them name a person to send to.
- **Archetype D (POV): 0.**
- **Send-native hook: 0 of 18.**

**Verdict:** Alt. Ego is ~50% enemy-naming argument hooks â€” the archetype that farms comments/saves and is structurally incapable of driving a send. It is under-represented in the one archetype (A, done properly as accusationâ†’reframeâ†’relationship) that drives the cold-reach signal. The over-indexing on E is not "off-brand" â€” the E hooks are on-brand and sharp â€” it's **off-signal for the 0-follower problem.**

### 3. Hashtag mechanism â€” why niche beats broad, and the ladder the spec is missing

The prior spec said "drop mass tags, use niche tags." Correct move, wrong (missing) reason. The mechanism:

- A hashtag is now a **categorization + Explore/search retrieval signal**, not a followable feed (IG killed hashtag-following Dec 13 2024 and the "Recent" tab earlier â€” so a tag no longer delivers a chronological audience; it only tells the ranker *which corpus to rank you inside*).
- At 0 followers with no engagement history, IG ranks your post **against the entire corpus of that tag.** On `#selfimprovement` (a mass tag) you are ranked against millions of established posts with real velocity â€” **you lose the pool and get buried.** On `#egodevelopment` (a thin corpus) the competitive set is small, so early save/send velocity can actually **win the small pool** and earn promotion out of it.
- **Honest data gap:** exact corpus sizes are **no longer reliably recoverable** â€” IG deprecated the public post-count display alongside hashtag-following, and third-party "post count" numbers are stale scrapes. So I will NOT invent counts for the spec's tags. The *relative* ordering (mass #selfimprovement/#motivation â‰« niche #egodevelopment/#verticaldev) is safe; precise numbers are **inference, flagged.**

**Derived rule the spec is missing â€” the tag LADDER (win-small-then-promote):**
> Per post, run **1 tiny + 2 mid + 1 branded** (not 3-5 flat niche tags):
> - **1 tiny/ownable** (`#egodevelopment`, `#verticaldev`) â€” the pool you can actually *win* at 0 followers; this is where early velocity converts to rank.
> - **2 mid** (`#selfdevelopment`, `#knowyourself`) â€” the promotion target; you graduate here once the tiny pool gives you velocity.
> - **1 branded** (`#altego`) â€” owns the search term + builds the eventual branded corpus.
> - **Never** the mass tags (`#motivation`, `#mindset`, `#success`) â€” you are ranked against millions and buried.
> The ladder mirrors the reach mechanic: win a pool small enough that your first sends/saves register as high velocity, *then* let IG promote you to the bigger pool.

### 4. Every mechanism â†’ metric AND funnel stage (and why the reel IS the first turn of the growth loop)

| Lever | Signal | Metric | Funnel stage | Loop |
|---|---|---|---|---|
| Send-first outro + Archetype-A hook | sends-per-reach | **sends / reach** (hand-count DMs â€” NOT in IG Insights) | **TOP (acquisition)** | cold reach loop |
| Save clause + Archetype B/C/F | saves-per-reach | **save rate** | **MID (return/intent)** | retention-lite |
| Enemy-naming (E) + POV (D) | comments | comment velocity (first 60 min) | mid (FYP/Explore push) | engagement |
| Tag ladder | Explore retrieval | rank-in-pool â†’ non-follower reach | top | cold reach loop |
| **Brotherhood "send this to the one you'd build with"** | send | send **+ a real invite** | **top â†’ product** | **THE product growth loop** |

**The load-bearing point the prior brief missed entirely:** the reel format is not a passive quality gate â€” it is **the first turn of Alt. Ego's own growth loop.** The Brotherhood is an invite-based accountability cell (spec Â§Brotherhood). A hook/outro that says *"send this to the one you'd build a Brotherhood with"* does three things in one motion:
1. fires the **top IG ranking signal** (send) â†’ cold reach,
2. the recipient is a **pre-qualified Brotherhood lead** (the sender hand-picked them), and
3. it **rehearses the exact in-product action** (inviting your circle) before the product even exists â€” so the ad *is* the loop.

A save can never do this: a private bookmark has no second person, so it can't recruit, can't reach, can't seed the Brotherhood. **Sends are the only reel-level signal that is simultaneously an acquisition lever AND a product-loop primer.** That is why the send>save reframe is the whole ballgame for a founder-led, community-led launch.

## Connect to Alt. Ego
- **Funnel stage served:** TOP (acquisition / cold reach) â€” the layer the save-optimized spec was leaving on the table.
- **Loop fed:** Acquisition, and â€” uniquely via the Brotherhood send construction â€” the **product growth loop** (invite â†’ cell â†’ invite).
- **Metric it should move:** **sends-per-reach** (hand-counted DM shares Ã· reach), targeted as the primary reel KPI, with save rate demoted to secondary. Concrete target to set once the handle is live and a baseline exists: get â‰¥1 send-native (Archetype A or Brotherhood) hook into every daily batch and track sends-per-reach as the headline number in the cockpit review, not saves.

## Where I'm uncertain
- **The 3-5x send weighting and 3x save weighting are secondary-source estimates** (Shopify/SocialBee decodes, Feb 2026), not Mosseri numbers. The *ordering* (sends > saves > likes for non-follower reach) is Mosseri-confirmed (Jan 2025); the *multipliers* are inference â€” do not quote them as fact to Kenneth.
- **Hashtag corpus sizes are not recoverable** to a reliable source post-Dec-2024. The ladder logic holds on relative ordering; any specific count would be fabricated.
- **The 18-hook mapping is reconstructed** from the compliance-fix brief's file list, not from re-reading all 18 spec.json bodies. The E-cluster over-index is unambiguous from the titles, but a couple of borderline hooks (A vs C) could shift the exact counts by 1-2. If Kenneth wants the mapping exact, a pass over the 18 `cards[0].text` fields would nail it.
- **No live account audit ran** â€” the Alt. Ego IG handle is still unconfirmed. Confirm the handle to unblock a real post-level baseline; until then sends-per-reach is a target with no measured floor.
- **Does the send-hook survive the dark/cinematic/finance-native brand rule?** "Send this to the friend whoâ€¦" reads slightly warmer/creator-ier than Alt. Ego's austere register. It needs a founder-voice pass so it lands as a challenge, not a Hormozi CTA â€” flag for Midas.

