---
employer: Citadel
role: Discover Citadel
lane: s-and-t
status: watch
term: Two-day event (season not stated)
class_years: "\"first- and second-year undergraduates\""
eligible: yes
location: New York, London, Hong Kong or Singapore
seat: nyc
seat_note: "New York, London, Hong Kong or Singapore: select New York"
opens: ""
closes: ""
date_confidence: stated
score: 58
score_note: Class-year fit is exact and rare - "first- and second-year undergraduates" names him directly. What caps it hard is that it is INVITATION-ONLY with no application surface and no date published, so there is nothing to submit. A watch item by construction, not by preference. Replaces the phantom citadel-launch.md.
apply_url: ""
source_urls:
  - https://www.citadel.com/careers/programs-and-events/
lead_urls:
  - https://prospectrockpartners.com/early-insight-programs-for-2027/
crm_link: ""
packet: none
cv_variant: "BUYSIDE-SELLSIDE"
ats: ""
reviewed: ""
sourced: 2026-08-31
applied: ""
revisit: "2027-01-15"
program: insight
track_class: buy-side
st_track: "Trading / Citadel Securities if a track is offered"
track_call: keep
track_call_by: outcry
---

# Citadel — Discover Citadel

## Why this fits (or doesn't)

**This is the role `citadel-launch.md` should have been for the last three weeks.** That entry
named a programme that does not exist and sat at score 0 behind a 403. Rendering Citadel's own
page first-party this pass produced the real list — and exactly one of the ten programmes on it
states a class-year bar, which is this one, and it names him:

> **"An invitation-only, two-day event in New York, London, Hong Kong or Singapore for a select
> group of first- and second-year undergraduates."**

That is a genuinely good fit on the two dimensions this board cares most about — class year and
lane. It is a markets firm, it is a New York option, and it is aimed at exactly where he is.

**And it is still only a 58, because of one word: *invitation-only*.** There is no application
URL, no form, and no published date. Scoring this in the 70s because the eligibility line reads
well would be scoring a *description* rather than an *action*. **Nothing here is submittable**,
which is the definition of a watch item under ROLE-SPEC, not a matter of taste.

**Two siblings on the same page carry no class-year bar at all** and are worth naming because
they are competitive surfaces rather than invitations — **Trading Invitational** and the
**Fixed Income and Macro Central Bank Challenge** (two-day, New York City). Neither publishes a
date either. **Terminal**, an algorithm coding competition, is the third. If any of them opens a
registration surface, they are likely a better *action* than Discover Citadel is, precisely
because a competition is something you can enter and an invitation is not.

## Eligibility check

**Eligible on the stated bar.** Class of 2029, entering sophomore year Fall 2026 — he is a
second-year undergraduate for the 2026-27 academic year, which is inside *"first- and
second-year undergraduates."*

**But eligibility and access are different things here.** "Invitation-only" means the stated
class-year bar describes who *can* be selected, not who can apply. There is no route from
"eligible" to "applied" published anywhere on the page.

**Dates: none stated.** No programme on Citadel's overview page carries an open or close date.
Recorded blank, `date_confidence: stated` — the board is recording that the page states nothing,
not that it inferred nothing.

**Explicitly NOT boarded, and why:** the **Citadel Associate Program** is listed under
"Undergraduates & Early Careers" but states no class-year bar and reads as a full-time
post-graduation seat (*"Learn the skills, strategy and craft of investing"*). The four PhD/postdoc
programmes are structurally out.

## Referral path

**`areas/network/contacts/david-silber.md` — and it does NOT apply. Recording it so no future
pass re-litigates it.**

Silber is Head of Institutional Equity Derivatives at **Citadel Securities, LLC**. This board's
standing rule, set on that file and repeated across six role files, is that **Citadel Securities
is not Citadel** — they are separate firms. That rule is what makes the `dirk-willer.md` /
Citi match real, and it only means something if it is applied when it is inconvenient. **It is
inconvenient here. No referral path.**

## Log
- 2026-08-31 — **Sourced first-party from `citadel.com/careers/programs-and-events/`**, rendered
  in a real browser after WebFetch returned a flat 403. **Created as the replacement for
  `citadel-launch.md`, which was killed this pass because the programme it named does not
  exist.** Eligibility quoted verbatim; no date published; no application surface. Scored **58**
  — class-year fit is exact, but invitation-only with no submittable surface caps it below the
  packet line by construction. Note also that `citadel.com/careers/students/` **301s** to the
  programmes URL, so the source URL the old file carried had moved as well.
- 2026-10-01 — revisit: **inconclusive fetch artifact, not death — re-dated 5 days.** `citadel.com/careers/programs-and-events/` returned HTTP 403 to both WebFetch and a plain curl; so did `citadel.com/careers/programs-and-events/discover-citadel/`, `.../discover-citadel/apply` and `citadelsecurities.com/careers/programs-and-events/discover-citadel-securities/`. **Lead only (search-index snippets of Citadel's own domain, NOT retrieved, NOT a source):** an `/apply` URL exists for Discover Citadel, and the snippet reads *"must be a first-year or second-year student (with a graduation date between December 2027 – June 2029)"*, with US/Europe/APAC regional events and Sydney *"in early September 2026"*. **If that retrieves first-party it contradicts this file's "invitation-only, no application surface" premise** and puts his class (June 2029) inside the window — confirm in Kenneth's own interactive browser, not headless. Score held at 58, `watch`. `revisit: 2026-10-06`.
- 2026-10-07 — OUTCRY S&T insight sweep: citadel.com Discover page 403 to fetcher (one attempt). Aggregator (as of 2026-09-27) lists the US Discover with deadline 2027-03-05 and program early April 2027, NYC, first- and second-year undergraduates — estimated, not first-party. Not a 21-day item. revisit 10-06 -> 2027-01-15.
- 2026-10-11 - OUTCRY: S&T-only insight rule (Kenneth 2026-10-11). track_class=buy-side (multi-strategy fund + market maker; invitation-only, nothing to submit). Kept at watch. Apply ONLY through: Trading / Citadel Securities if a track is offered. Buy-side call is OUTCRY's (keep), pending Kenneth.
- 2026-10-16 - seat gate (Kenneth 10-16, NY only): seat=nyc (New York, London, Hong Kong or Singapore: select New York).
- 2026-10-27 (hunter scan, evening): first-party snippet of citadel.com/careers/programs-and-events/discover-citadel/ now shows a 2027 cycle: "first-year or second-year student (December 2028 - June 2030 graduation date)", deadline March 5, 2027, event early April 2027, New York. That is his window, and it contradicts "invitation-only" above: there is an application. citadel.com 403s to fetch, so this stays watch, not open. The /apply-for-discover-citadel-us-cap/ page still shows the 2026 cycle. Buy-side hedge fund: track_call needed before it can surface. Revisit 2027-01-15 stands; the S&T-native sibling is citadel-securities-discover-us-2027.
