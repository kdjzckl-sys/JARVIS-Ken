# Visual design review: Auctus branch site (masterpiece pass, 2026-10-18)

**Reviewer:** visual-design fork. Findings only; no site file was edited.

**Pages reviewed:** `/`, `/course/`, `/tuesday-test/`, `/newsletter/` and `/newsletter/the-12-percent`. Each was shot full-page and above the fold at 1440×900 and 390×844, and `/tuesday-test` also in print emulation. The shots are in `os/auctus/site/masterpiece/shots/before-*.png`. No page overflows horizontally at either width.

Paths are relative to the worktree `C:/Users/lionelke/Downloads/auctus-site-preview` unless they start with `bin/`. In those cases `bin/newsletter/build.py` is the JARVIS generator, and the newsletter pages must be regenerated after it is edited.

**Overall verdict:** the homepage hero and the `/course` page are close to studio grade. Three things keep the site from reading as one premium brand:

- The newsletter pages still wear the old site's chrome. That includes a visible **"Pricing"** nav item on the branch, and the generator now emits a **duplicate "How it works"** link.
- Every heading repeats the same green-italic accent trick.
- The booking section shows a 720px empty box.

---

## P0: broken or embarrassing

1. **Newsletter pages are a different brand, and still say "Pricing".**
   - The branch's generated `newsletter/*.html` was never rebuilt after the 10-17 `build.py` edit. The nav reads *Services · How it works · Pricing · Operator · Insights · (Newsletter pill)* with an old deep-green "Free 20-min call →" pill CTA.
   - The nav is 78px tall against 56px on the homepage, and the container starts at x=132 against 154 there.
   - **Fix:** rebuild `bin/newsletter/build.py` `nav()` to the homepage's nav markup, then regenerate every newsletter page into the worktree (see 3). Replace the `nav()` body with:
     ```html
     <nav class="top" aria-label="Primary"><div class="wrap">
       <a class="logo-tile" href="/" aria-label="Auctus Systems and Ops, home"><img src="/logo.svg" width="339" height="154" decoding="async" alt="Auctus Systems &amp; Ops"></a>
       <div class="navlinks">
         <a href="/#services">What we install</a>
         <a href="/#how">How it works</a>
         <a href="/course/">Course</a>
         <a href="/newsletter/"{hub}>Newsletter</a>
       </div>
       <a href="{booking.book(campaign, content="nav")}" target="_blank" rel="noopener noreferrer" class="cta">Book a call</a>
     </div></nav>
     ```
     Then in `article.css`:
     - Line 34: replace `padding-top:16px; padding-bottom:16px` with `height:56px`.
     - `.brand-logo` / `.logo-tile img`: `height:32px`.
     - Line 45 `.cta`: `background:var(--green); border-color:var(--green); color:var(--ink); font-weight:500;`. This makes it Signal Green on Ink, matching the homepage.
     - Delete the `.navlinks a.pill` rules (lines 43-44), because the pill styling is gone.
   - **Gate on deployment:** the `/course/` link 404s on `main` until the branch ships. Either make this change only when the branch merges, or drop `Course` from the nav until then.

2. **`bin/newsletter/build.py` emits "How it works" twice, in the nav (lines ~189-190) and the footer (lines ~203-204).** The 10-17 Pricing→How-it-works rename collided with the existing item. This ships to the **live** site on Tuesday's 06:45 rebuild from `main`, so it is P0 even without the redesign.
   - **Fix now, independent of 1:** delete one `<a href="/#how">How it works</a>` line in `nav()` and one in `FOOTER`.
   - Also in `FOOTER`, change `<a href="/#services">Services</a>` to `What we install`, so the footer copy matches the homepage.

3. **Regenerating into the worktree is unsafe as written.** `build.py` hard-codes `SITE = r"C:\Users\lionelke\Downloads\Auctus Website New"` (line 39), which is the **main** checkout that Tuesday's ship runs on.
   - **Fix:** add `ap.add_argument("--site", default=str(SITE))` and use `pathlib.Path(args.site)` everywhere `SITE` is read. Then run `py bin/newsletter/build.py --site C:/Users/lionelke/Downloads/auctus-site-preview`.
   - Never pass `--preview-links`.

4. **The booking section is a 720px empty box (1040px on mobile) reading "The calendar loads here."** This is what any visitor sees before Calendly paints, or if it is blocked. In screenshots it reads as broken (`index.html` lines 352 and 436).
   - **Fix:**
     - `.cal-frame { min-height: 0; }` until loaded.
     - Give the facade real content: two day columns (*Friday* / *Saturday*) with 4 ghost time pills each, at `background: var(--panel); border:1px solid var(--rule); border-radius:999px; height:40px`, labelled with real slot times if known, or "Morning / Midday / Afternoon" if not.
     - Keep the green "Open the calendar" button under them.
     - Set `.cal-frame:has(iframe) { min-height: 720px; }` and on mobile `.cal-frame:has(iframe) { min-height: 1040px; }`, so the reserved height applies only once the widget exists. A plain `.cal-frame.loaded` class set in the existing loader JS at line ~760 also works.

5. **`/tuesday-test` print: the left column of the four-questions table is invisible.** It prints as cream-on-white: "Trigger: why does it start?" and the other three questions.
   - **Fix:** inside `@media print` add `.ask td:first-child { color:#111; font-weight:500; }`.

---

## P1: clearly below premium

6. **The green-italic accent is on every single heading:** "Two outcomes.", "each agreed before it starts.", "Anywhere in the US.", "Bottleneck", "a time.", "start to finish.", "worth going after first.", plus "Stack." and "Test." on the other pages. Repeated eight times, it stops being emphasis and becomes a template tell.
   - **Fix:** keep it in the **hero h1**, **The Bottleneck** wordmark, and **the closing Paper band** only. In `index.html`, remove the `<em>` from the h2s for How it works, Where we work, Book, Who you'll talk to, and What we install, leaving them plain Cream.
   - On `/course` keep "Stack." and drop the em from "and a number." and "both free." / "to a call.".
   - On `/tuesday-test` keep "Test.".

7. **The mobile hero merges the two sentences.** At 390px it renders "hours. Grow / the top line." on a shared line, which loses the two-beat headline.
   - **Fix:** `.hero h1 em { display:block; }`. Desktop is unchanged, because it already breaks there.

8. **The nav logo is illegible.**
   - At `height:28px` (line 232) and 24px on mobile (line 438), the 339×154 lockup puts "Systems & Ops" at about 4px tall. The newsletter pages use 36px and read fine.
   - **Fix:** `.logo-tile img { height: 34px; }` and on mobile `height: 30px;`.
   - Footer logo (line 719 markup): add `.foot .logo-tile img { height: 36px; }`.

9. **The step values are set in mono, but they are words now.** "Free / One week / Fixed fee / Optional" sit in JetBrains Mono 40px green (`.step .price`, line 306). That style was built for numerals before prices came off. Mono words look like code.
   - **Fix:** `.step .price { font-family: var(--serif); font-weight: 500; font-size: 36px; letter-spacing: -0.02em; font-variant-numeric: normal; }`. Keep the colour.
   - Optionally rename the class `.value`.

10. **The How-it-works heading breaks mid-phrase:** "Four steps, each / agreed before it starts." Once the `<em>` is dropped (6), widen it with `.head h2 { max-width: 20ch; }` on this section, or `#how .head h2 { text-wrap: balance; max-width: none; }`.

11. **The closing Paper band orphans "first."** "Find the hours and the revenue / worth going after / first."
    - **Fix:** `.close h2 { text-wrap: balance; max-width: 18ch; margin-inline: auto; }`.
    - Or shorten the line: "Find the hours worth going after first."

12. **The hero stats wrap badly on mobile:** "NY · NJ · / CT" (line 487).
    - **Fix:** wrap it in `<span style="white-space:nowrap">`, or change the text to "Tri-State" with "NY, NJ, CT. In person." as the sub-line.

13. **Mono uppercase kickers over every section** (WHAT WE INSTALL, HOW IT WORKS, WHERE WE WORK, THE NEWSLETTER, BOOK, WHO YOU'LL TALK TO, FAQ, TWENTY MINUTES), plus mono uppercase card labels (MOVES: TIME, PRIMARY MARKET) and mono chips. These are the strongest "generated page" tell after 6.
    - **Fix:** keep the hero kicker, and keep the section kickers as **sentence-case** small labels in Instrument Sans (`.kicker { font-family: var(--sans); text-transform: none; letter-spacing: 0; font-size: 14px; font-weight: 500; }`).
    - Or delete the redundant ones ("FAQ" above "Questions", "BOOK" above "Pick a time", "TWENTY MINUTES").
    - Keep mono only for real data: issue numbers and dates, and the step numerals 01-04.

14. **Section rhythm runs too airy in the middle of the page.** About 240px of empty band sits above each section head, so the page is 8,487px tall at 1440 and 11,655px on mobile.
    - **Fix:** reduce the section padding token by roughly a third. If sections use `padding: var(--s8) 0`, go to `clamp(96px, 10vw, 152px) 0` on desktop and `72px 0` on mobile.
    - Re-shoot afterwards. The goal is about 6,800px on desktop.

15. **"Who you'll talk to" is left-heavy.** Text sits in the left 55% and the right 45% is empty above the three-column row.
    - **Fix:** make `.head` a two-column grid at ≥900px: `#principal .head { display:grid; grid-template-columns: 1.1fr .9fr; gap: var(--s6); align-items:end; }`. Put the kicker+h2 in column 1 and the paragraph in column 2.
    - Or narrow the section's `.wrap` to 860px.

16. **The nav differs page to page.**
    - The homepage has no Course link (it is only in the footer). `/course` drops "Where we work". `/tuesday-test` has only logo + Print.
    - **Fix:** use one primary nav everywhere: *What we install · How it works · Course · Newsletter* + *Book a call*. Use `/#…` hrefs off-home.
    - `/tuesday-test` may keep its stripped bar, but should show the logo at 34px and a "Book a call" ghost button beside "Print this page".

17. **The `/course` hero lede runs 5 lines at ~21px,** heavier than the homepage's 3-line sub. Fix: cap it at `max-width: 34em` and cut it to two sentences (copy reviewer's call). Visually, `font-size: clamp(17px,1.4vw,19px)`.

18. **The calendar fallback line under the frame** ("Calendar not loading? Open it in a new tab, or email …") is centred under a right-column box at 14px. It reads as an error message. Fix: move it under the left facts table as "Prefer email? kenneth@…", in `color: var(--paper-faint)`.

19. **`/tuesday-test` print: the "Go through it with me" box prints `auctussystemsops.com/tuesday-test`,** which is the page they are already holding.
    - **Fix:** change `.print-url` text to `auctussystemsops.com/book`. The `/book` rewrite already exists.

---

## P2: polish

20. **The hero glow sits top-right** while the type is left-aligned, so it frames empty space. Move the radial centre to about `70% 30%`, shrink the radius about 25%, and drop opacity to `.18`. It should then read as a light source behind the headline, not a vignette.

21. **The primary CTA "→" glyph sits low** relative to the label baseline (Instrument Sans plus an arrow glyph). Fix: `.cta .arrow { transform: translateY(-1px); }`, or drop the arrow. Apple CTAs use "›" or nothing.

22. **The three "What we install" cards repeat the identical radius, border and padding** used by the Where-we-work panel and the course module cards: the SaaS-card kit. Fix: drop the card borders on this one section, using open columns separated by `border-left: 1px solid var(--rule)` like the steps row and the "Who you'll talk to" trio. The page then has one card language (Where-we-work and course modules) and one column language.

23. **The curriculum grid on `/course`:** modules 6 and 7 have two lessons and sit beside three-lesson cards, so the 2×4 grid has ragged bottoms. Fix: `.modules { align-items: start; }`, or `grid-auto-rows: 1fr` with the lesson list `margin-top:auto`.

24. **The "Lessons arriving weekly · Modules 1 and 2 first" pill** is mono in a bordered pill, which reads as a status badge. Fix: plain Instrument Sans 14px in `--paper-dim` with the green dot. Drop the border.

25. **Where-we-work chips:** the green-outlined chips (New York / New Jersey / Connecticut) and the white chips (Remote / All 50 states) use mono. Switch to Instrument Sans 13px, sentence case. Keep the colour logic: green = primary market.

26. **Newsletter issue rows (homepage):** the trailing "→" is top-aligned with the title while the meta column is bottom-weighted. Fix: `.issues a { align-items: start; }` on all three columns, and give the arrow `margin-top: 6px`.

27. **The FAQ list is capped at 860px and left-aligned,** leaving 420px of dead Ink on the right at 1440. Make it a two-column section (heading left at 4/12, list right at 8/12), the same grid as fix 15.

28. **The footer meta line is mono uppercase-ish** ("© 2026 Auctus Systems & Ops · auctussystemsops.com"). Switch to Instrument Sans 13px `--paper-faint`.

29. **Newsletter hub hero image** (Jersey City skyline, monochrome): it is the only photography on an otherwise type-only brand. That is fine for the editorial edition, but give it the homepage's top rule and a 1px Ink inset at the seam with the hero (`border-top:1px solid var(--rule)`), so it sits as a plate, not a background.

30. **The scroll-progress hairline** under the nav (green, 2px) is barely visible at 1440 because it starts at 0 width on a dark ground. Fine as is. Just confirm it is `transform: scaleX` driven (not width) and disabled under reduced motion. Reduced-motion is present on all three pages: 4 rules on `/`, 1 each on `/course` and `/tuesday-test`.

31. **`/tuesday-test` screen:** the fill-in table on Ink is 10 empty rows of dark cells. Give rows `height: 44px` and lighten the rules to `rgba(236,231,218,.14)`, so the grid reads as paper, not a loading skeleton.

---

## The 5 changes that most move it toward masterpiece

1. **One brand across every page.** Rebuild the newsletter nav and CTA in `build.py` to the homepage system, fix the duplicate "How it works" today (it ships Tuesday), add `--site`, and regenerate into the branch (P0 1-3).
2. **Spend the green italic once.** Hero, The Bottleneck wordmark and the closing band only. Strip it from the other 6+ headings, and turn the mono uppercase kickers into quiet sentence-case labels (6, 13).
3. **Replace the empty calendar box** with a designed Friday/Saturday slot facade that collapses until the widget loads (4, 18).
4. **Tighten the rhythm:** about a third less vertical padding, balanced headings with no orphans ("first.", "each / agreed"), the two-beat hero kept on mobile, and two-column layouts for "Who you'll talk to" and the FAQ, so no section is half empty (7, 10, 11, 14, 15, 27).
5. **Make the small things legible:** logo at 34px, step values in serif not mono, and the print-invisible questions column fixed (5, 8, 9).
