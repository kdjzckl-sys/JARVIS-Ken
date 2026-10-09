# Golden GTM strategy: the Instafest playbook

Picked 2026-10-07 by ferrari. This is a go-to-market playbook. The content tactic in `showcase-lab/GOLDEN-STRATEGY.md` (the native-caption identity hook) still applies, and it now serves this playbook as the reel format.

Every number below carries its source and its type. **Reported** means the figure came from the company or founder and has not been independently verified. **Estimate** means a third-party tracker produced it. Nothing in this file was posted, sent, or logged into.

---

## 1. The strategy in one sentence

**Turn the identity result into a phone-sized poster that people want on their Story, make it fast to reach, and seed it through the founder's own Story. Every share carries the link back.** The source is **Instafest** (Anshay Saboo, a USC student, November 2022).

Why Instafest and not Spotify Wrapped: Wrapped proved that the mechanic works, but it needs 400M+ existing users and a year of their data. Instafest is the same mechanic run by a single student with $0 and no existing audience, which is Kenneth's situation.

---

## 2. Why it worked: mechanism, numbers, links

**What it was.** A free web app. You signed in with Spotify, and it turned your most-played artists into a Coachella-style festival poster with your name on it. It offered three visual themes, a choice of time window (4 weeks, 6 months, all time), and a "Basic Score" that rated how niche your taste was ([TechCrunch, 2022-11-28](https://techcrunch.com/2022/11/28/instafest-app-lets-you-create-your-own-festival-lineup-from-spotify)).

**The numbers.**

| Claim | Figure | Type | Source |
|---|---|---|---|
| Posters generated | more than 5 million | reported (Saboo to TechCrunch), within days of launch | [TechCrunch](https://techcrunch.com/2022/11/28/instafest-app-lets-you-create-your-own-festival-lineup-from-spotify) |
| Users about a week after launch | more than 16 million | reported (Saboo's own Google Analytics) | [USC Today](https://today.usc.edu/instafest-usc-student/), [USC Today (Viterbi)](https://today.usc.edu/?p=14687) |
| His own target | 1M users over 1-2 months, with ads | founder statement | [USC Today](https://today.usc.edu/instafest-usc-student/) |
| How it was seeded | "just posted on my story", and friends shared it | founder statement | [USC Today](https://today.usc.edu/instafest-usc-student/) |
| Time to scale | about 1 week | founder statement | same |
| Paid spend | none described | absence of evidence, not proof | same |

**The mechanism, in five parts.**

1. **The output is a status object, not a report.** The poster said something about the user's taste ("my lineup") in a format everyone already recognized: the festival poster. Nobody had to explain it.
2. **Little effort before the payoff.** Signing in with Spotify took about 30 seconds and asked for no input. The value was ready before the user had time to get bored.
3. **The artifact is the ad.** Every Story share showed the format to a new audience of friends, who could only get their own poster by visiting the site. Each user became the next acquisition.
4. **A comparison hook.** The Basic Score and the "which artists made your lineup" angle gave people a reason to compare and argue, which kept the reshares going.
5. **Cultural timing.** It launched days before Spotify Wrapped ([TechCrunch](https://techcrunch.com/2022/11/28/instafest-app-lets-you-create-your-own-festival-lineup-from-spotify)), when people were already in the mood to share their taste. Wrapped comes back every December, so this timing can be repeated.

**The same mechanism at company scale (corroboration only).** For 2022 Wrapped, Spotify made the shareable artifact an explicit personality test: 16 "Listening Personality" types built on four axes, delivered as swipeable cards made for sharing ([Spotify Newsroom](https://newsroom.spotify.com/2022-11-30/everything-you-need-to-know-about-2022-wrapped/), [Engadget](https://www.engadget.com/spotify-wrapped-2022-130037719.html)). A Spotify spokesperson told TIME that more than 156 million users engaged (reported, [TIME](https://tollbit.time.com/6340656/spotify-wrapped-guide-2023/)). The largest identity-share loop on the internet chose a personality-type card as its centerpiece. That is the strongest evidence that Alt. Ego's archetype output can carry this loop.

---

## 3. The exact Alt. Ego replica

### 3a. The shareable artifact: the **Origin Card**

A 1080x1920 PNG sized for Instagram Stories, generated on the reveal screen. Layout, top to bottom:

- The brand mark (`ae-mark`) and "ALT. EGO" in Michroma, small.
- **"The Sovereign"**, the primary archetype, set large. This is the poster's headline.
- The one-line essence from `#reveal-essence` (for example: "You move through the world with quiet authority.").
- **The triad:** Secondary · **Shadow** · Pathway, all taken from `#reveal-secondary`, `#reveal-shadow` and `#reveal-pathway-name`. The Shadow line ("Shadow: The Tyrant") does the job of the Basic Score. It is the slightly uncomfortable detail that makes people reply "that's so you." Co-Star's blunt, slightly rude copy got screenshotted for the same reason ([Rolling Stone AU](https://au.rollingstone.com/culture/culture-features/the-unexpected-joy-of-co-star-42305)).
- The chart-plate sigil from `#reveal-plate-chart` as the visual, so each card looks distinct.
- A footer reading "What's yours? · @altdotego". **No URL in the art.** The link goes in the Instagram link sticker, which follows the house rule that end cards say "link in bio" and never show the URL.
- **Never on the card:** birth date, birth time, birthplace, name, or any free-text answer. The card shows only the archetype labels. This keeps it free of personal data.

Three themes, as Instafest had: paper, ink and glow. These reuse the brand kit's existing palettes in `brand-lab/kit`.

### 3b. Product changes (specific screens)

Everything below is in `Alt.-Ego-/alt-ego-app.html` on `beta/friends-2026-10-05`.

| # | Screen / code | Change | Why |
|---|---|---|---|
| P1 | Reveal screen, `.reveal-cta` (about line 5081), which today has only "Enter Your Worlds" | Add a primary button, **"Share your Origin Card"**, above it. Draw the card client-side on a `<canvas>`, then call `navigator.share({files:[png]})` on mobile, with a download fallback on desktop. Show a one-line hint: "Add to your Story, then tap the link sticker and paste alt-ego.org." | The reveal screen currently has **no share action at all** (confirmed by grepping the reveal block; the only share in the app is the credential "Copy share link" at line 6514) |
| P2 | Intake, Phase 1 birth step (about line 4699; the blurb says "Both are required") | **Make birth data optional for reaching the card.** Order becomes: prompts → dilemmas → reveal and card, with birth data offered afterwards as "Unlock your full Origin Report." | Live funnel, 7 days: 15 intake starts, **6 abandons at the birth step**, 6 completes (`dashboard/snapshot.mjs`, MEMORY 2026-10-07). Instafest's edge was low effort before the payoff. The engine can survive this: the chart prior is down-weighted (x0.25), and on the 2026-10-04 pre-fix benchmark, clear users with the chart off scored 79.4% top-1 (MEMORY 2026-10-04). Re-run `benchmark.mjs` with the chart off at the current scoring version before shipping |
| P3 | Landing (`index.html`) plus the events route | Add a `?c=<archetype>` ref param to the share link, and fire the events `share_card_generated`, `share_card_shared`, and `landing_view{ref:card}`. When `ref=card` is present, the landing hero reads: "Your friend is The Sovereign. Which one are you?" | Instafest's loop was "see a friend's poster, get your own." The comparison frame is the click reason, and without attribution there is no way to measure k |
| P4 | Stated test length | The friend-path promise becomes "Your card in about 3 minutes" only once P2 makes that true. Measure it; don't claim it | The landing says "About 10 minutes" but the measured intake was about 25 min (MEMORY 2026-10-05). A false time promise kills the cold traffic the card brings in |

Gates: P1 and P3 touch client and landing code with no new data and no auth, so they get an ANVIL/ultron review only for the ref param, which is user-controlled input reflected into the hero (escape it). P2 changes scoring inputs, so it needs a benchmark re-run and a `compare` before commit. Render needs a **Manual Deploy** for root files (MEMORY 2026-10-04).

### 3c. Content cadence (north star = Instagram reach)

Shares to Stories are not reach on @altdotego unless they come back to the account. The bridge is: **the card's footer asks people to tag @altdotego, and Kenneth reshares every tagged card to the @altdotego Story** (with the user's tag, which is consent by design). Reels carry the reach on the main feed.

- **@altdotego reels, 1 per day from Week 2:** "The 12" series, one archetype per reel, using the identity-hook format from `showcase-lab/GOLDEN-STRATEGY.md`. Frame 1 is a full-sentence identity line ("If you rewrite the group plan before anyone asks, you're The Sovereign"). Then the real reveal and the card animating in. 10-20 s, hard cuts, natural grade, original audio. Evidence: identity hooks 7.88x (n=14, 8 accounts, reels lab H01); 15+ first-frame words 6.17x (showcase lab rule #1).
- **@altdotego Stories, daily:** reshare tagged cards, plus a poll sticker ("Sovereign or Rebel?").
- **Kenneth's personal account, 2 per week:** founder episodes, 31-60 s, face on camera ("I built a test that told me my shadow is The Tyrant"). The reels lab's strategy v2 puts founder posts on his personal account (person-led accounts, face on the cover 3.22x).
- **Production path (free, no Higgsfield):** founder-captured shots for every Kenneth piece. Generatable work: the card renders and the reveal screen-recordings, which are deterministic captures via the existing `capture.mjs` and `build.cjs` pipeline, so no AI video is needed. Start frames come from the card PNG itself.

### 3d. Seeding plan (Kenneth sends everything by hand; agents only draft)

1. **Ring 0 (Day 1 of seeding):** Kenneth takes the test fresh, posts **his own card to his personal Story**, then adds the link sticker. This is exactly Instafest's seed ("just posted on my story").
2. **Ring 1 (Days 1-3):** 30 one-to-one texts or DMs to friends: "took my own test, I'm The X, what are you?" Kenneth sends them himself, and no agent sends anything. The ask is "post yours," not "sign up."
3. **Ring 2 (Days 3-10):** the Seton Hall group chats Kenneth is already in (clubs, class, teams). Post the card in the chat, not a link dump.
4. **Ring 3 (from Week 3, only if the share rate is at least 25%):** a Reddit self-post ("I built a free archetype test, this is my card, roast it") in a subreddit whose rules allow it. Check the rules first, and use an account with real history (Ferrari's Reddit rules).
5. **Amplifier (Day 31-60, outside this window):** the early-December Wrapped week. Ship "Your 2026 Origin Card" with a seasonal theme in the days before Wrapped, which copies Instafest's timing directly.

### 3e. First 30 days, week by week (2026-10-08 → 2026-11-06)

| Week | Dates | Build | Distribute | Measure / gate |
|---|---|---|---|---|
| **W1** | Oct 8-14 | P1 card + share; P3 ref param + events; P2 birth-optional as a branch, plus a benchmark re-run with the chart off. ANVIL review of the ref param | Nothing public. Kenneth plus 5 friends dry-run the share flow on real iPhones (Stories + link sticker) | Card renders on iOS Safari and Android Chrome; no personal data on the card; time to card measured |
| **W2** | Oct 15-21 | Ship P2 if the benchmark holds. Fix whatever the dry-run broke | Ring 0 and Ring 1. First 4 "The 12" reels. Daily Story reshares | Share rate = `share_card_shared` / completes. Card-referred landing views. Fit-check agreement |
| **W3** | Oct 22-28 | Iterate the card: A/B the Shadow line as large or small, and test the theme | Ring 2. 7 reels. Kenneth's founder episode #1. Ring 3 only if the share rate is at least 25% | k estimate = new completes from `ref=card` / shares. Weekly IG reach vs the W2 baseline |
| **W4** | Oct 29-Nov 4 | Freeze the card. Spec the December "Origin Card 2026" theme | 7 reels. Founder episode #2. Reshare the best user cards | Readout on Nov 5 |
| **Check** | **Nov 6** | | | Kill check (section 5) |

---

## 4. What Alt. Ego is missing vs Instafest, and the honest odds

| Instafest had | Alt. Ego has | Severity |
|---|---|---|
| About 30 s to the poster, with no input (Spotify sign-in) | About 25 min measured, plus a required birth step that loses 6 of 15 starters | **The biggest gap.** P2 narrows it, but the archetype still needs answers. Target: under 5 min to the card |
| A borrowed cultural format (the festival poster) everyone recognizes at a glance | The archetype card is a new format. Personality types are a recognized genre (MBTI, Wrapped's 16 types), but "Alt. Ego archetypes" are not | High. Lean on the genre ("your type"), not the brand |
| Wrapped week as a tailwind | October. The Wrapped window falls on Day 31-60 | Medium. That's why it's planned as the amplifier |
| An output built on the user's real data, so it's obviously "true" | An inferred archetype. The 100k synthetic benchmark puts top-1 at **51.1%** (`benchmark/`, dc50d0c) | High. A card that feels wrong doesn't get shared. The fit-check event tells us directly |
| A founder with a large personal following? **Unknown.** USC sources don't give Saboo's follower count | Kenneth's personal network, size not measured here | Unknown |
| Low trust stakes (music taste) | Higher stakes (identity, shadow). This cuts both ways: more reason to share, more reason to hide | Unknown. The share-rate data settles it |

**Honest odds (judgment, not data).** Instafest is survivorship: we see the poster generator that exploded, not the hundreds that didn't. A 16M-user week is a tail outcome. Rough odds for Alt. Ego in 30 days:
- **Under 5%** for anything resembling Instafest (more than 100k completes).
- **About 25-35%** for a working loop: share rate at least 25%, k at least 0.2, and weekly landing visitors 10x the current 42.
- **About 40%** that the share rate comes in under 15% and the card is a nice feature, not a channel.

Even the failure case leaves the product better: a reveal with a share button and an intake that loses fewer people at the birth step.

---

## 5. Leading metrics and kill condition

Baseline (7-day live funnel as of 2026-10-07): 42 landing visitors → 22 CTA → 15 intake starts → 6 completes, 0 waitlist.

| Metric | Definition | Target by Nov 6 |
|---|---|---|
| **Share rate** | `share_card_shared` / reveal completes, signed-in, debug excluded | at least 25% |
| **Card k** | completes from `ref=card` landings / cards shared | at least 0.2 |
| **Time to card** | median minutes from intake start to the reveal | under 5 min |
| **Birth-step abandon** | abandons at the birth step / intake starts | under 10% (from 40%) |
| **Fit-check agree** | positive fit-check / fit-checks | at least 60% |
| **Weekly landing visitors** | `readout.mjs`, 7-day | at least 420 (10x) |
| **North star: @altdotego reach** | IG insights, 7-day accounts reached | tracked from first post. No baseline exists yet (0 reels posted) |

**Kill condition:** By the check date, with at least 40 reveal completes since the card shipped, the share rate is under 15% **or** card k is under 0.1 (fewer than 1 new complete per 10 shares). If so, the card stays as a feature, the Instafest playbook is dropped as the GTM spine, and reach effort moves to the founder-episode lane on Kenneth's personal account (startup-reels-lab STRATEGY v2, L2). If fewer than 40 completes arrive by then, the test was underpowered, not failed: extend once to 2026-11-20. Do not extend twice.
**Kill check:** 2026-11-06

---

## 6. Runners-up rejected, and why

Scores run 1-5 on four criteria: **a** = strength and documentation of results, **b** = mechanism fit to Alt. Ego, **c** = solo founder at $0, **d** = usable within 30 days. Maximum 20.

| Case | Mechanism | Verified numbers (type, source) | Time to scale | Cost / preconditions | a b c d | Verdict |
|---|---|---|---|---|---|---|
| **Instafest** (picked) | Identity poster → Story share → friends make their own | 5M+ posters (reported, [TechCrunch](https://techcrunch.com/2022/11/28/instafest-app-lets-you-create-your-own-festival-lineup-from-spotify)); 16M+ users in about 1 week (reported, founder GA, [USC](https://today.usc.edu/instafest-usc-student/)) | about 1 week | $0, solo student; Spotify sign-in with zero input; Wrapped-week timing | 3 5 5 4 = **17** | **Pick** |
| Co-Star | Blunt, screenshot-able daily push copy plus a natal-chart identity | about 2M downloads by Jan 2019 (reported, [Female Founders Fund](https://blog.femalefoundersfund.com/co-stars-banu-guler-on-reinventing-astrology-for-the-new-generation-5658a33155fb)); 20M+ downloads "without any real marketing" (company claim, [Axios 2021-04-14](https://www.axios.com/2021/04/14/astrology-app-co-star-raises-15-million-funding)) | about 3.5 years to 20M | $750k pre-seed + $5.2M seed (Wikipedia); native app with daily push; a team writing daily copy | 3 4 2 2 = 11 | **Closest product fit, wrong speed.** Needs a native app with push and a daily copy engine. Borrowed: the blunt Shadow line on the card. Phase 2 once the Capacitor app ships |
| Spotify Wrapped | Annual identity card, 16 Listening Personalities in 2022 | 156M+ engaged users (reported, spokesperson to [TIME](https://tollbit.time.com/6340656/spotify-wrapped-guide-2023/)) | annual drop | Hundreds of millions of existing users plus a year of their data | 4 4 1 2 = 11 | Requires an installed base Alt. Ego doesn't have. Kept as the corroboration and the December timing hook |
| Wordle | Spoiler-free emoji share grid | 90 players on Nov 1, 2021 → 300k about 2 months later (NYT, via [Boston.com/AP](https://www.boston.com/news/national-news/2022/01/04/he-made-wordle-for-his-partner-now-its-an-online-hit/)); bought by the NYT for low seven figures | about 2 months | $0, solo; **a daily shared puzzle** | 4 2 5 2 = 13 | Strong evidence, but the loop runs on a daily synchronized ritual. Alt. Ego's result is one-shot. Borrowed: a share that teases without revealing private data |
| 16Personalities | Free test, a 4-letter code people put in bios | "nearly 100 million" completions (company, [16personalities.com](https://www.16personalities.com/articles/our-theory)) | about a decade; no timeline found | Free, 49 languages, SEO | 3 4 3 1 = 11 | Durable, not explosive, with no documented speed. Borrowed: the type name as a bio badge |
| Gas | Anonymous compliment polls rolled out school by school | No. 1 in social networking (Oct 2022); about 8M iOS devices and $7M net revenue (estimate, [Appfigures](https://appfigures.com/resources/insights/20230120/2-six-months-and-7000000-later-discord-acquires-gas)); acquired by Discord Jan 2023 | about 3 months | Funded team; high-school friend graph; App Store distribution | 4 2 1 1 = 8 | **Needs a network effect Alt. Ego doesn't have** (polls need classmates in the app) and a high-school audience. Shut down within the year |
| tbh | Same as Gas (Bier's earlier app) | 5M downloads, 2.5M DAU in about 9 weeks (reported, [WEF/Bloomberg](https://weforum.org/stories/2017/10/facebook-has-bought-kindness-app-thats-just-two-months-old)) | about 9 weeks | Same | 4 2 1 1 = 8 | Same rejection; Facebook shut it down for low usage in 2018 |
| BeReal | Campus ambassadors plus a daily synchronized photo | 14.7M downloads in Sep 2022 (estimate, [Oberlo](https://oberlo.com/statistics/how-many-downloads-does-bereal-have)); ambassadors paid $30-50 per referral (reported, [Brown Daily Herald](https://www.browndailyherald.com/article/2022/02/new-social-media-app-tells-students-to-bereal)) | about 2 years | **Paid ambassadors** plus a friend-graph network effect | 4 1 1 1 = 7 | Paid spend plus a network effect |
| Cal AI | Paid army of influencers and creators | about 250 influencers on monthly retainers, mid-six figures in one month; $35M+ annual run rate (reported, [Latka](https://getlatka.com/interviews/cal-ai-zach-yadegari-2025)) | about 1 year | **Paid spend** | 3 2 1 2 = 8 | Paid spend. Fails the $0 test outright |
| Locket | The founder's own TikTok demo went viral | about 5M sign-ups in about 3 weeks (reported, Moss); No. 1 free app in the US, Jan 2022 ([iPhone in Canada](https://www.iphoneincanada.ca/2022/01/14/locket-no-1-free-app-in-canada)) | about 3 weeks | Solo, $0, but the product is a **friends-only photo widget** (network effect) | 3 1 4 2 = 10 | Product needs friends in the app. Borrowed: the founder demos the product on his own account (already in the founder-episode lane) |
| Duolingo | Character-led, "unhinged" TikTok | About 50k → 1.3M followers in weeks (reported, [U. Oregon](https://journalism.uoregon.edu/alumni-profile-zaria-parvez)) | weeks, on a large existing brand | Brand with tens of millions of users, a staffed social team, a mascot | 5 1 2 3 = 11 | Grows an existing brand's reach. It doesn't acquire users from zero |
| Lensa Magic Avatars | Shareable AI avatar packs | 232k downloads per day at peak; $37M+ net in 60 days (estimate, [Appfigures](https://appfigures.com/resources/insights/20230106/5-is-the-ride-over-for-lensa-ai-(and-ai-generated-art))) | days | Paid per pack; **novelty of AI avatars in Dec 2022** | 4 3 1 1 = 9 | That timing can't recur, and image-generation cost isn't $0 |
| Finch | Word of mouth for a self-care pet | No verified figures; MediaPost says growth came from "word-of-mouth **and performance marketing**" ([MediaPost](https://www.mediapost.com/publications/article/415234/)) | n/a | Paid performance marketing | 1 3 3 2 = 9 | Undocumented, partly paid |
| Bumble | Campus sorority and fraternity seeding | 22M registered users by late 2017 (reported, CNBC/TechCrunch) | about 3 years | A dating network effect; Tinder-alumni founder with funding | 3 1 2 1 = 7 | Network effect |
| 2024-26 build-in-public consumer apps | Founder-led content | No case found with documented $0 results. The documented breakouts (Cal AI, Umax-style apps) ran on **paid** creators | n/a | n/a | not scored | Not enough evidence to compete. The founder lane stays the fallback in the kill condition |

### Where I'm uncertain

- **Instafest's numbers are founder-reported.** The 16M figure is "users" in Google Analytics, which counts browsers, not people. The 5M posters figure is the more conservative of the two. No independent tracker covered a web app.
- **How big Saboo's own network was is unknown.** If his Story reached a large audience, the "anyone can do this" reading weakens.
- **Whether the archetype card is something people want to show off is untested.** That is the single assumption the kill check exists to test. The fit-check agreement rate is the early read.
- **Instagram reach attribution.** Story shares on personal accounts don't show up as @altdotego reach. The tag-and-reshare bridge and the reels carry the north star, not the card shares themselves.
