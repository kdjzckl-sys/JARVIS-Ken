# LinkedIn profile: the page every post sends people to (draft)

**Status:** draft by TORQUE, 2026-10-07. Kenneth edits his profile by hand; nothing here touches LinkedIn. OUTCRY reviews the headline before it changes, because the same profile carries S&T recruiting.

**Why now:** the 6 Bottleneck posts start 10-08. The path is post → profile visit → DM or booking. A title-agency owner who clicks through and sees a student/recruiting profile with no offer is lost at that step, and the inbound layer can't see the loss.

**Ground rules:**
- Claim nothing that isn't true today. That means zero paying clients, so no "helped X firms" and no results.
- Credibility comes from the specific vertical numbers, not from a title.
- One profile has to serve two readers: a 45-60-year-old NJ title or mortgage owner, and an S&T recruiter. Both of them reward the same thing: someone who can say exactly what they work on.

## Headline (220 characters max). Pick one

**A: business-led, recruiting-safe (recommended)**
> Founder, Auctus Systems & Ops: AI for NJ/NY title and mortgage closing desks | Writing The Bottleneck: Real Estate | Math Finance, Seton Hall

**B: recruiting-led**
> Mathematical Finance, Seton Hall '29 | Founder, Auctus Systems & Ops (AI ops for NJ title & mortgage firms) | The Bottleneck newsletter

**C: problem-led**
> I find the hours a closing desk loses to chasing payoffs, documents and status calls, and build the fix | Founder, Auctus Systems & Ops | Seton Hall

A puts the vertical in the first 60 characters, which is what shows next to a post and a comment. B is the safer pick if OUTCRY judges that recruiters skim for school first. C reads best to an owner but tells a recruiter the least.

## About (first 3 lines show before "see more")

> I work on one problem: the post-contract work at NJ and NY title agencies and mortgage shops. Payoffs, document chases, status calls, the 59 steps after the offer is accepted.
>
> Each week I write The Bottleneck: Real Estate, one sourced number about where that time goes. Through Auctus Systems & Ops I measure it inside a firm and build the fix: a one-week, $2,500 diagnostic, credited to the build, and it starts with a free 20-minute call.
>
> I'm also studying Mathematical Finance at Seton Hall. If you run a closing desk and want to know whether AI fits it, book the call below. If it doesn't fit, I'll say so.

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
