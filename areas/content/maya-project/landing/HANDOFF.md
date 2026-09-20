# Du Bois landing page — handoff

**Built 2026-09-16. Not deployed.** No WordPress credentials have been supplied yet.

- Preview: https://claude.ai/artifact/NCoRHjxgN1cC8AnsaFgjzz
- File: `dubois-landing.html` (708 KB, self-contained — no external image requests)
- Social card: `dubois-og.jpg` (1200×630)
- Rebuild: `py -3.14 build/build_page.py`

---

## 1. Blocked on Janis — two items

**RESOLVED 2026-09-19 — the Givebutter campaign URL.** Supplied and wired:

```python
# build/build_page.py and build/gen_site.py
GIVEBUTTER = "https://givebutter.com/support-celebrate-maya-project-24liw0"
```

Givebutter is the donate action on every give button — this page plus `donate.html`,
`campaign.html` and `dubois.html`.

**Simplified later the same day (SITE-NOTES section 12).** The card was a four-tier amount
picker that deep-linked `?amount=<n>`, with a PayPal backup link underneath. Both are gone.
Each card is now a single **Donate via Givebutter** button pointing at the plain campaign
URL; the amount is chosen on Givebutter's own page. The picker's tier CSS and its JavaScript
(including the `YOUR-CAMPAIGN` sentinel, which only guarded the `?amount=` concatenation)
were removed from `site.js` and from the one-pager's inline script. **Nothing on the site
links to PayPal any more** — the constant is kept in `build/gen_site.py` with a comment,
since `hosted_button_id=L29J89SCVKQ5E` is the org's own verified live button. GoFundMe and
Cash App are unchanged under "Other ways to give" on the donate page.

**Also 2026-09-19 — Janis's contact details are off the site.** Her direct line
(501) 772-2930 and her named address janis@celebratemayaproject.org were removed from the
footer of all 21 pages, from `contact.html`, `campaign.html` and `donate.html`, and from
four archived news posts (via a reported `PII` scrub in `build/posts.py`). Every contact
route now goes to `celebratingmaya@gmail.com` or the PO Box. Her name, bio, board listing
and photo captions are untouched. Note that **the live WordPress site still publishes both**
— this rebuild has not replaced it, so if the goal is that they stop being public, the live
site is the thing that has to change.

**STILL BLOCKED — a WordPress login.** Nothing has ever been supplied, and two deliverables
now wait on it: the "See the new site" tab for the live site (`wp-preview-tab.html`, written
and browser-tested, see `CONNECT-LIVE-SITE.md`), and removing Janis's contact details from
the live pages. The rebuild side of both is done and deployed.

**2. Reception start time, and whether it is still invitation-only.** The press release
says *"An invitation-only fundraising reception will follow at the CALS Darragh Center."*
The new instruction is to publicize it with a $100 minimum. Those two things conflict, and
the page currently says "immediately following the conversation" because no time was given.
Needs: a start time, and confirmation that $100 now buys admission for anyone.

**3. The fundraiser copy Janis offered to send.** The reception section is written from
verified facts already on hand (the capital campaign, a permanent home in Little Rock, the
literacy and humanities programming, EIN, mailing address). Nothing is invented. When her
copy arrives it drops into the left column of the `#reception` section.

**Deliberately not written:** per-dollar impact claims ("$100 buys N books"). No data
exists for those and they are not the kind of thing to invent on a nonprofit's donation page.

---

## 2. This request changes an email that is still unsent

`outbound/2026-09-11-cmp-open-items.md` is drafted and **has not been sent.** Item 4 of it
argues *against* publicizing the reception:

> We deliberately kept the Darragh Center off every public post, because it's
> invitation-only and it's a fundraiser…

Janis has now decided the opposite. **Item 4 is moot and should be cut before that email
goes** — sending it as written argues against a decision she has already made. Items 1, 2,
3 and 5 still stand, and item 2 (the Eventbrite title carrying an article the film does not
have) is now more urgent, because this page and five posts all point at that listing.

---

## 3. Deploying into WordPress

The site is WordPress 7.1 running Elementor Pro on the `caridad` theme. Two options:

**Option A — a standalone page (recommended).** New page at `/dubois/`, a full-width or
blank template, one **Custom HTML** block, paste the entire file. Elementor's theme CSS is
not loaded on a blank template, so nothing collides. The canonical, OG and JSON-LD tags all
already point at `celebratemayaproject.org/dubois/`.

**Option B — inside the existing theme.** Strip everything outside `<body>`, paste the body
into an HTML widget, and move the `<style>`/`<script>` into the page's header hook. Note
that the `<head>` tags — OG, Twitter card, JSON-LD, canonical — must be added separately
via the SEO plugin or a header snippet; a Custom HTML block cannot emit them, and those are
the highest-value part of this build.

**For production, swap the inlined images out.** The single file is for review and approval.
Once approved, upload the seven files from `build/assets/` to the media library and replace
each `src="data:image/..."` with its media URL — that lets the CDN and browser cache do their
job and takes the HTML itself under 30 KB. `dubois-og.jpg` must be uploaded regardless: the
OG tags reference it at
`https://celebratemayaproject.org/wp-content/uploads/2026/09/dubois-og.jpg`, so either upload
it to that path or update the three `og:image` / `twitter:image` lines to match.

**Then validate, in this order:**
1. Facebook Sharing Debugger and LinkedIn Post Inspector on the live URL — confirm the card renders.
2. Google Rich Results Test — confirm the `ScreeningEvent` parses.
3. Open it on a phone.

---

## 4. Assets and provenance

Everything is derived from material the client already supplied; nothing was sourced
independently except the two venue addresses (verified against cals.org and arkansas.com).

| File | Origin |
|---|---|
| `poster.jpg`, `quote.jpg` | Supplied film art, resized and recompressed. Uncropped, unoverprinted |
| `rita.jpg`, `wade.jpg` | The originals in `webduboisimages/extracted/`, not the Word-embedded derivatives — see `AUDIT.md` §6 |
| `cmp.svg` | The site's own masthead vector |
| `cals.png` | The supplied file mislabelled `RRT logo.png` — it is the full CALS system logo |
| `netflix.svg` | Official wordmark, `#E50914` |
| `dubois-og.jpg` | Generated by `build/build_page.py` from the key art |

Photo credit for Rita Coburn (**Megan Schmidt**) ships in the page body and in the footer.

**Partner logo approval is still open.** The same question that gates the social posts gates
this page: the CALS and Netflix marks appear in the "Presented by" row, and neither partner
has approved their use. Per `outbound/README.md`, no CALS or Netflix contact has ever been
supplied. If Janis has not resolved it by publish time, deleting that one `<section>` removes
the marks and costs nothing else.
