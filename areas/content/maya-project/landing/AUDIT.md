# celebratemayaproject.org — measured audit

**Run 2026-09-16 against the live site** (headless Chromium, cold cache, desktop viewport).
Every number below was measured, not estimated. Re-run with `build/prep_assets.py`'s sibling
method: navigate, then read `performance.getEntriesByType('resource')`.

---

## 1. The finding that outranks everything else

**The event is in 23 days and the website does not mention it.**

| Check | Result |
|---|---|
| "Du Bois" appears anywhere on the homepage | **No** |
| "October" appears anywhere on the homepage | **No** |
| Homepage "Upcoming Events" section | *"Stay Tuned for more Information"* |
| Homepage lead story | *"We're Welcoming in this New Year with Hope"* |
| Homepage featured events | 2026 Spirit of Maya Awards (**April 16**), *Life Doesn't Frighten Me* (**April 11–12**) |
| `/events/` page | Lists **April 2025** dates under a heading that reads **"April 2024"**; May, June, July all say "TBD" |
| Footer copyright | **© 2025** |

The homepage is roughly five months stale and the events page is roughly seventeen months
stale. Posting for this event started **Monday, September 14** — two days ago — across
Instagram, Facebook and LinkedIn, and runs through the day of. Every one of those posts
sends people to Eventbrite. Anyone who instead does the obvious thing and visits
celebratemayaproject.org lands on a page advertising a birthday party that happened in
April.

---

## 2. Nothing on this site can be shared

The site has **no Open Graph tags, no Twitter card tags, and no meta description.**
Measured: `og:*` count = 0, `meta[name=description]` = missing.

This is the highest-leverage technical defect, because of the timing. When anyone pastes
a celebratemayaproject.org link into Facebook, LinkedIn, iMessage, WhatsApp or Slack, it
renders as a bare blue URL — no image, no headline, no context. During a five-post
campaign, that is the difference between a link people click and a link people scroll past.

There is also **no JSON-LD structured data** anywhere on the site. Google therefore cannot
place this event in search results, in the event pack, or in "things to do near me" — for
a free public event in a mid-size city, that is a meaningful share of the potential
audience, and it costs nothing to fix.

---

## 3. Performance — measured

| Page | Weight | Requests | Load | Notes |
|---|---|---|---|---|
| Homepage | **4,684 KB** | 137 | **15.5 s** | DOMContentLoaded 14.9 s |
| **/donate/** | **12,578 KB** | — | 5.0 s | This is the page that takes money |
| /events/ | 1,947 KB | — | 4.0 s | Also redirects: `/events/` → `/celebrate-maya-project/events/` |

Server TTFB is **1.99 s** before a single byte of content renders. The homepage loads
**70 script tags and 43 stylesheets**.

**Where the homepage weight actually is:**

| Asset | Size | Verdict |
|---|---|---|
| `CMP_Web_Banner-scaled.png` | **2,563 KB** | One banner. As a PNG. Should be WebP at ~150 KB — a **94% cut** on its own |
| `block-editor.min.js` + `components.min.js` + `core-data.min.js` + `blocks.min.js` | **~900 KB** | **The WordPress block editor is being served to public visitors.** Admin-only code. Pure waste |
| 5 separate icon fonts (`theme-icons`, `eicons`, `fa-brands`, `fa-solid`, `icomoon`) | **462 KB** | Five icon sets for a site that uses a handful of icons |

Those three lines are ~3.9 MB of the 4.7 MB. Fixing only them takes the homepage to
roughly **800 KB without touching the design.**

Stack detected: WordPress 7.1 · Elementor + Pro Elements · theme `caridad` · GiveWP ·
Contact Form 7 · Simple Banner · WP Smush. Note that **GiveWP is installed but not running
a donation form on the donate page** — it is loading its CSS and JS on every page anyway.

---

## 4. Accessibility

**8 of 8 images on the homepage have no alt text.** Zero. For an organization whose stated
mission is literacy and the humanities, and whose namesake was a writer, this is the one
finding worth fixing on principle as much as on compliance.

Also measured:
- **No `<h1>` on the homepage.** The first heading is an `<h3>`, followed by an `<h2>`.
  Screen-reader users get no document title and search engines get no primary topic signal.
- 5 of 8 images are still base64 SVG placeholders at load — a lazy-loader that never swaps
  in the real file.
- 0 images use native `loading="lazy"`.
- 21 of 124 tap targets on the events page are under 44 px.

---

## 5. The donate page buries the ask

The page offers **PayPal, GoFundMe, and Cash App** as three equal plain-text links. There
is no suggested amount, no default, no recommended option, and no form — just three logos
and a choice.

Three equivalent options with no default is the classic way to lose a donation: the visitor
has to make a decision you could have made for them. Kenneth's instruction — Givebutter
primary, PayPal as backup — is the correct fix, and it also means **demoting GoFundMe and
Cash App** rather than adding a fourth option beside them.

The page also still reads *"We're raising $600,000 through **2025**"*. It is September 2026.
The campaign's own stated deadline has passed in the copy.

---

## 6. What was built

`dubois-landing.html` — a complete, self-contained event landing page.

| | Live homepage | This page |
|---|---|---|
| Page weight | 4,684 KB | **708 KB** (every image inlined, zero external image requests) |
| Requests for images | — | **0** |
| Images missing alt text | 8 of 8 | **0 of 9** |
| `<h1>` | none | one, correct |
| Heading order | H3 → H2 (broken) | H1 H2 H2 H3 H3 H2 H2 H3 H3 H3 (valid, no skips) |
| Open Graph tags | 0 | full set + a rendered 1200×630 card |
| Structured data | none | `ScreeningEvent` with venue, performers, offer, capacity |
| WCAG AA contrast failures | — | **0** (measured; lowest ratio 4.63:1) |
| Horizontal scroll at 390 px | — | none |

Design notes, briefly: the palette is not Apple's — it is the warm paper stock already
running across the five social posts for this event, plus the exact purple lifted from the
CMP masthead vector (`#754db5`, darkened to `#6A43A8` so it clears AA on paper). One accent.
The film's key art is shown whole and uncropped as an object, never overprinted — the same
rule the post creative follows, and the one thing a distributor actually objects to.

Two build details worth recording:

- **The two headshots did not pair.** Rita's is a 3/4 portrait against a light grey room;
  Wade's PNG is RGBA but its alpha was flattened onto a **solid black field** before it was
  saved, and the light area at his lower left is his sweater, not background. They were
  reconciled by finding Wade's black field *by connectivity* — flood-fill inward from the
  border — rather than by brightness, which also selects his scarf and the shadow under his
  jaw. That field was then replaced with the tone sampled from Rita's own wall, and both were
  graded to mono to match the film's black-and-white art. `build/prep_portraits.py`.
- **The reveal-on-scroll animation is inverted from the usual pattern.** The hidden state is
  scoped to a class JS adds only after confirming IntersectionObserver exists. Hiding by
  default and revealing with JS is more common and is wrong here: any failure leaves a blank
  page on a nonprofit's event listing. Worst case here is "no animation", never "no content".
  A 2.5 s failsafe timer is the second belt.

---

## 7. Ranked recommendations

**Before October 9 — these affect this event**

1. Publish the landing page and **link it from the homepage hero**. The homepage is the
   single stale surface doing the most damage.
2. Add the Open Graph tags and the OG card (`dubois-og.jpg`, built and included). Do this
   before the next scheduled post goes out.
3. Add the `ScreeningEvent` JSON-LD. Free search visibility for a free public event.
4. Replace the homepage "Upcoming Events → Stay Tuned" block with this event.
5. Fix the Eventbrite listing title — it reads *"A Rebel with a Cause"*; the film has no
   article. This was already flagged in the 09-11 client note and is still open.

**Cheap, large, and not event-specific**

6. Stop serving the block editor to visitors (~900 KB), convert the 2.5 MB PNG banner to
   WebP (~2.4 MB), and drop unused icon fonts (~460 KB). Roughly **83% off the homepage**
   with no redesign.
7. Add alt text to all eight homepage images and give the page a real `<h1>`.
8. Rebuild the donate page around one primary action with suggested amounts, and correct
   the "through 2025" campaign copy.
9. Update the events page — it is showing 2025 dates under a 2024 heading.
