# Masterpiece pass: technical review (a11y, performance, SEO, correctness), 2026-10-18

**Scope.** Branch `feat/grey-blue-landing` (worktree `C:/Users/lionelke/Downloads/auctus-site-preview`, HEAD 88656f6). Pages reviewed: `/`, `/course/`, `/tuesday-test/`, `/newsletter/`, plus `article.css`, `vercel.json`, `sitemap.xml` and `robots.txt`.

**Method.** Static analysis plus a curl crawl of `:4100`. No browser was used (RAM). Findings only; nothing was edited.

**Headline.** The base is solid:
- One h1 per page, `lang="en"`, skip link on the main pages, focus-visible styles.
- Every interactive target is at least 44px. Reduced motion is honoured.
- The Calendly embed is lazy-loaded behind an IntersectionObserver, and its frame has reserved height (720/1040px), so it causes no layout shift.
- The JSON-LD on `/` and `/course` parses, and the `/#org`, `/#kenneth` and `/#site` ids are intact.
- Every internal link returns 200, and no link points at a noindex preview.
- The starter zip holds 25 files and no `.env`.
- No gmail address. `kenneth@` is the only email on any page.

**Most of what's left is not a code defect:**
- the booking target (P0);
- one newsletter hub generated before 10-17 (P1);
- polish (P2).

## P0

**P0-1. Every booking CTA points at the wrong Calendly event.**
- The target is `https://calendly.com/kenneth-lionel73/strategy-call`. CRO and Buyer confirmed that page is titled "Consulting Appointment", not the free 20-minute call, and it carries Kenneth's personal handle.
- It appears in `/` (3, including the inline widget's `data-url`), `/course` (2), `/tuesday-test` (1) and the generated `/newsletter` pages (2 each).
- Fix, after Kenneth creates the free-call event:
  1. Change `BOOK_BASE` in `JARVIS/bin/auctus/booking.py` (the single source; build.py, the leak calculator and the site patch all read it).
  2. Replace the slug in the three hand-kept pages; the site has no build step. Keep each link's `utm_*`.
  3. Rerun `bin/newsletter/build.py` (never `--preview-links`).
  4. Run `python os/auctus/inbound/inbound.py queued`. Every queued post goes BLOCKED until its link is regenerated.

  This is the one change that decides whether a click becomes a booking.

## P1

**P1-1. `/newsletter` hub (and the issue pages) still show "$2,499" and the old nav.**
- The branch copy of `newsletter/index.html` reads "…one week, fixed fee, $2,499, credited against the build…" and still has the "Pricing → /#pricing" nav link.
- `build.py` was fixed on 10-17 ("scoped and priced on the call", "How it works → /#how"). The generated pages simply haven't been rebuilt.
- Fix: right after the branch is merged to `main`, run `python bin/newsletter/build.py` against the site repo (no `--preview-links`) and push. Otherwise the hub shows a price until Tuesday's 06:45 ship.
- Don't hand-edit `newsletter/*.html`; build.py overwrites it.

**P1-2. `/tuesday-test` has no skip link, nav or footer landmark.**
- The only landmark is `<main>`. The top `.bar` holds Home and Print, but it isn't a `<nav>` or `<header>`.
- Fix: wrap `.bar` in `<header>` with `<nav aria-label="Page">` inside. Add `<a class="skip-link" href="#main">Skip to the worksheet</a>`, styled like the homepage's. Add a one-line `<footer>` with the email and the Course and Newsletter links, so a worksheet reader has a way back into the site.

**P1-3. The newsletter hub has no `<main>` landmark.** `id="main"` sits on a non-landmark element (skip link → `#main` works, but no landmark is exposed). Fix it in `build.py`'s page template: render that container as `<main id="main">`. That way it fixes all 13 generated pages at once.

## P2

**P2-1. Meta descriptions run past ~155 chars and get truncated in results.** Replacements (≤155):
- `/` (192 chars): "AI workflows and proprietary software that cut cost and time and grow the top line. Tri-State first, nationwide. Book a free 20-minute call."
- `/course` (194): "A free course for owners: one folder that Claude Code, Codex and Gemini all work in. Lead triage, follow-ups, weekly numbers. Drafted, never sent."
- `/tuesday-test` (169): "A one-page exercise before you buy any AI tool: write one workday as steps, find the ones nobody decides on, and time them. Free and printable."

**P2-2. Social cards on `/course` and `/tuesday-test` are thin.**
- Both are missing `twitter:title`, `twitter:description`, `twitter:image`, `og:image:width/height` and `og:image:alt`; `/` is missing `og:image:alt` too.
- Both reuse the homepage `og-image.png`.
- Fix: add the missing tags (copy `/`'s set). Ideally make two 1200×630 cards in the same Ink/Signal Green style ("The Operator's Stack — free course", "The Tuesday Test"), since these are the two URLs that get pasted into LinkedIn DMs this week.

**P2-3. `/tuesday-test` step headings read run-together to screen readers.**
- `<h2><span class="n">STEP 1</span>Write last Tuesday down</h2>` is announced as "STEP 1Write…".
- Fix: `<span class="n">Step 1</span><span class="sr-only">: </span>Write…`. Or render the label in CSS (`.n::after{content:""}`) with a real space in the text.

**P2-4. Font payload is wider than used.**
- Every page requests Fraunces roman and italic at `wght 400..600` plus the SOFT axis, but the page CSS uses only weights 400 and 500.
- Fix: `Fraunces:ital,opsz,wght,SOFT@0,9..144,400..500,50;1,9..144,400..500,50`. This trims the font transfer with no visual change.
- Keep `display=swap` and the existing preconnects (both are present).

**P2-5. `article.css` uses `font-weight: 600` on Instrument Sans (`.cta` and others), but the newsletter pages load only 400/500.** The browser fakes the bold. Fix: use 500, or add `600` to the newsletter font URL in `build.py`.

**P2-6. Small mono labels.**
- `/tuesday-test` table headers use 11px uppercase mono at `--type-faint`. Contrast passes (5.39 on Ink), but the size is small for a printed worksheet.
- `article.css` `.eyebrow`/`.label` are also 11px.
- Fix: 12px minimum, with letter-spacing ≤ .12em.

**P2-7. `/course` Course JSON-LD.** It parses, with `isAccessibleForFree: true` and the provider pointing at `/#org`. Course-info rich results also want `hasCourseInstance` (`courseMode: "online"`, `courseWorkload`) and an `offers` with `price: 0`. These are optional; add them to qualify for the rich result.

**P2-8. Homepage inline JS is about 8.7 KB**: attribution, lazy Calendly, nav theme and reveals. That's fine, and it isn't render-blocking (it runs at the end of body). No action; just note it before anything else gets added inline.

## Verified OK (no action)

- **Contrast.** Every token pair used passes AA:
  - lowest body pair: `--type-faint` on `--panel-2` = 4.73;
  - Ledger on Paper = 5.06;
  - Signal Green on Ink = 7.12;
  - white on `--green-deep` (newsletter `.cta`) ≈ 5.4.
- **Targets.** `.cta` 48, nav/footer links 44, FAQ `summary` 48, `/tuesday-test` buttons 44.
- **CLS.** The `.issues` list has reserved `min-height: 420px`, and the Calendly frame reserves 720/1040px.
- **Attribution.** `/` carries `utm_*` and `?via=` into Calendly through an allow-list. `/tuesday-test` and `/course` copy `utm_*` onto `a[data-book]` (2 and 3 links), with values regex-checked.
- **URLs and indexing:**
  - `vercel.json` redirects `/overview` and `/overview.html` to `/`.
  - The sitemap has 14 URLs, including `/course` and `/tuesday-test`.
  - `robots.txt` allows everything and points at the sitemap.
  - Canonicals are per page and slashless, which matches `trailingSlash: false`; prod serves folder pages slashless (live `/newsletter` returns 200).
- **Content checks:**
  - The homepage newsletter list links only issues whose pages are `index, follow` (07, 06, 05). Issues 08 and 11 are still `noindex` and unlinked.
  - Forbidden terms in visible text: 0 "website", 0 "automation agency", 0 "2,499" on `/`, `/course` and `/tuesday-test`. The one "$" on `/` is the FBI's "$275.1 million" in an issue summary, which is correct.
  - `/tuesday-test`'s print button is a real `<button type="button">`.

## Top 5 technical fixes

1. **P0-1:** point every CTA at the real free-call event, through `booking.py` → three pages → `build.py` → regenerate queue links.
2. **P1-1:** rebuild the newsletter pages right after the merge, so no public page shows "$2,499" or "Pricing".
3. **P1-2:** give `/tuesday-test` a skip link, a header/nav and a footer.
4. **P1-3 plus P2-5,** both in the `build.py` template: a `<main>` landmark, and no faux-bold 600.
5. **P2-1 + P2-2:** tighten the three meta descriptions, and give `/course` and `/tuesday-test` full social-card tags and their own 1200×630 images.
