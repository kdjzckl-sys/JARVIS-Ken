# Full site rebuild — content decisions and open questions

Eleven pages, built 2026-09-16 from the organisation's own copy, captured verbatim by
`build/crawl.py` into `build/crawl/*.md`. Nothing here is a model's paraphrase of what the
Project says about itself.

Rebuild: `py -3.14 build/crawl.py` → `build/prep_site_images.py` → `build/pages2.py`.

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
| Images missing alt text | 8 of 8 on the homepage | **0 of 45 across 11 pages** |
| Pages with an `<h1>` | homepage has none | **11 of 11, exactly one each** |
| Heading-order skips | H3 → H2 on the homepage | **0** |
| Open Graph tags | 0 sitewide | **8 per page**, plus a rendered 1200×630 card |
| Structured data | none | `ScreeningEvent` on the screening page |
| WCAG AA contrast failures | — | **0** (lowest measured 4.63:1) |
| Broken internal links | — | **0 of 27 checked** |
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
- News cards link back to the live `/news-page/` rather than to individual rebuilt post pages.
  Twenty-four individual posts is a separate pass.
