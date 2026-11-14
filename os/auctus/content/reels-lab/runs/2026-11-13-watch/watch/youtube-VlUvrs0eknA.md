# Breakdown: NBC 6 South Florida, title-fraud short (buyer / example)

- **URL:** https://www.youtube.com/shorts/VlUvrs0eknA
- **Creator:** NBC 6 South Florida (@NBC6SouthFlorida). This is local news, not something the owner made.
- **Numbers:** these are the figures watch.json recorded, logged out. 12,306 views, 575 likes, 14 comments. Channel has 633,000 followers. 54 s, 1080x1920, uploaded 2024-09-24.
- **Watch files:** `os/auctus/content/reels-lab/watch/youtube-VlUvrs0eknA/` (already watched; existing files used)
- **Status:** ok

## What the viewer sees and hears

**First frame (0.0 s).** A medium close-up of the owner looking down and to the left, with a flat, concerned face. The NBC 6 peacock sits top right. There's no text on frame 0.

**First 1.5 s.**
- **0.0 s:** the reporter's voice starts at once with "It didn't take long for [the owner] to start seeing red flags" [00:00.0].
- **0.5 s:** two graphics wipe in. A blue location tag ("BROWARD COUNTY / FLORIDA") lands top left. The headline lower-third lands at about 65% of the height: "SCAMMERS USING A.I. TO COMMIT TITLE FRAUD". It's set in white boxes with dark condensed caps and a blue diagonal-stripe accent on the left edge.
- **1.03 s:** hard cut to a close-up of hands typing on a laptop.

The topic is on screen before 1 s. The face does not do the hooking; the headline does.

**Beats (shot starts from pacing; speech times from the transcript).**

| Time | What you see | What you hear |
|---|---|---|
| 0:00-0:02 | Owner's face, then hands typing | Reporter: red flags, the contract for a vacant-lot sale |
| 0:02-0:08 | Angled laptop screen with a file list, held 6.1 s. It goes soft by 3.0 s (focus shift). | Reporter: she checked whether the sale was legitimate |
| 0:08-0:11 | Hand on the trackpad, then the owner reading at her desk | (setup ends) |
| 0:11.1 | Owner on camera. Name super at 11.6 s: name plus "TITLE COMPANY OWNER". | Red flag 1: "The first red flag that I received was the driver's license" [00:11.1] |
| 0:14.3 | The out-of-state driver's license, black redaction bars over it, set on a blurred copy of itself (3.5 s) | (license named) |
| 0:15.5-0:17.8 | Cut to the county tax bill, also redacted. The frame sits low on the document's numbers (4.2 s). | Red flag 2: the tax bills have gone to an address in the Bahamas since 1978 |
| 0:22-0:29 | Over-the-shoulder shot of the owner in soft focus, then an interview shot | She asks for a proof-of-life video and gets pushback ("she's hard of hearing") |
| 0:29.1 | The laptop showing the email thread that sets up a video call, with redacted addresses (3.2 s) | An unexpected email arranges a call |
| 0:32.3-0:46.0 | **The longest shot (13.8 s).** A monitor on her desk shows an older woman on the video call, with a plant and a sign in the foreground. | A call-audio line, "Can you write the right hand?" [00:33.4], then the reveal: "this is 100% a video playing on a loop" [00:38.6] |
| 0:46.0 | Owner interview | "how many title companies would have actually accepted it?" [00:44.2] |
| 0:49.7 | **0.1 s white flash** (dip to white) | |
| 0:49.8-0:54 | Owner, last soundbite | She mimics a careless closer and ends dry: "Okay, check." [00:52.8] |

**Pacing.**
- 15 shots in 54 s: 2.59 cuts per 10 s, median shot 3.17 s, longest 13.78 s.
- 2 cuts in the first 3 s. The first word lands at 0.0 s.
- Speech runs at 207 wpm, which is fast. That's news VO cut tight against soundbites, with no dead air.
- Integrated loudness is -16.9 LUFS.

**Text on screen.** These are broadcast graphics, not social captions. There are no burned-in word captions anywhere. Three text elements in total:
1. The location tag, top left, wiping in at 0.5 s.
2. The headline lower-third, from 0.5 s to about 8 s. It sits in the band where Instagram's caption UI would cover it.
3. The name super at 11.6 s.

The NBC logo stays on screen throughout. The documents carry black redaction bars.

**Motion.** Mostly hard cuts on the noun being said. Inside shots:
- 2.0-3.0 s: a focus or defocus move on the laptop screen.
- 0:17.8: the tax-bill shot is framed low on the figures, so it reads as a move down the page.
- 0:49.7: a single-frame dip to white.

There are no zoom punch-ins, whips or cursor highlights.

**Screen-recording treatment.** Screens are filmed with a camera, not screen-captured. The laptop screen and the monitor on the call are shot at an angle, with shallow depth of field and the desk around them in frame. The documents are flat scans on a blurred fill, with redaction bars.

**Audio.**
- Reporter VO and owner soundbites alternate.
- One line of call audio plays inside the long hold.
- Whether there's a music bed can't be told from the stored files: the source audio was deleted after processing, and the transcript shows speech running nearly wall to wall.

**CTA.** None in the video. It ends on the owner's punchline. The description only points to NBC 6's own social accounts.

## Eye-popping techniques (seen or heard)

1. **The topic label lands before the first second** (0.5 s). The lower-third names the threat and the trade in six words. *Why it works:* System-1 scrollers decide on the label, not the face. *Replicable:* **yes.** reel.py already puts a kicker and headline at y 300/356. Keep it above y 1,450, unlike NBC's lower-third, which sits in Instagram's caption zone.
2. **A red-flag countdown** (0:11 "first red flag", 0:15 the second, 0:38 the reveal). Each clue is stranger than the last. *Why it works:* an escalating mystery holds attention to the reveal, and each clue is a small open loop. *Replicable:* **yes,** as a VO structure, but only with real facts. Auctus has no fraud case of its own and must not invent one. Use quoted rules or public, cited events.
3. **Evidence cut on the noun** (0:14.3 license, 0:17.8 tax bill, 0:29.1 email). The document appears the moment it's named. *Why it works:* proof arrives with the claim, so the viewer believes without being asked to. *Replicable:* **yes.** reel.py's `at` phrase timing switches shots on a spoken phrase from the transcript. Pair each claim with the real Auctus screen that shows it.
4. **Redaction bars as a signal of authenticity** (0:14.3, 0:17.8, 0:29.1). *Why it works:* blacked-out fields say "this is a real document" louder than any label. *Replicable:* **yes.** ffmpeg drawbox or a CSS overlay in the Playwright frame step. The lead-engine assets are already blurred this way. Never redact demo data to make it look real; keep the SYNTHETIC/demo chip.
5. **One long hold on the key evidence** (0:32.3-0:46.0, 13.8 s, about 4x the median shot). *Why it works:* breaking the cut rhythm tells the viewer "look at this one". The reveal line lands while they stare at it. *Replicable:* **partly.** A long hold on one real screen with reel.py's 2% push works. A still screen holds less well than live video, so the VO has to carry the beat.
6. **A single-frame dip to white before the last line** (0:49.7). *Why it works:* it punctuates the turn to the closer and resets attention for the punchline. *Replicable:* **yes,** with ffmpeg's `fade=out:color=white` or an overlay of 2-3 white frames.
7. **A rhetorical question aimed at peers** (0:44.2, "how many title companies would have actually accepted it?"). *Why it works:* it turns one owner's near-miss into the viewer's own exposure, which is loss aversion. *Replicable:* **yes,** as a host-voice VO line.
8. **A dry punchline close** (0:52.8, "Okay, check."). The owner mimics the lazy reviewer. *Why it works:* it ends on contempt for the failure mode, which feels like an insider joke and makes the clip shareable. *Replicable:* **partly.** The host voice can end on a short ironic line, but there's no real owner's authority behind it.
9. **A focus shift on a filmed screen** (2.0-3.0 s). *Replicable:* **partly.** A blur ramp on a static PNG in ffmpeg reads as fake. A slow push is the honest equivalent.

## How replicable this is for Auctus (faceless, real product screens, ffmpeg + Playwright)

**Partly.** The structure travels fully:
- a topic label by 0.5 s
- clue, clue, reveal
- evidence cut on the noun
- one long hold
- a peer question
- a dry close

What doesn't travel is the owner on camera, the real fraud documents, and the newsroom's credibility. Auctus is faceless and has no client story to tell. Any "red flag" in an Auctus reel has to come from a quoted rule, a cited public report, or a real product screen with its demo chip on.

For this buyer, the frame matters more than the format. Title and settlement is Keel's vertical, and the risk side of AI (loss avoidance) fits a closing agent better than "save hours". The honest Auctus bridge is a property the product really has: Keel drafts and can't send (the b0 reel "This assistant can't send a single email"). A reel must not imply that Keel detects deepfakes or fraud; it doesn't.

## Eye-pop score: 3 / 5

- **For:** the topic is strong and specific, and the label is on screen at 0.5 s. The evidence sequence and the 13.8 s reveal hold are the real draw.
- **Against:** frame 0 is a static, text-free face, and the visuals are standard local-news B-roll. There are no captions, punch-ins or on-screen numbers. The stakes stay implied: no dollar figure is ever said or shown.
