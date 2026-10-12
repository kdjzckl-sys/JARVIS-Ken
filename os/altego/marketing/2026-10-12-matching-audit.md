# Matching audit: the claim, the queue, the series pick

ferrari for PRISM, 2026-10-12. This is the companion to `2026-10-12-content-brief-matching.md`. **Everything here is staged.** No change has been made to `plan-14d.json`, the slate, `postpack.py`, `DAILY-14.md`, the scripts or any decision file. PRISM applies these after Kenneth's call. Nothing posts.

## 1. Evidence check: "Instagram stopped ranking and started matching"

**The claim's source.** These are creators' captions, quoted in `JARVIS/wiki/raw/manual/2026-10-12-instagram-saved-sweep.md`.
- @michaelpkocher's profile (native fetch, 2026-10-12) is public: verified, about 55.2K followers. His bio sells AI automation for professional-services firms. None of his visible grid captions mention ranking, so the post itself wasn't recovered.
- @build.with.linas wasn't fetched.
- Both are treated as creators' claims.

**What Instagram and Meta actually say (primary sources, all fetched 2026-10-12):**

| Source | What it says |
|---|---|
| Mosseri, "Instagram Ranking Explained", about.instagram.com (2023-05-31) | On Reels, "the majority of what you see is from accounts you don't follow". Instagram says it "first source[s] reels we think you might like, then order[s] them based on how interesting we think they are to you". Top predictions: reshare, watch to the end, like, go to the audio page. Signals, roughly in order of importance: your activity, your history with the poster, the reel's content, the poster's popularity. Made less visible: "reels that are majority text", "reels that have already been posted on Instagram", low-res or watermarked reels, muted reels, reels with borders. |
| Mosseri, instagram.com/p/DFFyRp-pINJ (2025-01-21). Page reachable; exact quote via Social Media Today, 2025-01-22 | "The top three signals that matter most for ranking are watch time, likes and sends." "Likes are slightly more important for connected content, and sends are slightly more important for unconnected content." |
| Meta Transparency, IG Reels Chaining card (updated 2025-11-11) | Candidates are "reels from people or accounts you follow" plus "reels that are similar to those you've recently engaged with". A light model keeps about 100. Predictions include comment, share off Instagram, follow the author, reshare, use the audio, skip in under 3s, and watch more than 95% of viewers do. |
| Meta Transparency, IG Explore card (updated 2026-06-22) | Retrieval uses "item collaborative filtering, personalized PageRank, and two tower sparse network sourcing", drawing on "media similar to media you've engaged with". |
| Instagram, "Your Algorithm", about.instagram.com/blog/announcements/reels-algorithm-control (2025-12-10, extended 2026-04-15 and 2026-06-10) | On Reels: "Using AI, you can now more easily view and personalize the topics that shape your Reels", i.e. "what topics we think you're interested in". By June 2026 it's live across Feed, Reels and Explore, and recommended posts carry interest labels such as "From Running". |

**How far the framing goes beyond the primary sources**

- **"Stopped ranking" is wrong.** Every Meta source describes two steps: retrieval matches candidates to you, then ranking orders them on predicted watch, sends, likes, comments and follows. Matching decides whether a reel gets into your ~100 candidates. Ranking decides whether it wins once there.
- **"Matching to viewer profiles" is real, and newer than most of our lab.** Since December 2025 Instagram keeps a per-viewer, AI-built topic list. It shows that list to the user and labels recommendations by interest.
- **"Posts about the product reach nobody" is an inference, not a stated rule.** Retrieval looks for viewers whose history resembles the reel's. At zero awareness, nobody's history resembles "Alt. Ego's Origin Card", while millions resemble "personality type / MBTI / self-improvement". The inference is strongest exactly where we are: a 0-follower account, where all reach is unconnected.
- **Instagram does not say what the topic model reads** (on-screen text, caption, audio or visuals). "Name the viewer's interest in the hook" is a low-cost bet, not a documented lever.

**Our own evidence against the claim**

| | Our cell (file, n) | Verdict |
|---|---|---|
| Identity hooks | 7.88x vs 2.12x, n=14 / 8 accts, P=0.999, holding (H01, `startup-reels-lab/hypotheses.md`). Inside brand accounts 16.45x, n=8 / 4 accts (H01b) | **Agrees** |
| Product UI shown | 1.07x vs 2.51x, n=15 / 5 accts, P=0.82, **open** (H06) | Agrees, but weakly |
| Product first appears at 2-5s | 0.31x, n=18 / 9 accts, P=0.082. Without >100x posts, P=0.166; within-account 0.22x, k=9 (rule 3, `showcase-lab/PLAYBOOK.md`) | Agrees |
| Product timing otherwise | Frame 0 is neutral: 2.12x vs 2.02x, n=25 / 11. After 5s leans 1.8x (n=27 / 12, P=0.814). At 0.5-2s leans 6.51x (n=5, P=0.684). A plain screen demo beats a mockup: 1.92x, n=7 / 4 (rule 8) | **Disagrees with "reach nobody":** only the 2-5s window loses, and a plainly shown product doesn't |
| Founder on camera | 3.09x vs 1.02x, n=113 vs 66 / 20 accts; "founder lags" was killed (H12). Founder-personal account: 4.13x, n=15 / 3 accts (H16) | **Disagrees:** a post about a person reaches. The person can be the presenter; the hook still has to be about the viewer |
| Contrarian hooks ("stop being X") | 0.29x vs 2.36x, n=13 / 7 accts, P=0.946 (H18) | **Limits the claim:** these hooks are about the viewer and still lose. Being about the viewer is necessary, not sufficient: the viewer has to *claim* it |
| Sends | Identity share rate 0.67% vs 0.17%, n=3: **not evidence** (S01) | No usable data on the metric Mosseri names |

**What our data can't settle.** It's TikTok and YouTube Shorts only (STRATEGY limit 4), with 0 own posts (`areas/content/altego/performance.jsonl` is 0 bytes) and no IG rows. Instagram's "majority text" and "already posted" penalties can't show up in it.

**Verdict.** The mechanism is real and primary-sourced. "Stopped ranking" is wrong. "Product posts reach nobody" is supported for hooks and first frames, and contradicted as an absolute by our founder and screen-demo cells.

## 2. Queue audit: 42 slots in plan-14d.json plus the DAILY-14 founder cards

**How each item is scored.** On its hook (frame 1), first card and caption line 1, against the brief's four checks.
- **ABOUT-VIEWER:** the first clause is the viewer (you, or a type or group they're in), and no product noun appears before line 2 or 5s.
- **MIXED:** the viewer is there, but the hook leads with or contains a product noun or "my/I", or the first card or caption line 1 carries one.
- **ABOUT-US:** the subject is the brand, a feature, "my app" or Kenneth, with no viewer in the hook.

Founder rows are scored on DAILY-14's frame-1 line, which is what gets shot. The `scripts/NN-*.md` hook lines score the same. Word counts in brackets confirm the 15+ word frame-1 rule.

**Result: 12 ABOUT-US, 6 MIXED, 23 ABOUT-VIEWER, 1 unscored.**
- **D2C, the exposed lane, as expected:**
  - 6 ABOUT-US, 4 MIXED and only 3 ABOUT-VIEWER of 13 scored.
  - **All 3 finished D2C cuts fail.**
- **Meme:** 14 of 14 ABOUT-VIEWER. One (calendar-does) is flagged for the contrarian check.
- **Founder:** 6 ABOUT-US, 2 MIXED, 6 ABOUT-VIEWER.
  - The exposure is the build-in-public series: the S1 "Building Alt. Ego" cards fail 5 of 6.
  - Type B fails 3 of 3, C 2 of 3, A 2 of 3, and D only 1 of 5.
- **Days 1-4 as queued:** 8 of 12 posts fail. Only the memes pass, and the first passing founder card is Day 5.

**What the fixes cost.**
- Caption lines are free.
- Founder fixes are a different line read on camera, also free.
- MISSING slots take the line at build time.
- Only 3 finished cuts need a hook re-render (pagani):
  - shadow-pairs and receipts are about 1 template build each.
  - launch-interactive is the 39.6s `build.cjs`. A caption-only fix, keeping it as the pin, is the cheaper path, because profile visitors are already matched.

| # | Day | Lane / slug (tag) | File | Hook now (first clause) | What fails | Score | Proposed frame 1 (text only) | Proposed caption line 1 |
|---|---|---|---|---|---|---|---|---|
| D1 | 1 | d2c launch-interactive (altdotego-ep1) | finished 39.6s, pin | "ALT. EGO / Know yourself." | Brand wordmark on frame 1; first card "Answer the questions" lands at 2.4s, inside 2-5s | **ABOUT-US** | "you know your personality type by heart, and it has never once changed what you do." [16] | "you know your personality type. you've never done anything with it." |
| D2 | 2 | d2c shadow-pairs (ep3) | finished 15s | "every archetype has a shadow." | First clause is a concept; "you" only at word 7; the "ASTRA · SHADOW MAP" kicker is on every card, card 1 included | **MIXED** | "who you turn into when you're tired, stressed, or losing has a name. here are four of them." [18] | "who you turn into when you're tired, stressed, or losing has a name." (Drop the kicker on re-render. The end card "Astra maps your shadow..." stays: product as the answer.) |
| D3 | 3 | d2c receipts (ep6) | finished 15s; gated on the "47" bug | "you're the friend who says 'starting Monday'... when your House can see it." | Product noun ("your House") in the hook and in caption line 1. Cards 3-4 (THE FEED, STANDING) come late, which is allowed | **MIXED** | "you're the friend who says "starting Monday" every Sunday night. this is what happens when people can check." [18] | "\"starting monday\" is free to say in private. say it where people can check, and it's a debt." |
| D4 | 4 | d2c the-reveal (ep7) | MISSING | copy base "this is what your identity reveal shows" | Product output is the subject | **ABOUT-US** | "you already know your worst trait. you've just never seen it written down next to your best one." [18] | "you already know your worst trait. here's what it looks like written down." (Capture enters after 5s.) |
| D5 | 5 | d2c origin-card (ep9) | MISSING | "15s capture of the Origin Card" | A feature is the subject | **ABOUT-US** | "you'd argue with anyone who tried to sum you up in one card. so argue with this one." [18] | "you'd argue with anyone who tried to sum you up in one card. go ahead." |
| D6 | 6 | d2c the-dilemma (ep12) | MISSING | spec: identity line on frame 1, UI after 5s; no line written | Passes by spec | ABOUT-VIEWER | (offered, since none exists) "be honest: you'd swear you already know what you'd pick here. decide before the last frame." [16] | "you'd swear you know what you'd pick. decide before the last frame." |
| D7 | 7 | d2c saved-47-articles (ep13) | MISSING | "you've saved 47 articles this month" | — | ABOUT-VIEWER | — | — ("47" is a vignette. Mark it illustrative, the way sage-research's "41 hours" is.) |
| D8 | 8 | d2c power-hexagon (ep15) | MISSING | "what would your full potential look like" + Power Hexagon | Vague question; a product noun carries the reel | **MIXED** | "you're strong in two parts of your life and quietly avoiding the other four. you know which four." [18] | "two you train. four you avoid. you know which four." ("Power Hexagon" only from line 2 or in the late capture.) |
| D9 | 9 | d2c three-worlds-15s (ep18) | MISSING | "the three worlds in 15s" | Product explainer | **ABOUT-US** | "you've tried to figure yourself out, fix your routine, and find people who won't let you quit. separately." [18] | "you've tried all three on your own. here they are in one place." |
| D10 | 10 | d2c origin-report (ep19) | MISSING | "the first thing alt ego does: it initiates you" | The brand is the subject | **ABOUT-US** | "you've answered 'tell us about yourself' a hundred times. here's what it looks like when something answers back." [18] | "you've answered 'tell us about yourself' a hundred times. this one answers back." |
| D11 | 11 | d2c computed-not-guessed (ep21) | MISSING | "your identity is computed, not guessed" | The mechanism is the subject; "X, not Y" correction form | **ABOUT-US** | "you've taken a personality test and thought 'I just picked the answers I wanted to be true.'" [17] | "you've gamed a personality test before. you picked who you wanted to be." (Line 2 may state what's true: it reads written answers and dilemma choices.) |
| D12 | 12 | d2c fit-check (ep24) | MISSING | spec: identity line on frame 1; no line written | Passes by spec | ABOUT-VIEWER | (offered) "you've read a personality result and thought 'that's not me at all.' here, you get to say so." [18] | "you've read a result and thought 'that's not me.' here you can say so." |
| D13 | 13 | d2c d2c-repeat-best (ep25) | MISSING | depends on the Day 7 winner | — | UNSCORED | The new frame 1 must pass all four checks | IG makes reels "already posted on Instagram" less visible: re-cut, don't re-upload. |
| D14 | 14 | d2c brotherhood-house (ep27) | MISSING; gated on the "47" bug | "accountability from people who won't lie to you" + Council | Benefit-first; the viewer only at word 4; a product noun carries it | **MIXED** | "you've told everyone you're starting. not one of them has ever checked whether you actually did." [16] | "you've told everyone you're starting. nobody has ever checked." |
| M1 | 1 | meme creator-unfinished (ep2) | finished | "you're a Creator if your camera roll is 4,000 unfinished ideas..." | — | ABOUT-VIEWER | — | — |
| M2 | 2 | meme which-one (ep4) | finished 18s | "four kinds of people who still haven't started." | — (18s and the question form are covered in section 3) | ABOUT-VIEWER | — | — |
| M3 | 3 | meme jester-quiet-car (ep5) | finished | "Jesters: funniest in the room, quietest in the car after." | — | ABOUT-VIEWER | — | — |
| M4 | 4 | meme sage-and-innocent (ep8) | finished | "every group chat has a Sage and an Innocent." | — | ABOUT-VIEWER | — | — |
| M5 | 5 | meme sovereign-plan-changes (ep10) | finished | "how it feels to be a Sovereign when the plan changes..." | — | ABOUT-VIEWER | — | — |
| M6 | 6 | meme rebel-texts (ep11) | finished | "you're a Rebel if 'you should really start lifting'..." | — | ABOUT-VIEWER | — | — |
| M7 | 7 | meme gym-split (ep14) | finished | "EACH ARCHETYPE as a gym split which one are you?" | — (the "each sign as..." list format; under 15 words and a designed headline are already known) | ABOUT-VIEWER | — | — |
| M8 | 8 | meme sage-research (ep16) | finished | "you're a Sage if you've watched more videos about starting..." | — | ABOUT-VIEWER | — | — |
| M9 | 9 | meme explorer-stay (ep17) | finished | "you're an Explorer if you've moved to three cities in your head..." | — | ABOUT-VIEWER | — | — |
| M10 | 10 | meme text-left-on-read (ep20) | MISSING | "what each archetype does with a text left on read" | — | ABOUT-VIEWER | — | — |
| M11 | 11 | meme innocent-group-chat (ep22) | MISSING | "Innocent energy: still believes the group chat will make a plan" | — | ABOUT-VIEWER | — | — |
| M12 | 12 | meme calendar-does (ep23) | MISSING | "you don't know yourself. your calendar does." | Fails check 2: the viewer has to defend against it, a correction form next door to H18 | ABOUT-VIEWER, **flagged** | (offered) "your calendar could tell a stranger exactly who you are. you might not like what it says." [17] | "your calendar already knows who you are." |
| M13 | 13 | meme rebels-read-the-rules (ep26) | MISSING | "Rebels read the rules once, to know which one to break" | — | ABOUT-VIEWER | — | — |
| M14 | 14 | meme never-say-out-loud (ep28) | MISSING | "what your archetype will never say out loud" | — | ABOUT-VIEWER | — | — |
| F1 | 1 | founder s11 (kenneth-ep11) | Kenneth films | "my week in receipts, for people who keep score on themselves." | The first clause is Kenneth's week; the viewer comes second | **MIXED** | "if you keep score on yourself, here's my week in receipts. including the one thing I missed." [17] | "If you keep score on yourself: my week in receipts. Including the miss." |
| F2 | 2 | founder s01 (ep1) | Kenneth films | "I built a personality test and it told me my worst trait." | Founder and product are the subject; no viewer | **ABOUT-US** | "what's your worst trait? I built a personality test, and it told me mine. this part stung." [17] | "What's your worst trait? I built a test and it told me mine." |
| F3 | 3 | founder s02 (ep2) | Kenneth films | "every plan I followed was written for somebody else." | "I" is the subject; the caption names the app | **ABOUT-US** | "if every plan you've followed felt written for somebody else, same. so I started building the one I wanted." [19] | "If every plan you've followed was written for somebody else, this is Ep. 1." |
| F4 | 4 | founder s06 (ep6) | Kenneth films | "[X] of [Y] people quit my app at the exact same question." | The app's metric is the subject | **ABOUT-US** | "do you know what time you were born? [X] of [Y] people quit my app right at that question." [19] Only if the day's snapshot puts the quit at the birth-time question. Otherwise: "would you have quit here? [X] of [Y] people quit my app at this exact question. here's what I'm changing." [20] | "Do you know what time you were born? [X] of [Y] people quit my app there. Ep. 2." |
| F5 | 5 | founder s12 (ep12) | Kenneth films | "your best trait and your worst trait are usually the same trait." | — | ABOUT-VIEWER | — | — |
| F6 | 6 | founder s17 (ep17) | Kenneth films | "I'm a [YOUR ARCHETYPE]. this is how my type trains." | Kenneth's type is the subject; no viewer | **ABOUT-US** | "if you train nothing like the people you lift with, it might be your type. here's how mine trains." [19] | "Your type shows up in the gym too. Here's mine. What's yours?" |
| F7 | 7 | founder s22 (ep22) | Kenneth films | "[N] people started my personality test this week." | The app's metric is the subject | **ABOUT-US** | "if you took my personality test this week, you're one of [N]. here's what I shipped and what broke." [19] | "If you took it this week, you're one of [N]. Shipped, broke, next." (DAILY-14's fallback line addresses builders, not the ICP. Use it only if the snapshot fails.) |
| F8 | 8 | founder s08 (ep8) | Kenneth films | "if you always end up running the group project, you're probably a Sovereign." | — | ABOUT-VIEWER | — | — |
| F9 | 9 | founder s21 (ep21) | Kenneth films | "everyone who finishes my personality test gets asked one question after." | The test is the subject; "you" comes last | **MIXED** | "you've had a personality test get you completely wrong. everyone who takes mine gets asked: did we get you right?" [20] | "Ever had a test get you completely wrong? [F] of [N] said mine fit." |
| F10 | 10 | founder s09 (ep9) | Kenneth films | "if Sunday night is when you decide who you're gonna be this week..." | — | ABOUT-VIEWER | — | — |
| F11 | 11 | founder s20 (ep20) | Kenneth films | "if you still remember your personality type from a test you took years ago..." | — | ABOUT-VIEWER | — | — |
| F12 | 12 | founder s03 (ep3) | Kenneth films | "if you've quit 3 programs this year, this one's for you." | — | ABOUT-VIEWER | — | — |
| F13 | 13 | founder s23 (ep23) | Kenneth films | "two weeks ago [X] of [Y] people quit my app at the same question." | The app's metric is the subject | **ABOUT-US** | "would you have quit at this question? two weeks ago [X] of [Y] people did. here's what happened next." [19] | "Would you have quit there? Two weeks later, posting the number either way." |
| F14 | 14 | founder s10 (ep10) | Kenneth films | "for the people doing 5 things at once and still sleeping 8 hours..." | — | ABOUT-VIEWER | — | — |

**Collisions to resolve when applying.**
- F9 and D12 both use the "test got you wrong" idea, three days apart on different accounts. Pick one phrasing per account.
- F2 (a question form, H03: flat, 2.07x vs 2.35x, open) and D4 share "worst trait". Keep them worded differently, as above.

**Held, not queued, not scored.**
- chasing-greatness: rights, Kenneth's call. Its caption v2 already leads with the athlete, not the brand.
- launch-brag: do not post.

## 3. Series pick: pressure test

**Verdict: (d) holds with three amendments. The runner-up is (b), on Kenneth's account, not @altdotego.**

**Why (d) holds.** Nothing in our data argues for another format over (d) on @altdotego.
- Identity is the strongest holding hook cell in the lab: H01 7.88x vs 2.12x (n=14 / 8 accts, P=0.999), and 16.45x inside brand accounts (H01b, n=8 / 4).
- The meme lane already runs this format, and it scores 14 of 14 ABOUT-VIEWER above, against 3 of 13 scored D2C slots.
- The supply is real: there are 12 engine archetypes, and gym-split rendered all 12 (`os/altego/MEMORY.md`, 2026-10-07).
- (c) fails on more than rights:
  - Instagram makes reels "already posted on Instagram" less visible (2023 explainer).
  - Its April 2024 update replaces reposts with originals in recommendations (secondary coverage only: Gigazine, citing The Verge and Engadget).
  - A film clip carries borrowed audio, which lags in our lab (H14: 1.02x vs 2.99x, n=25 / 12, holding).

**Where the data pushes back on PRISM's version of (d)**

1. **The finished which-one cut is the wrong template.**
   - "Which one are you?" is a question and list hook, and those cells are flat or open: H03 questions 2.07x vs 2.35x (n=26 / 12); H20 lists 4.13x, P=0.62.
   - The cell that holds is the declarative "you're a [type] if [one specific scene]" (H01). creator-unfinished, rebel-texts, sage-research and explorer-stay already use it.
   - which-one also runs 18s, against the brand-account ≤15s cell (H04b: 3.34x vs 1.0x, n=21 / 9).
   - **Fix:** post which-one as an episode, and build the series on the declarative form at ≤15s.
2. **There's an Instagram-only risk our TikTok/Shorts lab can't see.**
   - The pagani template family is identity text on flat color cards, and Instagram names "reels that are majority text" as less visible in recommendations.
   - **Fix:** run the line over footage (hands, a gym, a car at night). That also covers the no-human lean: 0.50x, n=20 / 9, P=0.116, showcase Tier 2.
3. **"One repeatable series" is @lanafogarty's claim, not our evidence.**
   - Our only cell for series packaging is open: H13 numbered/episodic 4.22x, n=8 / 4, P=0.81.
   - So picking (d) is a packaging decision on a lane the plan already runs, not a new finding.
   - **Watch the CTA.** "Find out which one you are" sends people to an engine that gets synthetic users' archetype right 51.1% top-1 (`brand-books-lab/SERIES.md`, citing dc50d0c). Keep the fit check inside the promise: "tell us if it's wrong."

**Runner-up: (b), "18-year-old running two companies", on Kenneth's personal account.**
- It's the measured best format for a person-led account:
  - founder on camera 3.09x vs 1.02x (H12, n=113 / 66)
  - founder-personal account on camera 4.13x vs 0.75x (H16, n=15 / 3)
  - face on the cover 3.22x (H05c, n=124 / 20)
- It carries no rights exposure, and it doesn't compete with (d) for an @altdotego slot.
- It fails the matching test by construction, because the premise is about Kenneth. So every episode leads with the viewer first. DAILY-14's script 10 already does ("for the people doing 5 things at once and still sleeping 8 hours") and passes.

**The rest of the order.**
- **(a) is third.** Our own queue shows it's the exposed format: the S1 Building cards in the 14 days fail the matching test 5 of 6, and build-in-public matches builders, not the identity-curious 18-24.
- **(c) is last.**

Kenneth decides.

## Data lineage and gaps

- **Native fetches.**
  - instagram.com/p/DFFyRp-pINJ (Mosseri) and instagram.com/michaelpkocher both returned public content, summarized by the fetch tool; there are no verbatim long quotes.
  - transparency.meta.com/.../ig-reels/ returned a 404 (the card now lives at `ig-reels-chaining`).
  - searchengineland.com returned a 403.
- **Not verified.**
  - Whether IG's "Shares" insight equals Mosseri's DM "sends".
  - Whether the topic model reads on-screen text.
  - The April 2024 originality update, from Instagram's own post.
  - Eligibility and cost of any IG feature. None is recommended here, so no gate applies.
- **Not written, per PRISM's output rule.** No ferrari wiki brief and no `areas/alt-ego/ferrari/state.md` line. Both outputs stay in `os/altego/marketing/`.
