# Auctus as an AI consultancy (2026-11-13)

Kenneth, 11-13: "frame the website and instagram and everything else Auctus as an AI consultancy".

Kenneth, 11-14: "since I'm targeting higher revenue clients should we be AI consultancy for owner-run businesses". Asked which line to use, he chose **"mid-market"**, the standard term for $10M-$1B companies. "Owner-run businesses" read small. Every line below uses mid-market.

**What changes.** The category, nothing else.
- **Before:** "Growth operator for owner-run businesses" (site), and "AI operations for small and mid-market firms" (signature and email footer).
- **After:** **"an AI consultancy for mid-market companies."**

**What doesn't change.**
- The offer: free call, Diagnostic, fixed-fee build, optional run.
- The prices and the call hours.
- The proof rules.
- The voice: Kenneth talks in the first person and names the number each install moves.

**The one difference to keep.** Most AI consultants hand over a strategy deck and leave. Auctus finds where AI pays, builds it into the tools the team already uses, and measures the same number after it ships. Every surface carries that line in some form, because "AI consultancy" on its own sounds like slides.

## Core lines (copy these; don't paraphrase per surface)

| Use | Line |
|---|---|
| Category | AI consultancy |
| One-liner | Auctus Systems & Ops is an AI consultancy for mid-market companies. |
| What we do | We find where AI saves your team hours and recovers lost revenue, build it into the tools you already use, and measure the result. |
| Difference | A consultancy that builds, not one that hands you a deck. |
| Proof posture | Every install is tied to a number you already track. |
| Short descriptor (signature, footers) | AI consultancy for mid-market companies |
| Email identity line | I run Auctus Systems & Ops, an AI consultancy in Hoboken. |
| CTA | Free 20-minute call |

## Per surface

**Website** (auctussystemsops.com). Patch: `os/auctus/site/`. ANVIL applies and pushes it.
- `<title>`, og:title and JSON-LD WebPage name: "AI consultancy for mid-market companies | Auctus Systems & Ops".
- Meta description: "Auctus is an AI consultancy for mid-market companies. We find where AI saves hours and recovers revenue, then build it into your tools. Book a free 20-minute call."
- Hero kicker: "AI consultancy · Tri-State first, nationwide". The H1 stays ("Take back the hours. Grow the top line."). The sub opens with the category.
- Stance block: "A consultancy that builds, not a deck."
- Principal: "One consultant, start to finish."
- Footer tagline: "AI consultancy. Tri-State first, nationwide remote."
- JSON-LD ProfessionalService description: leads with "AI consultancy".
- New: the revenue-leak and time-savings calculator (`#calculator`).
- Fixes the stale hero fact "Fri & Sat / Call days".

**Instagram** (@auctussystemsandops). Kenneth edits the profile by hand.
- **Name field** (searchable): `Auctus | AI Consultancy`
- **Bio:**
  ```
  AI consultancy for mid-market companies.
  We find where AI saves hours and recovers lost revenue, then build it into your tools.
  Free 20-min call ↓
  ```
- **Link.** The Linktree, or one direct link.
  - Tile 1: "Book a free 20-min call" → `https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=instagram&utm_medium=reel&utm_campaign=ig-reels`
  - Tile 2: "Revenue leak calculator" → `https://auctussystemsops.com/?utm_source=instagram&utm_medium=bio#calculator` (the UTM goes before the `#`, or analytics never sees it)
  - Delete the dead Calendly tile.
- **Category:** "Business consultant" (Instagram's closest category).
- **Reels:** the end card reads "Auctus Systems & Ops · AI consultancy". Captions close with "AI consultancy for mid-market companies" where it fits.

**LinkedIn.** Kenneth pastes these himself (no automation).
- **Kenneth's headline:** "Founder, Auctus Systems & Ops · AI consultancy for mid-market companies · Math Finance, Seton Hall"
- **Company page tagline:** "AI consultancy for mid-market companies"
- **Company page about**, first line: "Auctus Systems & Ops is an AI consultancy. We find where AI saves your team hours and recovers lost revenue, build it into the tools you already use, and measure the result."

**Email.**
- Outlook signature `Auctus.htm` / `.txt`, line 3: "AI consultancy for mid-market companies".
- Unsent Auctus drafts: the same footer line.
- The identity line becomes "Auctus Systems & Ops, an AI consultancy in Hoboken". Only drafts that still match the old text are touched, and each must pass the 120-word voice check.

**The Bottleneck newsletter.** The author line stays as is. The masthead footer can say "From Auctus Systems & Ops, an AI consultancy." That's a `bin/newsletter` template change, so it's in scope next Tuesday.

## Rules that still hold

- No pricing in reels or posts. The site keeps its own pricing copy.
- Don't claim a team, offices or clients Auctus doesn't have. "Consultancy" names the category; it's not a headcount claim. The site keeps saying "I".
- Every number on any surface is either the visitor's own input (the calculator) or cited.
