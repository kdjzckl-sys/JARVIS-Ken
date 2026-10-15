---
agent: aston
query: Auctus reels study, AU1-AU5 checked against 379 scored posts from 11 AI-ops and real-estate educator accounts, run as one conservative-vs-assertive stance test
date: 2026-10-13
platform: Instagram Reels (@auctussystemsandops), LinkedIn company page twin, IG comment-keyword DM replies, LinkedIn connection notes
audience: NJ/NY title-agency and mortgage-shop owners, 40-60, scrolling after the kids are down
offer: Free 20-minute "where AI fits" call, Fri or Sat; next step the $2,500 one-week Diagnostic, credited to the build
cta: Free 20-minute call. Fri or Sat. Link in bio.
angle_picked: Angle 1 (conservative, AU3 v2 two columns) Mon 10-19, with Angle 2 (assertive, AU3-A) in the same slot Mon 10-26
angle_alternates: Angle 3 LinkedIn company-page twin Tue 10-20; AU2 v2 carousel Wed 10-21 as the faceless save-rate cell; AU1/AU4/AU5 v2 stay gated (issue 11, calculator, issue 12) and are out of this week's plan
---

# Auctus reels study: one stance test, two reels, all postable now

Platform: Instagram Reels on @auctussystemsandops (faceless, as ratified). Twin on the LinkedIn company page, never Kenneth's personal LinkedIn, since that's the Tue/Thu/Sat inbound test.
CTA: Free 20-minute call. Fri or Sat. Link in bio (`calendly.com/kenneth-lionel73/strategy-call`).
Offer: free 20-minute call; the Diagnostic ($2,500, one week, credited) only if it's worth fixing.
Evidence: `os/auctus/reels-lab/` (379 posts, 11 accounts, each post scored against its own account's median, breakout = 2.0x, base rate 19%). Tables in `FINDINGS.md`, claims in `hypotheses.md`.

**What changed from the first draft.** The first draft gave three angles that differed by mechanism (self-audit, loss arithmetic, sourced authority), and only two of them could post. This one is built as a stance test: the conservative and assertive reels use the same template, length, palette, CTA slot, weekday and hour, so stance is the only thing that changes. Both specs are on disk and both render on this box with no external dependency. The MBA, HMDA and calculator reels are taken out of this week, so nothing here waits on Bottleneck issue 11 (11-10), issue 12 approval, or the `closing-leak` deploy.

## Audience

A 52-year-old owner of a 9-person title agency in Monmouth County, or the processing manager at a Long Island mortgage shop, on the couch at 9:30pm with Instagram open after the last email. They aren't looking for AI. They're thinking about the file that's been stuck six days, and about the closer who's the only one who knows which lender still wants wet ink. The coaches they follow in this corpus (Tom Ferry, Ricky Carruth, Brandon Mulrenin, Loida Velasquez, Jason Pantana) put the founder on camera in 158 of 175 posts.

Dominant emotion: tired, with a low-grade dread about work only one person can do. Avoidance game. Frame: less dependence on one person, not more AI.

## Angle 1: Conservative, "What did AI finish?" (AU3 v2)

Stance: ask, don't tell. The viewer does the diagnosis and the post makes no claim about their office.

Spec: `os/auctus/content/reels/specs/ig-reel-au3-two-columns.json` (points template, 4 cards at 3.5s, 706 frames = 23.5s at 30fps).
Render: `os/auctus/content/reels/renders/au3-two-columns/reel.mp4`

On screen, white on near-black with a muted gold (C8A45C) divider:

What did AI finish for you in the last 30 days?
Draw two columns. / Left: what AI finished. Done, not started.
Right: what still runs on one person's memory. / Who chases the payoff letter. Which lender wants wet ink.
The pay stub you asked for twice. / The title fees retyped into the lender's closing disclosure.
The right column is your bottleneck.
Bring me the right column. Free 20-minute call. Fri or Sat. Link in bio.
Start with clarity. Start with Auctus Sys. & Ops.

Caption (paste as is):
Two lists. The left one is what AI finished for you this month. The right one is everything that still lives in one person's head: the payoff letter, the wet-ink lender, the pay stub you asked for twice. The right column is where your week goes. Bring it to a free 20-minute call, Fridays and Saturdays. Link in bio.

Hashtags: the five in the spec's `hashtags` field (title agency, mortgage processing, NJ and NY real estate, back office).

## Angle 2: Assertive, "Who can your closings not run without?" (AU3-A, new)

Stance: name the bottleneck for them, say what to fix first, and ask for a public action (a comment keyword). Same template, same 4 cards, same 23.5s.

Spec: `os/auctus/content/reels/specs/ig-reel-au3a-who-cant-you-close-without.json`
Render: `os/auctus/content/reels/renders/au3a-who-cant-you-close-without/reel.mp4`

On screen:

Who can your closings not run without?
Say the name out loud. / The one person who knows which lender still wants wet ink.
If they're out Friday, the file waits for Monday. / The payoff letter. The fee sheet retyped into the CD.
That person is your bottleneck. / Fix that before you pay for another AI tool.
Comment COLUMN. / I'll send you the three questions I ask first.
Free 20-minute call. Fri or Sat. Link in bio.
Start with clarity. Start with Auctus Sys. & Ops.

Caption (paste as is):
Every title office and mortgage shop has one name nobody can close without. The one who knows which lender still wants wet ink, who chases the payoff letter, who retypes the fee sheet into the CD. If they're out Friday, the file waits for Monday. That's the first thing to fix, before any AI tool. Comment COLUMN and I'll send you the three questions I ask first. Free 20-minute call, Fridays and Saturdays. Link in bio.

Hashtags: the same five, from the spec.

## Angle 3: LinkedIn company-page twin (text, Tue 10-20, 12:15pm)

This is the conservative stance in text form. It goes on the company page only, so the personal-LinkedIn attribution test stays clean.

What did AI actually finish for your office in the last 30 days?

Not "help with." Finish.

Draw two columns. Left: what it finished. Right: what still runs on one person's memory. Who chases the payoff letter. Which lender still wants wet ink. Whose desk the fee sheet gets retyped at before it goes into the CD.

The right column is where your week goes.

If you run a title agency or a mortgage shop in NJ or NY, bring me the right column. Free 20-minute call, Fridays and Saturdays: calendly.com/kenneth-lionel73/strategy-call

## Outreach pair 1: the COLUMN reply (IG DM, Kenneth by hand, within 12 hours of the comment)

This is inbound: the person commented first, so it isn't a cold IG open. Reply to the comment publicly with "Sent." and then DM one of these. Odd-numbered commenters get A and even-numbered get B, so the reply copy gets a stance read as well.

**A, conservative:**
Here are the three. 1) Which file this month waited on one person, and for how long? 2) What got typed twice, and from which system into which? 3) If that person were out next Friday, what wouldn't close? Write the answers down. If you want a second pair of eyes, I do free 20-minute calls Fri and Sat: calendly.com/kenneth-lionel73/strategy-call

**B, assertive:**
Here are the three. 1) Which file this month waited on one person, and for how long? 2) What got typed twice, and from which system into which? 3) If that person were out next Friday, what wouldn't close? Answer number 3 out loud on a call with me and I'll tell you in 20 minutes whether it's worth fixing. I have Friday 1pm or Saturday 10am open: calendly.com/kenneth-lionel73/strategy-call

Before sending B, check the two slots against the live Calendly. Calls run Fri/Sat only, with 12h notice, so swap the times if either one is taken.

## Outreach pair 2: cold LinkedIn connection note to the Friday no-answers (Mon 10-19 and Tue 10-20)

Who: the verified-phone title owners on the 10-08 send sheet (`2026-10-07-founder-led-inbound-playbook.md`, rows 8-17) whose Fri 10-16 dial went to voicemail or a gatekeeper. Skip anyone who picked up. Skip anyone whose LinkedIn result doesn't match both the name and the agency; don't guess a profile. Keep the variant the sheet already assigned, so phone and note read as one arm:

| Row | Owner | Agency | Note |
|---|---|---|---|
| 8 | Robert Viggiano | Sunnyside Title Agency | C |
| 9 | Ralph C. Bisesi | Landmark Title Agency | A |
| 10 | Ralph Aponte | Counsellors Title Agency | C |
| 11 | Betsy Kusnirik | Emerald Title Agency | A |
| 12 | Bill Schrader | R.W. Schrader Title Agency | C |
| 13 | Randel Jones | Federation Title Agency | A |
| 14 | Brian Getts | Riverside Abstract | C |
| 15 | Michael Dineen | Union Title Company | A |
| 16 | Nicholas P. Timpanaro | Fortune Title Agency | C |
| 17 | Beth Simeone | Smart Choice Title Agency | A |

These share the 10-notes/day cap with the NYAMB notes that run 10-19 to 10-23, so do five a day across Mon and Tue. Log each one the same day with `python os/auctus/inbound/inbound.py log --date 2026-10-19 --channel linkedin-note --firm "<Agency>" --how "after Fri voicemail, var C|A"`.

**C, conservative (under 300 characters):**
{First name}, I called Friday and missed you. One question I ask every title owner: what still runs on one person's memory in your office? The payoff chase, the wet-ink lenders, the fee sheet. I help NJ agencies take that off one desk. Happy to connect.

**A, assertive (under 300 characters):**
{First name}, I called Friday. Most NJ title offices have one person they can't close without, and when they're out the file waits. I fix that first, before any AI tool. Free 20 minutes, Fri 10-23 at 1pm or Sat 10-24 at 10am? I'll call you back Friday either way.

The A note promises a callback, and the 10-23 redial (10:30 to 11:30am on the sheet) keeps that promise. Both A slots fall after the redial window.

## Why these work

- **Angle 1: curiosity gap through a question, with a self-generated diagnosis.** System 1 can't skip an unanswered question. Question openers are the strongest hook row in the lab: n=28, 10 accounts, 1.15x median, 29% breakout against a 19% base (A12 "question hooks lag" killed, P=0.038). The viewer names their own bottleneck, and that's the job the call sells.
- **Angle 2: the same question gap, plus a named enemy (one person's absence) and a commitment step (Cialdini).** It opens on a question too, so the hook row stays the same and the stance carries the difference. The comment keyword is there for saves, not reach. Comment-keyword posts earn 1.76% saves against 0.66% (S03 holding, 4/4 accounts), and they don't separate on reach (A10 open, 0.99x). A save is the B2B signal: the owner keeps the three questions for Monday. The comment also hands Kenneth a named, warm DM thread that the conservative reel can't produce.
- **Angle 3: the same self-audit for the reader who never opens Instagram.** The first 210 characters carry the question and the "finish, not help with" turn, so the truncated preview still lands. Price stays off the post because the call is free.

## Recommended pick

**Lead: Angle 1 on Mon 10-19, then Angle 2 on Mon 10-26,** both at 8:45pm ET on @auctussystemsandops. Same weekday and hour, consecutive weeks. Conservative goes first because it has no comment step to staff. If Kenneth can't answer COLUMN comments within 12 hours that week, the assertive reel slips a week rather than posting unattended.

**Post-time steps (exact commands):**
1. Stage both now:
   `python os/auctus/inbound/inbound.py queue --id ig-reel-au3-two-columns --channel instagram --kind reel --topic title --planned 2026-10-19 --cta call --hook "What did AI finish for you in the last 30 days?" --draft os/auctus/content/reels/specs/ig-reel-au3-two-columns.json`
   `python os/auctus/inbound/inbound.py queue --id ig-reel-au3a-who-cant-you-close-without --channel instagram --kind reel --topic title --planned 2026-10-26 --cta dm --hook "Who can your closings not run without?" --draft os/auctus/content/reels/specs/ig-reel-au3a-who-cant-you-close-without.json`
2. After each post: `python os/auctus/inbound/inbound.py posted <id>`. Today there are 0 Instagram rows in `assets.jsonl` and 0 in `queue.jsonl`, so these are the first IG reels the attribution layer will see.
3. Every COLUMN DM that turns into a booking: `inbound.py log ... --asset ig-reel-au3a-who-cant-you-close-without --call yes`.

**Readout (Kenneth, from the Insights screen; the Instagram connector has no access token, so this can't be pulled automatically):**
- 7 days after each post (Mon 10-26 for A1, Mon 11-02 for A2), record views, saves, comments, and the number of COLUMN comments.
- Page median = the median views of the 12 earlier posts on @auctussystemsandops. A post at 2.0x or more is a breakout, which is the lab's metric.
- **The stance call:** assertive becomes the default stance for AU1/AU5 v2 when their gates clear if A2 beats A1 on saves per 1,000 views, or if it produces at least 1 COLUMN DM that books a call. If A2 gets 0 COLUMN comments, the comment step cost reach for nothing, and conservative stays the default. One pair is direction only (the Alt. Ego lab saw an 87x spread on identical hooks). Pair 2 (AU2 carousel, conservative "put your own numbers in" against a "Comment COLUMN" version) runs the weeks of 11-02 and 11-09 before the stance is locked.
- **Kill check 2026-11-09:** if all three of A1, A2 and the carousel come in under the page median and produce 0 DMs, faceless reels stop being a lane, and the AU1-F founder-on-camera question goes to Kenneth as a decision.

**Alternate-use:**
- **AU2 v2 carousel (Wed 10-21, 8:45pm)** as the faceless save-rate cell. Six slides, illustrative math labelled on every slide; spec unchanged in `os/auctus/content/2026-10-13-reel-templates-v2.md`. Before export, check the math: 60 x 3 x $35 = $6,300 a month, x 12 = $75,600.
- **AU1 v2 (MBA), AU4 v2 (calculator), AU5 v2 (HMDA):** off this plan. Each has a real gate (issue 11 on 11-10, the `closing-leak` deploy, issue 12 approval). When a gate clears, the post takes the stance pair 1 picked.
- **AU1-F (Kenneth at a desk mic):** still specced, still not adopted. That decision is Kenneth's, and the kill check above is what puts it in front of him.

## Constraints that shaped the draft

- **Stance is the only variable.** Same template, 4 cards, 3.5s per card, 23.5s total, same palette, kicker, hashtags, weekday and hour. If the assertive reel also changed format or length, the result couldn't be attributed to stance.
- **Both reels are gate-free.** Neither carries a statistic, so neither needs a source line, an issue to ship first, or a deployed page. The only dependency is Kenneth answering COLUMN comments by hand, and that's scheduled.
- **Length held at 16-30s:** n=59, 8 accounts, 1.15x, 27% breakout (A08 holding). 15s or under is killed (0 breakouts in 14). Inside the real-estate feeds, 16-30s broke out once in 19, so the length is supported but not proven for the buyer feed.
- **Founder on camera, said plainly.** 89% of the corpus has the founder on camera, and in the buyer-side feeds those posts ran 1.04x against 0.64x without (A03v holding). Faceless text-on-dark video appears twice in 379 posts (A02b, not evidence). The draft stays faceless because that's ratified. The kill check is what makes the founder question come up on a date instead of drifting.
- **Avoided the contrarian frame.** "You don't need AI" style openers broke out 11% against 21% (A14, n=81). The assertive reel still opens on a question and puts its claim in card 3.
- **No invented figures.** The cards use scenes (the wet-ink lender, the payoff letter, the fee sheet retyped into the CD), not numbers. Les-00019/20/21 ban invented client figures.
- **Fri or Sat on every CTA and every slot.** Posts go out Mon to Thu, IG DMs are only sent as replies to comments, and every LinkedIn note is sent by hand. Nothing is automated.
- **Underpowered where it matters.** The corpus has no mortgage or title creators and no Instagram or LinkedIn posts (login-walled), and the page's own median is unmeasured until Kenneth reads Insights. Our own posts will outrank the lab once they exist, which is why steps 1 to 3 register them.

Brief landed at JARVIS/wiki/raw/agents/aston/2026-10-13-auctus-reels-study.md — ready to /ingest when you want it processed.
