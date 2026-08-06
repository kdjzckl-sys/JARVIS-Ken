---
agent: pirate
date: 2026-08-06
slug: stillman-mentor-roster-is-public-and-the-sitemap
area: network/alumni
entities: ["Seton Hall University", "Hall Street Fund", "Stillman School of Business"]
verified_adds: 4
coordination_rows: 1
unverified_adds: 4
drafts: 4
sent: 0
---

# The Stillman mentor roster is public — and the sitemap ends URL guessing

**Mode: source + draft.** Nothing was sent. Kenneth sends every touch.

## The headline

This CRM has spent eight days asking for the **Stillman Executive Mentorship roster**. It has been
called "the highest-yield sourcing surface available," listed as **Route 1 item #2**, written into
Draft S, and described four separate times as *"not a web-sourcing target — ask Stillman."*

It is published in full at
`https://advancement.shu.edu/get-involved/business-mentorship-program.html`, and it prints, per
mentor: **`Name 'YY` + current title + current firm**. Roughly 33 people, every one of them a
documented, opted-in, **unpaid volunteer to Stillman students**.

That combination is rare enough to be worth naming. The **class-year wall** recorded on 2026-08-03
says Seton Hall publications print years and firm pages print current titles, and the two
populations barely overlap. This page is a Seton Hall publication that prints **both**, for people
who have **already said yes to the university once**. It is the best-shaped alumni document found
since the Board of Regents releases, and it is a **standing** page rather than an annual one.

## The four adds

| Name | Seat | Handling |
|---|---|---|
| **Mark Janiak '16** | AVP, **Blackstone** | Best seat of the four. **Division not published anywhere — Draft AB asserts none.** Not in BrokerCheck. |
| **Marcelo España '20** | Senior BD Associate, **GoldenTree Asset Management** | BrokerCheck shows a current registration with **Foreside Fund Services** (NY + Union NJ) — the third-party distributor many managers use. Corroborates; does not contradict. |
| **Jake Kohler '16** | VP, **Business Manager, Bank of America** | Deliberately **not** invited to Nov 4. Gets the **judge** ask instead. |
| **Steven N. Catudal '19** | Associate, **Oliver Wyman** | Seat stated honestly: FS strategy consulting, not markets. Sourced, not drafted. |

**España's why-them is the most interesting thing added this pass.** This pipeline holds investors,
advisers, traders and lawyers — and **not one person who has ever had to go and raise the money**. A
room that manages a $155k book it was handed is exactly the audience for whom "somebody had to sell
this fund to an allocator" is a genuinely new idea.

**Kohler is a deliberate ask-cost decision, not a downgrade.** A business-manager seat is the
operating side of a trading business: headcount, P&L attribution, risk limits, why a desk exists.
That is interesting, and it is a *bad* answer to "what does your day look like" sitting next to a
private-credit AVP. He is worth more as a pitch-round judge than as a fourth panel voice.

## The coordination call — read this before any send

**`extro` worked this exact roster on 2026-07-31 and owns Christopher Oelz '83** (VP, The GMS Group,
municipal bond dealer, CRD 1216642) with a **live first touch dated 2026-09-10**.

He is recorded in `pipeline.md` as **RESERVED — NO PIRATE TOUCH**. Two approaches from the same
student to the same alum in the same month, from two different angles, is worse than no approach: it
tells a 42-year veteran that the person contacting him does not keep track of himself.

extro also deliberately **held** España and Janiak under a "one door per board" rule. That rule
governs **extro's lane** — Kenneth building his own 1:1 network. It does not govern this one. A Hall
Street Fund panel invite is an institutional ask, on behalf of a fund, from a different seat, to a
different end. Both are drafted here, and the reasoning is written into both CRMs.

## The reusable finding: stop guessing Seton Hall URLs

**`https://www.shu.edu/sitemap.xml` resolves.** 3.5 MB, **40,184 URLs**, fetchable with `curl` and a
browser user-agent, and declared in `robots.txt`. `advancement.shu.edu/sitemap.xml` exists too.

```bash
curl -s -A "Mozilla/5.0 Chrome/126.0" https://www.shu.edu/sitemap.xml -o sm.xml
grep -o '<loc>[^<]*</loc>' sm.xml | sed 's/<[^>]*>//g' > urls.txt
grep -iE 'advisory-council|/business/alumni-|/alumni/news/' urls.txt | sort -u
```

The 2026-08-05 pass guessed six advisory-council URLs, got six 404s, and concluded the councils "are
not discoverable by URL guessing." They were one grep away. What enumeration settled in a single
pass, permanently:

- There are **exactly twelve** `shu.edu/business/alumni-*.html` profile pages. The six unread ones
  were fetched and are **all out of scope on seat**. The "Meet Our Alumni" family is **closed** — by
  enumeration, not by reading until bored.
- There are **exactly three** university advisory councils with public rosters. The business
  centres — International Business, Micah, Innovation & Entrepreneurship, Market Research, and the
  **Center for Securities Trading itself** — publish **no advisory board at all**. The 08-05 plan to
  enumerate centre councils is complete and the answer is nothing.
- `shu.edu/finance/` has four pages; `shu.edu/trading/` has four. Neither has a news feed.

## The routing surface, which may matter more than the four names

`https://www.shu.edu/alumni/volunteer-opportunities.html`. Seton Hall Advancement runs:

1. A **volunteer interest database** — a standing list of alumni who have raised their hand.
2. A live menu of current opportunities that already includes **"Stillman Seniors Assessment
   Panels"** and **"Thriving Transition Panelist."**
3. A **Pathfinders Shadowing Program** — *"host a student at your workplace."*

Point 3 is the **desk trek**, which has sat at #5 on the cheapest-to-costliest list, the most
expensive format, marked "warmest relationships only," with **no route to it**. It turns out to be an
existing programme with existing volunteers and a named owner: **Dorothy Lee, Director of Volunteer
and Strategic Engagement.** A group visit is a Pathfinders visit with the group size changed.

**Her email is obfuscated on the page and was not constructed.** Kenneth copies it off the live page.

## Drafts — four, none sent

| # | To | Ask | Channel | Send |
|---|---|---|---|---|
| **AA** | Dorothy Lee, Advancement | Markets names off the volunteer database + can Pathfinders host 8–12 analysts | Email | **Mon Aug 10** |
| **AB** | Mark Janiak '16 | Nov 4 panel seat | LinkedIn, **294/300** | Wed Aug 12 |
| **AC** | Marcelo España '20 | Nov 4 panel seat | LinkedIn, **279/300** | Wed Aug 12 |
| **AD** | Jake Kohler '16 | Judge one 30-min pitch round | LinkedIn, **293/300** | Wed Aug 19 |

Follow-ups AB2 (238), AC2 (212), AD2 (219) written; one each, then `quiet`, then next touch a
semester out.

**AA goes first, ahead of the LinkedIn batch, on purpose.** If Advancement answers, the Nov 4 invite
list changes and some of those notes should not go out as written.

## The binding constraint, in one line — and it changed shape today

**Nov 4 is 12.6 weeks out, needs 3 panelists, has 0 confirmed and 0 sent, and now carries ten
written invites, every one of them to an individual — an eleventh does not fill a chair.**

What changed is that **Draft AA is the only draft in this file that can produce more than one yes.**
Ten LinkedIn notes fill a panel only if three of ten land. One reply from an office that already
maintains a list of volunteers can fill it outright.

Two things did not change, and both are Kenneth's, not `pirate`'s:

1. **The Aug 12 send date is six days away.** Past Labor Day, a securitized-products salesperson's
   and a bulge-bracket director's September are gone.
2. **`[FILL: N]` is empty for the eighth consecutive run.** It is one number Kenneth already knows,
   it appears in every draft including AA, and it is the single line that makes the room real to an
   alum.

## Dry, and now closed

Many Are One honoree list (fully extracted, all schools — ~120 alumni, **class years only, never
firms or titles**; a lookup tool, not a discovery surface). All seven remaining Latino Institute
council-welcome articles — **zero markets, vein closed**. `/alumni/news/` fully enumerated, 89 slugs,
zero markets alumni. The two `www.shu.edu`-hosted Alumni Briefing PDFs. The H.A.L.L. page — **no 2025
or 2026 Murray Forum exists**. Three Advancement event-registration pages, all empty shells. The
alumni webinar series, on hold.

**One correction to the record.** The 2026-07-30 note says the CFA Research Challenge article "refers
to industry judges without naming a single one." That is true of the **win** article and false of the
**competition-preview** articles, which name the team's industry mentors — that is where **David L.
Dineen, CFA** came from, a working buy-side PM who already volunteers to the Stillman CFA team. Read
every CFA Challenge article Seton Hall publishes, not just the wins.

## Long-horizon observation (not a draft, not an ask)

Several firms in this pass run operational problems of the kind Auctus solves. Noted and stopped, per
the separation rule. Nothing in this pipeline goes near an Auctus pitch — the fund relationship is
the fund's.
