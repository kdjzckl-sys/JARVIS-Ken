# Auctus reel templates v2: AU1-AU5 checked against the Auctus reels lab

Written 2026-10-13 by aston. Replaces nothing: the 10-12 file (`os/altego/content/2026-10-12-reel-templates.md`) stays as it was. Kenneth builds and posts every reel by hand; these are specs. Nothing here was posted.

## What changed and why

The 10-12 Auctus templates stood on no study. They now stand on `os/auctus/reels-lab/`: 379 public posts from 11 accounts (6 AI-automation sellers, 5 real-estate agent educators), every post scored against its own account's median, breakout = 2.0x or more. Base breakout rate 19%. Method and limits: `os/auctus/reels-lab/notes.md`. Tables: `FINDINGS.md`. Claims and status: `hypotheses.md`. Every number below is a row in those files.

| # | Verdict | The row that decides it |
|---|---|---|
| AU1 | **Modify**: same figure and source, question-first opener | `hook_type = question`: n=28, 10 accounts, 1.15x median, 29% breakout (A12 "question hooks lag" **killed**). `hook_type = stat`: n=5, 4 accounts, 0.90x, 0 breakouts (A16 open) |
| AU2 | **Replace the container**: same illustrative math, as a 6-slide photo carousel | `format = carousel`: n=25, 2 accounts, 1.37x, 40% breakout (A02c open, one account carries it). Save rate on faceless text/graphic 1.77% vs 0.89% (S04 **holding**, 3/3 accounts) |
| AU3 | **Modify**: question-first, then the two columns | `hook_type = question` as above. `hook_type = how_to`: n=52, 10 accounts, 0.99x, 15% breakout vs 20% (A15 open) |
| AU4 | **Keep**, CTA amended to add a comment keyword | `screen_recording = True`: n=41, 5 accounts, 0.99x (A05 open, no penalty). `cta = comment_keyword`: n=89, 5 accounts, 0.99x on reach (A10 open) but save rate 1.76% vs 0.66% (S03 **holding**, 4/4 accounts) |
| AU5 | **Modify**: same figures and source, question-first opener | Same rows as AU1 |

Rows that apply to all five:

- **Length 20-24s stays.** `duration = 16-30s`: n=59, 8 accounts, 1.15x, 27% breakout (A08 **holding**, 7/8 accounts). `<=15s`: n=14, 4 accounts, 0.70x, 0 breakouts (A08b **killed**). Caveat: inside the real-estate educators 16-30s broke out once in 19 posts, 14 of them from one account. Supported, not proven, for the buyer feed.
- **On-screen text stays.** `on_screen_text = True`: n=365, 11 accounts, 1.00x vs 0.75x without (n=14, 6 accounts) (A11 **holding**).
- **A figure in the hook is neither a lift nor a cost.** `number_in_hook = True`: n=84, 11 accounts, 0.98x vs 1.00x, breakout 19% vs 19% (A01 open). Keep the sourced figures because they are true and specific, not because the data says numbers stop the scroll.
- **The exact AU build is untested in this niche.** Faceless text-on-dark video (`text_graphic_video = True`) appears twice in 379 posts, at 0.64x median (A02b, n=2, not evidence). Nothing here says it fails; nothing says it works.

## Founder on camera: the data, stated plainly

This niche runs on founders on camera: 337 of 379 posts (89%). Inside the five real-estate educators, posts with the founder on camera ran **1.04x against 0.64x** for posts without (n=158 vs 17, 4 accounts with both, P=0.999, A03v **holding**). Most of those 17 are guest and attendee covers, not designed faceless posts; faceless covers alone in that group are n=10, 0.79x, open (A04v). The strongest buyer-side format is the founder at a studio mic (`vertical_format = podcast_clip`: n=33, 4 accounts, **1.44x**, 39% breakout) against a plain talking head (n=106, 5 accounts, 0.92x, 7%).

Faceless does win in one place: photo carousels (above), almost all from one done-for-you agency.

**The v2 set stays faceless**, as ratified for Auctus. Whether to open a founder lane for Auctus is Kenneth's call, not something these templates switch quietly. If he wants it, the cheapest test is the optional AU1-F at the end of this file.

---

### AU1 v2: Question-first stat card (mortgage) — MODIFY

- **verdict:** Modify. The bare-statistic opener went 0 for 5 on breakouts across 4 accounts (`hook_type = stat`, 0.90x, A16 open); question openers ran 1.15x with 29% breakout across 10 accounts (A12 killed). Keep the figure, change the first line.
- **hook line:** What does it cost a lender to make one mortgage?
- **shot list:** 1) 0-3s: the question alone, white on near-black. 2) 3-7s: $10,936 counts up, then $973 appears beneath it. 3) 7-17s: a thin full-width bar with $973 as a sliver at the end; source line in the bottom third for the whole reel. 4) 17-24s: end card.
- **on-screen text:** "What does it cost to make one mortgage?" / "$10,936 to produce" / "$973 pre-tax profit" / Source: MBA, Q2 2026, 334 companies. / "Free 20-minute call. Fri or Sat." / "Start with clarity. Start with Auctus Sys. & Ops."
- **source (on screen, bottom third, unchanged from script A2):** Mortgage Bankers Association, Q2 2026, released 18 Aug 2026. Independent mortgage banks and bank subsidiaries, 334 companies. Per loan. Profit is pre-tax net production profit.
- **VO:** (0-3s) What does it cost a lender to make one mortgage? (3-7s) Ten thousand nine hundred thirty-six dollars. The profit was nine hundred seventy-three. (7-11s) That's the Mortgage Bankers Association, 334 companies, second quarter. (11-17s) Most of that cost is people: a processor chasing a pay stub, the same borrower typed into three systems. (17-24s) If you run a mortgage shop, I do free twenty-minute calls on where AI fits. Friday or Saturday. Link in bio. About 70 words, flat and unhurried (script A2 ran the same length).
- **length:** 24s
- **CTA:** Free 20-minute call. Fri or Sat. Link in bio.
- **brand fit:** Dark, minimal, premium. Muted gold (hex C8A45C) on near-black. Fraunces headline, Inter small text. Faceless. Every figure sourced on screen.
- **gear and production needs:** Remotion `stat` template, synthesized bed, voiceover (Piper or Kenneth). No camera. Script A2 with the new opener. Do not add the payroll share of the $10,936 (2024 Freddie Mac, different sample). Timing unchanged: post after issue 11 of The Bottleneck ships 11-10, or accept that the reel runs ahead of the issue.

### AU2 v2: Illustrative arithmetic, as a carousel (title and settlement) — REPLACE THE CONTAINER

- **verdict:** Replace the video with a photo carousel; the content stays. Carousels ran 1.37x with 40% breakout (n=25, 2 accounts, A02c open) and faceless text/graphic posts earn twice the save rate (1.77% vs 0.89%, S04 holding, 3/3 accounts). Honest limit: 24 of the 25 carousels are one agency's (LVL AI Automations), so treat this as the test cell, not a proven win. The arithmetic itself has no reach evidence either way (`number_in_hook`, A01 open).
- **hook line (slide 1):** What does retyping cost a 60-file title office?
- **shot list (6 slides, 1080x1350 on IG or 1080x1920 TikTok photo mode):** 1) the question over a dark still of a folder stack. 2) "60 files a month." 3) "3 hours of retyping on each." 4) "$35 an hour = $6,300 a month." 5) "$75,600 a year." 6) end card.
- **on-screen text:** ILLUSTRATIVE in the top corner of slides 2-5. Slide 5 adds "Not a measured result. Your file count and rate will differ." Slide 6: "Free 20-minute call. Fri or Sat. Link in bio." / "Start with clarity. Start with Auctus Sys. & Ops."
- **VO:** None. Synthesized audio bed.
- **length:** 6 slides (no running time; the bed runs about 20s)
- **CTA:** Free 20-minute call. Fri or Sat. Link in bio.
- **caption (paste):** "60 files a month, 3 hours each, $35 an hour: $75,600 a year. Illustrative math, not your office. Put your own numbers in. Free 20-minute call on where AI fits, Fridays and Saturdays. Link in bio."
- **brand fit:** Dark, minimal, premium. Muted gold (hex C8A45C) on near-black. Fraunces headline, Inter small text. Faceless. Never presented as a measured result.
- **gear and production needs:** Canva or the Remotion `points` template exported as stills, one stock or generated folder still. Check the arithmetic before posting: 60 x 3 x $35 = $6,300 a month, x 12 = $75,600. Script A1 is the source; the 22s video version stays available if Kenneth prefers video.

### AU3 v2: Two columns, question-first (any back office) — MODIFY

- **verdict:** Modify the opener only. "Take a sheet of paper" is an instruction hook; how-to openers ran 0.99x with 15% breakout against 20% (n=52, 10 accounts, A15 open). Question openers ran 1.15x and 29% (A12 killed). Still no statistic, still the safest first post.
- **hook line:** What did AI actually finish for you in the last 30 days?
- **shot list:** 1) 0-3s the question on a dark page. 2) A white line draws the divide. 3) Text fills each column as it is spoken. 4) End card.
- **on-screen text:** "What did AI finish for you in the last 30 days?" / LEFT: finished by AI, last 30 days / RIGHT: runs on one person's memory / "The right column is your bottleneck." / "Free 20-minute call. Fri or Sat." / "Start with clarity. Start with Auctus Sys. & Ops."
- **VO:** (0-3s) What did AI actually finish for you in the last thirty days? (3-7s) Take a sheet of paper. Draw two columns. Left: what it finished. (7-13s) Right: work that still runs on one person's memory. (13-16s) The right column is your bottleneck. (16-20s) Bring me the right column. Free twenty-minute call, Fridays and Saturdays. Link in bio. About 55 words; the 10-12 line about the office that stops answering at three was cut to make room for the question.
- **length:** 20s
- **CTA:** Bring me the right column. Free call, Fri or Sat. Link in bio.
- **brand fit:** Dark, minimal, premium. Muted gold (hex C8A45C) on near-black. Fraunces headline, Inter small text. Faceless. No statistic, so nothing to source.
- **gear and production needs:** Remotion `points` template. No camera. Script A3 with the new opener.

### AU4 v2: Calculator screen recording — KEEP (CTA amended)

- **verdict:** Keep the format. Screen recordings show no penalty (n=41, 5 accounts, 0.99x, 22% breakout vs 19%, A05 open) and software on the cover doesn't lag (n=68, 8 accounts, 0.99x, A19 open). Add a comment keyword: it does not separate on reach (A10 open, 0.99x) but comment-keyword posts earn 1.76% saves against 0.66% (S03 holding, 4/4 accounts), and the calculator is the thing to send.
- **hook line:** Put your own numbers in. Here is what 60 files a month costs.
- **shot list:** Screen recording of `closing-leak.html` at 1x: type files, hours and rate; the annual figure counts up. End card.
- **on-screen text:** The three inputs, the result, the ILLUSTRATIVE label, "Comment LEAK for the calculator" / "Free 20-minute call. Fri or Sat."
- **VO:** About 45 words, ending: "Comment LEAK and I'll send you the calculator. Or book a free twenty-minute call, Friday or Saturday. Link in bio."
- **length:** 20s
- **CTA:** Comment LEAK and I'll send you the calculator. Free 20-minute call, Fri or Sat. Link in bio.
- **brand fit:** Dark, minimal, premium. Muted gold (hex C8A45C) on near-black. Fraunces headline, Inter small text. Faceless. The one reel with a working product on screen.
- **gear and production needs:** Screen recording of the calculator (math checked at 390px on 10-07), Remotion for the frame. Only post once the calculator is deployed to the live site and the site patch is applied. Kenneth answers every LEAK comment by hand with the link; nothing automated.

### AU5 v2: Question-first chart reveal (NJ / NY) — MODIFY

- **verdict:** Modify, same rows as AU1: bare-stat openers 0 for 5 (A16 open), question openers 1.15x and 29% breakout across 10 accounts (A12 killed). Figures, source and gate unchanged.
- **hook line:** What share of New Jersey home loan applications in 2025 were withdrawn or closed incomplete?
- **shot list:** 1) 0-3s the question. 2) A single bar draws on to 26.5%, the NJ figure highlights. 3) The NY comparison (19.7%) draws beside it. Source line stays up the whole reel. 4) End card.
- **on-screen text:** 43,149 of 162,839. NJ 26.5%, NY 19.7%. Source: HMDA 2025, first-lien purchase and refinance. / "Free 20-minute call. Fri or Sat."
- **VO:** About 55 words: the question, "Twenty-six and a half percent. 43,149 of 162,839," the New York comparison, then the call line naming Friday or Saturday.
- **length:** 24s
- **CTA:** Free 20-minute call. Fri or Sat. Link in bio.
- **brand fit:** Dark, minimal, premium. Muted gold (hex C8A45C) on near-black. Fraunces headline, Inter small text. Faceless. Figures are TORQUE-verified on the primary source and staged for issue 12 (ships 11-17, not yet approved). Post after the issue ships.
- **gear and production needs:** Remotion `stat` template, data from `bin/newsletter/staging/12-the-43149-hmda_agg.py`. Do not post before issue 12 is approved.

---

### Optional AU1-F: founder at a desk mic — NOT ADOPTED, Kenneth's call

- **why it's here:** the one format the buyer-side data favors (`vertical_format = podcast_clip`, n=33, 4 accounts, 1.44x, 39% breakout; A03v holding). Listed so the choice is visible, not made.
- **spec:** AU1 v2's script, read by Kenneth to camera at a desk with a visible mic, 24-30s, the question as a text box on the cover, the MBA source line in the bottom third, same CTA. Posted on his personal account, the way the Alt. Ego founder lane is, so the Auctus page stays faceless.
- **the test if he wants it:** post AU1 v2 (faceless) and AU1-F the same week, register both with `inbound.py asset`, and compare each against its own account's median after 7 days, the same metric as the lab. One pair proves nothing (the Alt. Ego lab saw an 87x spread on identical hooks); run three pairs before deciding.

## Notes

- **CTA rule held:** every CTA names Friday or Saturday (Auctus calls run Fri and Sat only; Calendly takes 12 hours' notice). Post Mon to Thu.
- **Source lines held:** AU1 keeps the full MBA Q2 2026 line; AU5 keeps the HMDA 2025 line, the 43,149 / 162,839 counts, the TORQUE verification and the issue-12 gate.
- **What the lab can't tell you:** it has no title or mortgage creators (none passed the rules), no Instagram or LinkedIn, and labels come from covers, captions and the first spoken words, not full watches. Our own posts will outrank all of it once there are enough of them: register each one so they can be scored.
