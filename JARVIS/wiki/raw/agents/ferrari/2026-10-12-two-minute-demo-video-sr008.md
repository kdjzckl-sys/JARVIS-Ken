---
agent: ferrari
query: "CREATE: 2-minute product demo video (beta-invite asset + SR008 application link), maybach 2026-10-11 #1. Concept + script + shot list off the REAL app; lead with the mechanic (reveal -> build -> prove with friends), not the AI mentor; no invented metrics; founder lane = Kenneth's personal IG; draft only."
date: 2026-10-12
revision: "r2 (autoresearch retry 1/5; prior 17/20, weak on specificity: empty ingest diagnostic). Live checks re-run 2026-10-13 04:55-05:20 UTC."
mode: create
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: Alt. Ego 2-minute product demo (SR008 link + wave-1 invite) with 45s founder cut, 15s brand cut, and a pre-recorded answer to speedrun's video request
top_finding: "Speedrun has TWO video steps, and the brief only planned for one. The demo link goes in the application. Then a separate '[ACTION REQUIRED] a16z speedrun video request' email arrives. In 5 self-reports on Reddit it came 1 hour to 4 days after submission, and applicants turned it around in 1-2 days. So record the founder pitch BEFORE submitting. The original gate still holds: on 2026-10-13, prod /app (1,078,994 B) still has 0 origin-card / navigator.share strings and still contains 'Reading your chart'. origin/beta/friends-2026-10-05 is still at 4bc7c12 (10-05), and none of 8c53f4e / 5ce805d / 8a1ec37 is on it. Order: deploy -> capture -> record pitch -> submit, with 19 days left in the Oct 12 - Nov 1 window."
ingest_diagnostic:
  successful_live: [tiktok, youtube]
  blocked_with_workaround: [x, reddit]
  fully_blocked: [instagram]
  per_platform:
    instagram: "BLOCKED on 8 routes, 0 data. Native profile HTML for altdotego/finchcare/getfocustown/msgtomo was a 631,7xx B login shell, <title>Instagram</title>, no og:description. web_profile_info returned 429 on both i.instagram.com and www (6 calls). The instagram MCP said INSTAGRAM_ACCESS_TOKEN is not configured. socialblade.com/instagram/user/altdotego returned 200 but only a Next.js head with no counts. picuki 404 + captcha, imginn 403 Cloudflare, Wayback 429. Last known @altdotego: 7 followers / 0 posts (10-11 r3), not re-verified. First-party post ledger areas/content/altego/performance.jsonl has 0 lines."
    tiktok: "LIVE via native SSR (__UNIVERSAL_DATA_FOR_REHYDRATION__). @altdotego statusCode 10221 = does not exist. @finchcare 481,700 followers / 2,253 videos / 12.9M likes. @focustown 245 / 37 / 884, bio 'Search \"focustown\" in the AppStore to try!'. @texttomo 1,968 / 1 video / 79.6K likes. /embed/@focustown gave 10 per-video playCounts (3,431 to 77); ids decode to 2025-01-30..02-01. /embed/@texttomo and /embed/@finchcare parsed 0 videos (structure changed)."
    youtube: "LIVE via native channel HTML. @altdotego 404 = no channel. @finchcare 'Finch' 22.4K subscribers / 415 videos. @biancawakesup 'biancaaaa' 114 subscribers / 163 videos. @a16zspeedrun 404 (no speedrun channel at that handle)."
    x: "Native: x.com/altdotego 404 (0 B); x.com/speedrun and x.com/a16z returned a 154-189 KB JS shell, no profile data. Workaround api.fxtwitter.com: @altdotego 404 = no account. @speedrun 39,677 followers / 2,501 posts / joined 2024-02-23, bio 'Apply to our startup program: https://speedrun.a16z.com'. @a16z 1,096,307."
    reddit: "Native www.reddit.com/search.json 403 (0 B). Workaround api.pullpush.io worked. 'speedrun video request' surfaced r/a16zGames 1nhs35f (2025-09-15, 2 pts, ~60 comments pulled), r/a16zGames 1th7lwi 'A16Z Speedrun SR007 - Timeline/Status Thread' (2026-05-19, 9 pts, 24 cmts) and r/a16zGames 1wtcjf5 (2026-09-29). 'alt-ego.org' = 0 hits, 'altdotego' = 0 hits, 'a16z speedrun SR008' = 0 hits."
  notes: "Create mode, but the 5-platform pass ran anyway. It checked Alt. Ego's own footprint (the concepts' destinations), re-pulled the reference list, and pulled the speedrun video-step record. Product ground truth is first-hand: 16 WebKit + 15 Chromium e2e captures viewed as images (os/altego/beta-launch/, 10-04 and 10-08), curl of https://www.alt-ego.org/ and /app (10-12, re-run 10-13), and git ancestry in the Alt.-Ego- repo (re-run 10-13 after git fetch)."
---

# Alt. Ego: the 2-minute demo (SR008 link + wave-1 invite), r2

## TL;DR
This is a 2:00 demo built on three verbs, REVEAL -> BUILD -> PROVE. It comes with a 45s founder cut, a 15s brand cut, and a new fourth deliverable: a 60s founder-to-camera pitch. That pitch is recorded **before** submitting, because speedrun's separate video-request email has landed 1 hour to 4 days after submission in every self-report I found. All footage comes from one capture session on Kenneth's signed-in prod account, with no synthetic shots. **Recording today would still film the wrong product.** As of 2026-10-13 05:00 UTC the GTM build is not live (proof below). The Oct 12 - Nov 1 priority window has 19 days left. Two distribution facts changed this run, and both are verified live. @altdotego does not exist on TikTok (statusCode 10221), YouTube (404) or X (fxtwitter 404). So the brand cut is IG-only, and the "same-day YT Shorts cross-post" in r1 had no destination.

## Platform ingest, 2026-10-13 (all five platforms, what each changes)

| Platform | Native attempt | Workaround | What it showed | What it changes here |
|---|---|---|---|---|
| Instagram | 631,761 B login shell, no og tags | web_profile_info 429 x6; MCP token unset; socialblade shell; picuki 404; imginn 403; Wayback 429 | **Nothing.** Last known @altdotego is 7 followers / 0 posts (10-11 r3). `performance.jsonl` has 0 rows, so nothing has been registered via `/posted`. | Concept 3 is still post #1 on an empty grid. Kenneth's personal handle is `kenneth` in `os/altego/cadence/config.json`. That's a lane label, not a verified IG username, so I couldn't check it. |
| TikTok | **Live** (SSR JSON) | /embed/@handle for per-video plays | @altdotego **does not exist** (10221). Finch 481,700 / 2,253 videos. Tomo's owned TikTok is **1 video** (1,968 followers, 79.6K likes). @focustown 245 followers / 37 videos; its embedded videos are dated 2025-01-30..02-01 and did 77-3,431 plays. | No TikTok export of any cut. Two lane leaders (Tomo, Focustown) run near-empty owned TikToks, so a missing TikTok isn't what blocks a demo asset. |
| YouTube | **Live** (channel HTML) | none needed | @altdotego **404**. Finch 22.4K subs / 415 videos. @biancawakesup 114 subs / 163 videos. | The SR008 cut is uploaded **unlisted from Kenneth's own Google account** (or as a Drive/Loom link). There's no brand channel, and making one just to host one unlisted file is wasted work. |
| X | x.com shell, no data | api.fxtwitter.com | @altdotego **no account**. @speedrun 39,677 followers / 2,501 posts. | No X cut. If Kenneth wants a public SR008 signal later, @speedrun is the account it would tag. Not part of this brief. |
| Reddit | search.json **403** | api.pullpush.io | 3 r/a16zGames threads on the video step (below). 0 hits for `alt-ego.org` / `altdotego`. | This produced the run's headline finding: the video request is a second, time-boxed step. |

## What speedrun's video step actually is (Reddit, self-reported, n=5 timelines)

These are founder self-reports, not first-party, and the dates come from PullPush `created_utc`. They're the only timeline data in public:

- **r/a16zGames 1nhs35f (2025-09-15, SR006):** "The subject was: '[ACTION REQUIRED] a16z speedrun video request'." The poster says they got it "I didn't even submit my entire application." A reply says "Very likely that it is an automation, but i uploaded anyways." Another reply says "they want you to submit a video explaining your startup and what it does. Kinda like the YC founders videos."
- **Same thread, 2025-10-08:** "I applied on the 2nd October at 16:00 UK time zone and they invited me to send a video at 17:00 the same day. I submitted the video on Sunday and I found out an hour ago that I wasn't successful." **That's about 1 hour to the request and about 3 days from video to reject.** Another poster: "We applied the day before the deadline and got the video pitch invitation 4 days later."
- **r/a16zGames 1th7lwi (SR007 status thread, 2026-05-19):** OP "Applied date: 05/13/2026 · Video request: 05/16/2026 · Video submitted: 05/17/2026." That's 3 days to the request and 1 day to turn it around.
- **r/a16zGames 1wtcjf5 (2026-09-29):** "submitted my application on Sept 25 (Fri) and got a video request the next day on Sept 26 (Sat), submitted the video on Sept 27 (Sun)." So 1 day to the request and 1 day to turn it around.
- **First-party wording (FAQ, via bugatti 10-10 F4):** "we'll invite you to submit a brief video pitch or schedule a 15-minute interview." No length is given anywhere.

**What this means:** the demo link (Concept 1) and the video pitch are different artifacts. The request window is short, and the request may be automated, so getting one is weak signal. Have the pitch recorded before you hit submit, so a 1-hour or 1-day request doesn't get answered with a rushed take. **A contradiction to log:** bugatti 10-10 quotes Jordan Carver (May 2025): "There isn't currently a way to update an existing application." But a 2026-07-14 SR007 commenter writes, "I updated my application, so wondering if that might have unintentionally pushed me to the next application cycle." Treat the application as one-shot either way: an edit is either impossible or might re-queue you.

## Reference list (refreshed this run, live pulls 2026-10-13)
- **Finch:** TikTok @finchcare 481,700 followers / 2,253 videos / 12.9M likes (native SSR). r3 on 10-11 had 481,644, so it's flat (+56 in two days). YouTube 22.4K / 415 (native). **Kept.** It's still the lane's largest owned short-form account. The 07-28 read stands: growth is paid-led (610 active Meta creatives).
- **Focustown:** TikTok @focustown 245 / 37, and the 10 embedded videos are all dated 2025-01-30..02-01 (TikTok id >> 32). The owned account isn't the engine. The 09-29 creator-farm read (>=11 `*.studycorner` channels) is the engine, and I didn't re-pull it this run. **Kept, with an open flag:** the embedded dates are a year before the 2026-02-06 App Store release that 09-17 pinned. Either the embed is serving the oldest uploads, or this is the other "Focus Town" that 09-14 warned shares the name. Unresolved.
- **Tomo:** TikTok @texttomo 1,968 / **1 video** / 79.6K likes, bio "I'm building a clanker to you lock in !!" IG @msgtomo couldn't be recovered (walled). **Kept on watch for drop.** I can't confirm the 90-day IG cadence, and the owned TikTok is one post.
- **Erly:** @biancawakesup YouTube 114 subs / 163 videos (native). The 10-11 r3 TikTok numbers are carried, not re-pulled. **Kept.** It's the fixed-caption-stem reference for Concept 3.
- **Added:** none. PicPet (a16z SR006) is queued #2 for the Thu 10-15 decode. I'm keeping it off the list until its handles are verified at ingest, per the queue's "never guess them."
- **Dropped:** none. Nothing on the list has gone 90 days without a breakout signal that I could measure today. Tomo is the nearest to a drop, and IG is the one platform I couldn't see.

## Product state on capture day, re-checked 2026-10-13

| Check | 10-12 (r1) | 10-13 (r2) | Source |
|---|---|---|---|
| `origin-card` / `navigator.share` in prod /app | 0 | **0** | `curl https://www.alt-ego.org/app` = 200, 1,078,994 B |
| Birth-first flow in prod /app | yes | **yes**: "Reading your chart" x1; birth/Birth/BIRTH 76 hits | same curl |
| Landing copy | "10 minutes", "Start free" | **unchanged** (2 hits each, 71,995 B) | `curl https://www.alt-ego.org/` |
| Deploy branch | 4bc7c12 | **origin/beta/friends-2026-10-05 @ 4bc7c12 (2026-10-05)**. Local beta is 1 ahead (c46446e, license notice, unpushed) | `git fetch` + `git log` |
| GTM commits on deploy branch | none | **8c53f4e no, 5ce805d no, 8a1ec37 no** | `git merge-base --is-ancestor` |
| integ/gtm-2026-10-08 | 3225d8d | **3225d8d** (no commits on any branch since 10-11) | `git log --all --since=2026-10-11` |
| Brotherhood copy live | yes | **yes**: "Name who carried" x1, "someone has to name you" x1, "Invite your people" x1 | same curl |
| Beta tracker | blank | **still one blank 10-05 row** | `areas/alt-ego/beta-launch/tracker.md` |

## What the camera will actually see (described before decoding)

| Beat | Screen (source capture) | What's on it |
|---|---|---|
| Reveal | `e2e-webkit-reveal.png` (10-08) | Dark violet field, the leaping-figure mark, and a framed card. Small caps read "YOUR PRIMARY ARCHETYPE". Heavy serif reads "The Creator" ("Creator" in violet). Italic line: "You see what isn't there yet. You will keep it unfinished forever rather than find out it wasn't good." Below it is a SECONDARY card (The Sage), and a FEEDBACK tab sits on the right edge. |
| Fit check | `e2e-webkit-fit-check.png` | "Did we get you right? Three taps. This is how the test gets more accurate." Fits / Sort of / Not me for PRIMARY, SECONDARY and SHADOW (The Cynic), plus "What would you call yourself instead? (optional)". |
| Home (prod) | `e2e-prod-chromium-world-home.png` | "Welcome, Creator." The tiles are PATHWAY The Maker (Phase 1 of 7), TODAY'S FOCUS 3, COMMITMENTS 0 and INNER CIRCLE 0 ("Invite your people"). Then TODAY'S INSIGHT: "The Creator and the cost of standing alone." |
| Build | `e2e-webkit-world-brotherhood.png` (**mislabeled; shows Higher-Self**) | "WORLD II · THE ASCENT ENGINE / Higher-Self / Identity becomes capability." The tabs are Today, Pathway, Weekly, Mentor, Library, Gym, Hobbies, Hexagon. Card: "TODAY'S ASCENT, Phase 1 · The Maker." |
| Hexagon | `e2e-webkit-brotherhood-after.png` (**mislabeled; shows Hexagon**) | "POWER HEXAGON, Whole-person development." It's a cyan radar with six axes; MIND, BODY, SKILL, PURPOSE and EMO… are visible. |
| Prove | `e2e-prod-chromium-world-brotherhood.png` | Gold accent. "WORLD III · THE SOCIAL FORGE / Brotherhood / Where promises are witnessed." It has THE ROLL and HOUSE, with Circle / House / Everyone. Under THOSE WHO CARRY: "There is no way into this list by performing: someone has to name you." Button: NAME WHO CARRIED YOU. Row 01 is "You": "Your standing so far: 0 kept, 0 missed." |

**Four problems the capture session has to clear:**
1. **The 10-08 WebKit captures are labelled one world off** (the crossfade lags the screenshot). No WebKit capture of Brotherhood exists; the Chromium set is correct. Midas and pagani must not storyboard from filenames.
2. **The local build shows fabricated Brotherhood numbers.** `e2e-webkit-world-home.png` reads "House of Iron · 14-day Discipline Forge. Day 6 of 14. Your contribution: 5/5. House standing: 3rd of 12." In a fundraising video that reads as traction. **Record only on Kenneth's signed-in prod account.**
3. **A SIGN OUT pill floats over the content on signed-in prod.** It covers "once." on Home and "No one has named you" on Brotherhood (Chromium, 390px). Prod /app still ships sign-out UI (2 "Sign out" + 10 `sign-out` strings, 10-13). Strings can't tell me whether the overlap is fixed, so check it on the phone before recording.
4. **The live app is not the shipped GTM build** (table above). A reviewer who clicks through hits birth date, time and place first. Bugatti counts identity/astrology terms at 0/321 across speedrun alumni.

**Two content guardrails (unchanged):** no Mentor tab and no "AI" on screen or in the VO. The Mentor is a scripted fallback (`WHAT-WE-DID-2026-10-04.md`), and 4 speedrun alumni are AI character/companion apps (Fictional, Ex-Human, SoulLink, AndThen). Show one "shadow" surface per cut, because the reveal's shadow (The Cynic) and Home's "Shadow watch" (the Perfectionist) mean different things.

## Concepts (create mode)

### Concept 1: REVEAL -> BUILD -> PROVE, the 2:00 demo (SR008 link + wave-1 invite master)
- **Funnel stage:** bottom (action).
- **Format:** video, 2:00. The **SR008 export** is 1920x1080 with the 9:16 phone recording centered and beat labels plus captions in the margins. It's uploaded **unlisted from Kenneth's personal YouTube** (there's no @altdotego channel, 404 on 10-13), or shared as a view-only Drive link. The **invite export** is native 1080x1920.
- **Hook (first frame):** Kenneth's own reveal card, with him reading his own italic line. That's an identity hook (les-00002: 7.88x vs 2.12x, n=14), not a contrarian one (les-00004).
- **Captions burned in throughout.**

| Time | Beat | Shot (all founder-captured) | VO / on-camera (Kenneth) | On-screen text |
|---|---|---|---|---|
| 0:00-0:06 | Hook | iPhone screen recording of **Kenneth's own** reveal card, held still | `<INSERT: the italic line under Kenneth's primary archetype>`, then "That's what it said about me." | none |
| 0:06-0:16 | What it is | Kenneth on camera, phone selfie, natural light, one take | "I'm Kenneth. I built Alt. Ego. It tells you who you are, builds your days around it, and makes your friends the proof." | `REVEAL · BUILD · PROVE` |
| 0:16-0:48 | REVEAL | Landing "Start free" (1s) -> sign-in (cut) -> 2 prompt screens held 1.5s each, the rest at 4x -> 1 dilemma held -> reveal scroll: primary, secondary, shadow -> fit check with three real taps | "The test takes ten minutes. Eight prompts, then dilemmas. At the end it names three things: your primary archetype, your secondary, and your shadow. Then it asks if it got you right." | `REVEAL` |
| 0:48-1:12 | BUILD | Home "Welcome, `<archetype>`." (Phase 1 of 7) -> Higher-Self Today's Ascent -> Hexagon, with the radar drawing in | "The result doesn't stay a label. It becomes a seven-phase pathway, one focus for today, and a hexagon across six parts of your life, seeded from who the test said you are." | `BUILD` |
| 1:12-1:42 | PROVE | Brotherhood: "Where promises are witnessed." -> The Roll -> **hold 3s** on "someone has to name you." -> NAME WHO CARRIED YOU -> Kenneth's standing row | "Brotherhood is where it gets real. Commitments count as kept or missed. You can't climb onto this list. Someone has to name you." Then `<INSERT: "Mine reads N kept, N missed.">` | `PROVE` |
| 1:42-1:54 | The card (**only if integ/gtm is deployed**) | Reveal -> "Share your Origin Card" -> the card renders -> iOS share sheet opens. Do not post. | "Every result comes with a card sized for your Story. It links back, so the next person starts where you did." | none |
| 1:54-2:00 | Close | Kenneth on camera, same setup as 0:06 | "Ten minutes. alt-ego.org." | Leap mark + `alt-ego.org`. A numbers line goes in **only if** the tracker has real counts. Otherwise there's no line at all, not a zero. |

- **If the deploy hasn't shipped by capture day:** drop 1:42 and give PROVE the 12 seconds. Cut the birth/chart step from the montage.
- **VO:** about 190 words in 120s (about 95 wpm). It contains none of "AI", "self-improvement", "personal growth" or "best version"; bugatti P1 found 0/9 in-lane admits use those phrases.
- **Production path (free): 0 generatable shots, by design.** All footage is iOS screen recording plus two short selfie takes. Pagani finishes in CapCut or Canva free. There's no FLUX frame and no LTX pass, because synthetic footage in a product demo is a misrepresentation risk.

### Concept 2: "That's what it said about me", 45s founder cut (wave-1 DMs + Kenneth's personal IG)
- **Funnel stage:** mid (identity).
- **Platform:** a DM/iMessage attachment for wave 1, and the same file as a founder-lane reel on **Kenneth's personal IG** (`decisions/2026-10-09-altego-founder-lane-personal-account.md`). It's a person-led account, so the ≤15s brand rule (les-00001) doesn't bind. The decision's H12 says founder-on-camera runs 3.09x vs 1.02x on person-led accounts (n=113 vs 66, 20 accounts).
- **Hook (first 7 words):** "This is what it said about me," over his reveal line.
- **Shot list (cut from Concept 1, plus one new 4s take):** 0-5s reveal + read; 5-15s REVEAL montage at 6x, ending on "Did we get you right?"; 15-25s Home + Today's Ascent; 25-38s PROVE, holding on "someone has to name you."; 38-45s on camera: "Episode `<N>`. Ten minutes. Take it, then tell me if it got you right."
- **Caption:** "An app I built told me the one thing I avoid saying about myself. Ten minutes. Send this to the one person who'd tell you the truth about it. Link in bio."
- **CTA / tagging:** `https://www.alt-ego.org/?via=kenneth-ep<N>`, where N is the number said on camera (`daily.py post --lane founder` refuses to run without it). **It counts nobody until the deploy ships.**
- **Blocker inherited from the 10-09 decision:** the personal IG must be a Professional (Creator) account, or there are no per-reel insights. I couldn't verify that this run (IG walled, MCP token unset).
- **Production path (free):** 100% founder-captured, finished in CapCut free.

### Concept 3: "POV: it named my shadow", 15s faceless brand cut (@altdotego, IG only)
- **Funnel stage:** top (curiosity).
- **Platform:** **IG Reels on @altdotego only.** r1 said "cross-post the same day to YouTube Shorts," following the Erly persona pattern (@biancawakesup: 163 YT videos alongside its TikTok). @altdotego has no YouTube, TikTok or X account (all verified 10-13), so there's nowhere to cross-post. Opening a YT channel for the cross-post is Kenneth's call. It isn't assumed here.
- **Format:** ≤15s (les-00001: 3.34x vs 1x on brand accounts, n=21). It's a product showcase, so it opens on a meme-text caption over frame 1 (les-00003: 3.95x vs 1.93x, n=7).
- **Hook:** the overlay `POV: a 10-minute test named my shadow` over the reveal screen.
- **Shot list:** 0-2s reveal card + overlay; 2-7s scroll to the shadow name and hold; 7-12s Brotherhood, holding on "someone has to name you."; 12-15s end card `alt-ego.org · 10 minutes`. Original audio only.
- **Caption:** "Primary, secondary, shadow. Then your friends decide if you kept your word. Link in bio."
- **CTA:** bio link `?via=altdotego-ep<N>` (same deploy gate).
- **Production path (free):** Concept 1's screen recordings plus a CapCut/Canva overlay. 0 generatable shots.

### Pre-recorded answer to the video request (60s, Kenneth to camera, not posted anywhere)
Record it in the same session as Concept 1's selfie takes, and keep it in Drive until the email lands. Speedrun gives no length. 60s sits inside "brief," and it's half the demo, so it doesn't repeat it.
- 0-10s: "I'm Kenneth. I'm building Alt. Ego alone, as a student at Seton Hall." `<INSERT: confirm the solo/student framing matches the application form>`
- 10-30s: the problem, in the same words as the 4-sentence application text below (personality tests stop at the result; habit apps don't know who you are).
- 30-45s: the mechanic in three verbs, with the phone held up to the reveal card (one cut-in from Concept 1).
- 45-60s: why now and why him, from facts only: `<INSERT: one sentence Kenneth can stand behind; no metrics unless the tracker has them>`. Close: "The demo's linked in my application."
- **No numbers** unless `tracker.md` has them. One scale number and one depth number if it does (bugatti P2).

### The text that rides with the SR008 link (draft, 4 sentences, no metrics)
> Personality tests stop at the result, and habit apps hand you a plan without knowing who you are. Alt. Ego connects the two. A 10-minute test names your primary archetype, your secondary and your shadow, and that result seeds a seven-phase pathway and a daily focus. In Brotherhood, commitments count as kept or missed, and the only way onto the list that matters is for someone else to name you.

The first sentence rests on the 09-14 Archetype decode ("How It Works" ends at "Meet your archetype", with no step four). It's a lane read, not a census.

## Sequencing (19 days, 2026-10-13 -> 2026-11-01)
0. **Settle the leave-of-absence question first.** SR008 is full-time and in person in SF, late Jan - Apr 2027 (bugatti F1/F8), which is the whole spring semester. A yes on the application is worthless if the answer is no.
1. **Deploy `integ/gtm-2026-10-08`** (ANVIL SHIP @ 3225d8d). Fast-forward `beta/friends-2026-10-05`, then Render Manual Deploy for index.html, alt-ego-app.html and privacy.html (`os/altego/attribution/README.md`). This also turns on `?via=` counting. **Verify:** `curl https://www.alt-ego.org/app` should show `origin-card` > 0. Today it's 0.
2. **Fix or crop the SIGN OUT overlap.** De-slop the em dashes in the Brotherhood and Today's Insight copy (they're visible in frame). Route both to PRISM.
3. **Capture** on Kenneth's prod account: iPhone screen recording, Do Not Disturb on, `?debug=1` off. Record the Concept 1 selfie takes **and the 60s pitch** in the same sitting.
4. **Pagani finishes** the three cuts. Kenneth uploads the SR008 cut unlisted.
5. **Submit SR008** with the link. Expect the video-request email within 1 hour to 4 days, and send the pre-recorded pitch the same day.

## Connect to Alt. Ego
- **Funnel stage served:** bottom (Concept 1 + pitch), mid (Concept 2), top (Concept 3).
- **Loop fed:** acquisition (wave-1 invites + the founder lane), plus the fundraising track.
- **Metrics it should move:**
  - **SR008:** reaching the 15-minute interview. The base rate is about 10% to the video stage (TechCrunch via bugatti) and 0.31% accepted (59 of 19,000+ in SR006). The pitch is there so the request isn't the step that fails.
  - **Wave 1:** invited-to-finished, from `tracker.md` (blank today). Midas's 60%/70% are assumptions; the first cohort sets the bar.
  - **Founder cut:** `?via=kenneth-ep<N>` intake starts per 1,000 views (`os/altego/attribution/via-readout.mjs`). It reads 0 until step 1 ships.

## Where I'm uncertain
- **Instagram is fully dark this run.** I have no current count for @altdotego, nothing for Kenneth's personal account, and nothing for Tomo or Focustown IG. Cheapest fix: set `INSTAGRAM_ACCESS_TOKEN` for the instagram MCP (`instagram_whoami` then reads the account directly), or clip `instagram.com/altdotego` into `queue/clippings/`.
- **The video-request timing is 5 anonymous self-reports.** That includes one claim that the request may be automated. It's enough to justify recording ahead, but not enough to call a request "advancing."
- **Whether an application can be edited.** Carver (2025) says no; one SR007 commenter (2026-07-14) says they updated theirs. I'm treating it as one-shot.
- **The Focustown TikTok date anomaly** (embedded videos dated a year before the iOS release). It doesn't affect this brief, so it goes to the PicPet-week ref refresh.
- **The 10-08 "prod" unlock captures** show birth-after-reveal, which branch state says isn't live. My guess is the integ build was run against the prod DB. Trust today's curl over the capture.
- **Test length.** "10 minutes" is the landing copy; I didn't time it. If Kenneth's own run is longer, change the VO, not the landing page.
- **Two minutes** is Maybach's number. Speedrun states no length for either video.

Brief landed at JARVIS/wiki/raw/agents/ferrari/2026-10-12-two-minute-demo-video-sr008.md. It's ready to /ingest when you want it processed.
