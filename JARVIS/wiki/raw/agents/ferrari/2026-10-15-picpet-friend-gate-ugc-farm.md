---
agent: ferrari
query: Live-ingest PicPet (O3O Labs, a16z speedrun SR006) across IG/TikTok/YT Shorts/X/Reddit; decode the friend-required growth loop. Three questions are the invite surface, the first-session ask, and whether the content side is a creator farm (maybach 2026-10-11 #2, run after bugatti's 10-14 deep-map)
date: 2026-10-15
mode: analyze
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: PicPet (O3O Labs Inc., iOS id6742077014). US distribution and friend-gate loop read. Taiwan, the core market, is out of scope.
top_finding: "PicPet's US growth runs on paid creators, not organic content. The brand accounts are close to empty (IG @picpet.app 680 followers and 1 post; TikTok @picpet.app 31 followers and 4 videos). Content comes from a paid UGC farm, which a 10-04 Reddit job post prices at $600/mo base plus bonuses. It ran in two waves. Wave 1 started 03-25, after the 03-12 global launch, and pitched couples ('spice up long distance', the same caption on two different channels). Wave 2 started 08-15 and pitched US middle and high school friend groups (back-to-school, hoco, '6th grade'). In wave 2, 10 of 15 sampled YouTube channels were opened between 09-03 and 10-09, and their bios read 'PicPet Ambassador' or 'Search PicPet in the App Store'. Wave 2 lines up with the US ratings jump (109 on 08-07 to 1,148 on 10-06), but that doesn't prove it caused the jump. The gate itself asks for one named friend, not a count. Unlike Focustown's 5-friend gate, it has produced no 'add me' stranger threads anywhere I could reach."
ingest_diagnostic:
  successful_live: [instagram, tiktok, youtube_shorts]
  blocked_with_workaround: [x, reddit]
  fully_blocked: []
  notes: "App Store sellerUrl points to IG @picpet.app; picpet.app links IG plus Discord. IG: default-UA fetch has no og tags, so I used og:description via the facebookexternalhit UA (control @altdotego read 9/5/0). Threads: og via the same UA. TikTok: SSR user-detail JSON for 15 handles (statusCode 0 = exists, 10221 = absent, 10222 = private/empty). YouTube: ytInitialData search (sorted by date) for 'picpet' and 'picpet app', then each watch page for publishDate, views and channelId, then each channel /about for join date, subs and video count. 36 Shorts and 15 channels. X: native returned 404; api.fxtwitter.com found no official account (@picpet is an unrelated 2015 personal account in Milan; @picpetapp, @picpet_app and @PicPetApp are absent). Reddit: native about.json returned 403; api.pullpush.io returned submissions and comments for 'picpet', with pre-2025 and picept.ai name collisions removed. Discord: invite API with counts. Support FAQ: Notion public loadCachedPageChunk API. Not reached: TikTok video-level captions, views and comments; IG post and story content; the in-app invite screen; App Store privacy labels (contact sync)."
---

# PicPet: one-named-friend gate, paid UGC farm, App Store search in between

## TL;DR

In the US, PicPet runs the same three-stage machine Focustown ran: a paid creator farm, then App Store search, then a friend gate. The owned accounts contribute almost nothing. The variable that differs is the gate. PicPet asks for **one named close friend** where Focustown asked for **five of anyone**, and the stranger-recruiting spillover that filled r/focustown doesn't appear anywhere for PicPet.

## Reference list (refreshed this run)

US iTunes ratings, pulled first-hand 2026-10-15 with the iTunes lookup API. Deltas are against the 09-29 pull (16 days).

- **Still on:**
  - **Focustown** 7,035 → **7,886** (+851, about 53/day). It shipped 10-15 (v2.2.10). Still the fastest grower on the list.
  - **Wayk** 19,487 → **19,975** (+488, about 30/day).
  - **Yope** 10,626 → **10,808** (+182).
  - **Erly** 15,944 → **16,026** (+82).
  - **Tomo** 195 → **211** (+16). Still flat; the owned TikTok is still one video (10-13 read).
  - **Finch** is carried from 10-13 (TikTok @finchcare 481.7K) and wasn't re-pulled this run.
  - **Archetype** 21 → **23**. Negative control.
- **Added:** **PicPet.** Handles were verified at ingest: IG @picpet.app, TikTok @picpet.app, Threads @picpet.app, Discord "PicPet Worldwide", and no X account. US ratings 1,227 and TW 13,761. It belongs on the list for the mechanism. Its owned content isn't breaking out.
- **Off watch-for-drop:** **Shapes** shipped v1.22 on **10-09** after 8+ weeks dark (2,588 → 2,607). The 09-29 drop trigger is cleared.
- **Dropped:** none.
- **Note on PicPet US velocity:** 1,148 (10-06) → 1,227 (10-14, bugatti) → **1,227 (10-15)**. That's about 9.9/day across 10-06 to 10-14 and +0 over the last day. One flat day could be API caching, so I'm not calling a slowdown yet. Bugatti's 10-28 re-pull is the test.

## Live ingest

### Instagram
- **Accessed:** @picpet.app shows **680 followers, 0 following, 1 post** (og:description via the FB crawler UA, 2026-10-15). It's the App Store `sellerUrl` and the support FAQ's contact channel ("DM us on Instagram @picpet.app"). **Blocked:** the one post, stories and comments (walled; no post-level content).
- **Cadence:** effectively dormant on the grid (1 post). Per a US user's report (r/IsItBullshit, 2026-04-10, single source), the account works through **follows and stories**, not grid posts: it "followed about everyone from my school", reposted "reels and videos on their stories recycled from tiktok", and ran "first 50 to join the app will be in a airpod giveaway", with the join code posted to a **close-friends story**.
- **Hook patterns:** not observable on the grid.
- **Top-signal posts:** n/a (1 post, unread).
- **Context:** **Threads @picpet.app** has 1.8K followers and 27 threads (og, 10-15). It's larger than IG, which fits a Taiwan-led base, since Threads is where the founder's previous app Dila broke out (bugatti 10-14 [1]). I couldn't read the Threads content.

### TikTok
- **Accessed (SSR profile JSON):** @picpet.app has **31 followers, 4 videos, 59 likes**, created **2026-04-10**. Bio: "the hottest social media startup in the world--500k+ users and counting! download PicPet now on the App Store!" **Blocked:** video-level captions, views and comments for every account.
- **The creator layer** is where the volume is. Every account below exists and was read live:

| Handle | Created | Followers / videos / likes | Bio |
|---|---|---|---|
| @kat91889 | 2026-03-17 | 74 / 96 / 11.7K | "life lately… Picpet App" |
| @lifeewithkp | 2026-03-19 | 18 / 39 / 2,402 | "documenting the good stuff with picpet" |
| @clairesjournals | 2026-03-02 | 12 / 7 / 676 | (blank), named in the IsItBullshit post |
| @lifewithlexx16 | 2026-01-23 | 207 / 16 / 26 | "Search "PicPet" in the App Store" |
| @graciewep | 2025-05-26 | 41 / 27 / 779 | "PicPet Partner" |
| @rosiejdaye | 2026-09-04 | 40 / 41 / 642 | "PicPet Ambassador" |
| @annieluvspets | 2026-09-08 | 45 / 25 / 999 | (blank) |
| @record.withanthony | 2026-09-14 | 31 / 20 / 538 | "Search "PicPet" in the App Store to document your entire school year!" |
| @nikita.picpet | 2026-09-16 | 25 / 9 / 335 | "Search PicPet on the App Store" |
| @daes_picpet | 2026-10-09 | 9 / 2 / 5 | (blank) |

- **Cadence:** not measurable per video without captions. The video counts above (9–96 per account inside 1–7 months) mean multiple posts a week per creator.

### YouTube Shorts
- **Accessed (live):** **36 PicPet Shorts across 15 channels**, all with publish date, views and channel join date. No owned PicPet channel was found.
- **Two waves, dated:**
  - **Wave 1, couples and long distance (03-25 → 05-03, 12 Shorts).** Nat (@lifewithnat00) **joined 03-25 and posted that day**, and Kyle (@lifeewithkp) joined 03-26. Both carry the **identical caption** "Ahhh I love picpet 🥹 awesome way to spice up long distance #picpet #longdistancelove", and Nat posts it under 4 video ids, Kyle under 3. Views run 1,000–2,403. Taylor.life.19 is the third account ("#couple #picpetwidget"). The global storefront release was **03-12** (bugatti [5]), 13 days before the first Short. A same-period r/SumoneApp post (03-26) pitches PicPet as "similar to sumone… for couples".
  - **Wave 2, back to school (08-17 → 10-15, 24 Shorts).** The first is erika (joined 08-15, posted 08-17). Then **9 channels joined in 09-03 → 10-09**: ashhh1975 09-03, Rosie 09-04, Annie Broom 09-07, Gracie Weber 09-09, Isabelle Hernandez 09-10, Anthony Jimenez 09-14, Nikita PicPet 09-16, Raef 09-21, dae 10-09. **20 of the 36 Shorts are dated 09-13 or later.** Captions: "Download picpet for the upcoming school year!", "How to fix your social circle with PICPET!!", "BEST hoco tips!! … #highschool #freshmanyear PAID AD", "#6thgradegoals … PAID AD", "How to document your entire school year".
- **Reach:** views per Short run **0–8,705** (median about 1,200). Channels have **3–83 subscribers**. That's volume seeding, not breakout. The top Shorts are Annie Broom's "I loved this year because of this!" at 8,705 and Isabelle Hernandez's "Don't forget to make a PicPet!!" at 6,072.
- **Top-signal posts:**
  1. Annie Broom, 10-06, "I loved this year because of this!": 8,705 views, nostalgia framing aimed at a school year.
  2. Isabelle Hernandez, 10-10, "Don't forget to make a PicPet!!": 6,072 views, an imperative with no hashtags.
  3. Annie Broom, 10-05, "Favorite school hack!": 3,772 views, "hack" framing.
  4. Nikita PicPet, 09-29 and 10-14: about 1,170 views each, disclosed as **"PAID AD"** in the caption.

### X
- **Accessed:** no official account. fxtwitter returns 404 for @picpetapp, @picpet_app and @PicPetApp. **@picpet** exists but belongs to an unrelated personal account (Milan, joined 2015, 150 followers, empty bio). Native x.com returned 404. **PicPet doesn't run an X channel.** That fits a teen/couple consumer audience and a Taiwan base.

### Reddit
- **Accessed via PullPush** (native about.json 403). There's no r/picpet activity. **4 on-topic 2026 submissions:**
  1. r/SumoneApp, 03-26: "guys i build an app similar to sumone!… for couples". Builder-voice launch post.
  2. r/IsItBullshit, 04-10: the school mass-follow, recycled-TikTok stories, AirPods giveaway and close-friends join-code report above. It names @kat91889 and @clairesjournals as "unreal… spam posting promotion".
  3. r/ucla, 05-08: "my virtual pet is literally on its deathbed because none of my friends will open the app… link in the comments". Its voice and placement fit the seeded-post pattern, but **I can't distinguish it from a genuine user**, so it's flagged and not counted.
  4. r/UGC_forhire, 10-04: **"PicPet UGC Creators ($600/Month + Bonuses)… Post each video to Tiktok, Instagram Reels and Youtube Shorts… some creators earning $10k+/month… backed by a16z Speedrun."**
- **Comments:** 7 UGC applicants (09-29 → 10-09) list PicPet as past or target work. One Tokyo creator cites "100+ app videos since May 2026 for ElevenLabs, Praktika, FacePlay, PicPet". So the farm recruits **non-US** creators to post US-school content.
- **Discord** "PicPet Worldwide" has **910 members, 65 online**, and was created **2026-02-05** (snowflake). It's a small community, not a growth surface.

## The three questions, answered

**1. Invite surface.** The gate needs **a named friend**: "you need at least one friend to start" (support FAQ, verbatim). The artifact is a **join code**, per one US user's report that the code sat on a close-friends IG story. The domain is wired for **link invites**: `picpet.app/.well-known/apple-app-site-association` claims **all paths (`/*`)** for the app bundle `O3O.PicPetNewVersion`, with Firebase auth paths excluded, so any picpet.app link opens the app. That's the standard setup for an invite link (inference; I never saw an actual invite URL). **Contact sync: unknown**, because the privacy labels weren't reachable. Inviting a friend unlocks PicPet+ free (bugatti P3), so the referral is paid for with the subscription.

**2. First-session ask.** The FAQ answer to "How do I start?" is **"Add a friend, pick a pet, and start dropping pics!"** The friend comes **before any value**. There's no solo mode, no preview and no reveal. The obligation then carries retention: "If you ignore it for too long, it might… not make it."

**3. Creator farm?** **Yes, and it's disclosed.** Five independent signals point the same way: the paid job post with prices, "PicPet Ambassador/Partner" bios, "PAID AD" captions, one caption duplicated across two channels, and channels opened within days of each campaign start. That makes **4 of the last 5 "organic" lane stories decoded** that turned out to be paid or agency distribution (Tomo, Focustown, Erly, PicPet). Maybach's prior holds.

## Decoded patterns

- **Hook:** occasion plus group-identity hooks pinned to a calendar moment ("for the upcoming school year", "hoco tips", "your friend group needs this", "spice up long distance"). The hook names a **group the viewer already belongs to** and a **moment that's about to happen**. It never names the pet. The pet appears as the payoff. That's a variant of the identity hook (les-00002), aimed at the friend group rather than the individual.
- **Loop:** UGC Short → bio says "**Search PicPet in the App Store**" (no link-in-bio, the same as Focustown) → install → first session demands one named friend → code or link invite → shared pet that **dies unless each member posts a real photo** → coins and PicPet+ (free for inviting). Acquisition is paid. Activation and retention are viral and obligation-based.
- **Buyer:** in the US, **middle and high schoolers in an existing friend group** (wave 2) and couples (wave 1). The app is rated 9+. This is younger than any Alt. Ego target.
- **Cadence read:** brand IG has 1 post, TikTok 4, Threads 27, X none. The farm runs 10+ creators at multiple posts per week each, mirrored to TikTok, Reels and Shorts. Volume picks up into each calendar moment: global launch in March, back-to-school in August and September, homecoming in October.
- **Metric being optimized:** **App Store search installs → groups formed.** It isn't optimizing follows: the owned accounts aren't being grown at all.
- **US ratings vs the farm:** wave 2 starts 08-15/08-17, and US ratings ran 1.1/day (07-07 → 08-07) then 17.3/day (08-07 → 10-06). That's consistent with the farm. But October has the **densest** posting (13 of 36 Shorts) and a **slower** rate (9.9/day 10-06 → 10-14). Either the farm isn't the main driver, or back-to-school word of mouth was and the farm rode it, or a rating-prompt change (v2.4.4 → v2.8.0) inflated August–September. **Unresolved.**

### Spec map (Alt. Ego)

Lead with the gaps that are in spec but not built:

- **In spec, not built: record who invited whom.** PicPet's whole loop hangs on the code or link carrying the inviter. Alt. Ego's 10-05 brief found the app can't record it (no invite column, query string dropped client-side). A one-named-friend gate is worthless if it can't be attributed.
- **In spec, not built: a shared object that degrades when one member misses.** Brotherhood shows individual standing ("0 kept, 0 missed", 10-13 prod check). I found no shared state that visibly suffers when one member doesn't show. PicPet's obligation is collective: the pet dies for everyone. Bugatti's "the group can't progress without your proof" translation needs that shared object.
- **In spec and built:** the friend ask exists ("Invite your people", "Name who carried you"). Alt. Ego deliberately puts it **after** the solo reveal. PicPet's evidence doesn't argue for moving it earlier, because PicPet offers no solo value to put first.
- **New, and it supports the 10-05 call:** **one named friend beats a friend count.** Focustown's 5-of-anyone gate produced 10/19 stranger "add me" posts in a week. PicPet's 1-named gate produced **zero** across every surface I could reach. This is cross-app and n=2 apps, so it's directional. It's consistent with "count attested pairs of named people, never adds."
- **New, a decision for Kenneth, not a recommendation:** a paid UGC farm. The market rate is **$600/mo base per creator**, and 10 creators produce roughly 25–40 Shorts a month at about 1.2K median views. That conflicts with standing preferences (founder-led, Kenneth builds reels; `feedback_altego_reels_manual`). I'm recording the price only.
- **New, not applicable yet:** "Search X in the App Store" as the bio CTA. Alt. Ego is web-first (alt-ego.org), so the equivalent is a memorable URL until the Capacitor build is in the store.

## Connect to Alt. Ego

- **Funnel stage served:** bottom (activation into the first group) and mid (the obligation that holds a group together).
- **Loop fed:** acquisition through invites, and retention through group obligation.
- **Metric it should move:** **share of wave-2 signups with a recorded inviter.** Target: ≥50% invited-by among week-1 signups, against a currently unmeasurable baseline (0 recorded). Then **D30 for invited vs organic**, since D30 is the number PicPet's founder credits for the speedrun acceptance (bugatti F2).

## Where I'm uncertain

- **What caused the US jump.** The farm's timing fits, the October slowdown doesn't, and a rating-prompt change can't be ruled out without chart-rank history (Sensor Tower and data.ai not reachable).
- **TikTok reach is invisible.** I got profile counts but no video views or captions. The YouTube sample (36 Shorts) may under-represent the farm if TikTok is primary. The job post lists TikTok first.
- **The school mass-follow and close-friends code is a single user report** (04-10). It's plausible and consistent with everything else, but not corroborated.
- **The invite artifact was never seen.** The code comes from a user report and the link from AASA config (inference). Contact sync is unknown.
- **Taiwan isn't decoded.** 88% of ratings are Taiwanese, and the Taiwan engine (Threads? school seeding?) is what produced the 160K DAU and 54% D30 acceptance numbers. This brief decodes the US, which is a minority of the business.
- **A "zero stranger threads" result has limited reach.** PicPet has no subreddit at all, so the comparison with r/focustown is partly about whether a venue for strangers exists.

For deeper decode of the in-app invite screen and IG stories, clip https://www.instagram.com/picpet.app/ and one wave-2 TikTok (e.g. https://www.tiktok.com/@annieluvspets) into `queue/clippings/` via the Web Clipper and re-run. If Kenneth installs the app, a screen recording of the first session (sign-up → add-friend screen) would answer question 1 outright.

## Sources

Accessed 2026-10-15 unless noted.

1. iTunes Lookup API, US/TW, PicPet plus 7 reference apps: https://itunes.apple.com/lookup?id=6742077014 (primary).
2. picpet.app homepage and `/.well-known/apple-app-site-association` (primary).
3. PicPet support FAQ (Notion), https://octagonal-cougar-ce1.notion.site/Welcome-to-PicPet-Support-1ae6c635a8ba802ba955f06f89e35836, read via the public loadCachedPageChunk API (primary).
4. Instagram @picpet.app, @altdotego (control) and Threads @picpet.app: og:description via the crawler UA (primary metadata).
5. TikTok SSR profile JSON for 15 handles (primary metadata).
6. YouTube search ytInitialData plus 36 watch pages plus 15 channel /about pages (primary).
7. api.fxtwitter.com: @picpet, @picpetapp, @picpet_app, @PicPetApp (API mirror, not native).
8. Discord invite API, discord.gg/RX2mT4g2v4 (primary).
9. PullPush Reddit archive: r/UGC_forhire 10-04 job post, r/IsItBullshit 04-10, r/ucla 05-08, r/SumoneApp 03-26, plus UGC-applicant comments 09-29 → 10-09 (archived Reddit, scraped).
10. Bugatti 2026-10-14 PicPet deep map, JARVIS/wiki/raw/agents/bugatti/2026-10-14-picpet-deep-map.md: ratings series, release dates, monetization, founder history.
11. Ferrari 2026-09-29 Focustown and 2026-10-05 friends-beta invite-loop briefs (comparison baselines).
