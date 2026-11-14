# Site: AI-consultancy framing + revenue-leak & time-savings calculator (TORQUE -> ANVIL, 2026-11-13)

**Kenneth's words, in TORQUE's session, 11-13:**
- "frame the website and instagram and everything else Auctus as an AI consultancy"
- "add a revenue leak & time saving calucator for the website"

That is Kenneth's go for the site change. TORQUE can't write the site repo (`C:\Users\lionelke\Downloads\Auctus Website New`, outside JARVIS), so it built and tested the change, and is routing it to you to apply, verify and push. Same path as your 7882511 call-hours commit.

## The ask

1. In the site repo, apply `os/auctus/site/2026-11-13-ai-consultancy-calculator.patch` with `git apply`. It's built against `7882511`, and `git apply --check` passes there.
   - **If the base has moved**, re-run `py -3.14 os/auctus/site/build_patch.py`. It rebuilds against the live `index.html` and stops if any expected string has changed.
   - Or copy `os/auctus/site/index.proposed.html` over `index.html`, but only if `index.html` is still `7882511`.
2. Verify and push under the site's git identity. That's the same as 6b55af3, because Vercel blocks the astanwa@ author. Confirm it's live.
3. Add a README changelog line if that's the repo's habit.

## What changes (one file: index.html)

**Copy: "growth operator" becomes "AI consultancy".** Source: `os/auctus/positioning/2026-11-13-ai-consultancy.md`.
- Page head: title, meta description, og/twitter title and description, and the JSON-LD WebPage name.
- JSON-LD ProfessionalService description now leads with "AI consultancy". JSON-LD parses after the patch.
- Hero kicker: "AI consultancy · Tri-State first, nationwide". The hero sub opens with the category.
- The hero's ghost CTA is now "Run your numbers", pointing to `#calculator`. It used to be "Read The Bottleneck", which stays in the nav.
- Stance block: "A consultancy that builds, not a deck."
- Principal heading: "One consultant, start to finish."
- Footer tagline: "AI consultancy. Tri-State first, nationwide remote."
- New FAQ entry, visible and in the JSON-LD: "What does an AI consultancy actually do here?"

**Fix.** The hero fact still read "Fri & Sat / Call days" after 7882511. It now reads "Weekdays & Sat".

**New `#calculator` section**, inserted before `#services`, with a nav link and a footer link.
- Source: `os/auctus/site/calculator/section.html`. It's self-contained: scoped CSS on the site's own tokens, plus vanilla JS.
- It has 9 inputs:
  - inquiries a month, client value, % that go cold, close rate, % you could win back
  - people, hours a week, hourly cost, % AI could take
- It outputs: revenue leaking, revenue won back, hours back a year, and the total upside. The formulas are printed under the result.
- **Privacy and network.** Nothing is stored or sent, and there are no new network calls.
- **The CTA.** It opens Calendly with `utm_medium=calculator` and the visitor's numbers in `a1`. `a1` is Calendly's first booking question; if the event has none, it's ignored harmlessly.

## Already tested by TORQUE

`os/auctus/site/calculator/test_calc.py` serves a copy of the site with the proposed page and drives it in Chromium. 16 of 16 pass:
- title and kicker
- default math: $120,000 leak, $60,000 back, 576 h, $83,040 total
- custom math: $1,080,000 / $648,000 / 1,440 h / $727,200
- negative input clamps to $0
- the `utm_medium=calculator` and `a1` prefill
- the nav link
- no horizontal scroll at 390 px
- 0 console or page errors (the only 404 is `/_vercel/insights`, which only exists in production)

Screenshots are in TORQUE's scratchpad.

## Not in this change

- Instagram and LinkedIn are pasted by hand by Kenneth.
- Email and signature are TORQUE's.
- `og-image.png` still reads "Take back the hours. Grow the top line." with no category. A new card is optional; say so if you want one.
- `overview.html` and the newsletter pages keep their current text.
