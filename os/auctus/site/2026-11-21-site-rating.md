# auctussystemsops.com rated with the services-firm wording (local preview, 2026-11-21)

Rated on `http://127.0.0.1:8790/`, a scratch copy of the site repo (main, 50248ad) with the new "What I install" section from `2026-11-21-services-firm-copy.md` swapped in. Checked at 1440 px and 390 px with Playwright, using full-page screenshots, the page text, links, console and weight. The live site and the repo are untouched.

## Score: 7.9 / 10

| Dimension | Score | Evidence |
|---|---|---|
| First impression | 8 | The H1 "Take back the hours. Grow the top line." and a one-paragraph sub say who, what and how. The CTA is in the first screen at both widths. |
| Offer and positioning | 6 | The new section reads as a services firm. Six other lines still say "install"/"installed"/"installs", and the FAQ says the firm "builds it into the tools", so the page argues two positions. |
| Trust and credibility | 6 | Honest: no invented clients or results, a named founder, and a newsletter with every figure cited. It gives no proof beyond that, and the diagnostic step says "One week" against the 1 / 2 / 3-4 week tiers. |
| Path to the call | 9 | The call is offered in the nav, the hero, the calculator (it pre-fills the Calendly note with their numbers), an inline calendar with hours and a final band. Cost is answered in the FAQ. |
| Voice (not salesy) | 9 | Slop score 0.0 over 1,620 words. First person, specific, and no hype words. |
| Design | 8 | One accent, editorial type, a strong cream closing band. It's long: 9,577 px on desktop. |
| Mobile | 8 | 0 px horizontal overflow. 13,669 px long; the calculator fills about three phone screens. |
| Technical | 9 | 9 requests, ~324 KB, 0 broken internal links, alt on every image. The only console errors are Vercel Analytics, which exists only in production. |

## Fixes, ranked by what they do for closing

1. **Finish the services voice (15 min, copy only).** These lines contradict the new section:
   - nav and footer "What we install" -> "What I do";
   - How it works, step 3: "The install goes into production inside the tools your team already uses" -> "The work goes live inside the tools your team already uses";
   - step 4: "I operate and tune what was installed" -> "I run it and tune it";
   - Who you'll talk to: "the person who installs your system and runs it after it ships" -> "the person who does the work and runs it after it ships";
   - FAQ: "then builds it into the tools you already use and measures the result" -> "then does that work inside the tools you already use and measures the result";
   - meta description: "then build it into your tools" -> "then do that work with AI inside your tools".
2. **The diagnostic duration.** "One week" is true only for the Focused tier. The ratified tiers (decision 2026-11-18) run 1, 2 or 3-4 weeks by size. Change it to "One to four weeks, by size". No price is shown, so the site keeps its no-price rule.
3. **Who it's for.** "Mid-market" appears 4 times (hero, FAQ, newsletter, meta), while the cold emails go to owner-run firms of roughly 5-50 people. An owner who clicks through from one of those emails reads "mid-market" as "not me". One option: "for owner-run firms and mid-market companies" in the hero and FAQ. This is a positioning call, yours.
4. **The newsletter promise.** The section says "New issues land every Tuesday". The newest issue shown is 10 Nov, and 17 Nov was skipped. Either ship Tuesday's issue or change the line to "New issues most Tuesdays".
5. **Calculator defaults.** Before anyone types, the defaults show $675,000 a year leaking and $396,636 of upside (60 inquiries a month at $25,000 a client). For a 10-person firm that reads as hype. Smaller defaults, or starting blank, would avoid that.
6. **Nav "JARVIS".** A buyer can't tell what it is. Label it by what it shows, or move it to the footer.

## Noted, your call

- **The contact email.** The page's only contact address is lionelke@shu.edu (7 times on the live site), your 11-14 choice. It matches the SHU Outlook account the outreach is sent from. Some buyers will read a .edu address as a student project; kenneth@auctussystemsops.com exists if you ever want the domain address there instead.

## Not checked

The live Calendly embed, page speed on a real phone, and the /diagnostic, /course and /insights pages.
