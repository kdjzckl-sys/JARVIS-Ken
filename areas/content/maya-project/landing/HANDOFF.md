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

Givebutter is now the primary donate action on every give button (this page plus
`donate.html`, `campaign.html`, `dubois.html`); PayPal stays the backup link underneath,
using the org's own live hosted button (`hosted_button_id=L29J89SCVKQ5E`) lifted from the
existing donate page. The amount selector now deep-links —
`https://givebutter.com/support-celebrate-maya-project-24liw0?amount=250` — and both the plain and `?amount=` forms return 200. `site.js` keeps the
`YOUR-CAMPAIGN` sentinel check, so if the constant is ever emptied the button degrades to a
plain link instead of building a broken URL. Nothing else moved: GoFundMe and Cash App stay
demoted under "Other ways to give".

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
