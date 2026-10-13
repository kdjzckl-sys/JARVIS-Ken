# Auctus: 10 marketing scripts aimed at booked calls

Written overnight 2026-10-12 to 10-13 by the reels-scripts worker. Drafts only. Kenneth records, posts, dials and sends every one by hand. Nothing here was posted or sent.

## Read this first

- **The one goal is a booked call.** The front door is the free 20-minute "Where AI fits" call. **Calls run Friday and Saturday only.** Calendly takes bookings with 12 hours of notice. Mon to Thu is marketing time, so these scripts are posted Mon to Thu and every CTA names Friday or Saturday.
- **Zero paying clients, zero case studies.** Nothing below claims a client, a result or a testimonial. Every number is either a public figure with its source on the line below it, or arithmetic labelled ILLUSTRATIVE.
- **Who it is for.** The pipeline on disk is 61% real estate brokerage, 13% title and settlement, 16% property management, 11% mortgage (census of 860 deals, 2026-08-23). Title and mortgage are the better agent-users (all 4 brokerage DM conversations were "ChatGPT by hand, no automations"), so the scripts lean title, mortgage and the brokerage back office. Footprint is NJ and NY.
- **Auctus stays faceless.** The three video scripts are voiceover over text, B-roll and charts. No talking head. Nothing in this file puts Kenneth on camera.
- **Booking link.** Use `bin/auctus/booking.py` (`post_links(asset_id)`) for the link with its UTM tag. LinkedIn: link in the first comment, never in the post body. Instagram: link in bio. Register each post with `python os/auctus/inbound/inbound.py asset ...` right after posting.
- **Offer, stated once.** Free 20-minute call. If it is worth fixing, the next step is the Diagnostic: one week, $2,500, credited in full to the build. If it is not worth fixing, Kenneth says so.

| # | Format | For | Hook (first line) | Post / use on |
|---|---|---|---|---|
| A1 | Short video, 22s | Title and settlement | Sixty files a month. Three hours of retyping each. | IG @auctussystemsandops, Mon |
| A2 | Short video, 24s | Mortgage | It cost $10,936 to make one mortgage in Q2. The profit was $973. | IG, Wed |
| A3 | Short video, 20s | Any back office | Take a sheet of paper. Draw two columns. | IG, Thu |
| A4 | LinkedIn post | Title and settlement | A title office closes 60 files a month. | Kenneth's LinkedIn, Tue |
| A5 | LinkedIn post | Any | The free call, and what happens on it. | Kenneth's LinkedIn, Thu |
| A6 | LinkedIn post | RE brokerage | I asked four brokerage owners what they use AI for. | Kenneth's LinkedIn, Sat |
| A7 | Cold-call opener | Title agency owner | Gatekeeper and owner versions | Fri or Sat call block |
| A8 | Cold-call opener | Brokerage or property-management principal | Gatekeeper and principal versions | Fri or Sat call block |
| A9 | DM | Title or mortgage owner, after a connection | Short, one question, one ask | Manual send, any day |
| A10 | DM | Anyone who reacted to a post | Reply to a warm signal | Manual send, any day |

---

## A1. Short video: "Sixty files" (title and settlement)

- **Length:** 22s. Vertical 1080x1920. Dark, minimal, muted gold accent (Auctus).
- **Visual:** slow push on a dark desk, a stack of file folders. Numbers type in as large text, one per beat. No stock people.
- **ILLUSTRATIVE.** Every figure is the example from the closing-leak calculator (`os/auctus/inbound/market/leak-calculator/`), not a measured office. The reel says so on screen.

| Time | Voiceover | On-screen text |
|---|---|---|
| 0 to 2s | Sixty files a month. Three hours of retyping each. | 60 files a month / 3 hours each |
| 2 to 6s | At thirty-five dollars an hour, that is six thousand three hundred dollars a month. | $35 an hour = $6,300 a month |
| 6 to 10s | Seventy-five thousand six hundred dollars a year. | $75,600 a year |
| 10 to 14s | That is an example, not your office. Your file count and your rate will be different. | ILLUSTRATIVE. Not a measured result. |
| 14 to 19s | The retyping is the same data, entered by hand into the next system. I look for that on a free twenty minute call. | (hold the folders) |
| 19 to 22s | Fridays and Saturdays. Link in bio. | Free 20-minute call. Fri or Sat. / Start with clarity. Start with Auctus Sys. & Ops. |

- **Hook:** Sixty files a month. Three hours of retyping each.
- **CTA to book:** free 20-minute call, Friday or Saturday, link in bio.
- **Caption (paste):** "60 files a month, 3 hours each, $35 an hour: $75,600 a year. Illustrative math, not your office. Put your own numbers in. Free 20-minute call on where AI fits, Fridays and Saturdays. Link in bio."
- **Check before posting:** the arithmetic is 60 x 3 x $35 = $6,300 a month, x 12 = $75,600. The word "illustrative" must stay on screen for the full beat.

## A2. Short video: "$10,936" (mortgage)

- **Length:** 24s. Same look as A1.
- **Visual:** one big number at a time on dark. A thin bar shows $973 as a sliver of $10,936. Source line sits at the bottom the whole reel.
- **Source (on screen, bottom third):** Mortgage Bankers Association, Q2 2026, released 18 Aug 2026. Independent mortgage banks and bank subsidiaries, 334 companies. Per loan. Profit is pre-tax net production profit.

| Time | Voiceover | On-screen text |
|---|---|---|
| 0 to 2.5s | It cost $10,936 to make one mortgage in the second quarter. The profit was $973. | $10,936 to produce / $973 pre-tax profit |
| 2.5 to 8s | That is the Mortgage Bankers Association's number, from 334 companies. Per loan. | MBA, Q2 2026. 334 companies. |
| 8 to 14s | Most of that cost is people. Processors chasing a missing pay stub. Someone re-keying the same borrower into three systems. | (sliver bar grows to the full width, then the sliver of profit) |
| 14 to 19s | Every hour on work like that is inside the $10,936. | (hold) |
| 19 to 24s | If you run a mortgage shop, I do free twenty minute calls on where AI fits. Friday or Saturday. Link in bio. | Free 20-minute call. Fri or Sat. / Start with clarity. Start with Auctus Sys. & Ops. |

- **Hook:** It cost $10,936 to make one mortgage in the second quarter. The profit was $973.
- **CTA to book:** free 20-minute call, Friday or Saturday, link in bio.
- **Caption (paste):** "MBA, Q2 2026: $10,936 to produce a loan, $973 pre-tax profit. 334 companies. Where does the other hour go? Free 20-minute call, Fridays and Saturdays. Link in bio."
- **Do not add:** a share of the $10,936 that is payroll. That comes from a 2024 Freddie Mac study on a different sample. It is in newsletter issue 11 flagged as arithmetic. Keep it out of a 24 second reel.
- **Timing:** issue 11 of The Bottleneck ships 11-10 and its LinkedIn post is queued for 11-12. Post this reel after 11-10 so the full source is live, or accept that the reel runs ahead of the issue.

## A3. Short video: "Two columns" (any back office, no numbers)

- **Length:** 20s. Same look. No statistic in it, so there is nothing to source.
- **Visual:** a dark page, a white line draws a vertical divide. Text fills each column as it is spoken.

| Time | Voiceover | On-screen text |
|---|---|---|
| 0 to 2s | Take a sheet of paper. Draw two columns. | (line draws down the middle) |
| 2 to 7s | Left: what AI actually finished for you in the last thirty days. | LEFT: finished by AI, last 30 days |
| 7 to 13s | Right: work that still runs on one person's memory, and a phone call to an office that stops answering at three. | RIGHT: runs on one person's memory |
| 13 to 16s | The right column is your bottleneck. | The right column is your bottleneck. |
| 16 to 20s | Bring me the right column. Free twenty minute call, Fridays and Saturdays. Link in bio. | Free 20-minute call. Fri or Sat. / Start with clarity. Start with Auctus Sys. & Ops. |

- **Hook:** Take a sheet of paper. Draw two columns.
- **CTA to book:** "Bring me the right column." Free call, Friday or Saturday, link in bio.
- **Caption (paste):** "Two lists. The second one is where your week goes. I'll go through it with you on a free 20-minute call, Fridays and Saturdays. Link in bio."
- **Why this one:** it is the test already running in LinkedIn post 01 (Bottleneck 01), moved to video with no statistic attached. It is the safest of the three to post first.

---

## A4. LinkedIn post: "60 files" (title and settlement)

- **Post on:** Tuesday. Kenneth's personal profile. Link in the first comment only. No hashtags.
- **Asset id:** `li-scripts-a4-sixty-files`
- **ILLUSTRATIVE.** The numbers are the calculator example, labelled in the post.

**Post (paste this):**

A title office closing 60 files a month, with three hours of re-keying on each file, at $35 an hour, spends $75,600 a year on typing the same data twice.

That is an example. I picked round numbers to show the shape of the math. Your office has its own file count and its own rate, and the honest version of this exercise is to plug them in.

Here is what I notice when I look at a closing desk. The work that eats hours is rarely the closing itself. It is the handoff: an order comes in by email and gets typed into the file system, a payoff comes back and gets typed into a worksheet, a wire instruction gets confirmed by phone and noted by hand. Each step is small. Together they are a part-time job that nobody was hired to do.

If your desk looks like that, I run free 20-minute calls on where AI fits and where it does not. If it is not worth fixing, I will say so on the call. Fridays and Saturdays.

Link in the first comment.

**First comment (post immediately, then pin):**

Book a free 20-minute call (Fridays and Saturdays): paste `post_links("li-scripts-a4-sixty-files")["book"]` from `bin/auctus/booking.py`.

- **Hook:** A title office closing 60 files a month, with three hours of re-keying on each file, at $35 an hour, spends $75,600 a year on typing the same data twice.
- **CTA to book:** free 20-minute call, link in first comment.

## A5. LinkedIn post: "What happens on the free call"

- **Post on:** Thursday. Kenneth's personal profile. Link in the first comment only. No hashtags.
- **Asset id:** `li-scripts-a5-the-free-call`
- No statistics. Everything here is from the call script (`os/auctus/inbound/market/free-call-script.md`) and the published Diagnostic offer.

**Post (paste this):**

Most people will not book a call without knowing what it is. Here is the whole thing.

It is 20 minutes, on Friday or Saturday. You tell me how one workflow runs today: the last file where it went sideways, how many files a month go through it, who owns it, how many hours a week it takes. I do the math out loud, and you tell me if I got it wrong.

Then I tell you honestly whether it is worth fixing. If it is not, I say so, and I tell you what I would do by hand instead. That counts as a good call.

If it is worth fixing, the next step is a Diagnostic: one week, $2,500, credited in full to the build if you go ahead. It produces the measured version of what we just estimated, whether or not we work together after.

You will do about 70% of the talking. I will not pitch a platform.

If you run a title, mortgage or real estate office in New Jersey or New York and one workflow eats your team's week, that is who this is for.

Link in the first comment.

**First comment (post immediately, then pin):**

Pick a Friday or Saturday slot: paste `post_links("li-scripts-a5-the-free-call")["book"]`.

- **Hook:** Most people will not book a call without knowing what it is. Here is the whole thing.
- **CTA to book:** free 20-minute call, link in first comment.
- **Check:** "credited in full to the build" matches the live site offer. If Kenneth changes the Diagnostic shape (the unratified Week One $3,500 proposal), change this line first.

## A6. LinkedIn post: "N is four" (real estate brokerage)

- **Post on:** Saturday. Kenneth's personal profile. Link in the first comment only. No hashtags.
- **Asset id:** `li-scripts-a6-n-is-four`
- **Source:** four real DM conversations with brokerage owners on 2026-08-19 and 08-20 where AI came up (`os/auctus/MEMORY.md`, 2026-10-03). The post says the sample is four. Do not name the brokerages.

**Post (paste this):**

I asked four real estate brokerage owners in direct messages what they use AI for.

All four gave the same answer. They paste things into ChatGPT by hand. Nothing is wired into their files, their inbox or their transaction system.

Four is a tiny sample, so do not read it as a statistic. I am telling you because it matches what I see on the outside of the industry: the tool is in the building and the work still runs the old way.

If ChatGPT lives in a browser tab and your coordinator still chases signatures by phone, the tool is not the gap. The gap is the step between the tool and the file.

I run free 20-minute calls on where AI fits and where it does not. Fridays and Saturdays. If you want to compare notes, link in the first comment.

**First comment (post immediately, then pin):**

Free 20-minute call, Fridays and Saturdays: paste `post_links("li-scripts-a6-n-is-four")["book"]`.

- **Hook:** I asked four real estate brokerage owners in direct messages what they use AI for.
- **CTA to book:** free 20-minute call, link in first comment.
- **Check before posting:** confirm the four conversations still read as "ChatGPT by hand, no automations" in the DM log. If Kenneth does not want the count visible, cut the first two lines and open on "The tool is in the building and the work still runs the old way."

---

## A7. Cold-call opener: title agency owner

- **Use on:** a Friday or Saturday call block. Prospect comes from the verified call queue (`areas/auctus/lambo/cold-call-queue.csv`), not from this file.
- **The rule from the tape:** 53 connects, 0 meetings, because no call ended on a named day and time. 55% of connects died at a gatekeeper. So the opener is short, asks for a decision, and every version ends on two named slots.
- **Slots:** this Saturday at 10am or next Friday at 2pm. Adjust to the real calendar, keep two named slots, keep 12 hours of Calendly notice.

**To the owner (spoken, about 25 seconds):**

"Hi, it's Kenneth Lionel. I'm a student in New Jersey and I run Auctus Systems and Ops. I work with title offices on the re-keying between order, payoff and closing file. I'm not selling anything on this call. Do you have twenty seconds so I can tell you why I called?"

If yes: "I do a free twenty minute call where you tell me how one workflow runs and I tell you whether it is worth fixing. If it isn't, I say so. I have this Saturday at ten or next Friday at two. Which is easier?"

**To the gatekeeper:**

"Hi, it's Kenneth Lionel with Auctus Systems and Ops. I'm trying to reach the owner about the file handoffs in your closing process. Who handles that, and when is a good time to call back? I'm calling Fridays and Saturdays."

If asked "what is this regarding": "How orders and payoffs get from email into the closing file. It's a short conversation, not a sales call."

**If they say send me something:** "Happy to. So I send the right thing, is it the order intake or the payoff worksheet that costs your team the most time?" Then offer two slots again.

**If they say no:** "Understood. Can I ask what you use today for the handoff, so I stop calling the wrong people?" Log the answer.

- **Hook:** "I work with title offices on the re-keying between order, payoff and closing file."
- **CTA to book:** two named slots, Friday and Saturday.
- **Honesty line:** "I'm a student" is true and is the first thing he says. Keep it. Do not claim past clients.

## A8. Cold-call opener: brokerage or property-management principal

- **Use on:** a Friday or Saturday call block. Same slots rule as A7.
- **Angle:** the back office, not the agents. All four brokerage DM conversations were "ChatGPT by hand", so the opener starts from that.

**To the principal (spoken, about 25 seconds):**

"Hi, it's Kenneth Lionel with Auctus Systems and Ops in New Jersey. Quick context so this doesn't sound like a pitch: I talk to brokerage and property management owners about where AI helps the back office and where it doesn't. Most tell me it lives in a ChatGPT tab and nothing connects to their files. Is that close to your situation?"

Let them answer. Then: "I do a free twenty minute call on exactly that. You tell me one workflow that eats your coordinator's week, I tell you honestly if it's worth fixing. I have this Saturday at ten or next Friday at two. Which works?"

**To the gatekeeper:**

"Hi, it's Kenneth Lionel with Auctus Systems and Ops. I'm trying to reach the broker of record about back-office workflow, the paperwork between contract and close. Who would be the right person, and when should I call back? I call Fridays and Saturdays."

**If they say we already use ChatGPT:** "What do you use it on?" Do not defend AI. The usual answer is a chat window with no link to their systems, which is the gap.

**If they say send me a proposal:** "I'd rather send the right one. Is it the contract-to-close paperwork or the commission and invoice side that costs you more?" Then two slots.

- **Hook:** "Most tell me it lives in a ChatGPT tab and nothing connects to their files."
- **CTA to book:** two named slots, Friday and Saturday.
- **Check:** "most tell me" rests on four conversations. Say "the ones I've talked to" if the prospect pushes on it.

---

## A9. DM: cold, after a connection is accepted (title or mortgage owner)

- **Send:** manually, from Kenneth's LinkedIn. Never automated. One message, no sequence, no follow-up unless they reply.
- **Words:** 70.

**Message (paste this):**

Thanks for connecting, [first name]. I'm a student in New Jersey, and I work with title and mortgage offices on the handoff between intake and the file. I'm curious whether re-keying the same data into more than one system is a real cost for you or a non-issue. If it's real, I do a free 20 minute call where you tell me how it runs and I tell you honestly whether it's worth fixing. Fridays and Saturdays only.

- **Fill-in:** the first name is the only variable. Everything else is final.
- **Hook:** whether re-keying the same data into more than one system is a real cost or a non-issue.
- **CTA to book:** free 20-minute call, Fridays and Saturdays. Send the Calendly link only if they say yes.

## A10. DM: reply to a warm signal (someone liked, commented or replied to a post)

- **Send:** manually, within a day of the signal. Log with `inbound.py log` and ask "what made you reach out?" if they answer.
- **Words:** 62.

**Message (paste this):**

Appreciate the comment, [first name]. You mentioned [one thing they said]. That's the same step I keep seeing at other offices: the information exists, and a person types it into the next place. I run a free 20 minute call where you walk me through one workflow and I tell you whether it's worth fixing. I do them Fridays and Saturdays. Want me to send the link?

- **Fill-in:** the first name and "one thing they said" (their own words, quoted back). Both are filled from the actual comment. If there is no specific comment to quote, do not send this one.
- **Hook:** their own comment, quoted back.
- **CTA to book:** "Want me to send the link?" A yes from them is the booking.

---

## Gate results (final)

Run 2026-10-13 on the final text. The pasted text of each script (post body, message, spoken lines, voiceover, caption) was extracted and scored.

- **`bin/outbound/human_voice.py`: 12 of 15 text blocks pass; the 3 fails are A4, A5 and A6, and only on one rule.** The rule is the 120-word cap, which is a cold-email limit (the Auctus OS memory notes it false-fails LinkedIn posts). The posts are 189, 197 and 144 words. **No dash, markdown, AI-vocabulary, template-opener or "15 minutes" tell fired on any script.** The cold-call openers (A7, A8) and both DMs (A9, A10) pass in full, including the 120-word cap. One first pass failed the batch-sameness check on A3 (its caption repeated its voiceover); the caption was rewritten and passes.
- **`bin/slop/score.py --max 45`: whole file 31.8 [watch], exit 0.** Named tells: **none**. The only structure hit is a tricolon rate (5.0 against 2.0), from the on-screen number lists. Individual short blocks (under 150 words) score "heavy" on the scorer's tricolon and sentence-length structure rules even with zero named tells, because the scorer floors its rate on short text. Treat those per-block numbers as noise; the tells count (zero) and the whole-file score are the meaningful ones.
- **No-fabrication check (by hand):** every figure is one of: MBA Q2 2026 ($10,936, $973, 334 companies, from `bin/newsletter/bodies/11-the-10936.html`), the calculator example (60 x 3 x $35 = $6,300 a month = $75,600 a year, labelled ILLUSTRATIVE), or the four brokerage DM conversations (n=4, labelled). No client, result or testimonial is claimed.
