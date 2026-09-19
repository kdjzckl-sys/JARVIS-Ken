# Full site rebuild — content decisions and open questions

Twenty-one pages — eleven site pages plus ten rebuilt news posts (added 2026-09-17, §8) —
built from the organisation's own copy, captured verbatim by
`build/crawl.py` into `build/crawl/*.md`. Nothing here is a model's paraphrase of what the
Project says about itself.

Rebuild: `py -3.14 build/crawl.py` → `build/prep_site_images.py` → `build/pages2.py`
(which now also runs `build/prep_post_images.py`, `build/prep_update_images.py` and
`build/posts.py`).

**Review preview (all 21 pages, navigable):** https://claude.ai/artifact/7Q8tz85AHjeDj6pfM5Surm  
Refreshed 2026-09-17 with Janis's revisions (§10) and the ten post hero images (§9), which the
first preview predated. Private until shared from the artifact's share menu. Every give button on it points at the
Project's own live PayPal / GoFundMe / Cash App. NOTE: that preview predates the Givebutter
URL landing (2026-09-19, §4) — its give buttons still carry the sentinel. Re-publish it from
the current `site/` before sharing.

| Page | Replaces | Note |
|---|---|---|
| `index.html` | `/` | Du Bois screening leads; April 2026 events moved to past |
| `dubois.html` | *new* | The event page, now on the shared layout |
| `events.html` | `/celebrate-maya-project/events/` | Upcoming vs. past, dates corrected |
| `about.html` | `/about-us/` | Full history, both boards, founder bio |
| `campaign.html` | `/capitalcampaign/` | Campaign detail + the chair's letter, dated |
| `donate.html` | `/donate/` | Rebuilt around one primary action |
| `news.html` | `/news-page/` | 14 posts as cards |
| `partners.html` | `/our-partners-and-sponsors/` | Now *Funders & supporters*; all 66, list update pending (§10) |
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

**Unblocked 2026-09-19:** the Givebutter campaign URL is
`https://givebutter.com/support-celebrate-maya-project-24liw0`,
set in `build/gen_site.py` (and `build/build_page.py` for the standalone Du Bois page). All
eight give buttons across `donate.html`, `campaign.html`, `dubois.html` and
`dubois-landing.html` now point at it, and the amount selector deep-links
`?amount=<n>` — verified 200 on both the plain and the `?amount=` form. `site.js` retains the
`YOUR-CAMPAIGN` sentinel check as a guard, so emptying the constant degrades to a plain link
rather than constructing a broken URL.

---

## 5. Measured result

| | Live site | Rebuild |
|---|---|---|
| Homepage weight | 4,684 KB | **~600 KB** first load, ~140 KB thereafter (shared CSS/JS cached) |
| Homepage load | 15.5 s | — |
| Donate page weight | 12,578 KB | ~250 KB |
| Stylesheets / scripts | 43 / 70 | **1 / 1** |
| Images missing alt text | 8 of 8 on the homepage | **0 of 78 across 21 pages** |
| Pages with an `<h1>` | homepage has none | **21 of 21, exactly one each** |
| Heading-order skips | H3 → H2 on the homepage | **0** |
| Open Graph tags | 0 sitewide | **8 per page**, plus a rendered 1200×630 card |
| Structured data | none | `ScreeningEvent` on the screening page |
| WCAG AA contrast failures | — | **0** (lowest measured 4.63:1) |
| Broken internal links | — | **0** (22 unique targets, 545 references) |
| Mobile nav | — | Real disclosure: `aria-expanded`, Escape to close, 52 px targets |

All imagery is the Project's own, pulled from its media library: **31.4 MB of source photos
compressed to 2,754 KB for the entire site**, of which 832 KB is the ten posts' hero images
added in §9 and loaded only on the post that owns them. No single page loads more than ~600 KB.

---

## 6. Open questions for Janis

1. ~~**The Givebutter campaign URL.**~~ Supplied 2026-09-19 and wired — see §4.
2. **Which PO Box is correct** — 241792 or 241972.
3. **Reception start time**, and whether $100 now admits anyone or it stays invitation-only.
4. **The current capital-campaign target date**, since "through 2025" has passed.
5. **Partner logo approval** (CALS, Netflix) — same open question that gates the social posts.
6. The fundraiser copy she offered to send.
7. **Who is the woman in the 2021 giving-season portrait?** Nothing in the source names her —
   see §9. The photo is published uncaptioned; a name would let it be captioned properly.
8. **Does the 2026 New Year post want a real image?** Its hero is a stock "Happy New Year
   2026" card, carried over as published. Anything of the Project's own would be better.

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

~~**Not carried over:** each post's hero image.~~ **Done 2026-09-17 — see §9.**

Measured after the addition: **21 pages, 0 broken internal links, exactly one `<h1>` each,
0 heading-order skips, 0 images without alt text.** Still one stylesheet and one script.

---

## 9. Post hero images — added 2026-09-17

`build/prep_post_images.py` downloads each post's hero from the media library and
`build/posts.py` places it under the headline. **All ten posts got theirs — eleven images,
because one post has two.** None was chosen by eye.

**The obvious method was the wrong one.** `crawl.py` recorded the `<img>` it found on each
rendered page, and that list is not trustworthy: one 2023 photograph appears on three
different posts and a 2022 screenshot on two, because the rendered article reuses images.
Attaching "the picture on the page" would have put a 2023 photo on the 2025 FriendRaiser.
WordPress knows the real answer, so it was asked directly:

| Source | Posts | What it is |
|---|---|---|
| `wp/v2/posts?_embed=wp:featuredmedia` | 8 | `featured_media`, the hero field in the Project's own database. A primary-key join |
| the post's own `content.rendered` row | 2 | For the two posts with `featured_media: 0`. Read from `wp_posts`, not from the theme's output, so a sidebar or related-posts widget cannot leak in |

The FriendRaiser is the case that proves the point: the rendered page shows a 2023 photo, and
its actual featured image is the October 2025 event flyer. **Zero posts were left without an
image, and zero images were guessed.** The live site answered every request normally — no
blocking, no workaround.

**Two images on one post.** The 2026 luncheon post has no featured image and *two* images in
its own row, which its body then captions: "Pictured Left: Daisy L. Gatson Bates. Pictured
Right: Phyllis Yvonne Stickney." Both are already in `site/assets` as `daisy.jpg` and
`phyllis.jpg` — verified pixel-identical to the library originals — so they are reused rather
than shipped twice. Showing only one would have left "Pictured Right" pointing at nothing.

**One further change, and nothing else:**

| Change | Why |
|---|---|
| The 2026 luncheon post's "Pictured Left… Pictured Right…" line moved from a body paragraph into the figure's `<figcaption>` | It is a photo caption. With no photos on the page it was an orphan sentence referring to images that weren't there; with them restored it belongs under them. **Moved verbatim, not reworded** — and reported on every build, like the typo corrections. This is why the copy total reads 25,145 characters rather than §8's 25,222: the 77 characters are in the caption now, not deleted |

**The one thing a reader should not assume.** The 2021 giving-season portrait is correctly
bound to its post — WordPress attached it to that post on the day it published, and it is the
only image in the article — but **nobody in the source says who she is.** The post carries no
caption, and the library entry's title, alt text and caption are all empty. Her photograph
sits above a letter signed by Janis F. Kearney, which invites the inference, so the alt text
describes the photograph and stops: *"A black-and-white studio portrait of a woman, published
with the Project's 2021 end-of-year letter."* It is not captioned with a name, because a wrong
name under a real face is exactly the failure this whole pass was built to avoid. **If Janis
confirms the sitter, that is a one-line change.** Same for the New Year post, whose hero is a
generic "Happy New Year 2026" stock card rather than anything of the Project's — carried over
because it is genuinely what they published, not because it is good.

**Alt text.** Written from each post's own body, never from a filename. Four of the eleven are
event flyers, where the printed text *is* the content, so the alt carries the dates, venues
and honorees a sighted reader gets for free — the Maya @ 97 flyer's alt names April 24,
11:30am, the Clinton Presidential Center, and both recipients. Still **0 images without alt
text**, now across 78 images rather than 67.

**Not cropped.** Every hero keeps its own aspect ratio and is only bounded by an 1100×1100
box. Four are flyers whose margins hold the address, three are portraits; a centre-crop to a
tidy 16:9 would have cut a date off one and a shoulder off another. 18.7 MB of originals
became **832 KB across nine new assets**, and no post page gained more than 175 KB — the
heaviest is the Maya @ 97 flyer, which is a poster and has to stay readable.

**Also not done:** the news cards on `news.html` are still text-only, and each post's Open
Graph card is still the shared `dubois-og.jpg` rather than its own hero. Both are additive and
neither was in scope here.

Measured after this pass: **21 pages, 0 broken internal links, exactly one `<h1>` each,
0 heading-order skips, 0 images without alt text (78 images), 0 missing image files.** Still
one stylesheet and one script. Assets now 2,754 KB across 30 files.

---

## 10. Janis's revision pass — 2026-09-17

Her seven numbered notes, worked through in order. Text changes are hers verbatim wherever she
wrote a sentence. **Five of the seven are done; two are blocked on material only she has**, and
both are named below rather than approximated.

| # | Her note | Status |
|---|---|---|
| 1 | Funders & Supporters opening paragraph | **Done.** Her paragraph is the page lede |
| 1b | *"I will share an updated list of funders"* | **Waiting on her.** The 66-name list is unchanged |
| 2a | Who We Are: replace the three young poets with students working + a community program with adults | **Done.** Two photos, both from the Project's own library |
| 2b | History wording | **Done**, verbatim |
| 3 | History page photo → the first Day of Remembrance, Stamps AR | **Partly.** See §10.2 — the library has no Stamps 2014 photo |
| 4 | Change Janis F. Kearney's photo | **Blocked.** See §10.3 and `PHOTO-DECISIONS.jpg` |
| 5 | Updated Executive and Advisory Board directory | **Waiting on her.** The directory referred to was not attached |
| 6a | Writing History project photo | **Done** |
| 6b | Correction: 25 scholarships, 42 poetry awards | **Done**, in three places |
| 6c | Maya House → Remembrance & Education Center; retire the house photo | **Done.** See §10.4 |
| 7 | New overview of the Center | **Done**, verbatim |

### 10.1 How the new photographs were chosen

She asked for subjects, not files: *"students working"*, *"one of our public/community programs
with adults"*, *"students from our Writing History project"*, *"student scholarship and poetry
awardees"*. None of the nine photos already on the site is any of those.

The organisation's own WordPress media library turned out to **caption a large part of its 2021
bulk upload** — 124 of 445 items carry a caption, alt text or both. Those captions are the
Project describing its own photographs. Every new image was selected **by the org's own caption
and nothing else** — not by what the picture looks like:

| File | Media id | The library's own caption | Where it goes |
|---|---|---|---|
| `students.jpg` | 988471 | *Pfeifer 6* | Home, Who we are |
| `friendraiser.jpg` | 988424 | *First FriendRaiser* | Home, Who we are |
| `writing.jpg` | 988052 | *Writing it Right Youth Writing Workshop* | Home, Writing History card |
| `scholars.jpg` | 988410 | *2018 CMP Scholars* | Home, scholarships card |
| `remembrance.jpg` | 988454 | *Day of Remembrance* | About / history page |

`build/prep_update_images.py` re-reads each caption from the API on every fetch and prints a
warning if one has changed since, so a silently re-captioned photo is visible rather than
buried. 10.0 MB of originals became **531 KB across five files.**

### 10.2 The Day of Remembrance photo is not Stamps, and the page does not say it is

Janis asked for a photo from **that first Day of Remembrance in Stamps, October 2014.**

The library holds **eighteen photographs captioned "Day of Remembrance"** — and one of them,
988463, has **"Dumas Bobcats"** on the wall behind the subjects. That batch is Dumas, not
Stamps. Nothing in the library binds any photo to the 2014 Stamps event: no date, no place, no
caption beyond the three words.

So the photo now on the history page carries the org's own caption and **nothing more** — no
town, no year. It reads *"A Celebrate! Maya Project Day of Remembrance."* Putting a Dumas photo
under a Stamps caption is precisely the failure §9 was written to avoid.

**It is also the largest one available: 640×480.** All eighteen are early phone photographs, so
it is not upscaled and not cropped to a hero shape; it keeps 4:3 and sits in a column narrow
enough to carry it. **If Janis has a Stamps 2014 photograph, it is a one-line change** in
`build/prep_update_images.py`.

### 10.3 The founder portrait — one question, four candidates, on a sheet

There is no verified new photograph of Janis to swap in, so **nothing was swapped**. What the
library actually contains:

- **988428** is the only item the organisation itself captions **"Janis F. Kearney"**. It is a
  podium shot and visibly older — different hair, different era.
- **991765** is a recent colour studio portrait, uploaded 30 December 2025 alongside the New
  Year message, which is signed *"A Message from Janis F. Kearney, President & Founder."* It
  carries **no caption, no alt text, no title**, and it is not that post's featured image.
- **988648** is the same sitter as 991765, in black and white — and it is the portrait §9
  flagged as the unnamed woman on the 2021 President's Giving Season Message, also signed by
  Janis.
- The photo **currently** on the page is the one the Project itself placed under her bio on the
  live About page, and it is plainly the same woman as 991765 and 988648.

That is strong circumstantial evidence and not a caption, so it stays a question rather than
becoming an edit. **`PHOTO-DECISIONS.jpg` in this folder puts all four side by side** — one
glance, one answer. Her answer also closes §9's open question 7: if 991765 is her, then so is
the 2021 portrait, and that post can finally be captioned.

### 10.4 The house is gone, so the rendering of it is gone

Janis: *"The photo of the house we've used before is no longer relevant because the house has
been destroyed, and we are raising funds to build from the ground up."*

`rendering.jpg` was a photograph of the architect's rendering **of that house**. It appeared on
the homepage, the campaign page and the photo gallery. All three are removed, and the file is
deleted from `assets/` and from `prep_site_images.py` — leaving it in place only invites a
future edit to reach for it. `poets.jpg` went the same way for the same reason: retired, not
orphaned.

**Two archival news posts still show the house, and were deliberately left alone** — *Help
Build the Dr. Maya Angelou Home* (July 2023) and the 2022 rendering in *A Message from our
Capital Campaign Chair*. Those are dated articles the Project published; rewriting them would
be editing the record. **They now describe a plan that no longer holds, so Janis should decide
whether to retire, annotate or leave them.**

The campaign chair's letter on `campaign.html` is a direct quotation describing a renovation,
so the copy was not touched — its dateline now says what changed: *"Written at the launch of
the campaign, June 2022, when the plan was to renovate an existing house. That house has since
been destroyed and the Project is now building from the ground up; her letter is reproduced as
she wrote it."*

### 10.5 The $600,000 figure was removed, and that is a question, not a decision

Every place the site said **"$600,000 to rehabilitate a 92-year-old property"** described a
project that no longer exists. Janis's new copy gives the Center's three components, a Fall
2026 next step and an April 2028 opening — **and no number.**

Rather than carry a rehabilitation budget onto a ground-up build, the figure was dropped from
the homepage band, the campaign hero, the campaign body and the page's meta description.
**Nothing replaced it, because nothing was supplied.** This is the first open question below: a
capital campaign page with no target is a page that cannot be handed to a corporate funder.

The six-item room list ("three classrooms… two offices…") described rooms inside the destroyed
house and was **replaced, not adapted**, by her three components — museum, youth education
annex, community events center — in her words.

### 10.6 Two dates in her copy that read as a conflict

Her overview says the Center is established **"in Fall 2026"** and that the goal is to open it
**"by April 2028."** Both are on the site exactly as she wrote them, in the places she put them
— Fall 2026 as the next step, April 2028 as the opening. If that is not the intent it is a
one-line change; nothing was harmonised on her behalf.

### 10.7 Open questions, this pass

1. **What is the capital campaign target for the ground-up build?** The page currently names no
   figure. This blocks the campaign page more than anything else here.
2. **The updated funders list** she offered to send.
3. **The updated Executive and Advisory Board directory** — the note says "see updated
   directory"; nothing was attached, so the current eleven / eleven / four roster stands.
4. **Which founder portrait** — see `PHOTO-DECISIONS.jpg`.
5. **A Stamps 2014 Day of Remembrance photograph**, if one exists outside the website.
6. **The two archival posts that still show the house** — retire, annotate, or leave.
7. Everything still open from §6 — the PO Box digits (241792 vs 241972),
   the reception start time, partner logo approval, the 2021 portrait's sitter, the four news
   posts with no body.

Measured after this pass: **21 pages, 0 broken internal links, exactly one `<h1>` each, 0
heading-order skips, 0 images without alt text (78 images), 0 missing image files, 524 internal
link references resolving.** Still one stylesheet and one script. Assets **2,959 KB across 33
files** — five photos added, two retired.

---

## 11. News-card images and per-post social cards — added 2026-09-18

The two things §9 listed as "also not done". Both are additive; §1–§10 stand
unchanged, and no page's copy was touched.

### 11.1 Nothing was re-derived

This is the part that matters. Both changes read **`posts.HEROES`**, the table
`build/prep_post_images.py` fills from the `wp/v2/posts?_embed=wp:featuredmedia`
join and, for the two posts with `featured_media: 0`, from the post's own
`content.rendered` row. There is no second list. A news-card thumbnail and a
social card can therefore only ever be an image WordPress itself bound to that
post — the FriendRaiser card shows its October 2025 flyer, not the 2023
photograph its rendered page shows.

Nothing was re-fetched either. All nine post heroes came out of
`build/raw/posts/` (`cached` on every row of the build log), so the client's
server was not touched, and `build/crawl.py` was not re-run — `build/crawl/*.md`
already holds the verbatim capture.

Two new tables in `build/posts.py`, both derived, neither hand-written:

| Table | Read by | What it is |
|---|---|---|
| `CARD_IMAGE` | `pages2.news_card` | card title → that post's first hero |
| `OG_IMAGE` | `posts.build` | output file → `(asset, width, height)` |

**Where a post has two heroes, both take the first.** That is the 2026 luncheon
post, and "first" means first in that post's own stored row — the order its own
caption reads them in, *"Pictured Left… Pictured Right…"*. A document order, not
a preference between two women.

### 11.2 The cards: letterboxed, not cropped

Ten of the fourteen cards now carry the post's hero. **The other four carry
nothing.** Those are the four with no published body (§8), so they have no
verified image either, and a stand-in photograph on a dated article about a real
event is the exact failure §9 was written to avoid. They stay text-only and keep
their outbound link.

The existing `.card img` rule is `object-fit:cover` — a centre-crop. That is
right for the three programme photographs on the homepage and wrong here: four of
these ten are event flyers whose margins carry the date, the venue and the street
address, and two are upright portraits. So `img.card-thumb` keeps the same 4:3
box, so the news grid and the homepage grid read as one system, and swaps `cover`
for `contain`: the artwork is letterboxed on the paper stock and keeps all of
itself. Measured on the built page the box computes to 311×232 — a true 4:3 — and
the Maya @ 97 flyer still shows "April 24 | 11:30am" and the Clinton Presidential
Center line at card size. **One CSS rule, four lines. No file was re-exported and
no new asset was created.**

**Alt text is the post page's own alt, verbatim.** One image, one description. A
second, shorter one written for the card would be a second claim about the same
photograph, and for a flyer it would have to drop the dates and the address,
which is the only content a flyer has. The cost is that `news.html` is verbose to
a screen reader — ten full flyer descriptions down one page. That is a judgement
call and it is reversible in one line if Janis or a reviewer would rather have
short alt on the cards.

### 11.3 The social cards

Each post's `og:image` and `twitter:image` is now its own hero instead of the
shared `dubois-og.jpg`. **Ten of ten.** The eleven site pages are untouched and
still carry `dubois-og.jpg` at 1200×630.

Three details that came with it:

- **The dimensions travel with the image.** `og:image:width`/`height` were
  hard-coded 1200/630, which is true only of the rendered `dubois-og.jpg`.
  Declaring 1200×630 over a 366×512 portrait is a plain falsehood in the markup,
  and some scrapers reserve the box from those two numbers before the bytes
  arrive. They are now the file's real size.
- **`twitter:card` follows the shape.** `summary_large_image` is a ~1.91:1 frame
  and every platform centre-crops an image that is not that shape; a 1.91:1 crop
  of a square flyer takes the date off the top and the address off the bottom. So
  a wide hero gets the large card and a square or upright one gets `summary`,
  whose thumbnail is 1:1 and discards less. The split is **5 and 5**.
- **No meta tag can stop a platform cropping.** The only lossless option is a
  per-post letterboxed 1200×630 card rendered from each hero — about ten new
  files and roughly 600–700 KB of asset directory, never loaded by a page, only
  by a crawler. **It was not built**, because the brief was to reuse the existing
  files rather than ship second copies. It is a clean afternoon's work if the
  social preview turns out to matter more than the asset budget.

**One consequence worth Janis's attention.** `post-2021-giving-season.html`'s
social card is now the unnamed portrait from §9. A shared link to that post will
preview a photograph of a woman **nobody in the source names**. That is still the
honest state of the record rather than a new problem, but it is now the first
thing a reader sees rather than the third, which raises the value of §6's open
question 7.

### 11.4 The deployment line

`og:image` must be absolute. All 21 pages build it as
`https://celebratemayaproject.org/assets/<file>`, following the convention
already in every `<head>`. **That resolves only if `site/assets/` is served at
the domain root.** If the images go into the WordPress media library instead
(`HANDOFF.md` §3), `ASSET_BASE` in `build/gen_site.py` is now the single line to
change, and it moves all 21 pages at once.

### 11.5 Measured, before and after

Re-measured with an audit that reads the emitted HTML in `site/` and nothing
else, so a bug in the generator cannot also silence the check.

| | Before | After |
|---|---|---|
| Pages | 21 | **21** |
| HTML total | 260 KB | **263 KB** |
| Assets | 2,959 KB / 33 files | **2,959 KB / 33 files** |
| Broken internal links | 0 of 524 refs | **0 of 524** |
| Pages without exactly one `<h1>` | 0 | **0** |
| Heading-order skips | 0 | **0** |
| Images with no `alt` | 0 | **0** |
| Images with empty `alt=""` | 0 | **0** |
| Missing image files | 0 | **0** |
| Own stylesheets / scripts | 1 / 1 | **1 / 1** |
| News cards with an image | 0 of 14 | **10 of 14** |
| Posts on their own `og:image` | 0 of 10 | **10 of 10** |

**Zero new asset files, zero KB added to the asset directory.** The 3 KB of HTML
growth is the ten `<img>` tags and the per-post meta values.

Two honest footnotes on the numbers:

- **`news.html` went from 19 KB to 881 KB** if every card image loads. All ten
  are `loading="lazy"`, so first paint pulls only the cards in view, which puts
  the page level with `index.html` (885 KB) and well under `photos.html`
  (1,456 KB). Serving a 1080×1080 flyer into a ~353 px box is still oversized,
  and the fix would be ~480 px card renditions: about ten files, ~300 KB of asset
  directory, and roughly two-thirds off the page's full weight. **Not taken**,
  because reuse was the instruction — and because reuse means clicking a card
  through to the post costs no second download, the file is already in cache.
- **This audit counts 90 `<img>` tags across the 21 pages; §9 and §10 report 78.**
  The difference is a counting convention, not a regression — the masthead SVG
  appears twice on every page, which is 42 of the 90 on its own. The invariant
  that matters is unchanged and independently confirmed: **not one image on the
  site is missing alt text.** The asset figure (2,959 KB across 33 files) matches
  §10 exactly.

### 11.6 Still not done

Everything in §6, §7 and §10.7 stands. Nothing here closed any of it.
Specifically untouched, as instructed: `dubois-landing.html`, `HANDOFF.md`, the
funders list, the board directory, the founder portrait and the Stamps 2014
photograph.

**The review preview linked at the top of this file now predates the build.** It
was refreshed on 2026-09-17 and does not show the news-card images or the
per-post social cards; it needs regenerating before it is shown to anyone as
current.
