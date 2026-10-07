# LinkedIn profile: the page every post sends people to (draft)

**Status:** draft by TORQUE, 2026-10-07. Kenneth edits his profile by hand; nothing here touches LinkedIn. Headline and About were reviewed by OUTCRY (the same profile carries S&T recruiting); its edits are applied below. Never add "recruiting for S&T" anywhere on the profile, because it tells title owners you're leaving.

**Why now:** the 6 Bottleneck posts start 10-08. The path is post → profile visit → DM or booking. A title-agency owner who clicks through and sees a student/recruiting profile with no offer is lost at that step, and the inbound layer can't see the loss.

**Ground rules:**
- Claim nothing that isn't true today. That means zero paying clients, so no "helped X firms" and no results.
- Credibility comes from the specific vertical numbers, not from a title.
- One profile has to serve two readers: a 45-60-year-old NJ title or mortgage owner, and an S&T recruiter. Both of them reward the same thing: someone who can say exactly what they work on.

## Headline (FINAL: OUTCRY verdict, 2026-10-07)

> Mathematical Finance, Seton Hall '29 | Co-VP, Hall Street Fund | Founder, Auctus Systems & Ops: AI ops for NJ/NY title & mortgage firms | Writing The Bottleneck: Real Estate

173 characters. OUTCRY vetoed A (business-led) and C (problem-led) because neither carries a markets signal, and S&T contacts see the headline on invites and DMs. Verdict file: `os/career/routed/2026-10-07-linkedin-headline-verdict.md`.

**What Auctus loses:** in a truncated feed (~60 characters) the post shows the school, not the vertical. The posts themselves and the About section's first line carry the vertical, which covers most of that. Kenneth can overrule it.

**Before you edit:** screenshot the current headline so the change can be reverted.

## About (first 3 lines show before "see more")

> I work on one problem: the post-contract work at NJ and NY title agencies and mortgage shops. Payoffs, document chases, status calls, the 59 steps after the offer is accepted.
>
> Each week I write The Bottleneck: Real Estate, one sourced number about where that time goes. Through Auctus Systems & Ops I measure it inside a firm and build the fix: a one-week, $2,500 diagnostic, credited to the build, and it starts with a free 20-minute call.
>
> I study Mathematical Finance at Seton Hall and co-lead the Hall Street Fund, our student investment fund. If you run a closing desk and want to know whether AI fits it, book the call below. If it doesn't fit, I'll say so.

(The 59 steps come from Bottleneck issue 02: NAR's items 121-179.)

## Featured section (in this order)

1. **Link:** "Free 20-minute call: where AI fits your closing desk" → the Calendly link with `?utm_source=linkedin-personal&utm_medium=profile&utm_campaign=li-profile-featured`
2. **Link:** "The closing-leak calculator" → `https://auctussystemsops.com/insights/closing-leak?utm_source=linkedin-personal&utm_medium=profile&utm_campaign=li-profile-featured`. Do this only once the site patch is live; until then the page 404s.
3. **Link:** "The Bottleneck: Real Estate" → `https://auctussystemsops.com/newsletter/?utm_source=linkedin-personal&utm_medium=profile&utm_campaign=li-profile-featured`

Register them once so a booking from the profile gets credited:
```
python os/auctus/inbound/inbound.py asset --id li-profile-featured --channel linkedin-personal --kind profile --topic title --posted <date> --url https://www.linkedin.com/in/kenneth-lionel73
```

## Experience entry: Auctus Systems & Ops

> Founder · NJ/NY
> AI operations for title, settlement and mortgage firms. Diagnostic (one week, $2,500, credited to the build), then a scoped build. Publisher of The Bottleneck: Real Estate (weekly).

No client names and no outcome claims until there is a paying client to cite, with permission.

## Not doing

No "open to work" frame, no buzzword skills list, no follower bait. And no LinkedIn creator-mode or newsletter-on-LinkedIn setting, because that would split the newsletter list off the site's.
