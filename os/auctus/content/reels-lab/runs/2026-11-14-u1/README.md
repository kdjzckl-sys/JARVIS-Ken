# Batch u1: reels where someone is using it (2026-11-14)

**Kenneth, 11-14, after watching m1:** "redo the reels" and, on what to change: "Look, it should feel like someone is using it and create me reels that reach to the icp".

There are six reels: three first, then three more on request. All are rendered and checked; none are posted. Kenneth posts each one by hand.

## What changed from m1

**Before:** static screenshots with green boxes.

**Now:** each screen is a live recording of the real page at phone size, driven by a visible finger on the words the voice says. The finger taps, types, scrolls and points.

- **The pages are real.** Every frame is the actual page: the live site, the live /diagnostic page, the real sample report. The finger is an overlay; nothing on the page is mocked.
- **Bigger screen.** The phone is 774 x 972 px of a 1080 x 1920 reel. m1's window was 900 x 690.
- **ICP in every reel.** Each one opens with or carries "over $10 million", and frame 0 says it, for example "For $10M+ companies".
- **The ending.** The tap on the real green "Book" button ends the screen part, then the booking card: "First button in our bio." The renderer can't open Calendly itself (see below).

## The three reels, in suggested posting order

| # | Reel | Length | What happens on screen |
|---|---|---|---|
| 1 | `u1-calc-live` | 24.1 s | The live calculator. Types 100 inquiries and $40,000, scrolls to $1,800,000 leaking as the voice says "$1.8 million", taps "Bring these numbers to a free call". |
| 2 | `u2-diagnostic-live` | 26.9 s | A stat card ("95%", MIT NANDA 2025, source on screen), then a whip cut to the live /diagnostic page. The finger reads the hero, points at 1 week / Fixed fee / Credited, scrolls to "Three deliverables. All yours", then taps "Book a free 20-min call". |
| 3 | `u3-cycle-live` | 25.3 s | The real Cycle Diagnostic sample report (SYNTHETIC banner on screen). It points at 31d, at the REMOVABLE and BEST QUARTILE columns, and at "not demonstrable from this data". |

Kenneth then asked for more ("pull up the reels and create more reels"). Three were added:

| # | Reel | Length | What happens on screen |
|---|---|---|---|
| 4 | `u4-calc-hours` | 26.4 s | The calculator's hours side. Types 25 people and 10 hours a week, drags "Share AI could take" from 35% to 40%, and lands on 4,800 hours a year, worth $264,000 (live read: `screens/site/calculator-u4.boxes.json`). |
| 5 | `u5-diagnostic-faq` | 28.1 s | The live /diagnostic FAQ, tapped open: messy records, system access, and who does the work. Then the Book tap. |
| 6 | `u6-diagnostic-week` | 26.4 s | The live 7-day table, scrolled day by day from kickoff to a readout with a fixed price for the first build. |

Space them about a day apart. They replace m1's `m1-calc-upside`, `m1-ai-zero-return` and `w1-diagnostic-best-deals`.

The m1 Keel and builder reels have no live surface to record yet. Keel's screens are 1x PNGs, and making them "in use" needs the app running, which is ANVIL's to schedule. Until then, `w1-keel-inbox-decisions` and `m1-builder-on-call` are the only reels for those products.

## Numbers and claims

Each spec's `claims` list sources every line.

- **Calculator.** Example inputs typed live: 100 and $40,000, with every other input on the site default. The live page read `$1,800,000` leak, `$900,000` won back and `$959,136` upside (`capture_site.py`, `screens/site/calculator-u1.boxes.json`). The chip says "example inputs".
- **MIT 95%.** Same sourcing as m1: The Register and Virtualization Review, read 11-14. The primary PDF was not read.
- **Diagnostic page.** Every spoken fact is on the live page (live since ANVIL 7421ffa). No price.
- **Report.** Synthetic seed, and labelled so on screen and in the chip.
  - The table was restyled to fit a phone (cell padding, header size). No text changed.

## How the recording stays safe

- **Network allowlist per session.** The site and Google Fonts only; the report runs with no network at all.
- **Taps are never followed.** A tap on a link that leaves the page is shown and blocked, so no booking page opens and nothing is sent.
- **Calendly was not recorded.** It's bot-protected and doesn't load in a headless browser. The recorder doesn't try to get past that.

## Files

- **Specs:** `specs/u1-calc-live.json`, `specs/u2-diagnostic-live.json`, `specs/u3-cycle-live.json`, `specs/u4-calc-hours.json`, `specs/u5-diagnostic-faq.json` and `specs/u6-diagnostic-week.json`.
- **Renders:** each `renders/<id>/` folder has `reel.mp4`, `cover.png`, `sheet.png`, `post.txt` and `linkedin.txt`.
- **Review page:** `renders/review-u1.html`. Serve the renders folder, for example `py -3.14 -m http.server 4013` from there, then open `/review-u1.html`.
- **Renderer:** `bin/auctus/reels/use.py` plus the "use shots" section in `bin/auctus/reels/README.md`.

## Measurement

Same as m1:
- Instagram Insights link taps and profile visits per reel, plus the Calendly booking date.
- On LinkedIn, `utm_content=<reel id>`.
- At 72 h, add a row to `results.csv`.

Head-to-head with m1 on the same metric:

| u1 reel | m1 reel |
|---|---|
| `u1-calc-live` | `m1-calc-upside` |
| `u2-diagnostic-live` | `m1-ai-zero-return` |

The lab's kill condition is unchanged: 12 posted reels, 0 booked calls and under 20 profile visits. Kill check 2026-12-18.
