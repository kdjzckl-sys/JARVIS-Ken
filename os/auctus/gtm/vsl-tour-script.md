---
os: auctus
author: aston (consultant mode, for TORQUE)
date: 2026-10-21
format: Loom, screen + camera bubble, ~3:00, Kenneth records
status: script, ready to record after the 3 pre-record fixes
---

# "What's free on the site": the 3-minute tour

## Inventory first: what is actually live (fetched 2026-10-21, production)

| Free asset | URL | Status | Use in tour? |
|---|---|---|---|
| Free 20-min call | `/` (hero and `#book`) | **Live.** Mon–Fri 12–5pm, Sat 3–5pm ET (since 2026-11-12). The Calendly link is still the `strategy-call` slug ("Consulting Appointment") | Yes, as the close |
| The Bottleneck newsletter hub | `/newsletter` | **Live.** 8 issues in full (01, 1 Sep, to 08, 20 Oct). 09-11 show as unlinked "scheduled" teasers. Subscribe is a mailto, and Kenneth adds people by hand | Yes |
| Issue 08, "One file in eight settles late" | `/newsletter/the-12-percent` | **Live.** Ends with a do-it-yourself check: pull last year's closings and write the real cause next to each late one | Yes |
| Insights: response-time article | `/insights/response-time` | **Live.** HBR 2011 tables, plus "What to measure, starting Monday" (four numbers) | Yes |
| Insights: public-record deal flow | `/insights/public-records-deal-flow` | **Live** | Mention only. It's real-estate acquisition, which is off the current ICPs |
| The Operator's Stack course | `/course` | **404 on production.** It exists only on unpushed branch `feat/grey-blue-landing` | **No** |
| The Tuesday Test | `/tuesday-test` | **404 on production.** Branch only | **No** |
| Closing-leak calculator | none | **Never deployed.** It lives in `os/auctus/inbound/market/leak-calculator/` | **No** |
| Rotating "Free" bar | none | **Branch only** | **No** |
| Client portal | `/portal` | Live, but it's a login page, not a free asset | No |
| `/overview` (old homepage) | `/overview` | Live, but it carries implied-client lines | **Never show** |

The strongest free asset, the Tuesday Test, isn't live. **The better move is to push the branch first and record once.** TORQUE can re-script v2 in about 20 minutes. The script below is v1 and covers only what is live today, as briefed.

## Three fixes before recording (about 10 min, Kenneth or the site builder)

1. **`/insights/response-time`**: cut "In most firms I have looked at, it's more than half." It's an unsourced claim resting on clients that don't exist, and the camera will scroll right past it.
2. **Issue 08**: change "Nearly everyone who runs this finds the same shape" so it doesn't imply a sample we don't have.
3. **Calendly**: the free-call event must exist and the link must point at it. Otherwise the video ends on a page titled "Consulting Appointment."

## Recording settings

- Loom, Screen + Camera, with the bubble bottom-left.
- Browser at 100% zoom, one tab per page, opened in order before you hit record.
- Starter plan is enough: one video, well under the 5-min cap.
- Do **not** scroll onto the homepage "How it works" block, the booking card or the FAQ. Production shows $2,499 and "NJ and NY only" there, and both contradict the no-price rule and the Tri-State pivot. Stay on the hero and the "20 minutes" block.

## Shot list and spoken lines

Target is about 400 spoken words at a normal pace. Read it once out loud, then talk it. Don't recite.

**Shot 1 (0:00-0:15). Homepage hero. Camera bubble visible. Mouse still.**

> I'm Kenneth, I run Auctus. Before you book anything with me, here's what's on the site that you can use for free, and you don't have to talk to me for any of it. Three minutes.

**Shot 2 (0:15-0:45). Scroll slowly to "What happens in the 20 minutes." Hover each time block.**

> The main thing is a twenty-minute call. You pick the workflow that eats the most hours. We spend most of it on your numbers: how many files a month, how long each one takes, who owns it, what happens when it slips. Then I tell you if it's worth fixing. Sometimes the honest answer is keep doing it by hand, and I'll say that.

**Shot 3 (0:45-1:10). Click "Newsletter." Scroll the issue list slowly.**

> Second thing. I write a newsletter called The Bottleneck. It comes out every Tuesday at seven, and there are eight issues so far. Each one picks a place where small firms lose time or money. I don't have client case studies, so I don't use any. Every number is from a published source, and it's named right there.

**Shot 4 (1:10-1:45). Open Issue 08. Scroll past the NAR chart, stop on the "pull last year's closings" check.**

> This one's about late closings. Around twelve percent of contracts settle late, and the one cause anyone measures explains six out of a hundred. The useful part is down here. Pull last year's closings, mark the late ones, and next to each write what was actually missing and who was waiting on whom. It takes an afternoon, and you don't need me for it.

**Shot 5 (1:45-2:30). Insights, then the response-time article. Pause on the first HBR table, then scroll to "What to measure, starting Monday."**

> Third. There's a longer piece on response time. It's based on a Harvard Business Review audit of 2,241 companies. Firms that answered within an hour were about seven times more likely to get a real conversation than firms that took two hours. Nearly a quarter never answered at all. At the bottom there are four numbers to pull starting Monday: time to first reply, the share answered within an hour, how many conversations stalled, and how many touches it took on the deals you did close. If you can't pull those four today, that's the finding.

**Shot 6 (2:30-3:00). Back to the homepage hero. Cursor rests on "Book a 20-min call."**

> That's everything free. Read it, use it, and you don't owe me anything. If you'd rather have someone look at your numbers with you, the call is free and it's twenty minutes, on weekday afternoons or Saturdays. You'll leave with a next step or a clear no. The link's right here, and it's under this video too.

End the recording on the hero. Don't add a closing slide.

## After recording

- **Title:** "What's free on the Auctus site (3 min)".
- **Where it goes:**
  - The answer to "send me some info" on calls and in replies (the trainer's send-me-a-proposal cue).
  - The LinkedIn Featured section.
  - A P.S. on email follow-ups, never a first touch.
- **The link under the video:** the free-call Calendly URL with `utm_source=loom&utm_campaign=vsl-tour-v1`, so bookings from it can be attributed.
- **Accuracy check before sharing:**
  - Every number spoken (12%, six of a hundred, 2,241, "about seven times," "nearly a quarter," eight issues) appears on screen on the live pages. Re-check if any page changes.
  - "About seven times" is the article's own wording for the 1-hour versus 2-hour comparison.

## Re-cut trigger (v2)

Re-record when `/course` and `/tuesday-test` return 200 on production, which happens when the branch is pushed.

- The Tuesday Test replaces Shot 4 as the "do it yourself this week" asset. It's segment-neutral, which fits P&C and HVAC, and issue 08 is real-estate-only.
- The course becomes a 15-second mention after Shot 3.
- The no-price homepage lets the close show the booking card.

Do not record v2 lines until those pages are live.
