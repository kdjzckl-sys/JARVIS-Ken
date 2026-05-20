---
agent: ferrari
query: "Decode Cluely's cross-platform consumer-AI marketing motion (IG, TikTok, YouTube, X, Reddit). Live-ingest test of the new framework."
date: 2026-05-20
mode: analyze
platforms: [instagram, tiktok, youtube, x, reddit]
subject: cluely
top_finding: "Cluely is a clipper-led, founder-amplified UGC factory — not a brand channel. ~365K on IG (the loudest channel), ~114K on TikTok, ~162K on Roy's X. The asset is 700+ paid editors and ~50 creator-interns shipping ~200 videos/day across a swarm of accounts; the official handles are downstream of that swarm. Controversy is the hook engine, the founder is the persona, and the company is the punchline."
status: partial-ingest
ingest_diagnostic:
  successful_live: []
  blocked_with_workaround: [instagram, tiktok, youtube, x]
  fully_blocked: [reddit]
  notes: "All five native platform URLs returned login walls or 402/503 to WebFetch. Recovered via third-party analytics (socialpruf), case-study writeups (viral.app, startupspells, cotrugli, growingviral), Wikipedia, and WebSearch result-snippet scraping. Archive.org also blocked. Anything platform-specific in this brief is triangulated from those sources, not direct page reads — flagged inline."
---

# Cluely — Cross-Platform Decode

## TL;DR
Cluely is not running a marketing channel — it's running a paid clipper swarm (~700 editors, ~50 creator-interns, ~200 videos/day) that floods TikTok and Reels from disposable accounts, and the official @cluely handles are just the receipts. The hook engine is controversy ("cheat on everything"); the loop is volume + outrage + founder-as-character. Alt. Ego should steal the founder-as-character layer and the "ship 50 ideas, kill 47" tolerance for noise — but not the controversy substrate, because Alt. Ego sells identity-building, and identity buyers do not buy from a founder who is the joke.

---

## Live-ingest diagnostic (the real point of this run)

This was the first test of the new framework against live consumer-social URLs. Score honestly:

| Platform | Direct WebFetch | Mirror/Workaround | Net result |
|---|---|---|---|
| Instagram (@cluely) | BLOCKED (login wall, no body) | socialpruf.com analytics page worked | Got real numbers via third-party scraper |
| TikTok (@cluely) | BLOCKED (returns only "Make Your Day" header) | discover page also blocked | Numbers only via WebSearch snippet |
| YouTube (@cluely) | BLOCKED (returns footer only) | @trycluely is the real handle, also blocked | No real channel data |
| X (@cluely, @im_roy_lee) | BLOCKED (HTTP 402) | nitter.net 503, xcancel.com 503 | No real timeline data |
| Reddit | BLOCKED ("unable to fetch from reddit.com") | site:reddit.com search returned 0 hits | Nothing |
| archive.org snapshots | BLOCKED ("unable to fetch") | n/a | Nothing |

**Reality check for the spec:** WebFetch is effectively useless against consumer social platforms in their logged-out states. Every one of the five target platforms hit a wall. The framework needs to assume this and lean on (a) third-party analytics scrapers (socialpruf, socialblade, viral.app), (b) WebSearch result snippets which sometimes leak counts and titles, (c) case-study journalism, and (d) the wiki's own clipping pipeline (Kenneth's Web Clipper, since it runs from his authenticated browser). For deep platform-native decode — captions, comments, exact cadence — Kenneth needs to clip into `queue/clippings/` himself, or Ferrari needs a screenshot input. Don't pretend otherwise.

**One platform Ferrari can probably live-ingest reliably:** the company's own marketing blog (cluely.com/blog/virality worked, 404 on one URL but the other resolved). Founder-written first-person mechanism docs are gold and they're not behind login walls.

---

## Reference list refresh (90-day shipping check)

Triangulated from search + writeups, not direct visits. Confidence: medium.

**Still shipping breakout content:**
- **Cluely** — peak motion, still scaling clipper program
- **Granola** — quieter on social but raised $125M Series C at $1.5B in Mar 2026; their motion is product-led + B2B distribution, low IG signal
- **Linear, Vercel, Cursor** — still cited as the "AI builder stack" reference; low-cadence, high-craft posting, Linear in particular continues to be the design-led baseline
- **Lovable** — Elena Verna is publicly running their growth; creator-empowerment posture is on-strategy and on-record
- **Perplexity, Replit** — both publishing actively, Replit leaning into vibe-coding narrative
- **Raycast** — still active on IG (@raycastapp confirmed), promo-code posting

**Gone quiet / dropped:**
- **AirChat — DROP.** Confirmed shut down (Dr. Lancaster tweet, Nov 2025). Remove from reference list.
- **BeReal — KEEP as post-decline case study only.** Voodoo acquired June 2024, never recovered to peak; useful for "what dying consumer social looks like" but not for live patterns. Already framed this way in your reference list — no change.
- **Friend AI, Limitless, Tana** — no fresh signal in the search pass. Not necessarily dead, but they're not generating the case-study volume Cluely / Lovable / Perplexity are. Demote from "study daily" to "check quarterly."
- **Arc** — The Browser Company pivoted to Dia in 2025; Arc itself is in maintenance. Demote.

**Add to reference list:**
- **Lovable** — already there, but bump priority. Verna's stated playbook (creators-then-repurpose) is exactly the motion Alt. Ego should run.
- **TBPN** (mentioned in Cluely's own virality post as a same-day variance benchmark — 5K to 500K on identical content). Not a startup but a useful signal-noise calibration source.

---

## Analysis — what Cluely actually does

### The numbers (triangulated, May 2026)

| Surface | Followers | Source confidence |
|---|---|---|
| Instagram @cluely | ~365K (socialpruf says 375K, search snippet says 365K; 197K as of Feb 2026 → ~85% growth in 3mo) | High (socialpruf scraper) |
| Instagram @trycluely (secondary) | ~16K | Medium (search snippet) |
| Instagram @cluelysocial (Hiro To, social lead) | ~6.9K | Medium |
| TikTok @cluely | ~108-114K | Medium (search snippet inconsistent) |
| X @cluely | unknown, all mirrors blocked | None |
| X @im_roy_lee (founder, the louder account) | ~162-167K | High (search snippet) |
| YouTube @trycluely | unknown | None |
| Reddit | no official account confirmed; appears as discussion subject only | Low (couldn't fetch) |

**Cadence (IG, the only platform with real numbers):** 90 posts in 12 months = ~7-8/mo = roughly 2/week on the *flagship* account. Engagement rate 5.35%, average 103K likes/post, 3.57M impressions on top reel, 173M total impressions in 12mo, est. media value $5.85M.

**This is the critical iceberg:** the official account posts twice a week. The "5x/day across channels" claim in your original brief is the *swarm*, not the flagship. The flagship is curated. The volume is happening on 50+ creator-intern accounts and across paid clippers reposting at scale.

### Hook taxonomy (from case-study triangulation)

1. **Controversy as substrate** — "cheat on everything" was the original positioning. They removed cheating language from the website by June 2025 but kept the controversy energy in social. Stated rule (from startupspells): *if half the audience doesn't hate it, it's not viral enough.*
2. **Status-threat / regret hook** — "you're going to be replaced," "tech career regret," "AI vs humans"
3. **Fantasy matchup / absurd-bait** — "1 gorilla vs 100 men" style. Pure scroll-bait that has nothing to do with product.
4. **Stunt theater** — Roy's AI-scripted dinner date (Apr 2025), the post-event party that got police-disrupted (2,000 attendees). Manufactured spectacle, then film it.
5. **Founder-as-character** — Roy specifically separates "online persona (theatrical, polarizing)" from "offline identity (measured, private)." Stated by him.

### Format mix
- Short vertical video, ~15-30s, dominant
- Founder-POV reels (Roy talking to camera, hard cuts to product)
- Stunt documentation (the date, the party)
- UGC/clipper repurposing — same source video sliced into N variants

### Loop
**Acquisition loop:** controversy → algorithmic distribution → comments and quote-tweets (outrage and defense both push the post) → official account screenshots the controversy → loops back. Stated mechanism in Roy's own blog: "deserving content will inevitably go viral once it reaches a few thousand people."

**Volume engine, not creativity engine.** Stated philosophy from Roy's blog and the startupspells writeup:
- 50 creator-interns × 4 videos/day = 200 videos/day target
- 700 paid editors/clippers
- $1,000 per million views performance bonus
- Accounts treated as "delivery mechanisms, not long-term assets"
- "Viral sense gets you from 1→100, not 0→1" — they're amplifying things that already work, not creating from scratch

**Anti-loop / weakness:** one UGC video at 49M views generated <100 downloads. They know this. Roy's own post says viral content cannot substitute for product quality. The conversion is bad. Cluely is buying attention at scale and hoping a fraction converts; it's working because the cost-per-view is near-zero (clippers paid on performance).

### Implied buyer
Anyone studying for or sitting interviews, anyone on Zoom calls they want help in, anyone in sales calls. Tech-adjacent millennials and Gen Z. The buyer is *embarrassed to admit they're a buyer* — that's why controversy works as the marketing layer. It signals "you're not weird for wanting this."

### Cadence read
- Flagship IG: 2/week, high-craft
- Swarm IG/TikTok across creator-interns and clippers: ~200/day
- Roy's X: high-frequency, blocked from direct read but Roy himself says "1,000+ tweets in 3 months" reverse-engineering virality
- YouTube Shorts: present but unverified

### Metric being optimized
**Top of funnel: views, exclusively.** Not saves, not shares-as-DM, not installs per view. Roy is explicit that follower count past 10K doesn't matter on X. They're optimizing the algorithm-reachable surface area, not retention. The conversion gap (49M views → <100 downloads) confirms this is not bottom-funnel work.

### Comment-section ops
Not directly observable (all platforms blocked). Inferred from case studies: controversy seeds reply chains, Cluely and affiliated accounts amplify in QRTs rather than reply threads, official account treats comments as a stage rather than a service channel.

### Platform-specific vs shared
- **TikTok / Reels / Shorts:** same content, often the exact same cut, repurposed. Clippers chop one source into many variants.
- **X:** different motion entirely — founder-led, text-first, polarizing takes, virality thesis essays. Roy is the brand on X; Cluely is downstream.
- **Instagram flagship:** the "trophy case." Best 2/wk picks from what's already validated by the swarm.
- **Reddit:** appears to be organic mention only, no operator account. Reddit is hostile to this kind of motion and Cluely seems to know it.

---

## Connect to Alt. Ego

### What to steal (3, ranked by leverage)

1. **Founder-as-character, separate from product-as-platform.** Roy explicitly bifurcates his online persona from his offline self. For Kenneth: build a public Kenneth-character for Alt. Ego pre-launch that is consistent, opinionated, and visible — not anonymous. Identity-building products need a credible identity at the top of the funnel. This is high-leverage and free.
2. **High-variance content tolerance.** Ship 50 concepts to find the 3 that work. Cluely's whole model assumes 47 of 50 die. Pre-launch Alt. Ego should run a posting cadence designed for variance, not polish. The flagship account stays curated (~2/wk) but a "lab" or "behind-the-build" channel can run at 5x/wk with no penalty for misses.
3. **Founder's-own-blog mechanism essays.** Roy's `cluely.com/blog/virality` is the single most cited Cluely artifact in this brief. It's first-person, technical, and gets quoted everywhere. Kenneth should ship 1 long-form founder essay per month on the Alt. Ego site about the identity/ego-development thesis — that becomes the artifact every TikTok and IG post links to.

### What NOT to copy (2, with reasons)

1. **Controversy as substrate.** Cluely sells a product where embarrassment is the friction, so controversy lowers friction. Alt. Ego sells *identity development* — the buyer is someone trying to be a better, more integrated version of themselves. Controversy here doesn't lower friction, it signals the product is unserious. If Alt. Ego's founder is "the cheating guy," the product can't be "the becoming-yourself app." The category itself is sincerity-coded; copying Cluely's posture is category-incoherent.
2. **The clipper swarm.** Cluely's model burns $15M of A16Z money and tolerates 49M-views-to-100-downloads conversion because they're pre-PMF and capitalized for noise. Alt. Ego is pre-launch, founder-funded, beta target summer/fall 2026. Running a paid swarm would (a) drain runway, (b) generate the wrong kind of attention (curiosity, not commitment), (c) produce a community that doesn't show up on day 1 of beta. Alt. Ego's pre-launch loop should optimize for waitlist quality and beta-day retention, not views.

### Funnel stage served by this analysis
Top — this informs the acquisition layer specifically.

### Loop fed
Acquisition. Specifically: founder-led / community-led pre-launch motion.

### Metric this should move
Waitlist conversion rate (not raw waitlist count). Target: Alt. Ego waitlist should convert at >25% to active beta-day-1 users. Cluely's anti-pattern is what happens at <0.001%.

---

## Where I'm uncertain

- **Real TikTok and YouTube performance.** Without direct reads, the TikTok 108-114K range and the YouTube channel size are inferred from search snippets. If Kenneth wants confidence, he should clip the @cluely TikTok profile into `queue/clippings/` with his authenticated session and re-run.
- **The swarm vs flagship ratio.** I'm asserting the official IG is curated at 2/wk based on socialpruf's 90 posts/12mo count. That could be wrong if socialpruf is under-counting or if the swarm and flagship overlap more than I think.
- **X (@cluely) follower count.** Completely unknown. All three X mirrors and the original failed. If this number turns out to be small (<50K), it strengthens the "Roy is the brand on X, not Cluely" thesis. If it's large, the picture is more balanced.
- **The recommendation to skip controversy.** This is a category-fit call. If Alt. Ego's actual buyer turns out to be more "gamer / quantified-self / status-seeker" than "earnest self-improver," some controlled controversy could work. The compass.md positioning should arbitrate; I haven't read it in this run.

---

## Sources
- [Cluely's own virality thesis (Roy Lee)](https://cluely.com/blog/virality)
- [Startup Spells: Cluely UGC strategy breakdown](https://startupspells.com/p/cluely-ai-cheat-on-everything-ugc-viral-marketing-strategy)
- [viral.app: Cluely's intern + creator playbook](https://viral.app/blog/insights/cluely-viral-strategy)
- [COTRUGLI case study: $120M in 3 months](https://cotrugli.org/cluely-startup-growth-strategy-viral-marketing-case-study/)
- [Wikipedia: Roy Lee](https://en.wikipedia.org/wiki/Roy_Lee_(entrepreneur))
- [socialpruf @cluely IG analytics](https://socialpruf.com/instagram/cluely)
- [TechTimes: Cluely $15M Series A](https://www.techtimes.com/articles/310940/20250621/cluely-raises-15m-scale-controversial-undetectable-ai-tool-screen-based-assistance.htm)
- [Granola $125M Series C, Mar 2026](https://techcrunch.com/2026/03/25/granola-raises-125m-hits-1-5b-valuation-as-it-expands-from-meeting-notetaker-to-enterprise-ai-app/)
- [Airchat shutdown confirmation](https://x.com/DrLancaster/status/1859177036582924755)
