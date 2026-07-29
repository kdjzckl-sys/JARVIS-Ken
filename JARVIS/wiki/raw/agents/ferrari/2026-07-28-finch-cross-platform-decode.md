---
agent: ferrari
query: Live-ingest and decode Finch (Finch Care, the self-care pet app) across Instagram, TikTok, YouTube Shorts, X and Reddit — hook, loop, buyer, cadence/metric — plus two specific questions: how does a product with NO status mechanic market itself, and does it produce a share-native artifact?
date: 2026-07-28
mode: analyze
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: Finch Care Public Benefit Corporation — @finchcare (IG/TikTok/YouTube/Pinterest/Threads), @finchcareapp (X), r/finch, Discord "finchfam", FB group "finchfam"
top_finding: "Finch runs TWO different content operations that never touch. Instagram (498K, 2,157 posts) is a static illustrated MEME page in brand voice with zero product demo; TikTok (~477K, top video 63.4M views) is a first-person USER-VOICE testimonial video channel whose captions are indistinguishable from UGC. The owned TikTok handle is a UGC-laundering surface, not a brand channel. And the answer to 'what does it do instead of status' is PERMISSION — its first brand campaign (May 2026, 'Whatever It Takes to Get Through the Day') is explicitly anti-aspirational: CEO Nino Aquinas, 'If we want to normalize self-care, we have to stop making it look so perfect.' There is NO app-generated share artifact — the only thing that travels is a friend code (a text string) and a caption-level send CTA."
ingest_diagnostic:
  successful_live: [instagram, x]
  blocked_with_workaround: [tiktok, youtube_shorts, reddit]
  fully_blocked: []
  notes: "IG and X returned real bio + follower data to native WebFetch (IG twice, incl. a format read). TikTok profile + individual video URLs returned 'TikTok - Make Your Day' chrome only — recovered follower count, top-3 video view counts and ~11 verbatim captions from SERP snippets + the sparrowapps case study. YouTube: channel existence and content type recovered from Finch's own Linktree (primary); ALL stats blocked (Socialblade 403; the '501K subs' figure a SERP surfaced belongs to a different 'Finch' channel created 2012 — REJECTED, not reported). Reddit: reddit.com, old.reddit.com, redlib, frontpagemetrics and subredditstats all blocked/empty — ZERO quantitative data recovered; only structural facts (r/finch is an OFFICIAL in-app-linked community; Reddit named as an early word-of-mouth growth driver) recovered from Fandom + Chief Marketer."
---

# Finch Cross-Platform Decode — The Scale Leader That Refuses to Rank Anyone

## TL;DR

Finch is a ~$30–40M ARR bootstrapped app at 2M DAU whose growth engine is **paid UGC at industrial volume** (610 active Meta creatives, 11x growth Jan-2025→Jan-2026), with a brand-owned TikTok that posts in first-person user voice and an Instagram that is a pure illustrated meme page — two operations that share nothing but a bird. It has no leaderboard, no score and no rank, and what it ships **instead of status is permission**: its May-2026 first brand campaign explicitly rejects aspirational polish, and its only status-adjacent mechanic is *Guardians*, where you buy a title for your bird by **paying for someone else's subscription**.

The share-artifact answer is a clean negative: Finch at 2M DAU produces **no app-generated share artifact**. The only thing that leaves the app is a **friend code** — a text string — and that is the single most useful data point in this brief for Brotherhood.

---

## Reference list (refreshed this run)

Full 90-day sweep (window ≈ 2026-05-01 → 2026-07-28) run in parallel this pass. **Six baseline entries dropped — the biggest cull since the list was created.**

### Still on (10)

**Consumer-relevant (the ones that actually inform Alt. Ego):**
- **Lovable** — $500M run rate by Jun 2026, 8M users; got to ~$300M ARR with **essentially zero paid**. Debut brand campaign "Earworm" (YouTube/social/CTV) + recurring **"free days"** (Mar 8: 500k projects built vs. ~200k typical). The free-day mechanic is the copyable part.
- **Perplexity** — multimillion-dollar anti-Chrome push; Comet hit **#3 overall on iOS** (Mar 2026); **$200M raised for Comet, 2026-06-08**. Ran deliberate outrage bait (student spot calling out a professor for AI hypocrisy).
- **Granola** — $125M at $1.5B (Mar 2026), revenue **+250% in a quarter**; Apple Watch app shipped **2026-07-28** (today). Pure PLG, ~10%/wk compounding, no campaign at all.

**Dev-tool tier — real in-window activity but product-launch marketing, low Alt. Ego relevance:** Linear (highest cadence in the set; "Introducing Loops" Jul 20 + weekly changelog), Vercel (Ship 2026 multi-city, first international London Jun 17), Replit (inaugural **Vibecon** Jun 22), Notion (3.6 Jul 1; Agents iOS Jul 8), Raycast ("The New Raycast" cross-platform relaunch May 14), Cursor ($4B ARR by Jun 2026 — ⚠️ a reported SpaceX/Anysphere $60B acquisition Jun 16 is **secondary-source only, unverified**), Tana (⚠️ **thin** — May 27 rebrand + "Hey Tana" voice, then **no June or July edition** of their monthly cadence; watchlist, not equivalent).

### Dropped (6) — with reasons

- **Cluely** — no new campaign found in-window across five query angles. Last notable moment was the **2026-03-05 TechCrunch admission the $7M ARR figure was inflated ~35%** (real ≈ $5.2M); positioning has softened from "cheat on everything" to "AI meeting assistant." *Keep the playbook as a reference; the company has stopped shipping breakouts.*
- **Cal AI** — **acquired by MyFitnessPal** (closed Dec 2025, announced 2026-03-02). Runs standalone but no in-window campaign. Its engine (250 paid creators on retainer, $1M+/mo ads against $5.7M/mo revenue) is now **historical**. ⚠️ Note: Cal AI is the *keystone* structure in `pattern-library.jsonl` (records 1–2). **The structure stays; the company comes off the live list.**
- **Limitless** — **acquired by Meta.** Pendant sales ended 2025-12-05, subscriptions made free, Meta building its own. Dead as a brand.
- **Arc** — discontinued. Browser Company acquired by Atlassian ($610M, Oct 2025); team fully on Dia. Arc frozen, security patches only.
- **AirChat** — shut down (sunset announced ~2026-03-01, nothing since).
- **Friend** — no in-window evidence. The $1M NYC subway campaign was Sep–Oct 2025; the last dated event found is a *counter*-campaign (AI-boycott ads, Feb 2026). *Keep the playbook (OOH provocation → earned graffiti → press) — still the best low-budget identity-product reference — but the company is off the live list.*

### Added (7)

1. **Tomo** — ⭐ **the most Alt. Ego-adjacent entrant on this list.** iMessage-native AI accountability companion, framed as *"bet on yourself."* Out of stealth **2026-06-25 with a $5M seed led by Bain Capital Ventures** (Accel, Pear, Conviction, Basis Set). **10,000+ paying customers on word-of-mouth alone while still in stealth.** The companion app unlocks only for users who text it **20+ days/month** — an earned-access gate, not a paywall. Distribution channel is iMessage, i.e. no feed at all.
2. **The "-maxxing" category (Umax, LooksMax AI)** — AI face-rating on TikTok. **CNBC ran a 2026-07-11 piece on viral maxxing trends**; Forbes covered career-maxxing 2026-05-07. ⚠️ Category evidence strong; company-level metrics stale (Umax's 7M downloads = Fortune, Jul 2024).
3. **Duolingo** — not a startup, but the reference case. Charli XCX / Troye Sivan "Sweat Tour" guerrilla activation, **20M+ impressions, Jun 2026**. Also: CMO announced in Apr 2026 they're **dialing back** from "80% unhinged, 20% wholesome."
4. **Fanvue × OpenArt "AI Personality of the Year 2026"** — $90k prize pool, ElevenLabs founding sponsor; entrants build an AI persona, launch a public TikTok/IG account, post 4+ pieces tagged `#AIPersonality2026`. Ran Mar 23–Apr 19, results May 2026. **The strongest community-competition mechanic found this window.**
5. **Higgsfield AI** — $500M ARR Jun 2026 (up from $200M end-2025), 15M users, 4.5M generations/day, in talks at $5B. ⚠️ **Reference only — Higgsfield remains REJECTED from Alt. Ego's own stack** (`marketing-stack.md` hard rule 1). Listed because it is the clearest read on where AI-video demand went after Sora shut down (April) and Runway retreated.
6. **Anthropic** — Super Bowl 2026 spot won the **Super Clio**; "Ads are coming to AI. But not to Claude." Pre-window (Feb), marginal.
7. **Finch Care** — the subject of this brief. Scale leader of the gamified-self-dev lane and the only one in it running a *brand* campaign. Permanent comp.

**Plus, as a watch-list block:** **Habit Doom / Proofs / Jrive / FineStreak / proov / Forfeit-Overlord** — the indie verification cohort bugatti surfaced 2026-07-28. Added on the *marketing* axis specifically, because **not one of them has a content operation.** They appear in no social decode, have no campaign, no cadence, no owned audience. See the addendum — this is the single most actionable finding of the refresh.

---

## Handles — VERIFIED, not assumed

Resolved from Finch's own Linktree (`linktr.ee/finchcare`, fetched live — primary) and cross-checked against each platform.

| Platform | Handle | Status |
|---|---|---|
| Instagram | **@finchcare** | ✅ verified live (bio + followers returned) |
| TikTok | **@finchcare** | ✅ verified (handle confirmed on own Linktree + SERP); profile page walled |
| YouTube | **@finchcare** | ✅ verified (own Linktree + `/@finchcare/shorts` in SERP); stats walled |
| X | **@finchcareapp** | ✅ verified live (note: **different handle** — NOT @finchcare) |
| Reddit | **r/finch** | ✅ verified as an *official* community (linked in-app, Settings → Community) |
| Threads | @finchcare | listed on own Linktree, not ingested |
| Pinterest | @finchcare | listed on own Linktree, not ingested |
| Discord | `discord.gg/finchfam` | official |
| Facebook Group | `facebook.com/groups/finchfam` | official |
| Merch | `shop.finchcare.com` | official (holiday-2025 merch drop UTM) |

Company: **Finch Care Public Benefit Corporation**. Founders: **Thomas Aquinas Nugraha Budi ("Nino Aquinas", CEO)** and **Stephanie Yuan** — ex-Quora, both with lived depression/anxiety history, which is the origin story the press always leads with. VP Marketing: **Katie Shill**.

---

## Live ingest

### Instagram — @finchcare ✅ LIVE

- **Accessed (native WebFetch, 2×):** bio, follower count, post count, format read, four verbatim on-image copy lines. **Blocked:** per-post like/comment counts, comment-section ops, Reels tab.
- **Bio:** "Meet your new self-care best friend 🐣✨" *(recovered — native fetch)*
- **Followers: 498K · Following: 0 · Posts: 2,157** *(followers/format recovered — native fetch; the 0-following and 2,157-post figures recovered — SERP snippet)*
- **Format — this is the surprise.** The visible grid is **static illustrated meme-cards and carousels, not Reels.** Pastel palette, hand-drawn cartoon birds/penguins/owls/ducks, **bold text overlay on every post**, brand voice throughout. No product screen, no demo, no founder. *(recovered — native fetch)*
- **Cadence:** 2,157 posts since a 2021 launch ≈ **~1.2 posts/day sustained** *(estimated — derived from post count ÷ elapsed months; Finch's actual ramp is almost certainly back-loaded, so current cadence is likely higher)*.
- **Hook patterns — verbatim on-image copy** *(recovered — native fetch)*:
  1. **"It's always 'you have anxiety' and never 'thanks for planning every minute of the day precisely'"** — accusation→reframe. Takes a symptom the reader is judged for and re-labels it as a competence. This is structurally *identical* to the Archetype-A hook Ferrari recovered on 2026-07-10 ("You're not lazy", 420K) — now confirmed at 498K scale in the adjacent lane.
  2. **"CHOOSE YOUR CHARACTER"** — gaming register. Note: this is on Kenneth's explicit reject list for Alt. Ego (`ig-format-spec.md` — "character sheet / build sheet / cheat code = wrong brand tone"). Finch can run it because its brand is soft-cute; Alt. Ego cannot.
  3. **"Your life is literally happening right now. Don't forget to live it"** — present-tense urgency, no product.
  4. **"You can't pour from an empty cup, friend!"** — permission/self-forgiveness. Note the direct address, "friend."
- **Comment-section ops:** not observable without clippings.

### TikTok — @finchcare ⛔ walled → recovered

- **Blocked:** profile page and *individual video pages* both returned only the string "TikTok - Make Your Day". **Recovered via:** SERP snippets (which leak full captions and hashtags) + the sparrowapps case study.
- **Bio:** "Your new self care best friend" / "THE #1 fun self care app" *(recovered — SERP snippet)*
- **Followers: 465.3K–477.4K · Likes: 12.7M** *(recovered — two SERP snippets at different crawl times; report as a range, not a point)*
- **Top-signal posts** *(view counts recovered — sparrowapps case study; captions recovered — SERP snippets, verbatim)*:

  | Caption | Views | URL fragment |
  |---|---|---|
  | "This app will legit change your life ‼️ #FinchApp #FinchCare #SelfCare #MentalHealth" | **63.4M** | /video/7457035886274907438 |
  | "I guess it does work" | **45.9M** | not recovered |
  | "Who else enjoys making their bed now" | **33.2M** | not recovered |

- **Further verbatim captions recovered** *(SERP snippets)*:
  - "Share this with a friend who needs a self care pet ✨🐣 #selfcare #routine #cleantok #finchtok #finch" *(/video/7611803778399931661)*
  - "Going in to 2026 as the best version of myself thanks to this little self care game 💪🏽 #motivation #selfcare #selflove #routine #happiness"
  - "Showing up as my best self for them in 2026. 🐣 #momlife #selfcare #motivation #selflove #routine"
  - "This self care app makes me LOCK IN for realzzz ‼️‼️"
  - "Self care and the Finch app >>> doom scrolling 😁"
  - "This is proof that self care can be easy AND fun!! The app is called Finch btw ❤️🫶"
  - "Literally the best self care app ever 🫶🏼✨"
  - "Finch care is the right way to do self care 🥰🫶 #mentalhealth #finchfam #fyp #selfcare #motivation #app #birbs #finchcare #finchtok"

- **THE DECODE:** every one of those captions is written in **first-person user voice** — "*this* app", "*the app is called* Finch btw", "*thanks to* this little self care game". A brand does not write "the app is called Finch btw" about itself unless it is deliberately laundering UGC through its owned handle. **@finchcare is not a brand channel. It is a UGC distribution channel that happens to be owned.** That is why a 477K-follower account can put 63.4M views on one video: the creative is native-feel testimonial, not brand content, and it is almost certainly the same creative pool feeding the paid engine.
- **Cadence:** not directly recoverable. *(estimated)* high-frequency — the video IDs recovered span 2023 (7233…), Dec-2023 (7314…), Jul-2024 (7394…), Nov-2024 (7449…), Jan/Feb-2025 (7457…/7467…/7468…/7470…), and late-2025 (7589…/7611…), i.e. continuous multi-year posting with no visible gap.
- **Hashtag discipline:** owns a branded tag stack — `#finchtok`, `#finchfam`, `#finchcare`, `#birbs` — mixed with mass tags (`#selfcare`, `#mentalhealth`, `#fyp`) and a *borrowed adjacent* tag (`#cleantok`). At 477K followers the mass tags are affordable; at 0 followers they are not (per `ig-format-spec.md`).

### YouTube Shorts — @finchcare ⛔ stats fully walled

- **Accessed:** channel existence and content type only, via Finch's own Linktree (primary): a Shorts tab exists (`youtube.com/@finchcare/shorts`), and the channel hosts a **"Lofi Beats" playlist** (`PLOMqz6zmyn3c-frldVtQ8UX4B_Daheof5`) — i.e. YouTube is being used partly as an **ambient-utility surface** (study/sleep music), not purely as a Shorts distribution channel.
- **Blocked:** subscriber count, video count, view counts, upload cadence. Native fetch returned YouTube footer chrome; Socialblade returned 403 on both `/handle/` and `/c/` paths.
- **⚠️ Rejected figure:** a SERP surfaced "501K subscribers, channel created September 21 2012." Finch launched in **2021**. That figure belongs to a **different** channel (`socialblade.com/youtube/handle/finch`) and is **NOT reported as Finch's**. Flagging it explicitly because it is exactly the kind of number that gets laundered into a deck.
- **Read:** YouTube is a **secondary** surface for Finch. The one YouTube asset promoted from its own Linktree is a single video (`youtu.be/Har-tUpSmmU`), not the channel.

### X — @finchcareapp ✅ LIVE, and it's a ghost town

- **Accessed (native WebFetch):** bio, follower count, join date, one recent post. **Blocked:** timeline depth, engagement counts.
- **Bio:** "Meet your new best friend 🐣✨ Self care that is finally fun. Hatch your pet now." *(recovered — native fetch)*
- **Followers: 1,344. Joined: March 2021.** *(recovered — native fetch)*
- **Most recent post surfaced: April 15, 2024** — a joke about being Duolingo's distant cousin, "Birbs gotta stick together yanno!" *(recovered — native fetch)*
- **THE DECODE:** 1,344 followers against 498K on IG and ~477K on TikTok is a **370x gap**, and the freshest post the fetch could surface is over two years old. **Finch has effectively abandoned X.** This is a deliberate, correct allocation call by a company at 2M DAU: its buyer (75% women, 25–35, mental-health-forward) is not on X. Worth internalising — X is not a law of nature, it is a channel/market fit question.

### Reddit — r/finch ⛔ fully walled on data, recovered structurally

- **Blocked:** `reddit.com/r/finch`, `/about.json`, `old.reddit.com`, a redlib instance (403), `frontpagemetrics` (404), `subredditstats` (empty — the site itself states its data is stale "now that Reddit has decided to kill the open ecosystem"). **Member count, post titles, moderation rules, and comment tone were NOT recovered. Do not let anyone quote a subreddit size from this brief — there isn't one.**
- **Recovered structurally** *(Fandom wiki + Chief Marketer)*:
  1. **r/finch is an OFFICIAL Finch community.** The Fandom wiki documents that community links — Discord `finchfam`, Facebook `finchfam`, and **the subreddit r/finch** — are surfaced **inside the app** at Settings (three-bar icon) → Community, "with in-game links provided for maximum safety." Finch *routes its own users to Reddit from inside the product.*
  2. Chief Marketer, covering the May-2026 campaign: "Finch has active **Reddit**, Discord, and Facebook communities that drove early growth through **word-of-mouth** before this brand campaign launch." *(recovered — trade press)*
- **THE DECODE — and this is the load-bearing structural point of the brief:** Finch's community is not organic drift that happened to land on Reddit. It is **app-native distribution into third-party community surfaces.** Finch does not own a social graph; it owns a *product* and deliberately exports the social layer to Reddit/Discord/Facebook, where the community does the retention and evangelism work for free. That is why r/finch is unusually large for the category — **Finch built the funnel into it.**

---

## Decoded patterns

### HOOK — what stops the scroll, and it's different on every platform

Finch runs **two structurally different hook systems** and does not cross-post between them.

**TikTok hook (the install driver) — first-person verdict, delivered in <1.5s.**
Structure: `[intensifier] + [this app] + [outcome claim] + [‼️ / emoji]`. "This app will legit change your life ‼️". "This self care app makes me LOCK IN for realzzz ‼️‼️". Register is **peer-to-peer testimonial**, not brand — deliberately ungrammatical and over-punctuated ("realzzz", "btw") so it reads as a real person's post. There is no setup, no problem-statement, no product tour. The claim IS the hook, and the proof is the person saying it. The second-largest video ("I guess it does work", 45.9M) is a **skeptic-converted** hook — even lower-status framing, the viewer watches to see what broke the skepticism.

**Instagram hook (the save/share driver) — accusation→reframe, no product.**
Structure: `It's always "[the judgment you receive]" and never "[the competence it actually is]"`. Zero product, zero CTA in the image. This is a **validation artifact** — the reader saves it because it argues *for* them. Note that Finch spends 498K followers' worth of attention on posts **that do not sell the app at all.** IG is a brand-affinity and share surface; TikTok is the conversion surface. They are not the same asset repurposed.

**Register note across both:** the on-screen copy register is **lowercase-emotional, second-person, forgiving.** "You can't pour from an empty cup, friend!" — it addresses the reader as *friend*, not as operator. Alt. Ego's register is the inverse (declarative, finance-native, ≤9 words, no comfort). That is correct and should not be softened — but see BUYER below for where the two audiences actually touch.

### LOOP — it is PAID-LED with an organic-looking skin, and this is the most commonly mis-read thing about Finch

Finch is *not* an organic growth story, and anyone citing it as one is wrong.

- **Paid is the engine.** 610 active Meta creatives out of 2,100 total; active creatives grew **11x from 58 (Jan-2025) to 660 (Jan-2026)**; creative production went from 50–60/month in early 2025 to **400–700/month** by late 2025. The **identical UGC creatives run on both Meta and TikTok Ads** — no platform-specific production. Apple Search Ads used for brand defence. Android alone does **>$1M/month.** *(all recovered — sparrowapps case study)*
- **Ad hooks are testimonial and problem-first:** "Your therapist can't text you at 3am. Finch can." / "My anxiety dropped from 10 to 3 in two weeks." / "There's a self-care app that lets you raise a virtual pet, and it actually works." *(recovered — sparrowapps)*
- **Organic is one owned account + selective paid influencer one-offs — NOT an ambassador network.** *(recovered — sparrowapps)* ⚠️ **Contradiction flagged:** Finch's own Linktree (fetched live, primary) lists a **"Finch Creator Program"** with an Airtable application form, accessible via the app. The case study's "no ambassador network" claim is therefore **at minimum outdated or incomplete.** Treat "Finch has no creator program" as **refuted by primary source.** What the program's terms are is unrecovered.
- **The community loop is the retention/evangelism half:** app → Settings → Community → Reddit / Discord / Facebook. Word-of-mouth to 2M DAU **with no brand campaign at all** until May 2026.
- **The referral loop is a text string.** Friend codes. See the share-artifact section.

**So the loop, stated properly:** *Paid UGC at industrial volume acquires → the product's variable-reward pet loop (8-hour adventure cycles, streaks, Rainbow Stones, bird progression) retains → the app exports users into Reddit/Discord/Facebook where community does evangelism free → friend codes bring in 1:1 invitees → and the owned TikTok recycles the winning UGC creatives organically.* There is no viral coefficient dressed up as one. It is a very well-run performance-marketing business with an unusually good retention product underneath.

### BUYER — precisely where Alt. Ego overlaps and precisely where it does not

**Finch's buyer** *(demographics recovered — sparrowapps)*: **75% women, ages 25–35.** Geography: US 61.8%, Canada 10.3%, Australia 5.7%, UK 5.5%, Germany 2.6%. Campaign targeting *(recovered — MediaPost)*: "Gen Z and millennials seeking emotionally supportive self-care, particularly those managing motivation issues, anxiety, burnout, **ADHD**, depression, or routine maintenance." Similarweb app-affinity: Discord, Google Calendar, Google Keep, Samsung Health — i.e. a **planner-adjacent, Discord-native** user.

One sentence: **Finch's buyer is someone trying to survive the day and be forgiven for how they do it.**

Alt. Ego's buyer is someone trying to **prove they became someone.** These are different jobs-to-be-done and mostly different people.

**Where they genuinely overlap (2 places, both narrow):**
1. **The "best version of myself" vocabulary.** Finch's own TikTok captions use it verbatim: "Going in to 2026 as the **best version of myself** thanks to this little self care game", "Showing up as my **best self** for them in 2026." This is the *third* competitor (after Momo, 2026-06-26, and Habitica, 2026-07-06) confirmed to own Alt. Ego's headline words while running a completely different mechanic. **The phrase "best version of yourself" is now category-generic and cannot carry Alt. Ego's positioning.** Stop using it as a differentiator; it reads as a self-care app.
2. **The accusation→reframe hook** ("It's always 'you have anxiety' and never…"). Finch proves it works at 498K scale on a soft-wellness audience; Ferrari's 07-10 read proved it works on the self-dev audience. It's the one hook structure that travels across both buyers.

**Where they diverge — and this is the strategically useful half:**
- **Finch's user is not asked to be seen.** Finch has no feed, no public profile, no rank, and Goal Buddies deliberately hides everything except the one shared goal. Its buyer is **specifically avoiding exposure.** Alt. Ego's buyer *wants* the exposure — that IS the product.
- **Finch sells relief from judgment. Alt. Ego sells judgment you earn.** These are opposite emotional contracts. Do not borrow Finch's warm register; borrow only its *structures*.
- **Gender/geo skew.** 75% women, 25–35. Alt. Ego's Brotherhood is, by name and construction, not that. There is no meaningful audience-poaching play here.

### What Finch's content proves — and disproves — about a self-dev audience posting proof of itself

This is the question the run was sent to answer, and the evidence cuts **against the optimistic read**:

- **Disproves (partially):** Finch, at 2M DAU and ~$35M ARR with 733K App Store ratings, has spent five years building the largest audience in this lane **and has never asked a single user to post proof of themselves.** Not once. No proof feature, no share artifact, no verification (per bugatti 2026-07-28 — and Finch's users have *explicitly requested* photo proof and been ignored). The scale leader looked at proof-of-self and declined. That is a real signal, not an oversight: for a **soft-wellness** buyer, being asked to prove yourself converts the product from relief into another source of judgment, which is the thing they downloaded it to escape.
- **Proves (importantly):** the thing users *do* post about Finch, voluntarily and at 63M-view scale, is **the testimonial** — "this app will legit change your life," "I guess it does work," "who else enjoys making their bed now." They will absolutely post about **the change in themselves**. What they won't post is **evidence submitted for adjudication.** The gap between "I'll tell you I changed" and "I'll submit proof for you to judge" is exactly the gap Alt. Ego has to cross, and Finch's five years of data says **the soft-wellness half of the market will not cross it.**
- **The practical conclusion for Alt. Ego:** proof-of-self is a **buyer-selection mechanic, not just a product feature.** It will actively repel the Finch buyer, which is fine — that buyer was never Alt. Ego's. But it means Alt. Ego cannot use Finch's marketing playbook to acquire, because Finch's playbook is optimised to attract people who would flee the Brotherhood. **Copy Finch's structures; never Finch's targeting.**

### CADENCE + METRIC

| Platform | Cadence | Format mix | Metric being optimized | Confidence |
|---|---|---|---|---|
| **Instagram** | ~1.2/day sustained (2,157 posts since 2021) | static illustrated meme-cards + carousels, brand voice, **no Reels observed** | **save + share** (validation artifacts, no CTA in-image) | cadence **estimated** (derived); format **recovered** |
| **TikTok** | continuous multi-year, no gaps; high-frequency | first-person UGC-voice testimonial video | **install** (and comment/FYP distribution) | **estimated** (video-ID spread); captions **recovered** |
| **YouTube** | unknown | Shorts tab + a Lofi Beats playlist (ambient utility) | unknown | **not recovered** |
| **X** | effectively dead (freshest post surfaced: Apr 2024) | — | none — abandoned | **recovered** |
| **Reddit** | community-run, not brand-posted | text discussion + friend-code exchange | **retention + evangelism** (app routes users IN) | structural **recovered**, volume **not recovered** |
| **Paid (Meta + TikTok Ads)** | **400–700 new creatives/month**; 610 active | UGC talking-head + end-card CTA; animated; static banners | **CPI / CAC** | **recovered** (case study) |
| **Brand campaign (May 2026)** | 12-week flight, extensible | 90s animated musical + 30/60/90s cutdowns; statics repurposed as **memes and GIFs** for organic | **brand lift at 4/8/12 weeks + impact on performance-media cost** | **recovered** (Chief Marketer, MediaPost) |

**Engagement rates:** ❌ **not recovered on any platform.** IG per-post likes/comments were not visible; TikTok Studio-grade data is inaccessible; Socialblade 403'd. The only hard engagement numbers in this brief are the three TikTok view counts (63.4M / 45.9M / 33.2M, case-study-sourced) and TikTok's 12.7M cumulative likes. **Do not compute an ER from this brief.**

---

## Question 1 — How does a product with NO status mechanic market itself?

**Answer: it markets PERMISSION, and it converts status into GENEROSITY.**

Bugatti (2026-07-28) confirms Finch ships zero verification. Finch also ships zero leaderboard, zero score, zero rank, zero group tier — Goal Buddies is 1:1 and deliberately hides your other goals; Tree Town shows friends' birds, Friendship level, Good Vibes, gifts, and "their last four discoveries," with **no ranking or comparison of any kind.** So what fills the motivational hole that a leaderboard would otherwise fill?

**Four substitutes, in descending order of copyability:**

**1. PERMISSION as the campaign thesis (the big one).**
Finch's first-ever brand campaign — **"Whatever It Takes to Get Through the Day," launched ~2026-05-21** — is a 90-second animated musical directed by Oscar-nominated animator **Kirsten Lepore** through studio **Mathematic**, with creative director **Kevin Weir** leading a small team **outside the traditional agency model** — specifically **Weirwork, a one-person microagency (Weir is ex-Droga5)**. Media: **CTV (Roku, YouTube TV) + paid social (Meta, TikTok) + organic TikTok/IG**, 30/60/90s cutdowns, 12-week minimum flight, statics repurposed as **memes and GIFs** for organic. The campaign's own framing of its subject: *"our little ways of coping so we don't go insane"* — cats, deep-cleaning floors, sitting on the washer.

**Note the production economics, because they matter more to Alt. Ego than the creative does:** a $35M-ARR company's first brand campaign was made by **one freelance creative director + one animation director**, not an agency. That is the model Alt. Ego can actually run at zero-revenue scale — and it is directly compatible with the free stack (`marketing-stack.md`): a single strong creative idea, executed animated rather than filmed, sidesteps the founder-on-camera bottleneck entirely.

The jingle lyric, verbatim: *"We rage-clean the floor. We binge the same TV show we've seen 12 times before…. We light stuff on fire. We take a quick break to go sit on the dryer…"*

CEO Nino Aquinas, verbatim: **"If we want to normalize self-care, we have to stop making it look so perfect."**
VP Marketing Katie Shill, verbatim: *"We wanted our first campaign to reflect that reality… Bringing in Kevin and Kirsten and stepping outside the traditional agency model gave us the freedom to make something stranger, more human, and ultimately more honest."* And: *"Whatever it takes to get through the day, we want to be there to celebrate."*
Creative lead Kevin Weir: *"We need more weird work in the world."*

**This is the exact inverse of an aspirational status campaign.** A leaderboard says *you are behind.* Finch's campaign says *you are already doing it, and the weird way you're doing it counts.* Where status content creates a gap and sells the ladder, permission content **closes** the gap and sells the companion. That is the entire substitution.

**2. STATUS-BY-GENEROSITY — the Guardians program.** This is the closest Finch gets to a status mechanic, and it is a genuinely clever inversion. Guardians **donate real money to sponsor Finch Plus for users who can't afford it** (1, 2, 3, 7 or 15 people per one-time donation; a "Superhero Guardian" tier exists web-only; recipients chosen by **raffle**). In return: Guardian-only Discord channels including a **sneak-peek channel with Finch staff**, a **custom Discord role showing their title**, and — the key detail — **the Guardian's title is displayed on their bird inside the app.** *(recovered — Fandom + help.finchcare.com)*

So Finch **does** ship a visible, in-app, earned title that others can see. It just gates it on **paying for a stranger** rather than on out-performing a peer. Status is present; the *ladder* is charitable instead of competitive.

**3. THE PET AS THE SCOREBOARD.** The bird's growth, outfits and accumulated Discoveries are a **private, cumulative, non-comparative** progress artifact. It answers "am I getting somewhere?" without answering "am I ahead of you?" (This is the same displacement Ferrari logged on Momo, 2026-06-26 — the creature absorbs the achievement.)

**4. RELABEL THE CATEGORY AS A GAME, NOT A WELLNESS TOOL.** Finch positions as a game rather than a wellness app *(recovered — sparrowapps)*, and its own users echo it back: "thanks to this little self care **game**." A game gives you progression without requiring a ranking.

### What this means for Alt. Ego — the contrast case, stated bluntly

Alt. Ego is betting entirely on **earned, provable status.** Finch is the largest-scale proof that **the opposite bet also builds a $35M ARR business** — on a different buyer. The useful reads:

- **Status is not the only retention engine, but it IS the only *shareable* one.** Finch has to buy 400–700 creatives/month because its mechanic generates nothing worth posting. **Status generates its own creative.** That is Alt. Ego's structural advantage over Finch's model, and it should be priced into the plan: if Brotherhood's rank artifact works, Alt. Ego's CAC curve should bend in a way Finch's never has.
- **Do NOT market status the way Finch markets permission.** They are opposite emotional contracts and mixing them produces mush. Alt. Ego's content should create the gap, name the standard, and show the ladder. No forgiveness register, no "friend."
- **But steal the Guardians inversion for the Brotherhood's *soft* tier.** Bugatti's 07-28 brief flagged an unbuilt design gap: *nobody routes the forfeited stake to the group.* Finch proves the adjacent half — **paying into the community buys a visible in-app title.** Combine them: in Brotherhood, a member who covers another member's stake, or whose kept commitment funds the pot, earns a **visible, non-competitive title alongside their competitive rank.** Two status axes: one you earn by performing, one you earn by carrying someone. That is genuinely unbuilt across the entire cohort, and it's the mechanic that makes the Brotherhood survivable for the member who's currently losing.

---

## Question 2 — What share-native artifact does Finch produce?

**Answer: none. And that is the finding.**

I looked for every candidate and each one fails the test "does the app generate something a user posts to a public feed?":

| Candidate | Verdict |
|---|---|
| A shareable bird / progress card | ❌ Not found. The App Store description surfaces **no in-app share or social feature at all** — community is pointed to external platforms (TikTok, Discord, IG, Facebook). |
| A "Wrapped" / year-in-review | ❌ Not found. Searched explicitly; no Finch self-care wrapped/recap feature surfaced for 2025 or 2026. *(absence-of-evidence, not proof — but I searched for it directly.)* |
| Streak / rank badge | ❌ Doesn't exist. No rank, no score, no leaderboard. |
| Discoveries | ⚠️ **Friend-visible only.** Friends can see "their last four discoveries" *inside* the app. Not exportable, not a public artifact. |
| Tree Town | ⚠️ **In-app only.** Friends' birds, Friendship level, Good Vibes, gifts. No export. |
| Guardian title | ⚠️ **In-app + Discord only.** Visible on your bird and as a Discord role. A real status artifact, but it does not leave the walled communities. |
| **Friend code** | ✅ **The only thing that travels.** A **text string** users paste into Reddit, Lemon8 and TikTok comments with an "add me / let's be self-care buddies 🐦" frame. Recovered examples on Lemon8: *"Finch App Friend Code: Add Me! Let's Connect & Be Self-Care Buddies 🐦"*, *"Unlock Finch App Friendship Levels: Get Uber Besties & Friend Codes!"* |
| **The caption-level send CTA** | ✅ Finch's own TikTok: **"Share this with a friend who needs a self care pet ✨🐣"** — the share verb lives in the *marketing copy*, not the product. |

**So: the largest-scale test of whether a soft-wellness artifact travels was never actually run.** Finch never built the artifact. What it proves instead is subtler and more useful:

1. **Users will do the sharing work with a bare text string** if the *relationship* payoff is clear. A friend code has zero visual appeal, zero brag value, and no design — and it still propagates across three platforms because the payoff is "someone will check in on me." **Relationship pull > artifact polish.** This corroborates Ferrari's 2026-07-10 send-first finding from a completely independent direction: what drives a send is *naming a relationship*, not producing a beautiful asset.
2. **Finch's willingness to leave this on the table for five years at 2M DAU is itself a competitive opening.** The scale leader in this lane has no share artifact. Nothing is defended here.

### The Brotherhood share-artifact spec this implies

Alt. Ego's Brotherhood artifact should be **the union of the two things Finch proved separately**:

- **From the friend code:** the artifact must carry an *invite with a relationship in it* — not "look at my rank" but "this is the seat I'm holding for you." Finch's data says the relationship frame is what makes people paste an ugly string into a public comment.
- **From the Guardians title + the missing artifact:** unlike Finch, make the status **visual, exportable, and dated.** Finch's Guardian title never leaves the app; that's the failure to copy. Alt. Ego's artifact should be a **rank card bound to a kept, group-witnessed commitment** — the one thing that (per bugatti) no one in the cohort ships, and the one thing that is intrinsically worth posting because it says something true about the poster.
- **Do not build a "Wrapped."** Finch didn't, and annual recaps are a retention garnish, not an acquisition loop. The artifact has to fire **on every kept commitment**, not once a year.

---

## Connect to Alt. Ego

- **Funnel stage served:** all three, but the sharpest lesson is **bottom** — this run is primarily a *product-marketing* input (the share artifact + the status-substitute design) rather than a top-of-funnel content input.
- **Loop fed:** **acquisition** (the friend-code / send-first mechanic and the confirmed accusation→reframe hook) and **retention** (the two-axis status design: earned rank + carried-someone title).
- **Metric it should move:**
  1. **Sends-per-reach on IG/TikTok** — the binding constraint at 0 followers per Ferrari 2026-07-10. Finch's own caption ("Share this with a friend who needs a self care pet") is a validated send-first CTA at 477K scale; port the *structure*, not the register. **Target: ≥1 send per post, hand-counted, within the first 10 posts** *(no baseline exists — the Alt. Ego IG handle is still unconfirmed, so this is a first-baseline target, not a delta).*
  2. **Friend-code-equivalent propagation** — the number of Brotherhood invite artifacts pasted into public surfaces by users who were not asked to. Finch's version travels on a bare text string; Alt. Ego's should beat that trivially or the artifact is wrong.
- **Positioning change this brief argues for (route to `areas/alt-ego/state.md`, not compass):** **retire "best version of yourself" as differentiating copy.** Three competitors in three separate Ferrari runs (Momo 06-26, Habitica 07-06, Finch 07-28) now own that phrase while running entirely different mechanics. It no longer signals anything.

---

## Where I'm uncertain

- **Reddit is a genuine hole.** r/finch's size, cadence, mod rules and comment tone are **completely unrecovered** — every route (reddit.com, old.reddit, redlib, frontpagemetrics, subredditstats) was blocked or dead. Given the run brief named Reddit as first-class, this is the single biggest gap. **To close it: clip `reddit.com/r/finch` (front page + About sidebar + the pinned/friend-code megathread if one exists) into `queue/clippings/` via the Web Clipper and re-run.** That would also let me confirm or kill the friend-code-megathread hypothesis, which is currently inferred from Lemon8 posts, not observed on Reddit.
- **No engagement rates anywhere.** Zero per-post like/comment data on any platform. The three TikTok view counts are **case-study-sourced, not platform-sourced** — I could not independently verify 63.4M/45.9M/33.2M against TikTok itself because individual video pages are walled. If those numbers are load-bearing for a decision, clip the videos.
- **TikTok follower count is a range (465.3K–477.4K), not a point** — two SERP snippets, different crawl dates.
- **IG cadence (~1.2/day) is derived arithmetic, not observed.** Post count ÷ elapsed time. Real recent cadence is almost certainly different (probably higher).
- **YouTube is functionally unmeasured.** I know the channel exists and hosts Shorts + a lofi playlist. That's it. The "501K subs" figure a SERP offered is a **different channel** and is rejected.
- **The "no ambassador network" claim is contradicted by Finch's own Linktree** (a live "Finch Creator Program" with an Airtable form). I trust the primary over the case study, but I could not recover the program's terms, size, or launch date. **If Finch is running a real creator program at scale, the "paid-led, one owned account" read understates its organic machine** — that would be the finding most likely to change this brief.
- **What would change the recommendation:** if r/finch turns out to be *brand-moderated* rather than user-moderated, the "Finch exports its social layer and lets community run free" read flips into "Finch operates a community channel it controls," and the Brotherhood implication (own the graph vs. export it) inverts. I could not determine moderation ownership.

---

## Reference list — addendum: four things the refresh surfaced that change the Alt. Ego read

**1. Verification is commoditized at the PRODUCT layer and completely undistributed at the CONTENT layer.**
The entire verified-accountability cohort — six-plus products shipping the exact mechanic Alt. Ego was going to charge for — **has no content operation at all.** Not one appears in any social decode; no campaign, no cadence, no owned audience. They are solo devs shipping product into a void. Bugatti's read was "verification is commoditized, the wedge is dead." The marketing complement is the more useful half: **Alt. Ego does not win this on the feature. It wins it by being the only one who can market it.** That is a distribution moat, not a product moat, and it is the one Ferrari is actually responsible for.

**2. The register flipped from aspirational to honest across the whole of H1 2026 — and Finch is the in-category proof point.**
Marketing Dive's H1-2026 roundup is literally titled *"best brand campaigns of H1 2026 sold honesty"*: Burger King openly admitting decline, Dove turning unfiltered Reddit reviews into creative, Aerie putting Pamela Anderson against AI beauty standards. Finch's May-2026 campaign is the same move inside our lane. **This cuts against Alt. Ego's premium/cinematic default** (`feedback_content_visual_defaults`: premium/cinematic/minimal, dark theme). ⚠️ **This deserves a deliberate decision, not a drift.** The resolution I'd argue for: keep the *cinematic* production grade (it's the differentiator against a cohort of solo devs with no content), but **swap the copy register from aspirational to unflinching** — honest is not the same as soft. "Here is exactly what it costs" is honest *and* high-status. "It's okay if you didn't" is honest and low-status. Alt. Ego takes the first.

**3. "-maxxing" is Alt. Ego's native language and it peaked in 2026.**
Looksmaxxing → auramaxxing → smellmaxxing → solo-maxxing → career-maxxing. Gen Z now narrates identity as **continuous, named, publicly-performed optimization** — which is Astra/Higher-Self framing verbatim, already in the culture, already with a vocabulary. The mental-health backlash (CNBC 2026-07-11, Mount Sinai) is the opening rather than the obstacle: **every player in that space is extractive and appearance-scored.** An identity product that measures who you *are* and what you *kept*, rather than rating how you *look*, has clean counter-positioning against a category that is currently taking public criticism. This is a live top-of-funnel hook seam and the highest-value unexploited thing in the refresh.

**4. Two white spaces — one opportunity, one warning, and they are the same finding.**
- Mainstream habit trackers have **no venture breakout in the window.** Every search returns SEO listicles (Habitica, Loop, Streaks). All the energy is in indie habit-*verification* and now Tomo.
- The men's brotherhood/accountability lane (MANDEM ~10k men, MenUp365, Evolved Men, GMHGM) is **100% small paid communities, zero venture backing, zero breakout marketing.** Nobody has cracked distribution there. That is Brotherhood's exact market and it is wide open — *and* it is wide open because it is hard. Read it as both.

**The one mechanic worth stealing from the refresh (Duolingo):** their stunts work because **the stunt is welded to a product metric** — Duo's on-screen resurrection was contingent on users completing lessons. Copycats do the chaos and skip the weld. **Design constraint for every Brotherhood campaign: the mechanic must resolve through a Prove-Yourself action.** A campaign that can be completed by watching is not a campaign, it's an ad.

**Market context:** Sensor Tower *State of AI 2026* (2026-06-16) — time spent in Gen-AI apps went **17.2B hrs (H1 2025) → 36B hrs (H1 2026)**; Gen-AI app revenue **+232% YoY.** The category is not saturating.

**Refresh honesty notes:** Inc.com returned HTTP 403. **No in-window marketing evidence found for Cluely, Friend, or Cal AI** despite multiple query angles — absence of evidence, not proof of inactivity, but it's the honest read and it's why they were dropped. Solo-Leveling-style self-dev apps (Arise, Ignite, Self Quest, SYSTEM, Monarch) surface **only on TikTok discovery pages** — strong cultural signal, zero verifiable evidence, two unrelated apps share the name "Arise." Tolan/Portola was considered and **not added**: all its hard metrics ($12M ARR, 3M downloads, $20M Series A) are 2025, with 2026 confirmation secondary-source only.

---

## Sources

Accessed 2026-07-28. Tiers: **primary** (company-owned surface), **trade** (industry press), **case study**, **scraped** (SERP snippet / third-party aggregator).

1. **Instagram — @finchcare.** `https://www.instagram.com/finchcare/` — native WebFetch ×2. Bio, 498K followers, format read (static illustrated meme-cards/carousels, pastel, bold text overlay, brand voice), four verbatim on-image copy lines. Tier: **primary**.
2. **X — @finchcareapp.** `https://x.com/finchcareapp` — native WebFetch. Bio, 1,344 followers, joined Mar 2021, Apr-2024 post. Tier: **primary**.
3. **Finch Linktree.** `https://linktr.ee/finchcare` — native WebFetch. Full official handle list, **Finch Creator Program (Airtable)**, Guardians link, merch shop, Discord `finchfam`, FB group `finchfam`, Lofi Beats YouTube playlist. Tier: **primary**.
4. **Apple App Store — Finch: Self-Care Pet.** `https://apps.apple.com/us/app/finch-self-care-pet/id1528595748` — native WebFetch. Subtitle "Daily Journal & Habit Tracker", 4.9★ / **733K ratings**, feature list, **no in-app share/social feature in the description**, community pointed to external platforms, 2026 release notes = bug-fix boilerplate. Tier: **primary**.
5. **Sparrow Apps — "Finch: How a Self-Care App Hit $30M ARR Without VC Money."** `https://blog.sparrowapps.io/p/finch-how-a-self-care-app-hit-30m-arr-without-vc-money` — native WebFetch. **610 active / 2,100 total Meta creatives; 58→660 active creatives Jan-25→Jan-26; 50-60→400-700 creatives/month; identical UGC on Meta + TikTok Ads; Apple Search Ads for brand defence; >$1M/mo Android; top-3 TikTok view counts 63.4M / 45.9M / 33.2M; ad hooks verbatim; 75% women 25-35; geo split; "no ambassador network"; pricing $9.99/mo, $39.99-$79.99/yr; #8 US Health & Fitness.** Tier: **case study** (highest-density single source in this brief; the creative-volume figures are single-sourced).
6. **MediaPost — "Self-Care App Finch Promotes 'Whatever It Takes to Get Through the Day'."** `https://www.mediapost.com/publications/article/415234/...` — native WebFetch. Tagline, jingle lyric verbatim, channels (Roku CTV, Meta, TikTok, organic), **May 2026 / 12-week minimum**, target audience, **Aquinas + Shill quotes verbatim**. Tier: **trade**.
7. **Chief Marketer — "Finch's First Brand Campaign Celebrates the Weirder Side of Self-Care."** `https://www.chiefmarketer.com/finchs-first-brand-campaign-celebrates-the-weirder-side-of-self-care/` — native WebFetch. Media plan (Roku + YouTube TV), **30/60/90s cutdowns**, statics→memes/GIFs for organic, **"active Reddit, Discord, and Facebook communities that drove early growth through word-of-mouth"**, **brand-lift measurement at 4/8/12 weeks + impact on performance-media cost**, Shill + Weir quotes. Tier: **trade**.
8. **Campaign US — "Finch's first brand campaign embraces the weird truth about self-care."** `https://www.campaignlive.com/article/.../1958589` — **HTTP 403, could not open.** Its content was recovered only via SERP snippet: **2M daily users**, growth "mostly through word of mouth" since 2021, director **Kirsten Lepore** (Oscar-nominated) via studio **Mathematic**, creative director **Kevin Weir**, 90-second animated musical, "deliberate move beyond performance marketing." Tier: **trade (blocked — snippet only)**. NEXT-PASS VERIFY.
9. **Similarweb — Finch Google Play app profile.** `https://www.similarweb.com/app/google/com.finch.finch/` — native WebFetch. **#4 US Health & Fitness, #204 overall US** (2026-07-26); app-affinity (Discord, Google Calendar, Google Keep, Samsung Health); competitor set incl. Duolingo and Pinterest; developer = **Finch Care Public Benefit Corporation**. DAU/download counts **gated behind login — not recovered**. Tier: **scraped**.
10. **Finch Fandom wiki — Guardians, Tree Towns, Friendship, Goal Buddies, Discoveries, Official Finch Communities.** `https://finch.fandom.com/wiki/...` — **HTTP 402 on direct fetch**; all content recovered via SERP snippets. Guardians mechanic + **title displayed on the bird** + Discord role + sneak-peek channel; Tree Town = friends' birds, Friendship level, Good Vibes, gifts, "last four discoveries," **no ranking**; Goal Buddies = share one goal without exposing others; **community links surfaced in-app at Settings → Community, including r/finch**. Tier: **primary-adjacent (community wiki), blocked → snippet only**.
11. **Finch Help Center — Guardians category + "Entering the Guardians Raffle."** `https://help.finchcare.com/hc/en-us/...` — **HTTP 403 on direct fetch**; recovered via SERP snippet. Guardian funds sponsor one month of Finch Plus, recipients chosen by **raffle**; Guardian-only Discord channels; **custom Discord role with title; the Guardian's birb receives the title**. Tier: **primary (blocked → snippet only)** — corroborates ref 10 from a second Finch-owned surface.
12. **TikTok — @finchcare profile and individual video pages.** `https://www.tiktok.com/@finchcare` and `/video/7611803778399931661` etc. — **native fetch returned "TikTok - Make Your Day" only, twice.** Bio, **465.3K–477.4K followers, 12.7M likes**, and ~11 verbatim captions with hashtags recovered from SERP snippets. Tier: **primary (blocked) → scraped**.
13. **YouTube — youtube.com/@finchcare (+ /shorts).** Existence and Shorts tab confirmed via ref 3 (own Linktree) + SERP. **All stats blocked** (native fetch = footer chrome; Socialblade `/handle/finchcare` and `/c/finchcare` both **403**). ⚠️ `socialblade.com/youtube/handle/finch` (501K subs, created 2012) is a **different channel — rejected**. Tier: **primary (blocked)**.
14. **Reddit — r/finch.** `reddit.com/r/finch`, `/about.json`, `old.reddit.com`, `redlib.catsarch.com` (**403**), `frontpagemetrics.com/r/Finch` (**404**), `subredditstats.com/r/finch` (empty; site self-reports stale data post-API-lockdown). **NO quantitative data recovered.** Existence + official status via refs 10 and 7. Tier: **fully blocked on data**.
15. **Lemon8 — user friend-code posts.** `lemon8-app.com/@brandolphin/...` ("Finch App Friend Code: Add Me! Let's Connect & Be Self-Care Buddies 🐦"), `@magnific3ntmilli3/...` ("Unlock Finch App Friendship Levels: Get Uber Besties & Friend Codes!") — via SERP. Evidence that the friend code is the propagating artifact. Tier: **scraped**.
16. **Founder background.** Paste Magazine, Yoga Journal, Medium (`@skuni`, "A look back on Finch's first year") via SERP — founders **Thomas Aquinas Nugraha Budi ("Nino Aquinas") and Stephanie Yuan**, ex-Quora, lived depression/anxiety, quit day jobs, launched 2021. Tier: **trade → scraped**.
17. **bugatti 2026-07-28 — Verification-Layer Cohort Sweep.** `JARVIS/wiki/raw/agents/bugatti/2026-07-28-verification-layer-cohort-sweep.md` — read in full. Finch verification = **none, none roadmapped**, user request unimplemented. Product read owned by bugatti; **not re-derived here**. Tier: **internal**.
18. **Internal — `areas/alt-ego/ig-format-spec.md`, `areas/alt-ego/pattern-library.jsonl`, `areas/alt-ego/marketing-stack.md`, `areas/alt-ego/ferrari/state.md`.** Read for the reject list, prior comp decodes (Momo 06-26, Habitica 07-06, send-first 07-10), and the free production stack. Tier: **internal**.
19. **90-day reference-list refresh sweep** (dispatched in parallel this run, returned post-draft). Supplied the Still-on / Dropped / Added pass and the four addendum reads. Independently corroborated the Finch campaign from a third angle and added detail this brief's own fetches did not have: **launch ~2026-05-21**, agency = **Weirwork (one-person microagency, Kevin Weir ex-Droga5)**, and the campaign's self-description *"our little ways of coping so we don't go insane."* Key primaries it surfaced: TechCrunch (Lovable 2026-03-11; Granola Apple Watch 2026-07-28), TechTimes (Perplexity $200M 2026-06-08; Higgsfield 2026-06-30), BusinessWire (**Tomo $5M seed, 2026-06-25**), CNBC (**maxxing backlash, 2026-07-11**), Ad Age (Duolingo × Charli XCX), Marketing Dive H1-2026 roundup, Sensor Tower *State of AI 2026* (2026-06-16). Tier: **mixed trade/primary — see the refresh honesty notes in the addendum for what was thin.**

### Triangulation notes

- **"Finch is paid-led, not organic-led" (LOAD-BEARING):** single-sourced to the sparrowapps case study [5] for the creative-volume numbers, but **independently corroborated in shape** by the trade press [6][7], which describes the May-2026 brand campaign as "a deliberate move beyond **performance marketing**, which carried the app from launch to 2 million daily users." Two independent sources agree Finch's engine to date was performance marketing. The *specific* figures (610/2,100/400-700) remain **single-source**.
- **The brand-account-in-user-voice decode (LOAD-BEARING):** rests on ~11 verbatim captions recovered from SERP snippets [12], each attributed to a `tiktok.com/@finchcare/video/...` URL. The captions are the evidence and they are verbatim; the *inference* (that this is deliberate UGC laundering) is mine. **Confidence: high on the captions, medium-high on the inference.** A clipping of the profile would settle whether these are reposts, commissioned creator assets, or in-house writing.
- **Guardians title-on-bird:** **dual-sourced** across two Finch-owned surfaces [10][11]. Confirmed.
- **"No share artifact":** an **absence claim**, argued from the App Store description [4] (no in-app social/share feature listed), the Fandom feature pages [10] (Discoveries and Tree Town are both in-app-only), and a direct negative search for a Finch "wrapped"/recap. **Absence of evidence, well-searched.** A clipping of the app itself would be the only way to make this confirmed.
- **"No ambassador network" [5] vs. "Finch Creator Program" [3]:** **direct contradiction.** Primary (Finch's own Linktree) beats case study. Reported as refuted, with the program's terms flagged unrecovered.
- **Rejected outright:** the 501K-subscriber YouTube figure (wrong channel, 2012 creation date [13]); any r/finch member count (none exists in this brief).
