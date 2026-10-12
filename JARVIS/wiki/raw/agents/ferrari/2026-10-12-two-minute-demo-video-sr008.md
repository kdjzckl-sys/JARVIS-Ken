---
agent: ferrari
query: "CREATE: 2-minute product demo video (beta-invite asset + SR008 application link), maybach 2026-10-11 #1. Concept + script + shot list off the REAL app; lead with the mechanic (reveal -> build -> prove with friends), not the AI mentor; no invented metrics; founder lane = Kenneth's personal IG; draft only."
date: 2026-10-12
mode: create
platforms: [instagram, youtube_shorts]
subject: Alt. Ego 2-minute product demo (SR008 link + wave-1 invite) with 45s founder cut and 15s brand cut
top_finding: "Don't record yet. The live app is missing the two pieces the demo needs most: prod /app has no Origin Card code and still opens on the birth/chart step (both fixes sit on integ/gtm-2026-10-08, ANVIL SHIP, not deployed). Signed-in prod screens also have a SIGN OUT pill over the content, and the local captures carry fabricated Brotherhood numbers. Speedrun applications can't be edited after submission, so the order is deploy -> capture -> submit, inside the Nov 1 priority window."
ingest_diagnostic:
  successful_live: []
  blocked_with_workaround: []
  fully_blocked: []
  notes: "Create mode, so no competitor ingest. Product ground truth came first-hand: 16 WebKit + 15 Chromium e2e captures viewed as images (os/altego/beta-launch/, 10-04 and 10-08), curl of https://www.alt-ego.org/ and /app on 2026-10-12, and git branch containment in the Alt.-Ego- repo."
---

# Alt. Ego: the 2-minute demo (SR008 link + wave-1 invite)

## TL;DR
Below is a 2:00 demo built on three verbs, REVEAL -> BUILD -> PROVE, plus a 45s founder cut and a 15s brand cut. All three come from one capture session on Kenneth's own signed-in prod account. Every shot is founder-captured; none is synthetic. Recording today would ship the wrong product. Deploy `integ/gtm-2026-10-08` first and fix the SIGN OUT overlap. Submit SR008 only after the link exists, because speedrun applications can't be edited ("There isn't currently a way to update an existing application," Jordan Carver, via bugatti 10-10).

## Reference list (refreshed this run)
- **Still on (carried from the 2026-10-11 r3 pull, not re-pulled this run):** Erly (paid creator farm, fixed caption stem), Finch (TikTok 481,644 / near-daily), Focustown (IG 3,771, creator-farm engine), Tomo (IG 15K, owned short-form dormant, on watch for drop).
- **Added:** none. PicPet (a16z SR006) is queued #2 for the Thu 10-15 decode and stays off the list until its handles are verified at ingest.
- **Dropped:** none this run. This create run went to verifying the product surface the demo films, and the 10-11 pull is one day old.

## What the camera will actually see (described before decoding)

These are first-hand views of the e2e captures. Everything in the script below maps to a screen that exists.

| Beat | Screen (source capture) | What's on it |
|---|---|---|
| Reveal | `e2e-webkit-reveal.png` (10-08) | Dark violet field with the leaping-figure mark above a framed card. Small caps read "YOUR PRIMARY ARCHETYPE". Heavy serif reads "The Creator", with "Creator" in violet. Italic line: "You see what isn't there yet. You will keep it unfinished forever rather than find out it wasn't good." Below it sits a SECONDARY card (The Sage). A FEEDBACK tab is on the right edge. |
| Fit check | `e2e-webkit-fit-check.png` | "Did we get you right? Three taps. This is how the test gets more accurate." It has Fits / Sort of / Not me for PRIMARY, SECONDARY and SHADOW (The Cynic), plus "What would you call yourself instead? (optional)". |
| Home (prod) | `e2e-prod-chromium-world-home.png` | "Welcome, Creator." The four tiles are PATHWAY The Maker (Phase 1 of 7), TODAY'S FOCUS 3, COMMITMENTS 0 and INNER CIRCLE 0 ("Invite your people"). Below them: TODAY'S INSIGHT, "The Creator and the cost of standing alone." |
| Build | `e2e-webkit-world-brotherhood.png` (**mislabeled, shows Higher-Self**) | "WORLD II · THE ASCENT ENGINE / Higher-Self / Identity becomes capability." Tabs are Today, Pathway, Weekly, Mentor, Library, Gym, Hobbies, Hexagon. Card: "TODAY'S ASCENT, Phase 1 · The Maker. Today's focus: the highest-leverage action you can take in the next 90 minutes." |
| Hexagon | `e2e-webkit-brotherhood-after.png` (**mislabeled, shows Higher-Self Hexagon**) | "POWER HEXAGON, Whole-person development." It's a cyan radar with axes MIND, BODY, SKILL, PURPOSE and EMO… visible (six axes; the sixth label is off-frame). |
| Prove | `e2e-prod-chromium-world-brotherhood.png` | Gold accent. "WORLD III · THE SOCIAL FORGE / Brotherhood / Where promises are witnessed." Tabs are THE ROLL and HOUSE, with Circle / House / Everyone. "House of the First Mark is forming. The roll opens as the first wave joins and logs real proof." Under THOSE WHO CARRY: "Ordered by how many they hold, not by standing. There is no way into this list by performing: someone has to name you." Button: NAME WHO CARRIED YOU. Row 01 reads "You": "Your standing so far: 0 kept, 0 missed." |

**Four problems the capture session has to clear (all found this run):**
1. **The 10-08 WebKit captures are labelled one world off** because the world crossfade lags the screenshot. `world-higher` shows Astra, `world-brotherhood` shows Higher-Self, `hexagon` shows Astra's Origin Report and `brotherhood-after` shows the Hexagon. **No WebKit capture of Brotherhood exists**; the Chromium set is correct. Midas and pagani must not storyboard from filenames.
2. **The local build shows fabricated Brotherhood numbers.** `e2e-webkit-world-home.png` shows "FROM BROTHERHOOD, Active mission: House of Iron · 14-day Discipline Forge. Day 6 of 14. Your contribution: 5/5. House standing: 3rd of 12." That's demo data, and in a fundraising video it reads as traction. **Record only on Kenneth's signed-in prod account**, which shows the honest zeros.
3. **A SIGN OUT pill floats over the content on signed-in prod.** In both prod Chromium shots it covers body text at the bottom-left ("once." on Home, "No one has named you" on Brotherhood). The local captures don't show it because local has no auth. It will be in every frame. Fix it, or crop it in every shot. I checked at 390px Chromium, not on iPhone Safari.
4. **The live app is not the shipped GTM build.** On 2026-10-12, `curl https://www.alt-ego.org/app` contains no `origin-card` / `navigator.share` code. The Origin Card (8c53f4e), the `?c=` referral hero (5ce805d) and birth-optional intake (8a1ec37) exist only on `integ/gtm-2026-10-08` / `fix/gtm-p3-2026-10-08`. The deploy branch `beta/friends-2026-10-05` has none of them. Today the live flow opens with birth date, time and place, then "Reading your chart". A reviewer pattern-matching on astrology sees that in the first 30 seconds, and bugatti counts identity/astrology terms at 0/321 across speedrun's alumni.

**Two content guardrails:**
- **No Mentor tab and no "AI" on screen or in the VO.** The Mentor is a scripted fallback today (no AI key, per `WHAT-WE-DID-2026-10-04.md`), so showing it as AI misrepresents the product. Four speedrun alumni are AI character/companion apps (Fictional, Ex-Human, SoulLink, AndThen). The world-picker card for Astra says "private AI guidance", so skip the picker or cut before the text is readable.
- **Show one shadow surface per cut.** The reveal names the shadow archetype (The Cynic). The local Home "Shadow watch" card says "The Creator shadow is the Perfectionist." That's two different meanings of "shadow". Check which one Kenneth's own account shows, and use only that one.

## Concepts (create mode)

### Concept 1: REVEAL -> BUILD -> PROVE, the 2:00 demo (SR008 + wave-1 invite master)
- **Funnel stage:** bottom (action). For SR008 it's the asset the application links to. For wave 1 it's the "what am I signing up for" link.
- **Format:** video, 2:00. **SR008 export:** 1920x1080 with the 9:16 phone recording centered, beat labels and captions in the side margins, uploaded unlisted to YouTube (Kenneth uploads). **Invite export:** native 1080x1920.
- **Hook (first frame):** Kenneth's own reveal card. His own italic line is on screen and he reads it aloud. That's an identity hook (les-00002), not a contrarian one (les-00004).
- **Captions burned in throughout.** Reviewers often watch muted.

| Time | Beat | Shot (all founder-captured) | VO / on-camera (Kenneth) | On-screen text |
|---|---|---|---|---|
| 0:00-0:06 | Hook | iPhone screen recording of **Kenneth's own** reveal card, held still | Reads his own line verbatim: `<INSERT: the italic line under Kenneth's primary archetype, read off his reveal>`, then "That's what it said about me." | none (the card is the text) |
| 0:06-0:16 | What it is | Kenneth on camera, phone selfie, natural light, one take | "I'm Kenneth. I built Alt. Ego. It tells you who you are, builds your days around it, and makes your friends the proof." | `REVEAL · BUILD · PROVE` |
| 0:16-0:48 | REVEAL | Landing "Start free" (1s) -> sign-in (cut) -> 2 prompt screens held 1.5s each, the rest at 4x -> 1 dilemma held -> reveal scroll: primary, secondary, shadow -> fit check, three real taps | "The test takes ten minutes. Eight prompts, then dilemmas. At the end it names three things: your primary archetype, your secondary, and your shadow. Then it asks if it got you right." | `REVEAL` label, top-left margin |
| 0:48-1:12 | BUILD | Home "Welcome, `<archetype>`." (Pathway Phase 1 of 7) -> Higher-Self, Today's Ascent card -> Hexagon tab, radar drawing in | "The result doesn't stay a label. It becomes a seven-phase pathway, one focus for today, and a hexagon across six parts of your life, seeded from who the test said you are." | `BUILD` |
| 1:12-1:42 | PROVE | Brotherhood: "Where promises are witnessed." -> The Roll -> **hold 3s on** "There is no way into this list by performing: someone has to name you." -> NAME WHO CARRIED YOU -> Kenneth's own standing row | "Brotherhood is where it gets real. Commitments count as kept or missed. You can't climb onto this list. Someone has to name you." Then reads his own row as it stands on capture day: `<INSERT: "Mine reads N kept, N missed.">` | `PROVE` |
| 1:42-1:54 | The card (**only if integ/gtm is deployed**) | Reveal -> "Share your Origin Card" -> card renders -> iOS share sheet opens. Do not post. | "Every result comes with a card sized for your Story. It links back, so the next person starts where you did." | none |
| 1:54-2:00 | Close | Kenneth on camera, same setup as 0:06 | "Ten minutes. alt-ego.org." | End card: leap mark + `alt-ego.org`. A numbers line appears **only if** `areas/alt-ego/beta-launch/tracker.md` has real counts; otherwise there is no line at all, not a zero. |

- **If the deploy hasn't shipped by capture day:** drop the 1:42 beat and give PROVE the 12 seconds. Cut the birth/chart step out of the REVEAL montage. Know that a reviewer who clicks through will still hit the birth step first.
- **VO total:** about 190 words in 120s (about 95 wpm), which leaves room for UI holds. The VO contains none of "AI", "self-improvement", "personal growth" or "best version". Bugatti's P1: 0 of 9 in-lane admits use those phrases, and every one leads with a format.
- **CTA:** the SR008 version ends on the URL. The invite version is sent as a DM with the link (Concept 2's tagging).
- **Production path (free):** **0 generatable shots, by design.** A product demo with synthetic footage is a misrepresentation risk, and the one thing the reviewer has to believe is that the UI is real. All footage is iOS screen recording plus two short selfie takes (0:06 and 1:54). Pagani finishes in CapCut or Canva free: speed ramps, burned-in captions, the 16:9 phone-centered layout for SR008 and the native 9:16 for invites. There is no FLUX start frame and no LTX pass; the end card uses the app's own background. Capture is manual, by Kenneth, on his phone.

### Concept 2: "That's what it said about me", 45s founder cut (wave-1 DMs + Kenneth's personal IG)
- **Funnel stage:** mid (identity).
- **Platform:** iMessage/DM attachment for wave 1 (primary), and the same file as a founder-lane reel on **Kenneth's personal IG**, per `decisions/2026-10-09-altego-founder-lane-personal-account.md`. Person-led account, so the ≤15s brand rule (les-00001) doesn't bind.
- **Hook (first 7 words / first frame):** Kenneth's own reveal line on screen as he reads it. The first words on camera are "This is what it said about me."
- **Shot list:** cut from Concept 1's capture; nothing new is filmed except one 4s closing ask.
  - 0-5s: Concept 1, 0:00-0:06 (reveal card + his read).
  - 5-15s: REVEAL montage at 6x, ending on the fit check ("Did we get you right?").
  - 15-25s: BUILD, with Home and the Today's Ascent card only.
  - 25-38s: PROVE, holding on "someone has to name you."
  - 38-45s: Kenneth on camera: "Ten minutes. Take it, then tell me if it got you right."
- **Caption (IG):** "An app I built told me the one thing I avoid saying about myself. Ten minutes. Send this to the one person who'd tell you the truth about it. Link in bio." (It uses the friends-kit send-first outro. No em dashes, no emoji.)
- **CTA / tagging:** IG bio link `https://www.alt-ego.org/?via=kenneth-ep<N>`, where N is the next unused founder-episode number **said on camera**. The decision requires the tag to match the episode, so add "episode N" to the 38s line. DMs use the same link. Note: `?via=` counts nobody until the integ/gtm deploy ships, the same gate as the Origin Card. Allowlisted sources are `kenneth|altdotego|test`.
- **Production path (free):** 100% founder-captured, reusing Concept 1's footage. Finished in CapCut free.

### Concept 3: "POV: it named my shadow", 15s faceless brand cut (@altdotego)
- **Funnel stage:** top (curiosity).
- **Platform:** IG Reels on @altdotego, cross-posted the same day to YouTube Shorts (the 10-11 r3 Erly read: same file, same caption).
- **Format:** ≤15s, because it's a brand account (les-00001). Product showcase, so it opens on a meme-text caption over the first frame (les-00003).
- **Hook (first frame):** overlay `POV: a 10-minute test named my shadow` over the reveal screen. That's identity plus meme-text, and not contrarian.
- **Shot list:** 0-2s reveal card with overlay. 2-7s scroll to the shadow name and hold. 7-12s Brotherhood, holding on "someone has to name you." 12-15s end card: `alt-ego.org · 10 minutes`. No face, and the app's ambient audio or original audio only.
- **Caption:** "Primary, secondary, shadow. Then your friends decide if you kept your word. Link in bio."
- **CTA / tagging:** bio link `?via=altdotego-ep<N>` (same deploy gate).
- **Production path (free):** the screen recordings from Concept 1, with the overlay added in CapCut or Canva. 0 generatable shots.

### The text that rides with the SR008 link (draft, 4 sentences, no metrics)
> Personality tests stop at the result, and habit apps hand you a plan without knowing who you are. Alt. Ego connects the two. A 10-minute test names your primary archetype, your secondary and your shadow, and that result seeds a seven-phase pathway and a daily focus. In Brotherhood, commitments count as kept or missed, and the only way onto the list that matters is for someone else to name you.

The first sentence rests on the 09-14 Archetype decode ("How It Works" ends at "Meet your archetype", with no step four). It's a lane read, not a census, so soften it if Kenneth wants zero exposure. The numbers slot stays empty until the tracker has counts. Bugatti's P2 says to pair one scale number with one depth number when they exist.

## Sequencing (the part that decides whether this works)
1. **Deploy `integ/gtm-2026-10-08`** (ANVIL web SHIP @ 3225d8d, per `os/altego/attribution/README.md`). This also turns on `?via=` counting.
2. **Fix or crop the SIGN OUT overlap**, then de-slop the em dashes in the Brotherhood and Today's Insight copy (they're visible in frame). Route both to PRISM.
3. **Capture.** Use Kenneth's own prod account, iPhone screen recording, Do Not Disturb on, `?debug=1` off.
4. **Pagani finishes the three cuts.** Kenneth uploads the SR008 cut unlisted.
5. **Submit SR008 with the link inside the Oct 12 - Nov 1 priority window.** It can't be added after submission.

## Connect to Alt. Ego
- **Funnel stage served:** bottom (Concept 1), mid (Concept 2), top (Concept 3).
- **Loop fed:** acquisition. Wave-1 friend invites and the founder lane, plus the fundraising track (SR008).
- **Metrics it should move:**
  - SR008 advancing to the video/interview stage. That's a binary outcome against a base rate of about 10% (TechCrunch, via bugatti 10-10).
  - Invited-to-finished rate for wave 1, read from the tracker. The friends-kit ratios (60% sign up, 70% of those finish) are midas's assumptions, not data, so the first real cohort sets the bar.
  - `?via=kenneth-ep<N>` intake starts per 1,000 views on the founder cut, via `os/altego/attribution/via-readout.mjs`. It reads zero until the deploy ships.

## Where I'm uncertain
- **The 10-08 "prod" unlock captures contradict the branch state.** `e2e-prod-chromium-unlock.png` shows the birth-after-reveal step, yet `beta/friends-2026-10-05` doesn't contain 8a1ec37. My guess is the "prod" run used the integ build against the prod DB. Either way, today's curl of live /app has no Origin Card code, so treat the live flow as birth-first until Kenneth confirms on his phone.
- **Test length.** "10 minutes" is the live landing copy (curl, 10-12). I didn't time it. If Kenneth's own run is longer, change the VO, not the landing page.
- **Whether "Name who carried you" and "Invite your people" work end to end in prod.** Not exercised this run. If either errors on capture day, film the rule text only and cut the button press.
- **Whether two minutes is the right length.** Speedrun asks for "a link to a video of the demo" and states no length. The 2:00 figure is Maybach's.
- **The SIGN OUT overlap** was seen in Chromium at 390px, not on iPhone Safari.
- **The reference list was carried, not re-pulled.** It's one day old.

Brief landed at JARVIS/wiki/raw/agents/ferrari/2026-10-12-two-minute-demo-video-sr008.md. It's ready to /ingest when you want it processed.
