# Framer draft homepage: rating, 2026-11-22 (TORQUE)

**Draft:** https://framer.com/projects/HOkUXaMfEbADnhxs9Ad3 (UNPUBLISHED; the page is set to noIndex).
**Rubric:** `os/auctus/site/2026-11-21-site-rating.md` (same 8 dimensions).
**Evidence:** Framer canvas screenshots of the full Desktop (1200), Tablet (768) and Phone (390) breakpoints, plus targeted shots of the hero, masthead and calculator. The 1440 view is the 1200 layout with wider margins (content max 1120).

## Grade: 8.6 / 10 (live: 7.9)

| Dimension | Live | Draft | Why, and what blocks a 10 |
|---|---|---|---|
| First impression | 8 | 9 | The H1 and sub, the amber kicker and hairline, and "50 to 999 people" in the facts strip all land in the first viewport. A 10 needs proof up top, see Trust |
| Offer and positioning | 6 | 9 | Every line says the work gets done; "install" appears 0 times. Size cues agree across hero, facts, FAQ ("roughly 50 to 999") and the Bottleneck ("any mid-market company"). One point short because the calculator default is a "60-person firm", which is in range but at the low end |
| Trust and credibility | 6 | 7 | The founder photo is now on the homepage, plus the founder line, the cited newsletter and the 4-step process. **A real 10 needs a client result, and Auctus doesn't have one yet. The page doesn't fake one.** The honest +1 still waiting: the Four Leaks playbook as a free download, which needs Kenneth's OK to go public |
| Path to the call | 9 | 9 | Sticky Book a call on every width, the inline Calendly on desktop and tablet, a button on phones, and the calculator CTA that carries the `a1` prefill. Not 10 until the embed is seen rendering in Preview (iframes come out blank in canvas screenshots) |
| Voice | 9 | 10 | Slop 0.0 on all 1,543 words of page text, calculator and promo bar included (bin/slop/score.py: no tells, FK grade 4.4) |
| Design | 8 | 9 | The third color follows the rule (green = act, amber = notice), with one idea per section. Desktop is 7,994 px against the ~7,500 target (live 9,944) |
| Mobile | 8 | 9 | Phone is about 10,150 px against the ~10,000 target (live 14,446). The calculator opens on the result. No overflow in the 390 screenshots. The "0 px overflow" check in a real browser waits for Preview |
| Technical | 9 | 7 | Alt text on every image (2 logos, the photo), and the meta, OG image and description carried over. Missing: **JSON-LD** (it's custom code, so it needs your go, and it carries your street address: decide that first). "0 console errors" can't be measured on an unpublished draft. Fonts are served by Framer |

## Verified, and not yet verified

**Verified on canvas:**
- calculator defaults: $172,800 / $51,840 / 432 h / $71,280, matching the live math;
- the 3 newest issues (12, 11, 10);
- amber placement;
- the cream band carries no amber and no green;
- 0 code diagnostics;
- 0 blocking linter errors.

The linter's "siblings too close" warnings on the Phone breakpoint are a stale canvas measurement: the canvas reports that breakpoint as 200 px tall while the screenshot renders 10k px in order.

**Open in Framer Preview** (the play button in the editor; it doesn't publish) and check:
1. Calendly renders inline at desktop and tablet.
2. The promo bar advances every 7 s and next/close work.
3. The FAQ opens and closes.
4. The anchor links land below the sticky header.
5. Phone at 390 has no sideways scroll.
