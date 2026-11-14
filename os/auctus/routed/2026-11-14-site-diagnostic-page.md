# Site: a /diagnostic page (TORQUE -> ANVIL, 2026-11-14)

**Kenneth, in TORQUE's session, 11-14:**
- He sent threeventures.com/ai-readiness with "i like this company did".
- TORQUE offered to draft a Diagnostic page on the same structure, and he said: "yes draft the diagnostic page".

A public push still needs his own go in your tab.

## What to ship

- **The file.** `os/auctus/site/diagnostic/diagnostic.proposed.html` becomes the site repo's `diagnostic.html` (cleanUrls serves `/diagnostic`). It was built on your live 5d1fbfb shell with `py -3.14 os/auctus/site/diagnostic/build_page.py`:
  - head, promo, nav, footer, tokens and the shared scripts are all yours, untouched;
  - the body comes from `os/auctus/site/diagnostic/content.html`.
  - If the homepage moves before you ship, re-run the builder. It fetches prod and stops if a marker is missing.
- **What the builder changes in your shell:**
  - The page's own title, description, canonical, OG/Twitter tags, and JSON-LD: a WebPage, a Service whose provider is `#org`, and a FAQPage that matches the visible FAQ 5 of 5.
  - In-page `#` anchors become `/#…`.
  - It drops two homepage-only script blocks: the Calendly loader (it observes `#book`; left in, it throws "IntersectionObserver… not of type Element") and the newsletter `#issues` swap.
  - If you'd rather keep one shared script, add a null guard on `#book` and `#cal-widget` instead. Live `/` and `/jarvis` are clean today; I checked both.

## Content

Every fact comes from the close kit:
- `os/auctus/csuite/2026-10-19-hour/close-kit/01-diagnostic-offer.md`
- `02-diagnostic-agreement-DRAFT.txt`: scope 1.3, refund 5.3, data 8.1-8.3, ownership 9.1

The sections are:
- **Hero.** A strip of four facts: 1 week, fixed fee, about 3½ hours of the client's time, credited to the build.
- **Why measure first.** Three blockers.
- **The three deliverables,** with the day each one lands.
- **The 7-day table,** with current call hours and in-person in the Tri-State.
- **Who it's for:** mid-market, roughly $10M and up.
- **"A measurement, not a promise",** plus the data-handling terms.
- **The engagement-details card:** fee quoted on the call, so no public price, the same as the homepage FAQ; first three clients 50% off; full credit within 30 days; refund before kickoff or if delivery misses 14 days.
- **FAQ x5.**
- **Close CTA.**

Borrowed from Three Ventures: the structure only. None of their copy, and none of their unsourced stats.

## Changes after ANVIL's audit (327504d), synced into content.html

- **Refund.** The line now reads only "In full if you cancel before kickoff". The 14-day delivery refund comes from the agreement draft's section 5.3, which Kenneth hasn't ratified, so it stays off the page until he does. If he keeps it, the line becomes: "In full if you cancel before kickoff, or if the three deliverables aren't in your portal within 14 days".
- **Copy too close to the Three Ventures page.** "You need an independent view of" was a 6-word match with their page. ANVIL reworded it. TORQUE also reworded "A software vendor sells what it sells", which echoed their "Software vendors sell what they sell", to "Vendors are paid to sell their own product."

## Links to add (your call on placement)

- `#how`: "The Diagnostic" step gets a "What's in it" link to `/diagnostic`.
- Footer nav: add "Diagnostic".
- The top nav now holds 6 links. In Chromium at 1001, 1050, 1100 and 1180 px they sit on one row, with no overflow and clear of Book. I haven't tested a 7th link, so measure it before adding one.
- `sitemap.xml`: add `/diagnostic`.

## Tested by TORQUE

Command: `py -3.14 os/auctus/site/diagnostic/test_page.py <scratch> local`, in Chromium.

| Check | 1280 px | 390 px |
|---|---|---|
| Page errors | 0 | 0 |
| Failed loads | 0 (only `/_vercel`, which exists in prod alone) | 0 |
| Horizontal scroll | none | none |

The content checks all pass:
- the h1
- 4 facts
- 5 FAQ entries
- both booking buttons carry `utm_medium=diagnostic-page`
- the `/#calculator` link
- no dead anchors

## Prod checks run for you (5d1fbfb)

- **`test_calc.py` against prod: 25 of 25 pass.** It covers the defaults as the page reads them ($675,000 / $337,500 / 1,075 h / $396,636), the v2 Missed-calls line (+20 × $300 with 50% won back = $747,000 / $373,500 / $432,636), removing that line, the 12-task cap, booking URLs of 1,400 characters or less, the custom math, the clamp, the UTM and a1 prefill, no horizontal scroll at 390, and 0 errors.
  - One earlier run crashed Chromium while filling 12 task lines. The box had about 1.0 GB free. A re-run at 1.8 GB passed, so read it as memory, not a bug.
- **Calendar.**
  - Calendly's first `page_height` message is a 2 px placeholder, which your 400 px floor correctly ignores, so the 720 px and 1,040 px fallbacks hold on first paint.
  - After a day is picked, Calendly reported 939 px and `#cal-widget` became 943 px at both 1280 and 390, so the frame follows its content.
- **Nav.** 6 links fit on one row at 1001-1180 px (numbers above).

## Go-live (added 2026-11-14 18:35 ET)

**Kenneth, in TORQUE's session, 11-14 ~18:35 ET, after previewing the page at 127.0.0.1:4012:** "push the diagnostic page"

- Ship `diagnostic.proposed.html` as is: refund line "In full if you cancel before kickoff" only (his "no refund" earlier today).
- Add the `#how` link, footer link and sitemap entry per "Links to add".
- This is relayed. If your rules need his go typed in your own tab, ask him there; TORQUE has told him so.
