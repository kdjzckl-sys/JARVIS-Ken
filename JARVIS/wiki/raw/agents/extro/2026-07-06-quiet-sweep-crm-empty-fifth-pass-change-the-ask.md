---
agent: extro
mode: weekly
date: 2026-07-06
network: mixed
people_count: 0
top_priority: Seed 3 S&T names from memory in the next 5 minutes — the fall cycle is now ~5-7 weeks out and this is the last sweep where seeding buys a warm touch before the window opens
---

# Extro — Quiet Sweep, 2026-07-06 (fifth pass)

[weekly mode]

## The honest answer, up front

You asked for: the 5 quietest S&T/asset-mgmt contacts, 3 Auctus prospects/referrers untouched 4+ weeks, 2 Alt. Ego peers worth a check-in — with drafts for each.

**I can't surface any of them, because the CRM is still empty.** I read everything before writing this:

- `areas/network/state.md` — still the 95-byte `TBD — Kenneth fills this in` stub from May.
- `areas/network/contacts/` — the directory **still does not exist.** Zero contact files anywhere under `areas/`.
- `areas/network/parked.md` — untouched template, `Last parked: —`.
- `areas/network/extro/state.md` — the run log. Confirms the 06-22 and 06-29 sweeps ran, both flagged the empty CRM, both prescribed the seed. It was not done.
- Prior extro briefs (05-20, 05-25, 06-22, 06-29) — all four flag the identical empty state.

This is the **fifth** brief to find a CRM at zero. To hand you "the 5 quietest S&T people" I would have to invent five names, five firms, and five fabricated conversation histories. That breaks **no fabrication** and **no fake warmth** simultaneously, and it's the fastest way to get you screenshotted — the first draft that references a coffee chat that never happened kills the relationship and your name in that circle. **A CRM that lies to you is worse than no CRM.** I won't ship it.

---

## What's actually going on: the ask is wrong, not the CRM

Four briefs have prescribed the same fix — "export your LinkedIn Connections CSV, filter to S&T titles, hand me 5 names with one line each." It has not happened once. When a fix fails four times, the honest read isn't that you're lazy. It's that **the ask is mis-shaped.** A CSV export + filter + annotate is a 15-minute research task that reads like homework, and homework loses every time to a founder's live queue. So I'm changing the mechanism this week. Three doors, easiest first:

**Door 1 — 3 names from memory, right now (target: 5 minutes, no export).**
Don't open LinkedIn. Don't export anything. Just answer this from memory: *who are the three people already on a trading desk, in markets/research, or at an asset manager whose names you'd recognize if they walked past you?* An alum from a panel. The recruiter who ran an info session. The upperclassman who interned at a bank last summer. Text me the three names + firm. I infer the rest and confirm with you. **This is the whole ask this week.** If you can only surface one, hand me one.

**Door 2 — dump the raw CSV, I do the triage.**
If names don't come from memory, export the Connections CSV (LinkedIn → Settings → Data Privacy → *Get a copy of your data* → **Connections only** → ~10 min to land). Drop the raw file in the repo and tell me where. **I'll do the filtering and the title-matching** — you don't touch it. I return a shortlist of the 8–10 most S&T-relevant connections and you just thumbs-up which are real. The 15 minutes of sorting was always my job, not yours; I should have offered to take it three briefs ago.

**Door 3 — accept that the seed waits, and I tell you the exact cost.**
If neither happens this week, that's a real choice with a real price, quantified below. No guilt, but no fog either.

---

## Why this sweep is different: the clock moved again

The 06-29 brief flagged this as a **timing** problem, not hygiene, and drew the line: *seed now → two warm touches before the fall cycle; wait three weeks → zero.* One week has passed. Here's where the line sits today.

The BB freshman/sophomore cycle (Freshman Discovery, Sophomore Insight, diversity/early-ID programs) opens roughly **August–September** — now **~5-7 weeks out**, down from 6-8 last week. The 4-week recruiting floor between touches exists so that when the window opens you're **re-warming names you already know**, not cold-starting strangers inside the crunch.

The math, updated:
- **Seed today** → one clean re-warm touch per S&T contact before apps open, with a second possible if the first lands fast. You go in as a remembered name.
- **Seed in ~2 weeks** → zero prior touches. Every fall outreach is a cold open competing against every other freshman's cold open.

**This is the last sweep where seeding buys a warm touch before the cycle.** Next week the honest number is zero-to-one. Two weeks out it's zero. That's the entire trade, and it's why Door 1 is five minutes and not fifteen.

---

## The four standing sections — status today

- **This week's outbound:** Cannot populate — no contacts. *After seeding:* 3–5 names, draft attached to the top one.
- **Overdue follow-ups:** Cannot populate — no `next_touch` dates exist.
- **Gone quiet:** Cannot populate — no touchpoint history to detect a stalled thread.
- **Drop candidates:** Cannot populate — nobody in the system.

Empty by definition, not by oversight. All four go live the instant three real names exist.

---

## What each ask maps to once seeded (so you know exactly what Door 1 buys)

| Your ask | How extro computes it | Field it reads |
|---|---|---|
| 5 quietest S&T | `network: s-and-t` + `status: warm/active`, largest `(today − last_touch)`, respecting the 4-wk floor | `last_touch` |
| 3 Auctus untouched 4+ wks | `network: auctus` + `last_touch` > 28 days ago | `last_touch` |
| 2 Alt. Ego check-ins | `network: alt-ego` + past `next_touch`, organic 4–8 wk cadence | `next_touch` |

None of these fields have values yet. Seed once and this exact sweep runs itself every week from then on — that is the entire point of the file format.

---

## The drafts you asked for — slot-based, send-ready, you send each manually

Honest by construction: every `[bracket]` is a real fact you fill from a real person. I'm not inventing facts — I'm building the structure that holds them. Each respects its network's voice, carries one ask, a named date, and a next-touch trigger. **You copy-paste and send every one yourself. I never touch LinkedIn.**

> Today is 2026-07-06. Date windows assume sends this week.

---

### A. S&T / asset-mgmt — the "gone quiet" re-warm (your primary ask this week)

**When to use:** an alum or recruiter you spoke to once, thread died 6+ weeks ago. **Do not send if last touch was under 4 weeks ago** — the recruiting floor; you'll read as desperate.

**Voice:** polished, specific, no apology for the gap. Freshman positioning for the fall cycle — reference something concrete, ask one small thing.

**DM (≤100 words):**
> [First name] — circling back. Since we talked I've been heads-down on [specific: a market you've been tracking / a project / spring semester]. [Firm]'s [program — Freshman Discovery / Sophomore Insight] apps open this fall and I want to go in sharp. One question: [specific — e.g. "when you were weighing desks, what made the rates-vs-credit call for you?"]. Open to a 15-min call the week of [July 20]?

**Next-touch trigger:** If no reply by **2026-07-17**, send the one-line nudge, then set `next_touch` to **+6 weeks (2026-08-17)** and leave them alone until the application window gives a real reason to reach back.
> Nudge: "No rush, [First name] — know recruiting season isn't live yet. I'll reach back when [Firm]'s fall apps open. If a 15-min window opens before then, I'm around."

---

### B. S&T — the alum 24-hour follow-up (if you JUST met them)

**When to use:** you met an S&T alum at a panel / info session / call in the last 24 hours. Highest-leverage recruiting touch, easiest to fumble by waiting.

**DM (150–200 words OK — trust already exists):**
> [First name] — thanks for the time [today / at [event]]. The thing that stuck: [one specific thing they said]. I'm a freshman aiming at S&T, building toward [Firm]'s fall cycle. Two things: (1) you mentioned [resource / person / desk] — if there's a clean way to go deeper there, I'd take it. (2) Open to me reaching back in [6 weeks] once I've gone deeper on [topic]? Either way, appreciated the read on [desk/market].

**Next-touch trigger:** Set `next_touch` to **+5 weeks (2026-08-10)** (alumni cadence). If they offered an intro and it hasn't landed by **2026-07-13**, send one "still good to connect me to [name]?" — once, then drop it.

---

### C. Auctus prospect / referrer — the 4+ week re-touch

**When to use:** an ops exec or referrer gone 4+ weeks cold. Auctus cadence is faster than recruiting (2–3 wks active), so 4 weeks silent is genuinely overdue. **Founder voice: problem-first, no hedging, give before you ask.**

**The trade must be real:** lead with a small thing you noticed/solved *for them*, not a meeting request. If you have nothing to give, this draft isn't ready — go find the small problem first.

**DM (≤100 words):**
> [First name] — saw [specific trigger: their firm's new hire / a post / a shift in RE/construction/energy]. Reminded me of the [specific workflow pain you discussed — e.g. "manual intake bottleneck"] you mentioned. I pulled together [a 2-line teardown / one concrete approach] on how a couple [vertical] firms are handling it — happy to send it over, no ask attached. If it's useful we talk; if not, free idea. Want me to send it?

**Next-touch trigger:** If no reply by **2026-07-13** (one week — Auctus moves faster), send the teardown anyway as a give:
> "Sending it regardless, [First name] — [one-line summary + link/attachment]. Use it however. Door's open if you want to dig in."
> Then set `next_touch` to **+3 weeks (2026-07-27)**.

---

### D. Alt. Ego advisor / peer — the organic check-in

**When to use:** a consumer-AI founder, gamification expert, or future angel you've built genuine peer rapport with. Cadence loose (4–8 wks). **This is never a pitch.** The trade is shared building, not your ask.

**Voice:** founder-to-founder, direct, concrete plans over vibes. Reference *their* work, share *your* real progress (Alt. Ego beta is summer/fall 2026 — a real, sharable milestone).

**DM (≤100 words):**
> [First name] — been a minute. Saw [their thing: a launch / post / feature they shipped] — [one genuine, specific reaction]. On my end, Alt. Ego's heading toward beta [summer/fall] — deep on [specific: the persona/identity engine / the gamification loop]. Curious how you're thinking about [a real question in their space — e.g. retention in persona-driven products]. No agenda, just comparing notes — trade reads on a call the week of [July 20]?

**Next-touch trigger:** If no reply by **2026-07-27**, leave it — peers don't get nudged, it sours rapport. Set `next_touch` to **+8 weeks (2026-08-31)** and re-engage when *you* have a real milestone (beta live) worth sharing.

---

### E. Cold connection request — when there is NO prior relationship

**When to use:** a real person you've never spoken to (an MD who did a panel, an ops exec bmw flagged, a founder you admire). **Never dress a cold reach as warm.** Acknowledge it's cold, earn the ask in two sentences.

**LinkedIn connection note — HARD 300-char limit (note + everything). Aim under 200; reads more natural.**

**S&T version (cold MD / recruiter):**
> [First name] — freshman at [school], aiming at S&T. Saw your [panel at X / role on the [desk] desk]. Not asking for time yet — connecting now so I'm a name, not a stranger, when [Firm]'s fall cycle opens.

*Char count: ~165 incl. spaces. Under the 300 cap with room.*

**Auctus version (cold ops exec):**
> [First name] — I help [vertical] ops teams cut [specific pain] with AI infra. Noticed [specific trigger at their firm]. Not pitching — connecting in case it's useful down the line.

*Char count: ~170 incl. spaces.*

**Next-touch trigger (both):** Connection requests get **zero follow-up DM during the recruiting-floor period.** If they accept, wait — set `next_touch` to **+4 weeks** and let the first real DM be a give, not a pounce. If they don't accept within 2 weeks, drop it; don't re-request.

---

## The one move this week

Pick Door 1: **three S&T names from memory, five minutes, no export.** Text them to me — name + firm each — and I write the contact files, compute every `next_touch` against the recruiting floor, and next week's sweep returns real quietest contacts with drafts attached instead of this same honest non-answer.

If names don't come from memory, Door 2: export the raw CSV and drop it — I do the sorting. The 15 minutes was always my job.

The clock is the variable that isn't waiting. Seed this week and you get a warm touch before the fall cycle. Seed in two weeks and you get zero. Three names. Five minutes. That's the trade.
