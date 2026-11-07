# Keel marketing

Keel's audience and brand plan, plus the kit that carries it out. Status on 2026-11-07: every must-fix from the fresh-eyes review is applied (`REVIEW.md`, "Fixes applied"). All 26 drafts score 0.0 on the slop scorer, and the render check is clean. **Nothing has been posted, sent or scheduled.** Kenneth sends every message by hand.

The founder test sets the timeline. Target: 10 calls done by 2026-11-24, test closed by 2026-11-28, which is also the kill check. Marketing doesn't move the pass line. A KILL parks this folder along with Keel.

## What's here

| Path | What it is |
|---|---|
| `STRATEGY.md` | The plan: audience thesis, brand platform, what to copy from competitors and what not to, channels ranked, the 14 days, 30/60/90, budget ($0), risks, and every draft (D0 to D12) with its score. |
| `REVIEW.md` | The fresh-eyes review: 22 sources re-opened, the product claims checked against the code, the funnel math, must-fixes M1 to M11, and "Fixes applied". |
| `kit/index.html` | One review page that holds every page (at 390 and 1280), every social template, all drafts, the outreach and the check numbers. |
| `kit/principles.html` | "What Keel will not do". The one link in every message, and safe to share now. |
| `kit/manifesto.html` | The manifesto as a page. Safe to share. |
| `kit/landing.html` | The beta page with the "Ask about the beta" form. **Don't share it yet**: the form posts to `/api/waitlist`, which doesn't exist. |
| `kit/one-pager.html` / `.pdf` | The leave-behind, 1 US Letter page. Hand it over only after the call's log row is written. |
| `kit/outreach/` | The asks, warm first: `first-degree.txt`, `intro-ask.txt`, then `connect-note.txt` (3 a month, under 200 characters) and `linkedin-note.txt` (after acceptance). Plus version B, the screen, the follow-up, the thank-you and the in-person line. |
| `kit/content/` | The calendar (`calendar.md`, 11-07 to 11-20) and the raw drafts, plus the Show HN and Product Hunt drafts, held until the beta is live. |
| `kit/social/` | The SVG templates: OG card, X header, LinkedIn banner, square post, a 5-slide carousel, the build-log card. |
| `kit/src/`, `kit/tools/` | Sources and the build and check scripts. Edit `src/`, then run `py -3 -I os/forge/ventures/keel/marketing/kit/tools/build.py`. |
| `research/` | The three lane files the plan stands on: competitor GTM, audience playbooks, voice of customer. |

## Read first

1. `STRATEGY.md`, "The answer": the whole plan in six points.
2. `STRATEGY.md` §4 and §6: who to message, in what order, and on which day.
3. `kit/outreach/README.md`: the exact words to send, in funnel order.
4. `REVIEW.md` §4 and §6: why the date moved, and what's still missing on day 1.
5. `kit/index.html`: everything else, on one page.

## Kenneth's first three actions (Sat 11-07)

1. **Make four decisions and add the columns.** Read every draft aloud and fix anything that doesn't sound like you. Decide: accept or reject the pool rule (STRATEGY §4); ANGLE §7 Q5 (add "Keel cannot send; it only reads" to the prototype before call 1, or never); whether X-01a and X-01b go up before call 1 or after call 10; whether X is used at all. Add the TEST.md columns `source`, `ask version`, `Q4 send-access`, `Q5 read-only`, `feature requests`, `bugs`, and `saw a Keel post before the call (y/n/unknown)` (asked after Q6).
2. **Write and commit the frozen pool and the opener log**, in `founder-test/`, before any message goes out. That's about 100 named candidates with role, source and why each is in-segment, with friends excluded. The log gets one row per request: sent, accepted, messaged, replied, screened, booked, ask version, source. Count your first-degree founders and solo execs (N1).
3. **Send the warm rungs, then start the requests.** Message each first-degree founder (`first-degree.txt`). Send about 30 intro asks to people you already know, never Auctus clients or prospects (`intro-ask.txt`). Then start the blank connection requests to the pool, with the 3 notes on the three best-fit rows (`connect-note.txt`), and finish them on 11-08.

## Still open

- **Kenneth, before build log #1 on 11-13:** a postal address for the list footer (FTC CAN-SPAM, REVIEW §6.6), a registered PO box or private mailbox. And the free Buttondown list.
- **Kenneth, before the first link goes out:** host `principles.html`, fill `[[fill: LinkedIn URL]]`, and check that the share link opens on a phone in a logged-out browser. Fill `[[fill: principles page link]]` in X-06. The same check applies to the prototype link in TEST.md.
- **Kenneth:** a LinkedIn headline and About line written for founders, since strangers will look you up. The kit has a banner but no profile text (REVIEW §6.5).
- **Kenneth:** confirm the NYC Coffee Club (Fri 11-20) and the AI Founders & Investors Meetup (Tue 11-24) on the organizers' Luma pages. Check the Ship 'n Run price.
- **Kenneth and the brand owner:** the "what Keel keeps" claims-table row (STRATEGY §9 item 4). The other §9 proposals still stand: public copy uses the short form, three rows wait for live checks, and the fill-in gate test is still to be written.
- **stark, at hosting time:** `POST /api/waitlist`, then landing.html can be shared. Rasterize `og-1200x630.svg` to PNG. Keep `#seats` hidden until a PASS and a live hosted build.
- **stark:** one hand-off test that pins the fill-in gate (`lib/send/handoff.ts:184`). Until it exists, claims-table row 3 stays out of every draft.
- **Not done, small:** rename `social/weekly-receipt-1080x1350.svg` to `build-log-1080x1350.svg`, quote Linear verbatim in STRATEGY §3, correct the Cora date to 2024-12-16 in the research files and STRATEGY, and apply the voice notes on `follow-up.txt` and X-03 (REVIEW §1, §3, §7).
- **Watch:** Ignite (11-17 to 11-20) and Duet GA, for a read-only or draft-only mode that would take pillar 1's lead (STRATEGY §8).
- **The numbers to recompute on 11-10:** acceptance rate A, reply rate, bookings. Every funnel number in STRATEGY §4 is an ASSUMPTION until then. If fewer than 4 calls are booked by 11-13, that's the finding.
