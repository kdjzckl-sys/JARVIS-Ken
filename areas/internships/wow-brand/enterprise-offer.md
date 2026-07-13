# WOW Brand — Automated Podcast Guest-Acquisition Engine
### Enterprise proposal · prepared by Kenneth Lionel · 2026-07-08

> **Thesis.** The team's real product is the podcast. Right now the team spends most of its hours
> *finding and chasing guests* — cold email, cold call, IG DMs, one owner at a time. This proposal
> replaces the manual top-of-funnel with an automated engine that sources verified owners,
> personalizes every invite off a real hook, and hands the team a call-ready queue. The team stops
> prospecting and starts *booking and producing*. Volume goes up; the podcast gets better.

---

## 1. The problem, in numbers

The guest-acquisition motion today is human-bound at every step:

| Step | Done how today | Human cap |
|------|----------------|-----------|
| Find owners | Manual IG hashtag scroll + Google | ~30–50 prospects/rep/day, unqualified |
| Research the hook | Manual, per prospect | the bottleneck — skipped under time pressure → generic outreach |
| Write the invite | Copy-paste template, lightly tweaked | ~15–25 personalized emails/rep/day |
| Follow up by phone | Manual | whatever's left after the above |

*(Ranges are planning assumptions to validate against WOW's real numbers — replace with actuals.)*

The binding constraint isn't effort, it's that **personalized volume and podcast production compete
for the same hours.** Every hour spent hunting a guest is an hour not spent making the show better.
Generic blast is the usual escape valve — and it books poorly, because "come on our podcast" only
works when the owner believes *you actually know their business.*

---

## 2. What the engine does

A pipeline of specialized agents that runs the funnel to the point a human is genuinely needed —
the phone call.

```
  SOURCE            PERSONALIZE           BOOK
  (agent swarm) ->  (agent per channel) ->(WOW team)
  ----------        ---------------       -----------------
  Verified NJ/NY    Invite email built    Phone follow-up
  SMB owners by     on the REAL hook +    off the drafted
  vertical + IG     WIIFM; phone          script; book the
  hashtag. Owner,   follow-up script.     guest; log outcome.
  direct phone,     Nothing sends.
  email, IG, hook.
```

1. **Source.** Parallel agents sweep NJ/NY metro by vertical (automotive, retail/food/personal-care,
   home & trade services), prospecting owner-operated SMBs — prioritizing those with an active
   Instagram presence (already sold on exposure = an easier yes). Every lead clears a **verification
   gate**: real owner name, a direct line that reaches the owner, a deliverable email, and a
   specific, findable **hook** (award, milestone, origin story, niche, community angle). No fabricated
   contacts — a lead that can't be verified doesn't ship.
2. **Personalize.** For each verified owner, an agent drafts the guest-invite email — leading with
   the hook and the owner's WIIFM (free exposure, a clip library, borrowed authority, a network of
   featured owners) — plus a matched **phone follow-up script**. Draft-only.
3. **Book.** The team works a call-ready queue: owner, direct line, the hook, the drafted email
   already sent or ready to send, and the script. The human does only the part a human is best at.

---

## 3. Why these book better than blast

The moat is personalization *at volume*, which was impossible by hand:

- Every invite names a **real, specific detail** about the owner's business — the thing that makes
  the "you'd be a great guest" line credible instead of templated.
- Discovery is **Instagram-native**: owners already posting have self-selected as people who value
  exposure. The invite meets them where the appetite already is.
- The ask is a **gift, not a pitch** — free promotion to a business-owner audience. Framed right off
  a genuine hook, a warm guest invite converts materially better than cold sales outreach. *(Positive-
  reply and booking rates to be measured on the first cohort and reported back — no invented numbers.)*

---

## 4. Volume math (the case)

- **Human today:** ~15–25 genuinely personalized touches/rep/day, with the hook often skipped.
- **Engine:** sources + personalizes **40–60+ fully packaged, hook-personalized invites per run**,
  scaling with the number of agents — and the human's hours redeploy entirely to the phone, the
  highest-value and least-automatable step.
- **Net:** the team's booked-guest throughput becomes limited by *call capacity*, not by
  prospecting-and-writing capacity. That is the whole point — move the bottleneck to the step worth
  a human's time.

First live batch (today): **~60 verified NJ/NY owners across 3 verticals**, each packaged with an
invite email + call script. That's the proof cohort.

---

## 5. What WOW Brand gets (deliverables)

- **A call-ready guest queue** (`leads.csv`) — ranked, deduped, verified: business, owner, direct
  phone, email, IG handle, city, the hook, confidence.
- **A packaged outreach file per lead** (`outreach/<slug>.md`) — the personalized invite email + the
  phone follow-up script, ready for a human to fire.
- **Vertical coverage** across NJ/NY metro, extensible to any market or niche the show wants next.
- **A nightly refill loop** — the engine tops the queue back up as the team works it down, so the
  team never runs dry.
- **A verification gate** so nobody wastes a call on a bad number or a non-owner.

---

## 6. How it's built (tech)

- **Agent swarm** — specialized sourcing + personalization agents run in parallel, one per vertical,
  each writing a verified lead file. Consolidated, deduped by phone, and packaged automatically.
- **Verification gate** — a lead ships only with a real owner, a direct reach, a deliverable email,
  and a specific hook. Machine-checked; no fabrication.
- **Draft-only by design** — the engine never sends. Every email and call script is drafted for a
  human. This is a hard architectural rule, not a setting.
- **CRM-ready** — the lead store is a flat, portable CSV (drops into any CRM/sheet the team already
  uses) with a `status` field (`sourced` → `packaged`) so progress is always visible.
- **Nightly loop** — a scheduled runner drives the pipeline to a target and refills; a gate defines
  "done" so it runs unattended without going off the rails.

---

## 7. Guardrails (why this is safe to run)

- **No auto-send.** CAN-SPAM / TCPA exposure stays with a human in the loop; the engine drafts.
- **No headless Instagram automation.** IG discovery *seeds* the list; any DM is sent by a person
  (automated IG actions get accounts banned — non-negotiable).
- **Phone calls are consent-clean** — follow-ups only, off a script, to numbers sourced from public
  business listings.
- **Verification gate** blocks fabricated or unreachable contacts before they cost the team a call.

---

## 8. Rollout

| When | Milestone |
|------|-----------|
| **Today** | Engine live. First cohort (~60 verified NJ/NY owners, 3 verticals) sourced + packaged. |
| **Week 1** | Team works the queue; we measure real positive-reply + booking rates and tune the hook/copy against what actually books. |
| **Weeks 2–4** | Scale verticals + markets; nightly refill loop keeps the queue full; add a second geo. |
| **Month 2+** | Extend to any niche the show wants; layer in a lightweight booking-outcome log to close the feedback loop (which hooks book → source more of those). |

---

## 9. Packages (if productized beyond the internship)

*Illustrative — for when this becomes a service WOW sells or Kenneth runs as a system. Set to WOW's
economics.*

| Tier | What | Fit |
|------|------|-----|
| **Pilot** | One vertical, one market, ~60 packaged invites, 2-week measure | Prove the motion |
| **Growth** | 3 verticals, nightly refill, ~200+ packaged/wk, tuned copy | Full team throughput |
| **Enterprise** | Multi-market, multi-niche, CRM integration, outcome feedback loop, weekly reporting | Podcast at scale |

---

## 10. KPIs / SLA

- **Packaged invites/week** (engine output) — the gate's number.
- **Positive-reply rate** (measured, not assumed).
- **Booked guests/week** — the real scoreboard (team-owned).
- **Verified-contact accuracy** — % of numbers that reach the owner (target ≥ 90%).
- **Time-to-refill** — queue never runs dry.

---

**Bottom line.** WOW Brand's team should be producing the podcast and booking guests — not hunting
and typing. This engine does the hunting and typing at volume, with real personalization, and hands
back a call-ready queue. It's live today with a 60-owner proof cohort. The only human steps left are
the two that should stay human: the call, and the show.
