---
agent: extro
mode: weekly
date: 2026-06-22
network: mixed
people_count: 0
top_priority: Seed the CRM — the quiet-scan you asked for is impossible until real contacts exist
---

# Extro — Quiet-Scan + Re-Engagement Drafts, 2026-06-22

[weekly mode]

## The honest answer first

You asked for: the 5 quietest S&T contacts, 3 stale Auctus prospects/referrers, 2 Alt. Ego peers worth a check-in — with drafts for each.

**I can't produce that list, because there is no list.** The CRM is empty. I read everything before writing this:

- `areas/network/state.md` — still the 95-byte TBD stub from May. No contacts, no open threads.
- `areas/network/contacts/` — the directory does not even exist. Zero contact files anywhere in `areas/`.
- `areas/network/parked.md` — untouched template.
- Prior extro briefs (2026-05-20, 2026-05-25) — both flagged the same empty state and laid out the seeding workflow. **It was never run.** That's the real finding this week: it has been ~4 weeks since the seed was prescribed and the CRM is still at zero.

To "surface the 5 quietest people," I'd have to invent five names, five firms, and five fake conversation histories. That breaks two hard rules — no fabrication, no fake warmth — and it's the single fastest way to get you screenshotted: the first time you send a draft that references a coffee chat that never happened, the relationship is dead. So I won't. **A CRM that lies to you is worse than no CRM.**

What I *can* do, and have done below, is give you (1) the exact seeding move so next week this scan is real, and (2) network-matched draft templates so the moment you slot in a real name, the message is ready. The drafts are built on slots, not invented people — nothing in them claims a relationship that doesn't exist.

---

## What this scan WILL surface once seeded — and the cadence math behind it

The four sections you asked for map directly onto frontmatter math once contacts exist. So you know exactly what you're buying by spending 20 minutes:

| Your ask | How extro computes it | Source of the date |
|---|---|---|
| 5 quietest S&T | `status: warm/active` + largest `(today − last_touch)`, respecting the 4-wk recruiting floor | `last_touch` field |
| 3 Auctus untouched 4+ wks | `network: auctus` + `last_touch` > 28 days ago | `last_touch` field |
| 2 Alt. Ego check-ins | `network: alt-ego` + past `next_touch`, organic 4–8 wk cadence | `next_touch` field |

None of these fields have values yet. That's the whole problem. Seed once, and this exact query runs itself every week from then on.

---

## The seed — 20 minutes, TOS-clean, do it this week

1. **Export your connections.** LinkedIn → Settings & Privacy → Data Privacy → Get a copy of your data → select **Connections only** → Request archive. Lands in ~10 min as a CSV (`First Name, Last Name, URL, Company, Position, Connected On`). This is *your* data exported by LinkedIn — fully TOS-clean, zero scraping. We automate nothing past this.
2. **Triage to 8–12 real humans**, 2–3 per network, by `Company` + `Position`:
   - Bank / market-maker / asset-mgmt title → **s-and-t**
   - Ops title at RE / IB / construction / energy / healthcare → **auctus**
   - Consumer-AI founder / indie dev / gamification → **alt-ego**
   - Classmate / Acquisition Network / professor → **college**
3. **Hand them to me.** Per person: name, role, company, how you met, rough last-contact date, one line on the future trade. I write each `areas/network/contacts/<firstname-lastname>.md` and compute every `next_touch`.
4. **Alt. Ego is built, not exported** — you won't have many peers in your CSV. Pick 2–3 of {On Deck, South Park Commons, a16z Speedrun, Cerebral Valley, Indie Hackers} to plug into, and I'll track the humans you meet there.

After that, run this scan again and every name below is real.

---

## Re-engagement draft templates — slot-based, send-ready

These are the drafts you asked for, built so they're honest. Every `[bracket]` is a real fact you fill from a real person — I am not inventing the facts, I'm building the structure that holds them. Each respects its network's voice, has one ask, a named date, and a next-touch trigger. **You copy-paste and send every one manually.**

> Today is 2026-06-22. Date windows below assume sends this week.

---

### A. S&T / asset-mgmt recruiting — the "gone quiet" re-warm

**When to use:** an alum or recruiter you talked to once, then the thread died. Recruiting floor is 4 weeks minimum — if your last touch was under 4 weeks ago, *do not send*; you'll read as desperate. This is for the 6+ week silences.

**Voice:** polished, specific, no apology for the gap. You're a freshman positioning for the Fall-2026 application cycle (BB freshman/sophomore programs open ~Aug–Sept) — reference something concrete, ask one small thing.

**DM (≤100 words):**
> [First name] — circling back. Since we talked I've been heads-down on [specific thing: a market you've been tracking / a project / your spring]. The [Firm] [program name — e.g. Freshman Discovery / Sophomore] applications open in the fall and I want to go in sharp. One question: [one specific question — e.g. "when you were evaluating desks, what made the [rates vs. credit vs. equities] call for you?"]. Open to a 15-min call the week of [July 7]?

**Character note:** DMs aren't capped; keep it under 100 words. If this is a *first* connection (no prior thread), do not use this — use the cold connection note in §E instead.

**Next-touch trigger:** If no reply by **2026-07-06**, send the one-line nudge below, then set `next_touch` to **+6 weeks (2026-08-03)** and leave them alone until the application window itself gives you a real reason.
> Nudge: "No rush, [First name] — know recruiting season's not live yet. I'll reach back out when [Firm]'s fall apps open. If a 15-min window opens up before then, I'm around."

---

### B. S&T — the alum 24-hour-rule follow-up (if you just met them)

**When to use:** you met an S&T alum at a panel / info session / call in the last 24 hours. This is the highest-leverage touch in recruiting and the easiest to fumble by waiting.

**DM (150–200 words OK — trust exists):**
> [First name] — thanks for the time [today / at the [event]]. The thing that stuck: [one specific thing they said — e.g. "your point that sell-side flow reads differently from the buy-side seat"]. I'm a freshman aiming at S&T, building toward [Firm]'s fall program cycle. Two things: (1) you mentioned [resource / person / desk] — if there's a clean way to learn more there, I'd take it. (2) Open to me reaching back out in [6 weeks] once I've gone deeper on [topic]? Either way — appreciated the read on [desk/market].

**Next-touch trigger:** Set `next_touch` to **+5 weeks (2026-07-27)** (alumni cadence). If they offered an intro and it doesn't materialize by **2026-06-29**, send a one-line "still good to connect me to [name]?" — once, then drop it.

---

### C. Auctus prospect / referrer — the 4+ week re-touch

**When to use:** an ops exec or referrer who's gone 4+ weeks cold. Auctus cadence is faster than recruiting (2–3 wks active), so 4 weeks of silence is genuinely overdue. **Founder voice: problem-first, no hedging, give before you ask.**

**The trade must be real:** lead with a small thing you solved or noticed *for them*, not a meeting request. If you have nothing to give, this draft isn't ready — go find the small problem first.

**DM (≤100 words):**
> [First name] — saw [specific trigger: their firm's new hire / a post / an industry shift in RE/construction/energy]. Reminded me of the [specific workflow pain we discussed — e.g. "manual intake bottleneck"] you mentioned. I pulled together [a 2-line teardown / a quick approach / one concrete idea] on how a couple firms in [vertical] are handling it — happy to send it over, no ask attached. If it's useful, we can talk; if not, you've got a free idea. Want me to send it?

**Next-touch trigger:** If no reply by **2026-06-29** (one week — Auctus moves faster), send the teardown anyway as a give:
> "Sending it regardless, [First name] — [one-line summary of the idea + link/attachment]. Use it however. Door's open if you want to dig in."
> Then set `next_touch` to **+3 weeks (2026-07-13)**.

---

### D. Alt. Ego advisor / peer — the organic check-in

**When to use:** a consumer-AI founder, gamification expert, or future angel you've built a genuine peer rapport with. Cadence is loose (4–8 wks). **This is never a pitch.** The trade is shared building, not your ask.

**Voice:** founder-to-founder, direct, concrete plans over vibes. Reference *their* work, share *your* real progress (Alt. Ego beta is summer/fall 2026 — that's a real, sharable milestone).

**DM (≤100 words):**
> [First name] — been a minute. Saw [their thing: a launch / a post / a feature they shipped] — [one genuine, specific reaction]. On my end, Alt. Ego's heading toward beta [summer/fall] — I've been deep on [specific: the persona/identity engine / the gamification loop]. Curious how you're thinking about [a real question in their space — e.g. retention in persona-driven products]. No agenda, just comparing notes — want to trade reads on a call the week of [July 7]?

**Next-touch trigger:** If no reply by **2026-07-13**, leave it — peers don't get nudged, it sours the rapport. Set `next_touch` to **+8 weeks (2026-08-17)** and re-engage when *you* have a real milestone (beta live) worth sharing.

---

### E. Cold connection request — when there's NO prior relationship

**When to use:** a real person you've never spoken to (an MD who did a panel, an ops exec bmw flagged, a founder you admire). **Never dress a cold reach as warm.** Acknowledge it's cold, earn the ask in two sentences.

**LinkedIn connection note — HARD 300-char limit (note + everything). Aim under 200, reads more natural.**

**S&T version (cold MD/recruiter):**
> [First name] — freshman at [school], aiming at S&T. Saw your [panel at X / role on the [desk] desk]. Not asking for time yet — connecting now so I'm a name, not a stranger, when [Firm]'s fall program cycle opens. (~160 chars)

*Char count: ~165 incl. spaces. Under the 300 cap with room.*

**Auctus version (cold ops exec):**
> [First name] — I help [vertical] ops teams cut [specific pain] with AI infra. Noticed [specific trigger at their firm]. Not pitching — connecting in case it's useful down the line. (~165 chars)

*Char count: ~170 incl. spaces.*

**Next-touch trigger (both):** Connection requests get **zero follow-up DM for the recruiting floor period.** If they accept, wait — set `next_touch` to **+4 weeks** and let the first real DM be a give, not a pounce. If they don't accept in 2 weeks, drop it; don't re-request.

---

## The four standing sections — status today

- **This week's outbound:** Cannot populate — no contacts. *After seeding:* 3–5 names, draft included for the top one.
- **Overdue follow-ups:** Cannot populate — no `next_touch` dates exist.
- **Gone quiet:** Cannot populate — no touchpoint history to detect a stalled thread.
- **Drop candidates:** Cannot populate — nobody in the system to drop.

All four go live the moment the CSV is triaged. Right now they're empty by definition, not by oversight.

---

## One thing I'm flagging hard

This is the **third** extro brief (May 20, May 25, today) to surface the same empty CRM. The seeding step is 20 minutes and it gates everything — without it, every weekly network pass returns this same "nothing to review." The S&T fall application cycle opens in roughly 8 weeks (~Aug–Sept). Networking now is positioning for *that* window. If the CRM isn't seeded before then, you'll be cold-starting relationships during the cycle instead of warming names you already know — which is the exact failure mode the recruiting floor exists to prevent.

**The one move this week:** export the CSV, hand me 8–12 names. Everything above turns real.
