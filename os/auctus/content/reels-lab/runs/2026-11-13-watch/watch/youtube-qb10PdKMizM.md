# Watch: "You're Leaving $1,200,000 on the Table by Not Calling Leads Fast Enough"

- **URL:** https://www.youtube.com/shorts/qb10PdKMizM
- **Creator:** Alex Hormozi (@AlexHormozi)
- **Lane / kind:** buyer / example (a revenue-leak diagnosis on a trades business)
- **Numbers (yt-dlp, logged out):** 136,269 views · 3,809 likes · 41 comments · channel 4,640,000 subscribers · 144 s · 1080x1920 · uploaded 2026-08-15
- **Derived from the displayed numbers:** likes/views 2.80% · comments/views 0.03% · views/subscribers 0.029x. That reach is low for this channel. Hold the video up as a structure model, not as proof it went viral.
- **Watch status:** ok. Files from an earlier watch were reused: `os/auctus/content/reels-lab/watch/youtube-qb10PdKMizM/`
- **Pacing (watch.json):** 8 shots · 0.49 cuts per 10 s · median shot 13.87 s · longest 51.76 s · 0 cuts in the first 3 s · first word at 0.0 s · 192 wpm · -17 LUFS

## What the viewer sees and hears

**First frame (0.0 s).** A medium close-up, straight on. Hormozi sits at a desk in a backwards black cap, an over-ear headset with a boom mic, and a white tank top with the ACQUISITION.COM logo. Behind him is a dark backdrop with thin vertical light bars. A blank white sheet covers the bottom quarter of the frame. One caption sits at chest height, about 60% of the way down: "We are **a $1.2M pool**". The caption is a small white sans-serif with the number phrase in bold yellow. It takes up about a third of the frame width.

**First words (0.0 s).** The voice is the caller, not Hormozi. A business owner on the line says "We are a $1.2 million pool service and repair company in Raleigh". The revenue figure is both the first word heard and the first thing to read.

**First 1.5 s.** At 0.0 s his hand rests on the desk. At 0.5 s he reaches for a red marker, and the hand blurs toward the lens. By 1.0 to 1.5 s the marker is on the paper and he is writing. The camera and the caption both hold still. There is no cut until 6.6 s.

**Beats**
| t | Picture | Audio |
|---|---|---|
| 00:00.0 | Front angle; he writes on the paper | Owner gives revenue, trade and city |
| 00:06.6 | Same angle; he keeps writing | Owner's stated problem: he can't hire, keep or train people, who stay about a year |
| 00:23.7 | **Only angle change.** A second camera, a little wider, with his head turned camera-left | Hormozi asks the close rate |
| 00:25.9 | Back to front | Owner: "about 30%" |
| 00:27.9 | Front | He "calls the shot" in three steps: fix the sales motion, raise prices, pay the crew more |
| 00:48.1 | Front, one 51.8 s take, marker in hand | Owner pushes back (the close rate is too low to raise prices). Hormozi "pulls the thread" from retention to pricing to the sales process, then walks the process: online prices, web sign-up, an automatic reply within five minutes, no phone calls |
| 01:39.9 | Front, cut lands on "We don't do any calls" | Hormozi: calling leads at once "could double" conversion |
| 01:50.5 | Front, a 33.5 s take to the end | The reframe: "If I paid you another $1.2 million to do one thing" (call every lead within 60 s; "$100,000 a month"). Owner says yes. The payoff line at 02:09.3: "that's what's sitting on the table right now, because you're not contacting leads fast enough". It closes on "you could close 60%" for inbound PPC leads who already know the price |
| 02:21.3 | End | No CTA is spoken |

**Text on screen.** Word-chunk captions of one to four words ("The problem for us", "What's your close rate", "Selling", "interesting", "We don't do any calls"). They sit centered at chest height in the same spot for the whole video, white with yellow on key words and numbers. The caption is small next to the frame. The stills show no pop or scale animation; the hook strip holds the same chunk, unchanged, from 0.0 to 3.0 s.

**The paper.** The red handwriting is upside down to the camera. He writes it facing himself ("Pool +1.2M/yr" can be made out upside down when the frame is enlarged), and later lines are too small to read at phone size. No shot cuts to an overhead insert. **The paper is a prop, not a display.** The viewer gets every number from the captions and the voices, not from the math.

**Motion moves.** None show in the stills. The hook frames from 0 to 3 s have identical framing, so there is no punch-in on the hook. All seven front-angle shots share one framing. The only visual change is the cut to the second camera at 00:23.7. There are no pans, whips, masks, highlights or cursor. The cut detector can miss soft zooms, but the stills show no change of scale.

**Audio.** Two voices: the owner on a phone-line feed and Hormozi on the studio mic. The pace is fast, at 192 wpm, and the overall level is -17 LUFS. Music and SFX can't be checked, because watch.py deletes the audio after transcribing and the transcript holds only speech.

**CTA.** None in the video. The description adds an anecdote: an owner who reaches 100% of leads within 60 seconds has a 55% close rate. That is a claim in the description, not a cited benchmark.

## Eye-popping techniques (seen or heard)

1. **Revenue-first caption [00:00.0].** The business's size is the first thing heard and the first thing read, with the number in yellow. An owner near $1M reads it as their own business and stays; anyone else is filtered out in one second.
   *Replicable: yes.* ASS subtitles or drawtext on frame 0. For Auctus the figure must be the viewer's own input or cited, so show it as a typed input on a calculator field, labelled as an example input, never as a result.
2. **A hand starts working at 0.5 s [00:00.5].** The reach for the marker is the only motion in a still shot, and it says "I'm about to work out your number" before a word of advice.
   *Replicable: partly.* No hands in a faceless reel. The equivalent is a Playwright recording of the revenue-leak calculator: the cursor clicks into the revenue field at 0.5 s and the digits type in. That needs the calculator live (NEEDS CAPTURE: `#calculator`).
3. **Cut on the diagnostic question [00:23.7].** The only camera change comes as he asks for the close rate. The edit marks the input that matters, not the rhythm.
   *Replicable: yes.* Cut to a tight crop of the close-rate field when the host voice asks for it.
4. **"Pull the thread" chain [01:08.7 to 01:18.7].** He walks from the stated symptom (staff leave) to the cause (prices too low) to the root (the sales process). The owner's own complaint turns into a different, cheaper problem.
   *Replicable: yes, in the script.* The host voice can run the same three steps over the calculator's inputs.
5. **The leak reframed as being paid [01:53.9 to 02:09.3].** He offers, hypothetically, to pay the owner another $1.2M a year for one job: calling every lead within 60 seconds. The owner says yes. Then he says that money is on the table now. Loss aversion: the gain becomes a loss the owner already carries.
   *Replicable: yes, as a line.* Use only the viewer's own number. Don't assert that conversion doubles.
6. **Annual to monthly [02:04.5].** "$100,000 a month" turns a yearly abstraction into a monthly bill.
   *Replicable: yes.* The calculator should show the leak both per year and per month.
7. **Long single takes (51.8 s and 33.5 s).** They hold because a live owner is pushing back on a famous face.
   *Replicable: no.* A static product screen for 14 s loses a faceless reel. Every shot in an Auctus version needs motion: typing, a number counting up, or a crop move.

## Rules taught (stated by the creator, not verified)

- **[00:31.6 to 00:45.9]** Fix the sales motion first, then raise prices, then pay the crew more so they stay.
- **[01:08.7]** "So this is why you got to pull the thread": the problem the owner names sits downstream of pricing, which sits downstream of the sales process.
- **[01:19.9 to 01:23.3]** The first check on the sales process is response time: does a new lead get a call within 60 seconds?
- **[01:45.6]** He says calling leads immediately could double conversion. That is his estimate, with no source.
- **[02:15.5]** He says inbound PPC leads who already saw the price could close at 60%.

## What it hands the revenue-leak calculator

His arithmetic is revenue x (target close rate / current close rate - 1): 1.2M x (60/30 - 1) = $1.2M a year, or $100k a month. That holds only if lead volume and average ticket stay the same.
- **Inputs the video names:** annual revenue (or leads per month x average ticket), current close rate, current time to first contact, and a target close rate.
- **The target close rate must be the visitor's own input** unless Auctus cites a published speed-to-lead source. "Double" and "60%" are Hormozi's claims. The positioning rule says every number on the site is the visitor's own input or cited (`os/auctus/positioning/2026-11-13-ai-consultancy.md`).
- **Show the result per year and per month,** with the formula visible under it so the owner can check it in their head.

## Score

**Eye-pop: 2 / 5.** It's visually static: 0.49 cuts per 10 s, a 13.9 s median shot, no visible motion moves, small captions, and handwriting the viewer can't read. The only eye-pops are the yellow "$1.2M" on frame 0 and the reach for the marker at 0.5 s. It keeps viewers through a live diagnosis and Hormozi's authority, not through craft. **What to take is the structure** (the revenue figure first, the diagnostic question, pulling the thread, the leak as a payment offer, the monthly figure), not the look.

**Replicable in a faceless Auctus reel (ffmpeg + Playwright): partly.** The number-first caption, the cut on the question, the three-step diagnosis and the monthly framing all transfer. The face, the live caller and the long takes don't. In the Auctus version, the calculator screen is the paper: the host voice asks for each input while Playwright types it in, and the leak counts up. The MKT lesson les-00029 says to cut it to 16 to 30 s, not 144.
