---
agent: ferrari
query: "watch reels on competitors that we have to go against like imprint, status archetype, etc. reverse engineer how they market their reels and apply our own schema to them to build a brand from the ground" (PRISM dispatch, 2026-10-28)
date: 2026-10-28
mode: analyze
platforms: [instagram, tiktok, youtube_shorts]
subject: Imprint, Status, Archetype/Dimensional, Co-Star, The Pattern, Finch, Umax: reel marketing teardown + Alt. Ego reel brand
top_finding: "Across 134 scored competitor reels, the response ask is the strongest mechanic: reels that give the viewer a job (send it, comment your type, ask for a code) ran 2.71x their own account median (n=25, 5 accounts, P=0.999) and reels with no visible share/comment mechanic ran 0.34x (n=29, 7 accounts, 6 of 7 agree). 'Archetype' resolves to Dimensional's shadow series ('How [TYPE]s look after [self-sabotage]', 2.71x median, n=15), the closest thing in the market to Alt. Ego's Shadow; the app that ships our exact mechanic (myarchetype.app) is private and dead."
ingest_diagnostic:
  successful_live: [tiktok, youtube_shorts]
  blocked_with_workaround: [instagram]
  fully_blocked: []
  notes: "TikTok profile SSR JSON + yt-dlp public listings/info for 8 accounts; every reel downloaded <=720p to the scratchpad, read only by ffmpeg into 15-frame contact sheets (7 in the first 3s), then deleted. Instagram profiles walled ('Profile isn't available' logged out; public profile API 429); a crawler-UA og-tag fetch was refused by the permission layer and not retried. Imprint recovered through the Meta Ad Library (logged out): top 10 active ads by impressions, watched. X and Reddit not attempted: the job was reels."
---

# Competitor reels: teardown and Alt. Ego's reel brand from the ground up

## TL;DR
The competitors that won on reels gave the viewer a job and put a full sentence about *them* on frame one, in plain caption text, over one unbroken take; none of them won by showing the product or by looking expensive. Alt. Ego's version is a light, native-text, one-take shadow roll call ("How Warriors look after...") on @altdotego and Kenneth's maker confession plus friends-take-the-test reveals on his personal account. Full lab: `os/altego/competitor-reels-lab/`, headline doc `BRAND-FROM-GROUND.md`.

## Reference list (refreshed this run)
Not a full sweep this run; deltas come from this ingest only, measured on first-party profile data.
- **Still on:** Finch (active, but every post since September at 0.04-0.18x its median), The Pattern (active, title-card format dropped in September and reach fell 5x), Dimensional (sporadic: 3 posts since August 2025), Tomo, Yope, Erly, Instinct, Friend (unchanged from the 09-14 list, not re-checked).
- **Added:** **Imprint** (Polywise): the one competitor spending now, all of it on Meta ads (at least 30 active creatives seen, most started 2026-09-24). **Status** (WishRoll, 210K App Store ratings): the cleanest founder-led launch playbook in the lane, though its accounts went quiet in July 2025.
- **Dropped:** **Umax** as a content reference: TikTok has posted nothing since 2024-03-16. **Co-Star** as a *current* reference: dark since 2025-08-06 (its 2024-25 posts remain the best identity-meme evidence we have). **Archetype - Identity Blueprint**: TikTok now private, YouTube shorts at 3-7 views. The 09-14 "uncontested" read stands.

## Live ingest

### Instagram
- Accessed: nothing organic. `@imprintapp` (owner-declared on imprintapp.com) shows "Profile isn't available" logged out; the public profile API returned 429 twice. | Workaround: Meta Ad Library, logged out, for Imprint only.
- Cadence: UNMEASURED.
- Top-signal posts (Imprint ads, by the Library's impression sort): "pov: how it feels getting addicted to this psychology game instead of doom scrolling" over ~40 rapid stills of books and brain diagrams; a two-column "boring AF doomscroller | most interesting in the room" x/check ledger (three variants: park selfie, AI-looking party still, split-screen skit); a podcast-mic creator's tier list ("how to become disgustingly educated", Imprint S-tier at 13.5s); "My girlfriend didn't recognize me after I got addicted to Duolingo for Finance"; a 127s 3D-animated "POV: you switch from Instagram to Imprint" short. Ads carry no public view counts, so none is scored.
- Comment ops: not observable without clippings.

### TikTok
- Accessed: 7 accounts via profile SSR (followers, video counts, bios) and yt-dlp (35-post view listings; likes, comments, shares, saves, audio per post). 129 TikTok reels collected, 117 watched and scored (the rest are photo carousels or excluded).
- Cadence: Dimensional shipped its 12-entry shadow series in about 3 weeks (2025-06-27 to 07-22); Status's `@cl16flitter` posted maker pitches roughly weekly Dec 2024-Feb 2025; Finch and The Pattern post several times a week now.
- Hook patterns: "How [TYPE]s look after [self-sabotage]" (Dimensional); "Me explaining to [niche] that there's a game that..." + invite code (Status); "how it feels to..." / "me when..." (Co-Star); "when [X] hits" + "send this to..." (Finch); dated event title card (The Pattern).
- Top-signal posts: Co-Star "how it feels to not be obsessed with anyone..." over wild horses, 1.6M views, 59.9x, 28.1K shares · Finch "when the iced coffee hits", 813K, 29.2x, 18.8K shares · Dimensional "How ENTJs look after pushing so hard for success...", 102K, 11.8x · Status "Me accidentally mentioning to randoms that i made a game... lmk if you wanna test!!", 61K, 6.2x, 517 comments · Umax "My bro needed to glow up...", 1.2M, 2.6x, 6,121 saves.
- Comment ops: founders/teams answer comments on camera (Status, Umax, Dimensional); Umax turned "we need Android" into a three-post arc ending in a launch (957 comments on the payoff). Comment text itself not read.

### YouTube Shorts
- Accessed: Imprint `@imprintapp/shorts` (19 collected, median 175 views, dormant since 2024-07-28) and Archetype `@ArchetypeApp` (2 shorts, 7 and 3 views).
- Top-signal: an in-app quiz card ("The Pratfall Effect... A/B/C/D") at 11.4x a 175-view median; the same "How to use contrasting" short posted twice got 2,759 and 73 views (38x apart on identical content).

### X / Reddit
- Not attempted: reels were the job.

## Decoded patterns
- **Hook:** a full sentence on frame one about the viewer (15+ words: 1.75x, n=44/6; the 8-14 word band: 0.58x, 8 of 8 accounts), naming a type and its failure mode. Identity hooks 3.01x here (n=16, 2 accounts, open) and holding in the startup-reels lab (7.88x, n=14/8).
- **Loop:** response-first. Send-to captions (Finch), "comment your type" (Dimensional), invite codes and "lmk if you wanna test" (Status), "rate him out of 10" (Umax). The comment section is the queue, and replies become the next posts.
- **Buyer:** 16-28-year-olds who already like typing themselves (MBTI, astrology, fandoms) and will tag the friend a post describes.
- **Cadence read:** cheap and serial. The best series costs one person, one sound and 8.7 seconds; the costliest formats (street interviews, event trailers, 60s founder talks, 127s animation) are among the weakest.
- **Metric being optimized:** comments and shares on organic; installs on Imprint's paid.
- **Spec map:** *in spec but not built:* a per-commenter DM link with its own `?via=` tag (Kenneth can hand-tag for now); shadow and House names for 9 of 12 archetypes are not in any reel spec yet (must be pulled from the engine). *In spec and built:* shadow in every reveal, fit check, guest run, `?via=` tags, landing `/app?start=1`. *New:* a fixed archetype header per reel; a 13-slide "each archetype's ___" carousel lane.

## Concepts (the five pilots; full shot lists in BRAND-FROM-GROUND.md)

All five are **video** and **founder-captured**: phone, daylight, CapCut or the IG editor free. **No generatable shots**: Kenneth called free AI video "horrible" on 10-26 and rejected the stock-footage family on 10-28, so the free FLUX/LTX path is deliberately unused here.

### Concept 1: Shadow Roll #1, Warrior (@altdotego)
- Funnel stage: top · Format: video, 9s, one take
- Hook: "How Warriors look after training through the rest day they swore they'd take because resting felt like falling behind"
- Shot list: a friend in gym clothes in window light, deadpan → half-smile → shrug; fixed header "WARRIOR · shadow: the Destroyer" (cyan)
- Caption / CTA: "comment your archetype. send this to the Warrior who hasn't taken a rest day since June."
- Production path: founder-captured; native text in CapCut; series sound reused on every entry

### Concept 2: Shadow Roll #2, Lover (@altdotego)
- Funnel stage: top · 8s one take, a friend on a couch rereading a text; header "LOVER · shadow: the Addict" (violet); "send it."

### Concept 3: How it feels, Hero (@altdotego, the faceless test)
- Funnel stage: top · 7s, Kenneth's own daylight footage (passenger-seat road or walking off the track), white band with the line; "Hero. shadow: the Striver" in the caption; send-to CTA

### Concept 4: Built it #1 (Kenneth personal)
- Funnel stage: mid · 10s, Kenneth's face, not talking, a maker-confession paragraph to one niche ("guys who've taken every personality test"), ending "comment READ and I'll send it to you"; he answers every comment with a `?via=` DM link

### Concept 5: Did we get you right? #1 (Kenneth personal)
- Funnel stage: mid/bottom · 25-35s, a friend guesses his archetype, takes the test on Kenneth's phone, reads his result and shadow aloud at the reveal, answers the fit-check question for real; "guess his archetype before 0:15"

## Connect to Alt. Ego
- Funnel stage served: top (S1/S2) and mid (S3/S4)
- Loop fed: acquisition, through the comment and share loop
- Metric it should move: `?via=` intake starts per 1,000 views, plus comment rate >= 0.5% on Shadow Roll posts and READ comments on 3 of the first 6 Built-it posts (kill rules in BRAND-FROM-GROUND.md)

## Where I'm uncertain
- Instagram is almost absent; the north star is IG reach.
- Most organic competitors are dormant: we're learning from their 2024-25 launch windows.
- Light vs dark does not separate in this corpus; the light call rests on Kenneth's taste, the showcase lab (dark 0.37x) and differentiation from the dark-gold archetype-app look.
- Friends' faces on @altdotego overrides the stored "faceless brand" default: Kenneth's call (S2 is the faceless lane if he says no).
- Audio: this lab (original 0.69x) and the startup-reels lab (original 2.99x) disagree; our own posts settle it.
- For deeper decode of Imprint's organic Instagram, clip `https://www.instagram.com/imprintapp/reels/` into `queue/clippings/` via the Web Clipper and re-run.

Brief landed at JARVIS/wiki/raw/agents/ferrari/2026-10-28-competitor-reels-brand-from-ground.md — ready to /ingest when you want it processed.
