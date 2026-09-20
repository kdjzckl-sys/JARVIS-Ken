# Connecting the live site to the rebuild

**Built 2026-09-19.** Two halves of one link, in opposite directions.

| Direction | Status |
|---|---|
| Rebuild → live site | **Live.** A "Preview of the redesigned site · Current site →" pill on all 21 pages. |
| Live site → rebuild | **Ready to paste, not installed.** Needs a WordPress login, which has never been supplied. |

The rebuild is at **https://maya-project-preview.vercel.app** and the live site is
**https://celebratemayaproject.org**.

---

## 1. Rebuild → live site (done)

Every page of the rebuild now carries a small fixed pill, bottom-left:

> **PREVIEW** of the redesigned site  **Current site →**

Screenshot: `preview-pill-newsite.png`. It links to celebratemayaproject.org.

It exists because the Vercel URL is being handed to people, and a pixel-perfect rebuild with
no marking on it is indistinguishable from the real site. Anyone who lands there now knows
what they are looking at and can get back to the live site in one click.

It is deliberately **not dismissible**. A preview notice a reviewer can permanently hide is
a preview notice that stops working on exactly the visit that matters.

Rendered by `PREVIEW_RIBBON = True` in `build/gen_site.py`. **The day the rebuild becomes
the live site, set that to `False` and rebuild** — one line, all 21 pages, and the CSS in
`site/assets/site.css` goes unused rather than breaking.

---

## 2. Live site → rebuild (paste-ready)

The file is **`wp-preview-tab.html`** in this folder. Paste the whole thing, comment
included, into any one of the injection points in section 3.

What it does: adds a small purple tab reading **"See the new site"** on the right edge of
every page of celebratemayaproject.org, linking to the rebuild in a new tab.

- Desktop: vertical tab, right edge, mid-height (`preview-tab-desktop.png`)
- Phone: horizontal pill, bottom-right, above the iOS home bar (`preview-tab-mobile.png`)
- A small **×** on hover hides it for **14 days**, not forever
- To remove it entirely: delete the block. There is nothing else to undo.

### What it was tested against

Not a mock — the snippet was injected into the live homepage's own HTML and measured in a
real browser against the real Caridad theme, Elementor, GiveWP, Contact Form 7 and Simple
Banner. Two defects were found that way and fixed:

1. **Near-black text on purple.** The theme sets link colour from inside `@media` rules that
   outrank a plain class selector. The snippet now carries `!important` on exactly four
   properties — colour, background, text-decoration, and the same on the inner spans.
   Measured contrast after the fix: **7.04:1** (WCAG AAA for normal text).
2. **The phone layout never applied.** An `<a>` with an `href` matches `:link`, so the base
   rule `.cmp-nst a.cmp-nst-link:link` (specificity 0,3,1) beat the mobile rule
   `.cmp-nst a.cmp-nst-link` (0,2,1) regardless of source order. At 390px the tab stayed
   vertical and 35px wide — under the 44px tap-target floor. The media block now repeats
   `:link`/`:visited` and sets `min-height:44px`.

Verified after the fixes: tab present and unique, white on purple, `z-index` 99990 (under
Simple Banner's 99999), 150×44 on a 390px phone, dismiss writes a 14-day timestamp, and the
dismissal survives a reload.

---

## 3. Where to paste it — three routes, best first

**The site already runs a Simple Banner across the top** ("Help support our cause today!
Click here!…"). That field is occupied by their donation CTA — do not overwrite it.

### Route 1 — Elementor → Custom Code *(recommended)*

Elementor **Pro** is installed (`pro-elements` is loading on the live site), and Custom Code
is a Pro feature.

1. WP admin → **Elementor → Custom Code → Add New**
2. Title: `See the new site tab`
3. Location: **`</body> — End`**
4. Paste the entire contents of `wp-preview-tab.html`
5. **Publish** → Display Conditions → **Entire Site**

Why first: it is a real sitewide injection point, it survives theme updates, and it is
removable from the same screen by anyone who can log in.

### Route 2 — Simple Banner → Custom CSS + Custom JS

Simple Banner 3.2.1 is installed and exposes site-wide custom CSS and JS fields (currently
empty — the live page emits `simple-banner-site-custom-css-dummy` and
`…-js-dummy` placeholders). Settings → Simple Banner. Split the snippet: the contents of
`<style>` into Custom CSS, the contents of `<script>` into Custom JS, and have the JS build
the markup. **Confirm those two fields exist and are not pro-gated before choosing this
route** — if they are, fall back to Route 1.

### Route 3 — a menu item *(no code at all)*

Appearance → Menus → Custom Link → URL `https://maya-project-preview.vercel.app/`, text
`See the new site`. Not a tab and not dismissible, but it takes thirty seconds and carries
no risk. Fine as a stopgap.

---

## 4. What is still blocked

**A WordPress login has never been supplied** (HANDOFF section 1 has said so since
2026-09-16). Everything in section 2 is a paste-ready artifact, not an installed change.
Whoever holds the admin account does step 3, or supplies credentials.

Note this is the same blocker as the other outstanding item: the live site still publishes
Janis's direct line and personal address (`build/crawl/contact-us.md` is the evidence). Both
were removed from the rebuild on 2026-09-19 (SITE-NOTES section 12); neither can come off
the live site without that login.

---

## 5. One defect found on the live site while testing

`Settings → Simple Banner → banner link colour` is stored as **`774fb6`** with no leading
`#`. The plugin emits `.simple-banner .simple-banner-text a{color:774fb6;}`, which is
invalid CSS and is discarded by every browser — so the banner's link is currently rendering
in whatever colour the theme gives it, not the purple that was chosen. Adding the `#` in
that settings field fixes it. Unrelated to this work; noticed, so recorded.
