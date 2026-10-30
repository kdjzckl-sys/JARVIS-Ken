---
agent: ferrari
query: "watch reels on competitors that we have to go against like imprint, status archetype, etc. reverse engineer how they market their reels and apply our own schema to them to build a brand from the ground" (PRISM dispatch, 2026-10-28)
date: 2026-10-28
revision: v2 (autoresearch retry 1, written 2026-10-30; supersedes the v1 brief at the same date only if it scores higher)
mode: analyze
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: Imprint, Status, Archetype/Dimensional, Co-Star, The Pattern, Finch, Umax. Reel marketing teardown plus Alt. Ego's reel brand
top_finding: "Any explicit ask in caption or on screen ran 2.71x its own account's median reach vs 0.97x without (n=25 vs 109, 5 accounts, all 5 agree, bootstrap P(better)=0.999); the 18 engagement asks inside that (send / comment / code / rate) ran a median 3.4x. Reels with no visible share mechanic ran 0.34x (n=29, 7 accounts, 6 of 7 agree). New on 10-30: Status's distribution never lived on its own socials (X @thestatusai: 2 posts, 11.8K followers). It lives in a fan-run subreddit, r/statusAI, where users trade invite codes for in-game energy: 100+ posts since 2026-08-01, latest 2026-10-13."
ingest_diagnostic:
  successful_live: [tiktok, youtube_shorts, x]
  blocked_with_workaround: [instagram, reddit]
  fully_blocked: []
  notes: "TikTok and YT Shorts: profile SSR JSON + yt-dlp listings on 2026-10-28 (corpus.jsonl, 158 reels watched, 134 scored). Instagram: profile walled, Meta Ad Library used for Imprint (10-28). X (10-30): x.com logged-out HTML returned title, follower and post counts for 2 handles; nitter.net returned a 12,341-byte shell with no profile data for both; xcancel.com returned HTTP 451. Reddit (10-30): www.reddit.com/search.json returned HTTP 403 'Blocked'; PullPush archive (api.pullpush.io) returned submissions and comments."
revisions:
  - { iter: 1, prior_score: 17, new_score: 18, ts: 2026-10-30T13:38:51, source: autoresearch_loop }
---
# Competitor reels: teardown and Alt. Ego's reel brand from the ground up (v2)

## How to read the tags
Every number carries its source and the date it was pulled.
- `[corpus 10-28]` = `os/altego/competitor-reels-lab/corpus.jsonl`, built from TikTok profile SSR + yt-dlp on 2026-10-28. Reach multiples are each post's views over its own account's median.
- `[stats L#]` = a line of `os/altego/competitor-reels-lab/analyze_out.txt`. **P** is `P(better)`: the bootstrap probability that the cell's median log-reach beats the rest of the corpus (defined in `analyze.py` line 4). **wk** = accounts where the effect points the same way.
- `[AdLib 10-28]` = Meta Ad Library, logged out. `[AppStore <id> 10-28]` = the App Store listing as recorded in `ACCOUNTS.md` / `TEARDOWN-*.md`.
- `[x.com 10-30]` = logged-out x.com HTML. `[PullPush 10-30]` = api.pullpush.io Reddit archive.
- `[not re-checked]` = carried from v1's lab file and not re-pulled on 10-30.

## TL;DR
The competitors that won on reels did three things. They gave the viewer a job: any ask 2.71x, engagement asks 3.4x `[stats L31; PATTERNS.md L12]`. They put a full sentence about the viewer on frame one: 15+ words ran 1.75x and 8-14 words ran 0.58x, with 8 of 8 accounts agreeing `[stats L47-48]`. And they shot one unbroken take. None of them won by showing the product or by looking expensive.

The 10-30 pass on X and Reddit adds the missing half. **The ask in the reel only works because something downstream catches it.** For Status, that catch is a Reddit invite-code economy that has kept running after its official accounts went quiet. For Imprint, it is word of mouth that repeats its ad line, "replace doomscrolling." So Alt. Ego's reels need a catch built before the first post: the `?via=` link plus a reward for the person who refers. Full lab: `os/altego/competitor-reels-lab/`; headline doc: `BRAND-FROM-GROUND.md`.

## Reference list (refreshed this run)
- **Still on:** Finch (posts several times a week; every post since September at 0.04-0.18x its median `[corpus 10-28]`). The Pattern (dropped its title-card format in September and reach fell about 5x `[corpus 10-28]`). Dimensional (3 TikTok posts since 2025-08 `[corpus 10-28]`). Tomo, Yope, Erly, Instinct and Friend are carried from the 09-14 list and were not re-checked.
- **Added: Imprint**, the "Imprint: Learn Visually" app. Seller: Polywise, Inc. `[AppStore id1482780647 10-28]`. Imprint is the one competitor spending now: at least 30 active Meta creatives, most started 2026-09-24 `[AdLib 10-28]`. Its organic channels are dead: YT Shorts dormant since 2024-07-28 with a 175-view median `[corpus 10-28]`; X @ImprintApp shows 0 posts and 4 followers and joined June 2018 `[x.com 10-30]`.
- **Added: Status**, "status - sims but social media". Seller: WishRoll Inc. 210K ratings at 4.6, v1.9.62 dated Sep 28 `[AppStore id6596771144 10-28]`. Its TikTok accounts went quiet in July 2025 `[corpus 10-28]`. X @thestatusai shows 2 posts and 11.8K followers and joined February 2020 `[x.com 10-30]`. r/statusAI is alive: 100+ submissions since 2026-08-01, the most recent 2026-10-13 `[PullPush 10-30]`. That count is the API's 100-row cap, so the real number is at least 100.
- **Dropped:** Umax as a content reference (last TikTok post 2024-03-16 `[corpus 10-28]`). Co-Star as a *current* reference (dark since 2025-08-06 `[corpus 10-28]`; its 2024-25 posts remain the best identity-meme evidence we have). "Archetype - Identity Blueprint": TikTok private and its 2 YT shorts at 7 and 3 views `[corpus 10-28]`. The app that ships Alt. Ego's exact mechanic (myarchetype.app) is private and dead `[not re-checked]`.

## Live ingest

### Instagram (blocked, worked around)
- Native: `@imprintapp` (linked from imprintapp.com `[ACCOUNTS.md L11]`) showed "Profile isn't available" logged out, and the public profile API returned 429 twice `[10-28]`. A crawler-UA og-tag fetch was refused by the permission layer and not retried.
- Workaround: Meta Ad Library, Imprint only `[AdLib 10-28]`. These are the top 10 active ads by the Library's impression sort:
  - "pov: how it feels getting addicted to this psychology game instead of doom scrolling", over about 40 rapid stills.
  - A two-column "boring AF doomscroller | most interesting in the room" ledger, in 3 variants.
  - A podcast-mic tier list, "how to become disgustingly educated", with Imprint ranked S-tier at 13.5s.
  - "My girlfriend didn't recognize me after I got addicted to Duolingo for Finance".
  - A 127s 3D-animated "POV: you switch from Instagram to Imprint".
- Ads carry no public view counts, so none is scored. Cadence: UNMEASURED.

### TikTok (live)
- Coverage: 7 accounts; 129 reels collected, 117 watched and scored `[corpus 10-28]`.
- Cadence: Dimensional shipped a 12-entry shadow series between 2025-06-27 and 07-22. Status's `@cl16flitter` posted roughly weekly from Dec 2024 to Feb 2025. Finch and The Pattern post several times a week `[corpus 10-28]`.
- Top-signal posts `[corpus 10-28]`:
  - Co-Star, "how it feels to not be obsessed with anyone...": 1.6M views, 59.9x, 28.1K shares.
  - Finch, "when the iced coffee hits": 813K, 29.2x, 18.8K shares.
  - Dimensional, "How ENTJs look after pushing so hard for success...": 102K, 11.8x.
  - Status, "Me accidentally mentioning to randoms that i made a game... lmk if you wanna test!!": 61K, 6.2x, 517 comments.
  - Umax, "My bro needed to glow up...": 1.2M, 2.6x, 6,121 saves.
- Dimensional's shadow series as a whole: 2.71x median, n=15 `[TEARDOWN-dimensional.md, not re-checked]`.
- Comment ops: founders and teams answer comments on camera (Status, Umax, Dimensional). Umax turned "we need Android" into a three-post arc ending in a launch, with 957 comments on the payoff `[corpus 10-28]`. Comment text itself was not read.

### YouTube Shorts (live)
- Imprint `@imprintapp/shorts`: 19 shorts, median 175 views. An in-app quiz card ("The Pratfall Effect... A/B/C/D") ran 11.4x. The same "How to use contrasting" short was posted twice and got 2,759 vs 73 views, 38x apart on identical content `[corpus 10-28]`.
- Archetype `@ArchetypeApp`: 2 shorts, 7 and 3 views `[corpus 10-28]`.

### X (live, counts only)
- Native x.com, logged out, returned the profile title plus counts in HTML `[x.com 10-30]`:
  - `@ImprintApp`: 0 posts, 0 following, 4 followers, joined June 2018.
  - `@thestatusai`: 2 posts, 0 following, 11.8K followers, joined February 2020.
- No post text rendered. Logged-out post counts can undercount, so treat follower counts as the firm read.
- Mirrors: nitter.net returned the same 12,341-byte shell with no profile data for both handles; xcancel.com returned HTTP 451.
- Not attempted on X: Dimensional, Co-Star, Finch, The Pattern, Umax.
- Read: neither competitor uses X as a channel. Status's 11.8K followers on 2 posts are an audience parked there, not one being worked.

### Reddit (blocked natively, recovered via archive)
- Native: `www.reddit.com/search.json` returned HTTP 403 "Blocked" `[10-30]`. Workaround: PullPush archive `[PullPush 10-30]`.
- **Status, r/statusAI** (fan-run, not an official account):
  - "How to stack energy in Status Ai (Easy Guide!)", 2026-07-20, score 61, 29 comments. The guide says to "find other r/statusAi posts or the megathread... and put your referral/invite into it." Invites earn in-game energy, so the subreddit is a referral marketplace.
  - "Really hope this is still real", 2026-03-09, 11 comments, points to statusai.com/faqs.
  - "Social media style alternatives", 2025-12-20, 6 comments: users asking what replaces Status. That is churn intent we could catch.
  - "Development of StatusAI", 2026-08-13.
- **Imprint** (organic mentions, no owned subreddit found):
  - r/lifelonglearning "My must haves for daily learning (updated 2026)", 2026-02-12, score 101, 11 comments, ranks it "#1- imprint, it cost a little bit of money".
  - r/IWantToLearn, 2026-10-09, lists it with Nerdsip and Yuno as "apps to replace social media".
  - r/Regrets, 2026-10-07: "I also got the imprint app".
  - The organic frame, replacing social media, is the same one its top paid ad runs ("instead of doom scrolling"), so Imprint's paid and word-of-mouth positioning agree.
- Collision: "Imprint" search results are polluted by Imprint, the co-brand credit-card issuer (r/CreditCards and r/enshittification, 2026-10-08/09). Any Reddit or search listening on Imprint needs a "learn" / "app" filter.
- Not attempted on Reddit: Dimensional, Co-Star, Finch, The Pattern. The query "dimensional personality app" returned no on-topic posts in the top 4.

## Decoded patterns
- **Hook:** a full sentence on frame one about the viewer, naming a type and its failure mode.
  - 15+ words: 1.75x vs 0.92x for the rest. n=44, 6 accounts, P=0.996, 4 of 6 agree `[stats L47]`.
  - 8-14 words: 0.58x. n=26, 8 accounts, P=0.005, 8 of 8 agree `[stats L48]`.
  - Identity hooks: 3.01x. n=16, only 2 accounts, P=0.976, status "open". Two accounts is not enough to call it.
- **Loop: the ask plus a catch.**
  - Any explicit ask: 2.71x vs 0.97x. n=25/109, 5 of 5 accounts `[stats L31]`.
  - Self-identify-in-comments: 1.41x, n=53/7. Save-as-reference: 1.35x, n=33/6. No visible mechanic: 0.34x, n=29/7 `[stats L65-67]`.
  - What catches the ask, per competitor: invite codes feeding the r/statusAI referral megathread `[PullPush 10-30]`; Finch's "send this to..."; Dimensional's "comment your type"; Umax's "rate him out of 10" `[corpus 10-28]`.
- **Buyer (observed, not demographic):**
  - People who already type themselves: MBTI in Dimensional's hooks, astrology on Co-Star `[corpus 10-28]`.
  - People actively trying to swap doomscrolling for something that improves them: Imprint's ads `[AdLib 10-28]` and r/IWantToLearn `[PullPush 10-30]`.
  - Status users who go looking for a replacement when the app stalls `[PullPush 10-30, 2025-12-20]`.
  - **Age band: UNMEASURED.** v1's "16-28" had no source and is withdrawn. App Store age ratings or Meta Ad Library audience data are the next places to look.
- **Cadence:** cheap and serial. The best series costs one person, one sound and about 8.7 seconds. The costliest formats (street interviews, event trailers, 60s founder talks, the 127s animation) are among the weakest performers `[corpus 10-28]`.
- **Audio:** original audio ran 0.79x reach, effect 0.69, n=28, P=0.065 `[stats L4]`. The startup-reels lab found original 2.99x. The two disagree, and our own posts settle it.
- **Metric being optimized:** comments and shares on organic; installs on Imprint's paid (ads carry no counts, so this is inferred from the CTA type).
- **Spec map:**
  - *In spec and built:* shadow in every reveal, fit check, guest run, `?via=` tags, landing at `/app?start=1`.
  - *In spec, not built:* a per-commenter DM link with its own `?via=` tag (Kenneth hand-tags for now).
  - *New from v2:* a referral reward for the referrer, the Alt. Ego version of Status's energy-for-invites.
  - *Not in any reel spec yet:* shadow and House names for 9 of 12 archetypes; these must be pulled from the engine.

## Concepts (the five pilots; full shot lists in BRAND-FROM-GROUND.md)
All five are video and founder-captured: phone, daylight, finished free in CapCut or the IG editor. There are no generatable shots because Kenneth called free AI video "horrible" on 10-26 and rejected the stock-footage family on 10-28.

1. **Shadow Roll #1, Warrior** (@altdotego, top, 9s, one take).
   - Hook: "How Warriors look after training through the rest day they swore they'd take because resting felt like falling behind" (21 words, inside the 15+ band).
   - Header: "WARRIOR Â· shadow: the Destroyer" in cyan.
   - CTA: "comment your archetype. send this to the Warrior who hasn't taken a rest day since June."
2. **Shadow Roll #2, Lover** (@altdotego, top, 8s): a friend on a couch rereading a text. Header "LOVER Â· shadow: the Addict" in violet; CTA "send it."
3. **How it feels, Hero** (@altdotego, top, 7s; the faceless test): Kenneth's own daylight road or track footage under a white text band. Caption "Hero. shadow: the Striver" plus a send-to CTA.
4. **Built it #1** (Kenneth personal, mid, 10s): his face, not talking, over a maker confession to one niche ("guys who've taken every personality test"). It ends "comment READ and I'll send it to you", and every reply gets a `?via=` DM link. This is Status's "lmk if you wanna test" (6.2x, 517 comments `[corpus 10-28]`) translated.
5. **Did we get you right? #1** (Kenneth personal, mid/bottom, 25-35s): a friend guesses his own archetype, takes the test on Kenneth's phone, reads the result and shadow aloud, and answers the fit-check question. Caption: "guess his archetype before 0:15".

## Connect to Alt. Ego
- Funnel stage served: top (concepts 1-3) and mid (concepts 4-5).
- Loop fed: acquisition, through the comment, share and referral loop.
- Metrics and kill rules (BRAND-FROM-GROUND.md):
  - `?via=` intake starts per 1,000 views.
  - Comment rate at or above 0.5% on Shadow Roll posts.
  - READ comments on at least 3 of the first 6 Built-it posts.
  - New: share of intake starts arriving through a referrer's `?via=` rather than a post's, which shows whether the catch works.

## Where I'm uncertain
- **Instagram is still almost absent, and IG reach is the north star.** For Imprint's organic IG, clip `https://www.instagram.com/imprintapp/reels/` into `queue/clippings/` via the Web Clipper and re-run.
- **X shows counts but no content.** The 11.8K vs 4 follower split is solid. What Status's 2 posts said, and whether they drove anything, is unknown.
- **The r/statusAI read is volume, not causation.** 100+ posts in 90 days proves a live community. It does not prove the referral megathread drives installs; that would need the megathread's comment count over time.
- **Most organic competitors are dormant.** We are learning from their 2024-25 launch windows, not their current play.
- **Light vs dark does not separate in this corpus.** The light call rests on Kenneth's taste, the showcase lab (dark 0.37x) and staying distinct from the dark-gold look of archetype apps.
- **Friends' faces on @altdotego override the stored "faceless brand" default.** That is Kenneth's call; concept 3 is the faceless lane if he says no.
- **Every `[not re-checked]` figure** (Dimensional's 2.71x series median, myarchetype.app status) rests on the 10-28 lab files alone.

