---
agent: extro
mode: weekly
date: 2026-06-29
network: mixed
people_count: 0
top_priority: Seed the CRM this week — the fall S&T cycle is now ~6-8 weeks out and every weekly sweep returns zero until real names exist
---

# Extro — Quiet Sweep, 2026-06-29

[weekly mode]

## The honest answer, up front

You asked for: the 5 quietest S&T/asset-mgmt contacts, 3 Auctus prospects/referrers untouched 4+ weeks, 2 Alt. Ego peers worth a check-in — with drafts for each.

**I can't surface any of them, because there are still no contacts.** I read everything before writing this:

- `areas/network/state.md` — still the 95-byte `TBD — Kenneth fills this in` stub from May. No contacts, no open threads, no recent context.
- `areas/network/contacts/` — the directory **still does not exist.** Zero contact files anywhere in `areas/`.
- `areas/network/parked.md` — untouched template, `Last parked: —`.
- `areas/network/extro/state.md` — the run log. Confirms the 2026-06-22 quiet-scan ran, flagged the empty CRM, and prescribed the seed. It was not run.
- Prior extro briefs (2026-05-20, 2026-05-25, 2026-06-22) — all three flagged the identical empty state and laid out the same 20-minute seeding workflow.

So this is the **fourth** brief in a row to find a CRM at zero. I'm not going to soften that. To produce "the 5 quietest people" I'd have to invent five names, five firms, and five fabricated conversation histories. That breaks two hard rules at once — **no fabrication, no fake warmth** — and it's the single fastest way to get you screenshotted: the first draft you send referencing a coffee chat that never happened, the relationship is dead and so is your name in that circle. **A CRM that lies to you is worse than no CRM.** I won't ship it.

What I *can* do — and have, below — is (1) make the seed step impossible to keep deferring by cutting it down further, and (2) hand you the network-matched, slot-based drafts so the moment a real name exists the message is already written. Nothing in any draft claims a relationship that isn't real.

---

## Why this one is different from the last three: the clock

The prior briefs flagged the empty CRM as a hygiene problem. As of today it's a **timing** problem, and that's the part worth your attention.

The BB freshman/sophomore program cycle (Freshman Discovery, Sophomore Insight, diversity/early-ID programs) opens roughly **August–September** — call it **6–8 weeks out**. The recruiting floor (the 4-week minimum gap between touches that keeps you from reading as desperate) exists precisely so that when the cycle opens you are **re-warming names you already know**, not cold-starting strangers inside the window.

Run the math: if you seed the CRM today, you get **one, maybe two** clean touches per S&T contact before apps open — enough to be a remembered name. If you seed it in mid-August, you get **zero** prior touches and every outreach during the cycle is a cold open competing against every other freshman's cold open. The seed step is no longer "good practice." It's the difference between warm and cold for the one cycle that's actually approaching.

**This is the last sweep where seeding-now still buys you two touches before the cycle. Next week it's one. Three weeks from now it's zero.**

---

## The four standing sections — status today

- **This week's outbound:** Cannot populate — no contacts. *After seeding:* 3–5 names, draft included for the top one.
- **Overdue follow-ups:** Cannot populate — no `next_touch` dates exist anywhere.
- **Gone quiet:** Cannot populate — no touchpoint history to detect a stalled thread.
- **Drop candidates:** Cannot populate — nobody in the system to drop.

All four go live the moment the CSV is triaged. They are empty by definition, not by oversight.

---

## What each ask maps to once seeded (so you know exactly what 20 minutes buys)

| Your ask | How extro computes it | Field it reads |
|---|---|---|
| 5 quietest S&T | `network: s-and-t` + `status: warm/active`, largest `(today − last_touch)`, respecting the 4-wk floor | `last_touch` |
| 3 Auctus untouched 4+ wks | `network: auctus` + `last_touch` > 28 days ago | `last_touch` |
| 2 Alt. Ego check-ins | `network: alt-ego` + past `next_touch`, organic 4–8 wk cadence | `next_touch` |

None of these fields have values yet. Seed once, and this exact sweep runs itself every week from then on — that's the whole point of the file format.

---

## The seed — now cut to ~15 minutes, TOS-clean

The previous brief asked for 8–12 names across four networks. That's clearly been the friction — it reads like homework. So here's the **minimum viable seed**: do *only* the S&T column this week, because that's the one with the closing clock. The other three networks can wait a week without cost.

**S&T-only minimum seed (this week):**

1. **Export your connections.** LinkedIn → Settings & Privacy → Data Privacy → *Get a copy of your data* → select **Connections only** → Request archive. Lands in ~10 min as a CSV (`First Name, Last Name, URL, Company, Position, Connected On`). This is *your* data, exported by LinkedIn — fully TOS-clean, zero scraping. We automate nothing past this.
2. **Filter to bank / market-maker / asset-manager titles only.** Sort the `Company` column. You're looking for: anyone at a BB or boutique (trading, S&T, markets, PM, research), any asset manager, any campus recruiter at those firms, any alum on a desk. **Pick the 5 most real** — people you've actually exchanged a word with, even once.
3. **Hand me those 5.** Per person, one line: name, role @ firm, how you met (cold / panel / alum / mutual), rough last-contact date, one line on the trade (what you'd offer / what they could offer). That's it.

Five names. One line each. I write all five `areas/network/contacts/<firstname-lastname>.md` files, compute every `next_touch` against the recruiting floor, and next week's sweep returns five *real* quietest contacts with drafts attached.

If five is still too many to find this week, **hand me one.** One real S&T contact unblocks the whole machine and proves the loop end-to-end. I'd rather have one true file than zero.

> Auctus and Alt. Ego seeds: deferred to next week by design — no clock pressure there. Alt. Ego won't be in your CSV anyway (those peers are built at events/communities, not LinkedIn connections); when you're ready, pick 2–3 of {On Deck, South Park Commons, a16z Speedrun, Cerebral Valley, Indie Hackers} to plug into and I'll track the humans you meet there.

---

## The drafts you asked for — slot-based, send-ready, send manually

These are honest by construction: every `[bracket]` is a real fact you fill from a real person. I'm not inventing the facts — I'm building the structure that holds them. Each respects its network's voice, carries one ask, a named date, and a next-touch trigger. **You copy-paste and send every one yourself. I never touch LinkedIn.**

> Today is 2026-06-29. Date windows below assume sends this week.

---

### A. S&T / asset-mgmt — the "gone quiet" re-warm (your primary ask this week)

**When to use:** an alum or recruiter you spoke to once, then the thread died, 6+ weeks ago. **Do not send if your last touch was under 4 weeks ago** — the recruiting floor; you'll read as desperate.

**Voice:** polished, specific, no apology for the gap. You're a freshman positioning for the fall cycle — reference something concrete, ask one small thing.

**DM (≤100 words):**
> [First name] — circling back. Since we talked I've been heads-down on [specific: a market you've been tracking / a project / your spring semester]. [Firm]'s [program — Freshman Discovery / Sophomore Insight] apps open this fall and I want to go in sharp. One question: [one specific — e.g. "when you were weighing desks, what made the rates-vs-credit call for you?"]. Open to a 15-min call the week of [July 13]?

**Next-touch trigger:** If no reply by **2026-07-10**, send the one-line nudge, then set `next_touch` to **+6 weeks (2026-08-10)** and leave them alone until the application window itself gives you a real reason to reach back.
> Nudge: "No rush, [First name] — know recruiting season isn't live yet. I'll reach back when [Firm]'s fall apps open. If a 15-min window opens before then, I'm around."

---

### B. S&T — the alum 24-hour follow-up (if you JUST met them)

**When to use:** you met an S&T alum at a panel / info session / call in the last 24 hours. Highest-leverage touch in recruiting, easiest to fumble by waiting.

**DM (150–200 words OK — trust already exists):**
> [First name] — thanks for the time [today / at [event]]. The thing that stuck: [one specific thing they said]. I'm a freshman aiming at S&T, building toward [Firm]'s fall cycle. Two things: (1) you mentioned [resource / person / desk] — if there's a clean way to go deeper there, I'd take it. (2) Open to me reaching back in [6 weeks] once I've gone deeper on [topic]? Either way, appreciated the read on [desk/market].

**Next-touch trigger:** Set `next_touch` to **+5 weeks (2026-08-03)** (alumni cadence). If they offered an intro and it hasn't landed by **2026-07-06**, send one "still good to connect me to [name]?" — once, then drop it.

---

### C. Auctus prospect / referrer — the 4+ week re-touch

**When to use:** an ops exec or referrer gone 4+ weeks cold. Auctus cadence is faster than recruiting (2–3 wks active), so 4 weeks of silence is genuinely overdue. **Founder voice: problem-first, no hedging, give before you ask.**

**The trade must be real:** lead with a small thing you noticed/solved *for them*, not a meeting request. If you have nothing to give, this draft isn't ready — go find the small problem first.

**DM (≤100 words):**
> [First name] — saw [specific trigger: their firm's new hire / a post / a shift in RE/construction/energy]. Reminded me of the [specific workflow pain you discussed — e.g. "manual intake bottleneck"] you mentioned. I pulled together [a 2-line teardown / one concrete approach] on how a couple [vertical] firms are handling it — happy to send it over, no ask attached. If it's useful we talk; if not, free idea. Want me to send it?

**Next-touch trigger:** If no reply by **2026-07-06** (one week — Auctus moves faster), send the teardown anyway as a give:
> "Sending it regardless, [First name] — [one-line summary + link/attachment]. Use it however. Door's open if you want to dig in."
> Then set `next_touch` to **+3 weeks (2026-07-20)**.

---

### D. Alt. Ego advisor / peer — the organic check-in

**When to use:** a consumer-AI founder, gamification expert, or future angel you've built genuine peer rapport with. Cadence loose (4–8 wks). **This is never a pitch.** The trade is shared building, not your ask.

**Voice:** founder-to-founder, direct, concrete plans over vibes. Reference *their* work, share *your* real progress (Alt. Ego beta is summer/fall 2026 — a real, sharable milestone).

**DM (≤100 words):**
> [First name] — been a minute. Saw [their thing: a launch / post / feature they shipped] — [one genuine, specific reaction]. On my end, Alt. Ego's heading toward beta [summer/fall] — deep on [specific: the persona/identity engine / the gamification loop]. Curious how you're thinking about [a real question in their space — e.g. retention in persona-driven products]. No agenda, just comparing notes — trade reads on a call the week of [July 13]?

**Next-touch trigger:** If no reply by **2026-07-20**, leave it — peers don't get nudged, it sours rapport. Set `next_touch` to **+8 weeks (2026-08-24)** and re-engage when *you* have a real milestone (beta live) worth sharing.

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

Export the CSV. Filter to S&T titles. Hand me **5 names — or even 1** — with one line each. Everything above turns real, and next week's sweep returns actual quietest contacts instead of this same honest non-answer.

The clock is the new variable. Seed now and you get two warm touches before the fall cycle. Wait three weeks and you get zero. That's the entire trade.
