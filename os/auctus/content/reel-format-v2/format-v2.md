# Auctus reel format v2

aston for TORQUE, 2026-10-21. This replaces the stat, points and quote reels the queue has been rendering since August. The numbers it fixes are in `diagnosis.md`.

**The short version:** most of what made the old reels look generated was motion. In v2 the text holds still, the edit cuts, the person (or the real screen) is the motion, and the logo appears twice: on the cover and on the end card.

## What credible founders and small firms actually do on Reels

These are accounts I looked at myself today: the blind cover contact sheets in `os/auctus/reels-lab/sheets/` (12 covers per sheet, no view counts printed), plus their corpus rows from the 10-13 lab collection. I give no follower counts here; `os/auctus/reels-lab/sources.md` has the ones the platforms reported on 10-13.

| Account | Link | What I saw on the covers | How the brand is carried |
|---|---|---|---|
| Brandon Mulrenin (Reverse Selling, a sales-training firm) | https://www.youtube.com/@BrandonMulrenin/shorts | The same office every time: bookshelf, mid-shot, him talking. Each cover has a white rounded box with a short plain summary ("Stop trying to sell") and one yellow keyword in the live caption. | One set, one accent color, and an end card that says only `go to: "reverseselling.com"` in yellow on black. No logo bug. |
| Loida Velasquez (real-estate agent coach) | https://www.youtube.com/@LoidaVelasquez/shorts | Head and shoulders at a podcast mic against a white wall. One bold word of caption at mid-frame, timed to her voice. A few covers are a phone call, a desk, or a news screenshot with a reaction. | Her face and her setting. 28 of 35 posts are a plain talking head. |
| Tom Ferry (real-estate coaching) | https://www.tiktok.com/@tomferry | A neon "Tom Ferry" signature in his podcast set, stage clips to large rooms, guests at the mic, one rates screenshot with him over it. Condensed capitals for captions. | The set is the logo: his neon signature appears physically in the shot. |
| LVL AI Automations (Lobo Brothers; done-for-you AI for SMBs, the closest offer to Auctus's) | https://www.tiktok.com/@lvl_aiautomations | Mostly photo carousels on white (diagrams, "You Choose: $2500/mo vs $150/mo") plus webcam-style clips of one founder labeled "Part 1/2/3". | Plain-language diagram slides with one headline style. 24 of 35 posts are carousels. |
| Mark Kashef (Prompt Advisers, an AI consultancy) | https://www.tiktok.com/@markkashef | One fixed cover template: his face center-frame, a two-line capital headline in white plus a color, tool logos floating, saturated gradient. | Template consistency. It reads as a YouTuber packaging style, not a firm. |
| Jono Catliff (automation-agency founder) | https://www.tiktok.com/@jonocatliff | All 35 are green-screen: him in front of the tool UI, an orange label headline, emoji and starburst stickers. A comment-keyword CTA on every one. | The template again. His audience is builders, not buyers. |

What the six have in common:

1. **A human is in every reel.** In the lab's 379 posts across 11 accounts, 337 (89%) have the founder on camera, and every one of the 11 accounts does it. Faceless text-on-dark video, which is the current Auctus build, appears in **2 of 379** posts (Tom Ferry 0.76x and Brandon Mulrenin 0.51x of their own medians). That's too few to be evidence for or against, but it tells you nobody credible brands this way.
2. **The brand is a setting, a caption style and an end card.** It's not a corner bug. Mulrenin's URL card, Ferry's neon sign, Velasquez's mic and wall.
3. **On-screen text is either a caption of what's being said or one headline on the cover.** None of the six use word-rise motion cards.
4. **The buyer-side feeds are the most on-camera.** Among the five real-estate educators, posts with the founder on camera ran 1.04x their own median against 0.64x without (A03v, **holding**, n=158 vs 17, 3 of 4 accounts). But a *plain* talking head is the weakest on-camera frame: 0.92x and 7% breakout (n=106), against the founder at a studio mic at 1.44x and 39% (n=33). (Source: `os/auctus/reels-lab/FINDINGS.md` and `notes.md`, the lab run of 2026-10-19.)

Not observed: a local HVAC owner or a P&C agency owner posting short-form. Neither the lab corpus nor two public-listing probes I ran today (one returned a single untitled item, one 404'd) produced one, so nothing here speaks for those owners as creators. They're the audience. They aren't the model.

## Ranked formats

### 1. Founder on camera, over the document. **The pick.**

Kenneth at a desk, in mid-shot, with the real artifact in frame: a printed deposit receipt, a renewal list, a service calendar on the monitor behind him. He talks to one owner problem for 20-30 s, with plain captions.

- **Why it ranks first:** it's what every credible account above does, and it's the only format that can't look AI-made, because it's him. On the buyer side the evidence holds (A03v).
- **The constraint I'm applying.** The [MKT] lesson les-00028 says "Do not use a talking-head format." It's a hard constraint, but its evidence is thin (5 of 10 accounts agree). What the lab separates is *bare* talking head versus the founder in a set or over material, not face versus faceless. So v2 frames A as founder-over-the-document (green-screen or desk-with-artifact, the frames the lab scores at or above median), never a selfie to camera against a blank wall. That satisfies the lesson; it doesn't work around it.
- **It needs a decision from Kenneth.** Auctus is faceless by standing preference ("Auctus is unchanged: still faceless until he says otherwise", memory, 2026-10-08). Kenneth has to lift that for Auctus specifically. Until he does, A doesn't post, and B leads.
- **Production:** shoot on the phone on a tripod at eye level, window light, with a lav or the phone within 1 m. Caption in Instagram's Edits or CapCut, then correct every caption by hand. jarvis-reels doesn't build A, and it doesn't need to.

### 2. Screen-recorded build: "here's the thing I set up, 20 seconds."

The real screen at 1x speed, with Kenneth's voice over it. If A is approved, his face goes in a corner bubble. Otherwise there's no face.

- **Why second:** it proves the mechanism exists without a client. Auctus has zero clients, so a real working thing on demo data is the most credible proof it can show. It also stays inside the faceless rule. In the lab, screen-recording posts carried a 2.6% save rate against 0.8% (n=41, 5 accounts; descriptive, not a tested hypothesis), and demo hooks broke out 29% of the time against a 19% base (A17, open).
- **Precondition:** the thing on screen has to exist and run. Each reel needs a 30-60 minute build on obviously fake data, with "Demo data. Not a client." on screen for the first 3 s.

### 3. Still-card text reel at reading speed.

Flat Ink cards, one line each, hard cuts, no motion. The logo shows on the cover and the end card only.

- **Why third:** it fixes "too fast" today from `spec.json` alone (see `render-gap.md`, the v2-lite spec), and it costs nothing to make. But it's the format credible founders don't use (2 of 379 posts). Without the code changes it still has the word rise and the karaoke, so it fixes the pace and not the "AI look".
- **Better as a carousel.** The same cards posted as a photo carousel is the one faceless shape with evidence behind it: faceless text/graphic posts earn 1.77% saves against 0.89% (S04, **holding**, 3 of 3 accounts).

**If Kenneth keeps Auctus faceless,** the order becomes B, then C, and A waits.

## Rules for every format

### Pacing

| Rule | Value | Why |
|---|---|---|
| Reading rate for on-screen text with no speech under it | **2.5 words/s (150 wpm)** | Below the BBC's 160-180 wpm, because the viewer reads cold. |
| Hold per card | **≥ 0.5 s + words ÷ 2.5**, minimum **2.0 s**. Until ANVIL's change lands, add the renderer's 0.67 s motion dead time. | The diagnosis floor, with margin. |
| Max words per card | **9** with today's renderer (`secondsPerCard` caps at 5.0 s; 9 words need 4.77 s), **10** after the change. | 5.0 − 0.67 − 0.5 = 3.83 s × 2.5. |
| Hook | **≤ 5 words** today (it's fixed at 3.0 s), **≤ 8** after the change. Max 2 lines. | The hook is not grown today. |
| Outro (renderer) | **≤ 3 words** today. The real CTA goes on the last card. | The outro holds 2.4 s and only grows at 250 wpm. |
| Text blocks on screen at once | **One**, plus the logo on the cover and end card. No persistent kicker, no progress bar. | Kills tells 6 and 12. |
| Transition | **Hard cut, 0 frames.** One allowed exception: a 4-frame (0.13 s) opacity dissolve into the end card. No slide, no word rise, no karaoke, no zoom, no Ken Burns. | Kills tells 1-4. |
| Length | **16-30 s** | les-00029 / A08 holding (1.15x, 7 of 8 accounts). 15 s or under is killed (A08b). |
| Captions in A and B | **Chunks of 2-5 words, one line**, timed to the spoken words. Each chunk on screen ≥ 0.83 s. No single-word pop, no colored keyword. | The 0.83 s minimum is Netflix's 5/6 s minimum subtitle event (Timed Text Style Guide, General Requirements). Plain chunks read with the sound off. |

### Type at 1080×1920

On a phone, 1080 px renders at roughly 390 pt, so 1 pt ≈ 2.8 px. Nothing on screen goes under **48 px (~17 pt, iOS body size).**

| Role | Face | Size | Color |
|---|---|---|---|
| Hook / card line | Fraunces 600 (opsz 72) | **96 px** hook, **84 px** card, line-height 1.08, max 3 lines | Paper `#ECE7DA` |
| Supporting line (sparingly) | Instrument Sans 500 | **56 px** | Muted `#A8A396` (7.73:1 on Ink, computed today) |
| Figures, labels, "Demo data." | JetBrains Mono 500 | **48 px** | Signal Green `#16B36A` (7.12:1 on Ink) |
| Captions (A/B) | Instrument Sans 600 | **60 px**, in an Ink box at 80% opacity, 18 px / 28 px padding | Paper |

### Safe zones (IG UI)

Keep all text inside **x 65 → 850 px, y 270 → 1250 px**. That keeps the top 14% (270 px) clear of the status bar and Reels header, the bottom 35% (670 px) clear of the caption, handle, audio and CTA block, and the right 230 px clear of the like/comment/share/save rail. These are the widely published working figures for 1080×1920 Reels. I could not reach Meta's own page to confirm them, so check one frame in the IG upload preview before the first post. Today's renderer uses top 130 / bottom 400 / right 200 (`shared.tsx`), which puts text where IG covers it.

Captions in A/B sit centered at about y = 1180, which is the lowest safe line. That keeps the face and the document clear.

### Logo

The brand system recommends **Direction D, "Ledger"**: the Fraunces "Auctus" wordmark over a stepped Signal Green rule (`os/auctus/brand-system/`). Kenneth hasn't picked a direction yet (README, "What Kenneth decides", item 1). v2 is written for D. Pick C and the swap is the end card and the avatar, nothing else.

- **Cover:** the simplified lockup (`logos/ledger/svg/auctus-ledger-simplified-on-dark.svg`), 160 px wide, top-left at x 65 / y 300, inside the safe zone. It's the only logo use inside the body of the reel.
- **End card:** the brand-system animation (`animation/endcard-ledger-9x16.svg`). The rule draws, "Auctus" rises from behind it, SYSTEMS & OPS fades in. Trim the 3.5 s original to **3.0 s** by shortening the final hold (frames 72-105 → 72-90, so the URL sits for 0.6 s). This is the one piece of designed motion in a v2 reel, and it's the brand's, not a template's.
- **Never:** a corner wordmark bug on every frame, the logo on a generated photo, the logo animated anywhere except the end card.
- **Avatar:** the sub-mark tile (`auctus-ledger-avatar-1080.png`).

### Color

Ink `#0D0D0B` flat background (no gradient, no drift), Paper `#ECE7DA` type, Signal Green `#16B36A` for one thing per screen (the rule under the hook, a figure, the keyword). No gold, no photos behind type, no generated stills. In A/B the footage is color-corrected only, with no LUT and no orange-and-teal grade.

### Sound

- **A:** Kenneth's voice and room tone. Either no music, or one track from Instagram's library picked at post time and kept well under the voice.
- **B:** voiceover plus the real UI sounds (clicks, the send).
- **C:** render silent (`"music": "none"`) and add a track in IG at post time if you want one. Trend audio is A20, open, 2 accounts: not evidence.
- **All formats:** no whoosh risers and no synthesized pads, ever.

### Cover and CTA

- **Cover:** every cover carries a text headline of ≤ 6 words in Fraunces in the top third (les-00027 / A11 holding: 1.00x vs 0.75x).
- **CTA:** a comment or DM keyword unique to the reel (les-00030 / S03 holding on saves, 1.76% vs 0.66%), then "Free 20-minute call, Fridays and Saturdays, link in bio." Calls run Fri/Sat only (12 h Calendly notice). The caption carries `Comment "<kw>"` so `log-post.ps1` can parse it. On screen the keyword is a plain word in quotes, never `(//kw)`.
- **Before a reel goes up,** the thing the keyword promises has to exist on disk. Each script in `three-scripts.md` lists what that reply contains.
- **Bio link:** the bio must carry the site link with the IG UTM (MEMORY 10-18; Kenneth sets it by hand). "Link in bio" with no link set is a dead CTA.

### Copy

- No invented client, firm, count or result, in the reel or the caption.
- No category words on screen ("AI", "automation", "agent", "agentic"); name the mechanism instead.
- Caption structure: hook, two plain sentences, CTA, 3 hashtags.
- Run the caption through `bin/slop/score.py` and post only at 0.0 (the 10-20 post-pack standard).
