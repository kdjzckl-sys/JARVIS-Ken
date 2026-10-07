# Site patch: free call + capture (2026-10-07)

`2026-10-07-free-call-site.patch` takes auctussystemsops.com from "Find your bottleneck" with zero measurement to the ratified free-call front door with analytics and attribution on every page. 17 files. Built by `make_patch.py` against site HEAD f73f1e2. It applies clean (checked with `git apply --check`), there's no horizontal scroll at 390px, and every CTA renders on a single line.

## What it changes

- **Vercel Web Analytics tag on every page.** It reports nothing until you switch it on (step 2 below).
- **UTM on every booking link.** `utm_campaign` = page (`site-home`, `nl-the-179`, `site-closing-leak`…) and `utm_content` = spot (`nav`, `hero`, `pricing`, `contact`, `end`).
- **CTA wording.**
  - Nav button: "Free 20-min call →". Body buttons: "Book a free 20-minute call →".
  - Home contact heading becomes "Most engagements begin with a *free 20-minute call.*", with a "First call" line above the Diagnostic.
  - Pricing card gets a "Start with a free call →" line under the Diagnostic.
  - The $2,500 price stays on the page.
- **Newsletter end-of-issue paragraph:** the free call first, then the Diagnostic.
- **Closing-leak calculator:** live at `/insights/closing-leak`, with an insights card and a sitemap entry.

## Your clicks (about 10 minutes)

1. Apply, commit and push:
   ```
   git -C "C:\Users\lionelke\Downloads\Auctus Website New" apply --3way "C:\Users\lionelke\Downloads\JARVIS\os\auctus\inbound\site-patch\2026-10-07-free-call-site.patch"
   git -C "C:\Users\lionelke\Downloads\Auctus Website New" add -A
   git -C "C:\Users\lionelke\Downloads\Auctus Website New" commit -m "Free 20-min call front door, UTM, analytics, closing-leak calculator"
   git -C "C:\Users\lionelke\Downloads\Auctus Website New" push
   ```
2. Vercel → the site project → **Analytics → Enable** (Web Analytics, free tier).
3. Register the calculator as an asset: `python os/auctus/inbound/inbound.py asset --id site-closing-leak --channel site --kind calculator --topic title --posted <date> --url https://auctussystemsops.com/insights/closing-leak`

If `apply` fails, ship-tuesday has probably pushed a newsletter rebuild since the patch was made. Run `python os/auctus/inbound/site-patch/make_patch.py` again: it always starts from the site's current HEAD.

## The booking link lives in ONE place

`bin/auctus/booking.py` holds `BOOK_BASE`. The newsletter builder (`bin/newsletter/build.py`, which ship-tuesday runs every week), the calculator builder and this patch all read it. When the "Where AI fits: 20 min" Calendly event exists, change that one line, re-run `make_patch.py`, and apply.

The newsletter template was updated too, so the 10-13 ship-tuesday run puts the new CTA, UTM and analytics on the newsletter pages even if this patch isn't applied by then. Apply it anyway: the home page and insights pages only change through this patch.
