# Full site rebuild — content decisions and open questions

Twenty-one pages — eleven site pages plus ten rebuilt news posts (added 2026-09-17, §8) —
built from the organisation's own copy, captured verbatim by
`build/crawl.py` into `build/crawl/*.md`. Nothing here is a model's paraphrase of what the
Project says about itself.

Rebuild: `py -3.14 build/crawl.py` → `build/prep_site_images.py` → `build/pages2.py`
(which now also runs `build/posts.py`).

**Review preview (all 21 pages, navigable):** https://claude.ai/artifact/7Q8tz85AHjeDj6pfM5Surm  
Private until shared from the artifact's share menu. Every give button on it points at the
Project's own live PayPal / GoFundMe / Cash App; the Givebutter button is still the sentinel.

| Page | Replaces | Note |
|---|---|---|
| `index.html` | `/` | Du Bois screening leads; April 2026 events moved to past |
| `dubois.html` | *new* | The event page, now on the shared layout |
| `events.html` | `/celebrate-maya-project/events/` | Upcoming vs. past, dates corrected |
| `about.html` | `/about-us/` | Full history, both boards, founder bio |
| `campaign.html` | `/capitalcampaign/` | Campaign detail + the chair's letter, dated |
| `donate.html` | `/donate/` | Rebuilt around one primary action |
| `news.html` | `/news-page/` | 14 posts as cards |
| `partners.html` | `/our-partners-and-sponsors/` | All 66 partners |
| `photos.html` | `/our-photos/` | Real photos; the live gallery renders nothing |
| `contact.html` | `/contact-us/` + `/volunteer/` | Merged; see below |
| `privacy.html` | `/terms-of-site/` | Rewritten; see below |
| `post-*.html` ×10 | the ten `/YYYY/MM/DD/` posts | Full text, added 2026-09-17; see §8 |

---

## 1. Two pages on the live site are unedited theme demo text

This is the most serious thing found, and it is not a design problem.

**`/volunteer/`** is the `caridad` WordPress theme's sample content, published as if it were
the Project's own. It currently tells visitors to:

> "contact **CUPS** to find out how you can help build resilience in **Calgary**"
> "We partner with a number of organizations in **North Texas**"
> "Register as a volunteer by completing the **Charityfy** Volunteer Application"
> "Submit your application along with **a scanned copy of your photo ID** to **caridad@caridad.com**"
> "obtain a police information check from the **Calgary Police Service**"

That last pair matters beyond embarrassment: the page instructs volunteers to email a scanned
government photo ID to a domain the Project does not own or control. Anyone who followed that
instruction sent identity documents to a third party. **This should come down today**,
independently of anything else in this rebuild.

**`/terms-of-site/`** is the same template's sample privacy text — "how **Charity** collects,
uses and stores your personal data", with complaints directed to **charity@email.com**.

What was done: `/volunteer/` is replaced by a real *Get involved* section on `contact.html`
that routes to the Project's own address. `/terms-of-site/` is replaced by `privacy.html`,
written to describe what this organisation actually does — newsletter email, donations through
named processors, no selling of data, how to unsubscribe, and an explicit "never email us a
photo ID or card number". **It is plain-language, not legal advice, and it says on the page
that counsel should review it before it is relied on.**

---

## 2. Contradictions in the source copy — flagged, not silently fixed

| Item | Live site says | What was published | Needs a ruling |
|---|---|---|---|
| **PO Box** | Capital campaign page: **241972**. Donate and Contact pages: **241792** | 241792 (two of three agree) | **Yes — this is a cheque address.** Two digits are transposed on one of them |
| Campaign deadline | "raising $600,000 **through 2025**" (both pages) | "$600,000", deadline dropped | Yes — what is the current target date? |
| Building size | Campaign: "2,500-plus". Donate: "2,700" | "2,500-plus square feet" | Minor |
| Chair's letter | "**Two months ago**, the Project embarked…" | Quoted and dated "June 2022" | No — but if she wants a current letter, that is a rewrite |
| Director's name | Campaign page: "Rita Coburn **Whack**" | "Rita Coburn" | No — same person, current name |
| Source typos | "ofour own", "ceriﬁed", "edcuate", "coversations", "conciousness" | Corrected | No — paste artifacts |

Nothing was invented to paper over a gap. Where a fact was missing, the sentence was dropped
rather than filled in.

---

## 3. Events: past is labelled past

Per instruction, the April 2026 events were kept but reframed. The live homepage still
advertises the **April 16** awards luncheon and the **April 11–12** play as if upcoming; both
are five months gone. They now sit under **Recently** with a "Past" badge, alongside the 2025
events recovered from the old events page — which, note, listed **April 2025** dates under a
heading that read **"April 2024"**, with May, June and July as "TBD".

`events.html` has exactly one upcoming item: the October 9 screening.

---

## 4. Donate page

Rebuilt around a single primary action, as instructed: **Givebutter primary, PayPal backup.**
GoFundMe and Cash App are both still reachable, demoted to an "Other ways to give" block with
cheque and phone. The live page presents PayPal, GoFundMe and Cash App as three equal
plain-text links with no amounts and no default — three equivalent choices and no
recommendation is how a donation gets lost.

Suggested amounts are $50 / $100 / $250 / $500 with $100 preselected. Note that **$100 is
already this organisation's established price point** — the 2025 "Still We Rise" luncheon
tickets were $100 each, sold through PayPal — so both the reception minimum and this default
sit on ground their audience already knows.

**Still blocked:** the Givebutter campaign URL. Every give button carries the sentinel
`https://givebutter.com/YOUR-CAMPAIGN`, and `site.js` checks for that string and degrades to a
plain link rather than constructing a broken `?amount=` deep link. One line in
`build/gen_site.py`.

---

## 5. Measured result

| | Live site | Rebuild |
|---|---|---|
| Homepage weight | 4,684 KB | **~600 KB** first load, ~140 KB thereafter (shared CSS/JS cached) |
| Homepage load | 15.5 s | — |
| Donate page weight | 12,578 KB | ~250 KB |
| Stylesheets / scripts | 43 / 70 | **1 / 1** |
| Images missing alt text | 8 of 8 on the homepage | **0 of 67 across 21 pages** |
| Pages with an `<h1>` | homepage has none | **21 of 21, exactly one each** |
| Heading-order skips | H3 → H2 on the homepage | **0** |
| Open Graph tags | 0 sitewide | **8 per page**, plus a rendered 1200×630 card |
| Structured data | none | `ScreeningEvent` on the screening page |
| WCAG AA contrast failures | — | **0** (lowest measured 4.63:1) |
| Broken internal links | — | **0** (22 unique targets, 545 references) |
| Mobile nav | — | Real disclosure: `aria-expanded`, Escape to close, 52 px targets |

All imagery is the Project's own, pulled from its media library: **12.7 MB of source photos
compressed to 1,890 KB for the entire site** — still less than the single 2,563 KB PNG banner
the live homepage ships today.

---

## 6. Open questions for Janis

1. **The Givebutter campaign URL.** Blocks the primary donate button on three pages.
2. **Which PO Box is correct** — 241792 or 241972.
3. **Reception start time**, and whether $100 now admits anyone or it stays invitation-only.
4. **The current capital-campaign target date**, since "through 2025" has passed.
5. **Partner logo approval** (CALS, Netflix) — same open question that gates the social posts.
6. The fundraiser copy she offered to send.

## 7. Not done

- **`/our-videos/` has no replacement.** The live page is genuinely empty — the crawl returned
  zero content blocks — so there was nothing to carry over. It needs video URLs from Janis.
- The newsletter form posts to a placeholder action. It needs wiring to whatever list the
  Project actually uses; the current site uses Contact Form 7.
- ~~News cards link back to the live `/news-page/`.~~ **Done 2026-09-17 — see §8.** Four of
  the fourteen still link out, because no body for them was ever published.

---

## 8. News posts — added 2026-09-17

`build/posts.py` builds ten post pages from the same verbatim crawl, on the shared layout.
25,222 characters of the Project's own writing that previously existed on the rebuild only as
a one-line card.

**Why ten and not fourteen.** The news page lists fourteen posts. `crawl.py` captured a full
body for ten of them. The other four — *Celebrating Maya @ 95*, *Celebrating Spring and New
Beginnings 2022*, *Our Soil. Our Land. Our Stories.*, and *Spirit of Maya Winner Stacey
McAdoo* — exist on the live site as a headline and a summary with no article behind them.
Their cards still link out to `/news-page/`. **Nothing was written to fill those four in**;
if Janis has the original copy, each one is about ten minutes of work.

**What was changed in the ten, and nothing else was:**

| Change | Why |
|---|---|
| Trailing empty `###` headings dropped | WordPress's related-posts widget, not the article. Detected structurally — a heading with no body under it — not by a title list |
| `H3` promoted to `H2` where a body had no `H2` | Several posts open on an H3, which reads as an H1→H3 skip. Relative depth preserved; a body already mixing both is untouched |
| Two typos | `opportunity announce` → `opportunity to announce`; `Welcomes It's Newest` → `Welcomes Its Newest`. Every correction prints on each build — none is silent |
| Email addresses and `www.` links made clickable | Markup, not words |
| A date added to the Carolyn Allen letter | It carries no WordPress byline. The date is read from the post's own URL, not inferred |

**Not carried over:** each post's hero image. Those live in the WordPress media library at
full size and were never downloaded; no photo was substituted from the existing asset set,
because attaching an approximately-right picture to a dated article is how a caption becomes
wrong. The posts read fine without them, and adding them later is a download, not a rewrite.

Measured after the addition: **21 pages, 0 broken internal links, exactly one `<h1>` each,
0 heading-order skips, 0 images without alt text.** Still one stylesheet and one script.
