# Batch m1: book-now reels for $10M+ companies (2026-11-14)

**Kenneth, 11-14:** "ok when I'm gone, create reels that will bring in more appointments where people will be able to sign immediately ICP: business with 10MM+ and with a lot of cash flow, people looking to implement AI into their business etc"

Five reels, all rendered and checked, none posted. Draft-only: Kenneth posts every one by hand on Instagram and, if he wants, as a native LinkedIn video.

## What changed from b0/w1

1. **The ask is to book now, nothing else.**
   - Every reel ends on "Book the free twenty-minute call. First button in our bio."
   - Linktree, read logged out 11-14: tile 1 is "Book a free 20-minute call" and opens the Calendly event. So the path is bio link, then button 1, then the calendar: two taps.
   - The comment-keyword ask (KEEL, CYCLE) is gone from w1. It needed a manual DM before anyone could book.
2. **It names the buyer.**
   - "Running a company past $10 million?" or "Past $10 million and ready to put AI to work?"
   - The kicker on frame 0 of the calculator reel reads "For $10M+ companies".
3. **LinkedIn gets one-tap booking.**
   - Every render has a `linkedin.txt` with the direct Calendly link, tagged `utm_source=linkedin&utm_content=<reel id>`. That's per-reel attribution Instagram can't give.
   - A $10M+ owner is more likely on LinkedIn than on IG. Post it there by hand, as a native video.
4. **Renderer v2.**
   - Highlight boxes that hop on the spoken word, hard cuts, whips, and a 3x punch-in.
   - New stat and quote cards, for a cited number with its source on screen.
   - The b0 reels re-rendered byte-identical, so nothing old moved.

## The five reels, in suggested posting order

| # | Reel | Length | Hook (frame 0 + first line) | Why it should book |
|---|---|---|---|---|
| 1 | `m1-calc-upside` | 26.3 s | "For $10M+ companies / What slow replies cost you." | The live calculator runs on screen with example inputs and lands on $675,000 a year leaking. Then: "hit the green button, and your numbers come with you to the call." That's a reason to book that ends in a calendar. |
| 2 | `m1-ai-zero-return` | 29.3 s | A full-screen "95%": MIT's 2025 report found 95% of companies got zero return from generative AI | Speaks to the cash-rich buyer about to spend on AI: the ones who got a return held vendors to business metrics. Then the Diagnostic: one week, fixed fee, you keep the plan. |
| 3 | `m1-builder-on-call` | 27.4 s | "You talk to the builder." | Answers the vendor-demo fatigue. Three real builds on screen (assistant, lead engine, cycle report), then "Talk to the builder." |
| 4 | `w1-diagnostic-best-deals` | 27.5 s | "Which days can you cut?" | The Cycle Diagnostic on a synthetic report. Box hops on the removable-days line. |
| 5 | `w1-keel-inbox-decisions` | 27.5 s | "What needs you, already drafted." | The assistant demo, ending "Want one built for your team?" |

Space them about a day apart, so each gets its own 72-hour read.

## Files (gitignored renders; rebuild any with `py -3.14 bin/auctus/reels/reel.py os/auctus/content/reels-lab/specs/<id>.json`)

Each reel has its own folder under `os/auctus/content/reels-lab/renders/<id>/`:
- `reel.mp4`: the video, 1080x1920, -14 LUFS, 0 decode errors.
- `cover.png`: frame 0.
- `post.txt`: the Instagram caption plus the bio link.
- `linkedin.txt`: the LinkedIn post text with the direct booking link.

Specs are in `os/auctus/content/reels-lab/specs/<id>.json`. Each one carries a `claims` list with the source for every spoken and on-screen claim.

## Claims that rest on outside sources

**MIT NANDA, "The GenAI Divide: State of AI in Business 2025."**
- **The 95% figure.** Read in The Register (2025-08-18): "95 percent of enterprise organizations have gotten zero return from their AI efforts." Virtualization Review (2025-08-19) says the same.
- **The vendor clause.** Quoted from The Register: "hold vendors accountable to business metrics."
- **The primary PDF was not read.** If anyone asks, the source is the report named on the card, via those two articles.
- **Left out on purpose.**
  - The "90 days for mid-market" line: secondary coverage may have dropped a "top performers" qualifier.
  - HBR's "nearly 7x within an hour" lead-response stat: the article is paywalled and couldn't be checked.

Everything else is our own screens and our own offer:
- The calculator is the live site's own defaults, captured logged out. The site says "the defaults are only examples", and the voice says "on these example inputs".
- The Diagnostic facts come from close-kit `01-diagnostic-offer.md`: "One week. Fixed fee. Credited to the build." and "you keep the map, the model and the plan".

## How to tell if it's working (booked calls, not views)

- **Instagram.** One bio link for every reel, so per-reel attribution comes from Insights: profile visits and link taps per reel. Add the Calendly booking date on top.
- **LinkedIn.** Calendly shows `utm_content=<reel id>` on each booking.
- **Where the numbers go.** At 72 hours, add a row per reel to `os/auctus/content/reels-lab/results.csv`.
- **The lab's kill condition still stands.**
  - **Kill condition:** 12 posted reels produce 0 booked calls and fewer than 20 profile visits.
  - **Kill check:** 2026-12-18.

## Two things that would make "book immediately" faster (Kenneth's call, not done)

1. **Point the IG bio link straight at Calendly** instead of the Linktree. That makes it one tap, not two.
   - The cost: the calculator and website tiles leave the bio.
   - The reels say "first button in our bio". With a direct link that line still reads fine; "link in bio" is the safer wording if he switches.
2. **Add a revenue-band question to the Calendly free-call event.** For example: "Annual revenue: under $10M / $10-50M / $50M+". The calls then self-qualify to the $10M+ ICP before Kenneth spends 20 minutes.
   - It's a booking-form change, so Kenneth's go. It also adds a little friction.

Not built: a pay-now Diagnostic checkout ("sign immediately" in the literal sense). It needs Kenneth's call on the public price and the refund line (still open on the Diagnostic page), plus a Stripe link.
