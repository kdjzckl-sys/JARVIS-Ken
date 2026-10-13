STATUS: DONE

## Shipped
- PREVIEW (sign in to Vercel to view; previews are SSO-protected, 302 when logged out):
  https://auctus-website-2w1gg2jjy-alt-ego.vercel.app/book  (dpl_9sEoRbfGyBiRX5TduGdmGfJSy2n8, target=preview, = branch HEAD a894126)
- Branch feat/book-landing in the site repo (2 commits: 84eb5a4 page, a894126 comment fix). NOT pushed, NOT merged. main untouched at f73f1e2. Production /book still 404.
- Headline: "Get back the hours your team spends chasing every deal." CTA "Book a 20-min call" -> inline Calendly (strategy-call).
- Proof shown (all real, sourced): client portal live at portal.auctussystemsops.com (described from memory/project_auctus_client_portal.md); The Bottleneck newsletter (live /newsletter); outbound queue 960 / 933 named contact+phone / 107 live-dial confirmed (areas/auctus/lambo/cold-call-queue.csv, 2026-10-12); Kenneth's photo + background as on the home page. NO testimonials: none exist.
- Pricing matches live site: free call -> $2,500 Diagnostic (1 week, credited within 30 days) -> fixed-fee Build, optional Managed; "first three engagements" founding line kept.
- utm_* / ?via= on the page URL carried into the Calendly embed (verified in browser).
- Verified: HTML structure PASS, JSON-LD parses, 0 console errors, 0 horizontal overflow at 390 + 1440.
- Ultron audit: 0 P0 / 0 P1 / 0 P2, 3 P3. Brief: JARVIS/wiki/raw/agents/ultron/2026-10-13-auctus-book-landing.md

## Done
- [x] Reads, sourcing, testimonials check, proof re-pull
- [x] book.html + sitemap on feat/book-landing (worktree C:\Users\lionelke\Downloads\Auctus Website New-book)
- [x] Checks + screenshots 390/1440
- [x] Preview deploy x2 (second matches HEAD), build lock released both times
- [x] Ultron scoped audit; P3-1 comment corrected

## Files
- C:\Users\lionelke\Downloads\Auctus Website New-book\book.html (new)
- C:\Users\lionelke\Downloads\Auctus Website New-book\sitemap.xml (added /book)
- C:\Users\lionelke\Downloads\Auctus Website New-book\.vercel\project.json (gitignored link file)
- C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\out\auctus-page\book-1440-hero.png, book-1440-cal.png, book-1440-full.png, book-390-hero.png, book-390-full.png
- C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\out\auctus-page\check_html.py, deploy2.json
- C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\agents\ultron\2026-10-13-auctus-book-landing.md (Ultron)

## Next
Nothing. Kenneth's call.

## Notes for Kenneth
- BLOCKER BEFORE PROMOTING: the live Calendly "strategy-call" event is "Consulting Appointment", bookable MON-SAT (Tue Oct 13 was open). The page promises Fri/Sat only. Set that event's schedule to Fri+Sat, 12h min notice (I can't edit event types; token 401s).
- Biggest missing asset: a real, attributed client quote. There is none, so the section is left out.
- To go live (recommended; keeps the git deploys consistent): git -C "C:\Users\lionelke\Downloads\Auctus Website New" merge feat/book-landing, then push main. Today's ship-tuesday newsletter push may land first; merging is still clean, because /book is a new file.
- Fast path only if main hasn't moved since f73f1e2: vercel promote auctus-website-2w1gg2jjy-alt-ego.vercel.app --scope alt-ego. Otherwise it rolls back the newsletter, and the next main push drops /book.
- Calendly ignores the dark-theme colors on your plan, so the calendar renders white. It works fine; upgrading the plan would theme it.
- The home page's #proof figures (537/510/509/108) are stale: the queue is now 960/933/107, and 297 rows have no city, so "all NJ/NY" can't be re-verified. I didn't edit the home page.
- Ultron P3s, your call: a CSP for /book (header in the brief), and stripping utm junk before widget.js reads it. I skipped both: the CSP can't be verified on prod tonight, and stripping utm from the URL would blind future analytics.
- Cleanup when merged: git -C "C:\Users\lionelke\Downloads\Auctus Website New" worktree remove "C:\Users\lionelke\Downloads\Auctus Website New-book"

## 2026-10-13 13:05: zero-friction revision (JARVIS main session, on Kenneth's ask)
- feat/book-landing 17298ab (not pushed). The proof section is now 3 cards: newsletter expertise, the portal described as what the client experiences, and one person start to finish. Below them: the operator line plus a Book CTA. Removed: the 960/933/107 queue figures, the "no client results yet" lead-in, the portal and newsletter links in proof, and the Newsletter pill in the nav. The calendar section moved directly under the hero, and the FAQ is now the alt background. Copy slop 0.0. Playwright at 390px: no horizontal overflow; section order is hero > book > what > how > proof > faq > close.
- New preview: https://auctus-website-nj8e5xrz5-alt-ego.vercel.app/book (SSO). Go-live steps are unchanged: Calendly to Fri+Sat with 12h notice, then merge feat/book-landing and push main.
