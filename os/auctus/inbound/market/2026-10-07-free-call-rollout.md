# Free-call rollout: what to set up (Kenneth's clicks)

Ratified 2026-10-07. TORQUE built the qualifier (`bin/auctus/qualify.py`). The site and Calendly are outside JARVIS, so the steps below are yours. About 30 minutes in total.

## 1. Calendly (fix the token first: it 401s, so the fleet can't read bookings)

Create a new event type:
- **Name:** "Where AI fits: 20 min"
- **Duration:** 20 min
- **Location:** Google Meet or phone
- **Buffer:** 10 min after
- **Availability: Friday and Saturday only** (Kenneth, 2026-10-07: calls Fri/Sat, Mon–Thu is marketing). Set it on this event's own schedule, not your account default, so other meetings aren't affected.
- **Superseded 2026-11-12:** Kenneth moved availability to Mon–Fri 12–5pm + Sat 3–5pm ET for both event types; ANVIL set it in Calendly and confirmed after a reload. The line above is the 10-07 record.
- **Booking window:** up to 14 days out, **minimum notice 12 hours** (not 2 days). With only two call days a week, a 2-day minimum means someone who reads a post on Friday can't book until the following Friday.

Add three **required** invitee questions:
1. What made you book? *(one answer)*: LinkedIn post · Instagram · The Bottleneck newsletter · Someone referred me · Google search · Other
2. What kind of firm, and roughly how many people? *(one line)*
3. What's the one workflow that eats the most hours on your team? *(paragraph)*

Workflows → **Email reminders ON**: 24 hours and 1 hour before, to the invitee only. Leave every other workflow off: no follow-ups, no no-show emails.

Keep the existing Diagnostic event, but take it off the public page. It's the link you send *after* a free call.

## 2. Site (auctussystemsops.com repo)

- **Primary CTA everywhere:** "Book a free 20-minute call" → the new Calendly link with `?utm_source=site&utm_medium=cta&utm_campaign=site-free-call`.
- **Diagnostic section:** keep it and the $2,500 price (67% of buyers prefer published pricing, per Gartner via Demand Gen Report). Reword the button to "Start with a free call". Under it, one line: "Most Diagnostics start from a 20-minute call. If there's nothing worth fixing, I'll say so."
- **Closing-leak calculator: built.** It's at `os/auctus/inbound/market/leak-calculator/closing-leak.html`; rebuild it with `build.py`, which pulls nav, head and footer from the site's own insights page.
  - Copy it to `<site>/insights/closing-leak.html`, add a card on `insights/index.html`, add it to `sitemap.xml`, and deploy.
  - The math runs in the browser and nothing is collected or emailed. Its one CTA is the free call, tagged `utm_campaign=site-closing-leak`.
  - Checked 2026-10-07 at 390px: no horizontal scroll, math correct (60 files x 3h x $35 = $75,600/yr), and the slop score is 0.
  - After deploying, run `python os/auctus/inbound/inbound.py asset --id site-closing-leak --channel site --kind calculator --topic title --posted <date> --url https://auctussystemsops.com/insights/closing-leak`.
  - The booking link is still the current `strategy-call` slug. When the new free-call event exists, change `BOOK` in `build.py` and rebuild.

## 3. LinkedIn posts (the 6 Bottleneck drafts, 10-08 to 10-20)

Swap the closing line for: "If this is your closing desk, I do free 20-minute calls on where AI actually fits. Link in the comments." Put the Calendly link with that post's UTM (`utm_campaign=li-bottleneck-NN-slug`) in the first comment, not the post body. Research shows no-link-in-body posts score higher (Socialinsider, vendor data). The drafts live in `areas/content/`, which is outside TORQUE's walls. Edit them by hand, or have JARVIS do it.

## 4. When someone books (until the Calendly token works)

Copy the three answers into:

```
python bin/auctus/qualify.py --firm "<firm>" --first "<first name>" --source "<answer 1>" \
    --firm-type "<answer 2>" --headcount "<n or range>" --workflow "<answer 3>" \
    --asset <utm_campaign if any> --booked "YYYY-MM-DD HH:MM"
```

It returns fit, maybe or no, writes a reply draft to `areas/auctus/lambo/qualify/`, and logs the booking into the inbound layer. **Send the reply within 60 minutes.** You send it; nothing goes out on its own.

Once the token works, the next step is a Calendly webhook → `qualify.py`. That's a forge/stark build, routed when you want it.
