# Masterpiece pass: changelog (2026-10-18)

Builder fork, working from the three reviews in this folder. Site branch `feat/grey-blue-landing` (worktree `C:/Users/lionelke/Downloads/auctus-site-preview`). It went from `88656f6` to `d98cf4e` and is not pushed. The main checkout `Auctus Website New` is untouched; it is still on `main` at `18aa6d4` and clean.

## Commits

| Commit | Stage |
|---|---|
| `1b434c7` | 1/4 Newsletter pages on the homepage system (`article.css` + pages regenerated from `bin/newsletter/build.py --site`) |
| `4c4a1af` | 2/4 Homepage copy and visual pass |
| `6406d22` | 3/4 `/course` and `/tuesday-test` |
| `247f44e` | 4/4 Homepage copy to slop 0.0 |
| `d98cf4e` | No layout shift on font swap (fallback face, `ch` → `em`) |

**JARVIS side** (not committed by the builder; the auto-commit hook picks it up): `bin/newsletter/build.py`.

- **New option:** a `--site PATH` argument. The default is still the main checkout, so `ship-tuesday.ps1` behaves exactly as before.
- **Markup:**
  - The nav and footer now match the homepage's links and order.
  - A Course link appears only when the site being built contains `/course/index.html`. On `main`, Tuesday's ship therefore renders no Course link and nothing 404s.
  - There is a `<main id="main">` landmark.
- **Fonts:** Fraunces is requested at weights 400–500 only.
- **Hub copy:** the em-dash density is gone, and so is the "no lead magnets" line.
- **Photo credits:** they no longer use em dashes.

## Before → after

Numbers come from `os/auctus/site/learn` (v4-no-price `f0a1cd8` → v5-masterpiece `d98cf4e`) and from this pass's checks.

| Metric | Before | After |
|---|---|---|
| Slop `/` | 45.0 [slop] | **0.0** |
| Slop `/course` · `/tuesday-test` | 0.0 · 0.0 | 0.0 · 0.0 |
| Slop `/newsletter/` | 58.6 [slop] | **0.0** |
| Visible "Pricing" link or price on branch pages | newsletter pages: yes | **none** |
| Duplicate "How it works" (live Tuesday) | yes | **fixed** |
| Mobile CLS | 0.0035–0.0042 (v2/v3), 0.0465 mid-pass | **0.0007** |
| Homepage height, desktop / mobile | 8,487 / 11,655 px | **7,713 / 10,576 px** |
| Green-italic headings, `/` | 8 | **3** (hero, The Bottleneck, close) |
| Horizontal overflow (5 pages × 2 widths) | 0 | 0 |
| Console errors (excluding Vercel analytics 404) | 0 | 0 |
| Internal links on 5 pages | all 200 | **15/15 200** |
| Lowest text contrast | 4.73 | 4.73 (AA ≥ 4.5; cream-faint on the calendar frame) |
| CTAs under 44px | 0 | 0 |
| Meta descriptions over 155 chars | 3 | **0** |
| `/course` and `/tuesday-test` Twitter + OG image tags | partial | **complete** |

## Review findings: done or skipped

### Visual (`review-visual.md`)

| # | Finding | Status |
|---|---|---|
| 1 | Newsletter pages off-brand, "Pricing" | **Done.** build.py nav/footer + `article.css` (56px bar, 34px logo, Signal Green CTA, weight 500, pill rules removed); regenerated into the branch |
| 2 | Duplicate "How it works" | **Done** (TORQUE, before the builder) |
| 3 | build.py can't build into the branch | **Done** (`--site`) |
| 4 | 720px empty calendar box | **Done.** Fri/Sat slot facade; collapses to the widget when Calendly's iframe exists (MutationObserver adds `.loaded`) |
| 5 | Print: questions column invisible | **Done** |
| 6 | Green italic everywhere | **Done.** `/`: hero, The Bottleneck, close. `/course`: "Stack." `/tuesday-test`: "Test." |
| 7 | Mobile hero merges sentences | **Done** (`em` display:block) |
| 8 | Logo illegible | **Done.** 34px desktop, 30px mobile, 36px footer, on all pages |
| 9 | Mono step values | **Done** (serif) |
| 10–11 | Headline breaks | **Done** (em dropped, wider head, balance + em cap on the close) |
| 12 | "NY · NJ · / CT" | **Done.** "Tri-State / In person here. Remote elsewhere." |
| 13 | Mono uppercase kickers | **Done.** Sentence-case Instrument Sans; FAQ/Book/Twenty-minutes kickers deleted; mono kept for the hero line and data |
| 14 | Too airy | **Done.** Section padding clamp(88–120px), mobile 64px |
| 15 | "Who" left-heavy | **Done** (two-column head) |
| 16 | Nav differs per page | **Done.** What we install · How it works · Course · Newsletter + Book a call everywhere; `/tuesday-test` gets Print + Book a call |
| 17 | `/course` lede heavy | **Done** (34em cap, shorter) |
| 18 | Calendar fallback line reads as an error | **Done.** Now "Prefer email?" under the facts table |
| 19 | Print shows own URL | **Done** (prints auctussystemsops.com/book) |
| 20 | Hero glow position | **Done** |
| 21 | CTA arrow low | **Done** (CSS-drawn, -1px) |
| 22 | Card kit repeated | **Done.** "What we install" is open columns with a hover hairline |
| 23 | Ragged module grid | **Done** (align-items: start) |
| 24 | Status pill | **Done** (plain sans + dot) |
| 25 | Chips mono | **Done** |
| 26 | Issue-row arrow alignment | **Done** |
| 27 | FAQ dead space | **Done** (4/8 grid) |
| 28 | Footer meta mono | **Done** on all pages + newsletter |
| 29 | Hub hero photo seam | **Skipped.** The rule already exists in `article.css .hero` (border-bottom); judged fine in the after-shots |
| 30 | Progress hairline | Verified scaleX + reduced-motion; no change |
| 31 | Sheet rows read as skeleton | **Done** (lighter rules) |

### Copy (`review-copy.md`)

- **Done:** edits #1–#11 and #13–#18; #12 via CSS arrows.
- **Done: all five honesty items**, with one caveat. The 50% line stays, and it is counted; it comes off once the third client uses it.
- **Done:** voice is first person across `/`.
- **Extra:** five more tricolons trimmed on `/` to reach 0.0.

### Tech (`review-tech.md`)

| Finding | Status |
|---|---|
| P0-1 booking target | **Not done; Kenneth's step.** Needs the free-call Calendly event first. Then: `booking.py BOOK_BASE`, the three hand-kept pages, rerun build.py, regenerate queue links |
| P1-1 newsletter price/nav | **Done on the branch.** It regenerates on `main` at Tuesday's ship |
| P1-2 `/tuesday-test` landmarks | **Done** |
| P1-3 `<main>` | **Done** |
| P2-1 meta lengths | **Done** |
| P2-2 social tags | **Done** (dedicated 1200×630 cards not made: no image pipeline in scope) |
| P2-3 step headings for screen readers | **Done** |
| P2-4 Fraunces axis | **Done** |
| P2-5 faux 600 | **Done** |
| P2-6 11px labels | **Done** (12px; SVG figure ticks left as canvas-measured) |
| P2-7 Course JSON-LD | **Done** (offers Free + CourseInstance online, `PT3H17M` = sum of the 22 lesson length targets) |

## Not done, and why

- **Booking link (P0-1).** It needs Kenneth's new Calendly event. Every CTA still opens "Consulting Appointment".
- **Dedicated OG images** for `/course` and `/tuesday-test`. They need an image build; the house card is used for now.
- **LCP, mobile:** 640ms against 332ms for v3. It's noisy on this box, under load with four seats open, and the hero LCP element is text. Re-measure off-peak before acting.
- **`versions.jsonl`** holds two `v5-masterpiece` rows (`247f44e`, then `d98cf4e`). The compare report uses `d98cf4e`.

## Screenshots

`os/auctus/site/masterpiece/shots/after-*.png` (1440 and 390 full pages for `/`, `/course/`, `/tuesday-test/`, `/newsletter/`, `/newsletter/the-275-million`), plus `after-tuesday-test-print.png`, `after-tuesday-test.pdf` and the fold crops. The before shots sit beside them.

## v6: cream rhythm + promo bar to carousel rules (2026-10-18, site commit 6a4e63b)

Kenneth: "I like the cream page on the bottom, add more of it on the landing page so there is more life to the pages... use taste skill and other skills and use the new ui/ux libraries."

**Skills used:**
- `frontend-design`: the taste skill. No skill is literally named "taste". It drove the hero label and promo template-tell fixes.
- `apple-design-web`: light/dark chapters, not stripes, and the nav stays dark chrome.
- `apple-design-foundations`: semantic tokens, and "elevated = lighter" for the raised Paper card.
- `ui-libraries`:
  - `patterns/carousel.md` auto-rotation rules: Stop/Start first tab stop, focus stops it for good, interval = max(5000, words/3*1000+2000) ms.
  - Rule 3: 48px hit areas.
  - `systems/accessibility.md`: WCAG 2.2.2.

**Chapters:**

| Chapter | Ground | Why |
|---|---|---|
| Hero | Ink | The opening moment |
| What I install (+ operator stance) | Paper | The product in daylight, right after the dark hero |
| How it works | Ink | The green step numerals need the dark |
| Where I work | Paper | A short light breath; the region card becomes raised paper |
| Newsletter, booking, who you'll talk to | Ink | The act chapter; the booking band had to stay Ink |
| FAQ + close | Paper | Kenneth's favourite; the FAQ joins the cream close as one long light finish, with a hairline between |

The footer stays Ink.

**How:** `section.paper` remaps the semantic tokens (`--canvas`, `--panel`, `--type*`, `--rule`, `--green`/`--signal`/`--link` → Ledger). Components inside adapt without per-component rules. Paper CTAs are Ink fill with Paper text; hover is Ledger with white.

**Contrast:**

| Text on | Ratio |
|---|---|
| Type on Paper | 15.76 |
| Dim on Paper | 9.19 |
| Faint on Paper | 5.57 |
| Ledger on Paper | 5.06 |
| Ledger on the raised card | 5.49 |

In the browser, every Paper text node measured ≥ 5.06, with 0 fails. The page-wide minimum is still 4.73, on an Ink band, unchanged from v5.

**Promo bar:**
- 48×48 targets.
- Stop/Start is the first tab stop.
- Focus stops rotation for good.
- 7 s per slide.
- Sentence-case "Free" tag; appended arrows removed.

Browser check (Chromium, `v6_verify.py`): rotates; hover pauses; focus stops it for good; Next advances; dismiss hides and persists across reload; reduced motion never auto-rotates. 0 overflow at 1440 and 390; console clean.

**Learning layer (v5 → v6):**

| Metric | v5 | v6 |
|---|---|---|
| Slop | 0 | 0 |
| Outcome share | 0.672 | 0.678 |
| Contrast fails | 0 | 0 |
| CTAs under 44px | 0 | 0 |
| HTML bytes | 60,448 | 71,149 |
| CLS mobile (noisy) | 0.0007 | 0.0037 |

"First body CTA 0px" is an artifact: the scorer counts the promo bar's links as body CTAs.

**Not changed:**
- `/course` and `/tuesday-test`: the Paper treatment doesn't obviously belong there yet. The worksheet already prints on paper.
- No conversion data exists for any version.

**Shots:** `shots/v6-home-1440(.png|-fold.png)`, `v6-home-390*`, `v6-promo-390.png`.
