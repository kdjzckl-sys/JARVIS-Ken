# How web speed dialers actually work

Research note, 2026-08-28. Written to decide how far `/dial` should go, and what
each step would actually cost. Sources at the bottom.

---

## 1. The four transport tiers

Every browser dialer is one of these four. They differ in **who places the call**,
and that single fact determines the speed ceiling, the cost, and the legal exposure.

### Tier 0 — `tel:` click-to-call *(what `/dial` uses today)*

The page emits `<a href="tel:+12015551234">`. The OS hands it to whatever
registered a `tel:` handler — Phone Link, Google Voice, Skype, a softphone. The
browser places nothing; it asks the OS to ask an app.

- **Cost:** zero. No carrier, no account, no per-minute billing.
- **Ceiling:** ~25–35 dials/hr. You still physically wait for the call to connect,
  and hang-up/redial is manual.
- **Failure mode, and it is live on this box:** if no app claims `tel:`, the click
  does *nothing*, silently. Phone Link is installed here but **no `tel:` UserChoice
  handler is registered**, so the console also copies the number to the clipboard
  and renders it in 3xl type. It degrades to "dial from your handset," which is
  the honest baseline.

### Tier 1 — the phone bridge *(how PhoneBurner hits ~80/hr)*

You call **one** number once — a conference bridge — and stay on it all session.
The platform then places outbound calls and joins them to your existing leg. Your
phone never hangs up.

This is the single biggest speed jump available, and it is worth understanding
why: it removes **call setup latency** from the human's clock entirely. Ringing,
dial tone, carrier handshake — all of it happens while you are still talking to
the previous prospect or reading the next screen. That is where "80 dials/hour"
comes from, not from typing faster.

- **Cost:** a telephony account and per-minute billing (you are on a call the whole
  session, even between prospects).
- **Still one line at a time** — a human is on standby for every connect, so it is
  a *power* dialer, not a predictive one.

### Tier 2 — WebRTC softphone in the browser

The page itself becomes the phone. With Twilio's Voice JavaScript SDK, a
`Twilio.Device` object holds a WebRTC connection: your mic streams to Twilio,
Twilio relays audio back, and an outbound call is routed through a TwiML App's
Voice URL. No desk phone, no bridge, no `tel:` handler.

- **Buys you:** call recording, live transcription, whisper coaching, one-click
  **voicemail drop**, and **local presence** (see §2) — none of which Tier 0 can do
  at all, because your OS owns the call, not your app.
- **Cost:** Twilio account, a number, per-minute voice, plus a token-minting
  endpoint on the server. Also a real compliance surface: you now own a phone
  number's reputation.

### Tier 3 — parallel / predictive dialer

Dials 3–5 numbers simultaneously and connects the rep only to whoever answers
live; the rest are dropped. Vendors cite 2–5× more conversations per hour.

**This is the line I did not cross in `/dial`, deliberately.** Dropped calls are
"abandoned calls," they are what gets numbers flagged as spam, and the abandonment
rules exist specifically because of this dialer class. For a one-person shop
calling a list that is substantially realtor **mobile** numbers, the downside —
your number burned, your brand spam-labeled, plus regulatory exposure — is not
worth 2×. Any vendor promising "100 dials/hour" is selling Tier 3 and quietly
handing you its liabilities. Confirm the specifics with someone who does this
professionally; my read of the rules is not legal advice.

---

## 2. The two features that move connect rate more than speed does

Speed raises *dials*. These raise *connects per dial*, which is worth more.

- **Voicemail drop.** ~80% of cold dials reach voicemail. Leaving a 25-second
  message manually costs ~30s each; a one-click pre-recorded drop costs ~1s and
  advances the queue. Over 30 dials that is roughly 10 minutes an hour recovered.
  **Requires Tier 2+** — the app must own the call to inject audio.
- **Local presence.** Matching your outbound caller ID to the prospect's area code
  lifts answer rates materially. Requires owning a pool of numbers, and requires
  rotating and registering them properly or carriers spam-label the pool. Also
  Tier 2+.

Neither is reachable from `tel:`. This is the real argument for Tier 2, more than
raw speed is.

---

## 3. The data learning layer

Every vendor claims one. Concretely there are only a few things worth learning
from a call log, and they need only arithmetic — no model:

| Signal | Learns | Acts on |
|---|---|---|
| hour of day | when people answer | when to schedule dialing blocks |
| day of week | which days convert | which days to protect |
| **phone confidence** | whether harvested numbers perform | whether the enrichment lane is worth running |
| attempt number | when the 5th call stops paying | when to stop chasing a lead |
| meetings / 100 dials by cohort | which segment is real | where BMW should source next |

Published B2B benchmarks converge on **10–11am and 4–5pm, Tue–Thu**, with Friday
and post-5pm materially worse; MIT/InsideSales put best-vs-worst at ~2×.

**But those are aggregate B2B numbers, and this pipeline is NJ/NY real-estate
brokerages** — a segment whose day is shaped differently, since agents show
property midday and brokers are in early. So `bin/dial/learn.py` treats the
published figures as a **prior**, not a rule:

```
posterior = (observed_connects + prior_rate * K) / (observed_dials + K)     K = 20
```

- 0 calls in a bucket → the answer *is* the prior, labeled `prior`
- < K calls → `blended`, prior still dominant
- ≥ K calls → `observed`, your own tape wins

Every bucket carries its own `n` and its own label. A learning layer with no data
that prints confident numbers is worse than none, because it launders a guess into
a dashboard. Verified by injecting a synthetic tape that connected best at 08:00
and worst at 10:00 — the inverse of the prior — and confirming the recommendation
moved from `10:00 (prior)` to `08:00 (observed)`.

**The gap this exposed:** `log.csv` stores date only. Hour-of-day is the most
actionable signal and was unlearnable, so `logCall` now stamps `t=HH:MM` (ET) into
the note rather than widening the 8-column schema every reader depends on.

---

## 4. Where `/dial` sits, and what each next step costs

| | status |
|---|---|
| Pre-ranked queue, prefetched script, 1-key disposition | **built** |
| Calling-window guard, DNC/corporate/enterprise exclusions | **built** |
| Learning layer w/ priors + blend, live counter, personal best | **built** |
| Two-screen handoff (desk holds context, handset holds the number) | **built** — the answer to the `tel:` blocker below |
| vCard export so the RETURN call arrives named | **built** |
| Stage chips + forward-only dispositions | **built** |
| Shared-switchboard collapse, toll-free flag, bad-number exclusion | **built 2026-08-30** |
| `tel:` handler registered on THIS BOX | **moot** — superseded 2026-08-28 by dialing from the handset |
| Voicemail drop + local presence + recording | **unreachable by decision** — needs Tier 2, and Tier 2 is off the table |
| Bridge dialing (~80/hr) | **unreachable by decision** — same |
| Parallel dialing | **deliberately excluded** |

Every row below the built ones is closed, not pending. See the 2026-08-28
decision section — treating them as a roadmap is how this doc misleads.

### Correction (2026-08-28): the `tel:` handler is not a 15-minute registry edit

This table previously called it "15 min, free." That was wrong, and checking the
box would have produced a **broken button**, which is worse than today's honest
clipboard copy. What the box actually reports:

- no `UserChoice` under `…\UrlAssociations\tel`, and no `HKCR\tel` class — the
  association is literally `Undecided_tel`
- Phone Link (`Microsoft.YourPhone` 1.26071.164.0) **does** declare `tel`, `sms`
  and `ms-phone` in its manifest, so it is a *candidate* handler
- but Phone Link has never been set up: `LocalState` holds one file
  (`StartMenuCompanion.json`), there is no `YourPhone` registry key, and no
  phone is paired over Bluetooth

So the missing piece is not a registry write — it is **pairing a phone**. The
real chain is: pair Phone Link to the handset (Link to Windows on the phone,
calling permission granted, Android — iPhone calling support is not equivalent)
→ Windows resolves `tel:` through the manifest → the dial button goes live. And
it only works while the phone is reachable from the box.

Forcing a `tel:` registration *before* that just routes clicks into an unpaired
Phone Link showing a "link your phone" screen. Leave the clipboard path — it
tells the truth — until the pairing is done.

### Correction (2026-08-28): Tier 2 is the prerequisite, not the luxury — and the payoff is AMD, not voicemail drop

Two changes, both from the research brief at
`JARVIS/wiki/raw/manual/2026-08-28-ai-speed-dialer-own-crm-research.md`.

**1. Tier 2 sits at the front of the roadmap, not the back.** Every AI layer
worth having — answering-machine detection, live transcription, objection
coaching, post-call summarization, disposition inference — runs on the *call
audio*. `tel:` hands the call to the phone's cellular radio, where no code can
reach the media stream. So Tier 0 and Google Voice are not weak transports on the
way to an AI dialer; they are **incapable of ever carrying one**. WebRTC in the
browser is the single unlock for the whole roadmap. It also costs about **$15 to
work the entire 687-lead queue once** ($0.018/talk-minute combined, $0.0075/call
AMD), which removes cost from the decision entirely.

**2. The payoff line below is wrong: it is AMD, not voicemail drop.**
- **Answering-machine detection** is the highest-ROI item in the stack and is not
  an LLM. At a ~45% machine-answer rate it saves 30–40s per machine-answered call
  — roughly **3 hours across one pass of the queue**.
- **Prerecorded voicemail drop is a legal exposure, not a free win.** FCC
  declaratory ruling (21 Nov 2022): ringless voicemail to a wireless phone is a
  "call" using an artificial or prerecorded voice and requires consent. Penalties
  are $500/violation, $1,500 willful, **uncapped** — and this pipeline is largely
  realtor *mobile* numbers, so the B2B carve-outs do not cover it. Build the
  AMD-driven voicemail **skip** (no message left, no legal surface); do not ship
  a prerecorded **drop** without counsel. A voicemail Kenneth speaks live is
  unaffected.

Also closed by the same research: **autonomous AI voice agents cannot cold-call
this list at all.** FCC 24-17 (8 Feb 2024) holds that an AI-generated voice is an
"artificial or prerecorded voice" under the TCPA, so those calls require prior
express consent, which cold Auctus prospects have not given. The existing
"Kenneth initiates every call" principle is therefore load-bearing, not just
taste.

**Cheapest item on the whole list, and it was missing here:** register the number
at **FreeCallerRegistry.com** (First Orion + Hiya + TNS — the analytics engines
behind T-Mobile, AT&T and Verizon) *before the first dial*. Free, ~5 minutes. A
fresh unregistered number dialing 687 NJ/NY realtors is the textbook profile for
a "Spam Likely" flag, and a burned number cannot be tuned back.

### Correction (2026-08-28): "42 JS-rendered sites need a headless render"

Also wrong, and it would have sent effort at the wrong problem. Under that bucket
sat four ordinary extractor bugs, all fixed without a browser — the largest being
an **off-by-one that cut the homepage off every email-derived lead** (7 contact
paths, list sliced to 6). 19 leads called "unreachable" were serving HTTP 200 at
their root the entire time. A liveness sweep found only **3** genuinely dead
domains, not 31. Harvest recovered 23 → 34 routable numbers; dial queue **687**.

A residual JS-rendered bucket is real, but it is smaller than the label claimed,
and it was hiding cheaper bugs underneath. Full detail in
`areas/auctus/enrich/state.md` (slug `phone-harvest-2`).

---

### 2026-08-28 — the lane fired, and the first call landed on the wrong day

**The console placed its first real call.** `The Agency Rutherford`, 21:00 ET,
`no-answer`, `via /dial` — the first `call` row in a log that had carried 1,020
rows and zero of them. The `/dial/phone` handoff also published a real session
(`source:"phone"`), so the two-screen path is verified end to end, not just
server-side.

**One dial, and it exposed two defects that would have compounded silently.**

**1. Date in UTC, time in ET, from the same write.** `today()` in `lib/deals.ts`
was `new Date().toISOString().slice(0,10)` while the `t=HH:MM` stamp beside it
was ET. At 21:00 ET on a Friday, UTC is already Saturday, so the row read
`2026-08-29 … t=21:00` — a Saturday date carrying a Friday-evening hour. The
calling window stays open until 21:00 ET, so **every call in the last hour of the
day** (the last two, Nov–Mar) was filed on the wrong day.

That is not cosmetic. Day-of-week is one of the five things the learning layer
exists to answer, and this migrated Friday-evening dials into Saturday — whose
published prior is 3%, i.e. it would eventually recommend against the exact hours
being worked. It also moved `next_touch` and `updated` a day early on those same
calls. Fixed by making the store's clock ET (`etToday()`), on the same grounds
the calling window already uses ET: every lead is NJ/NY by the footprint gate, so
ET *is* the called party's day. Verified across the EDT/EST boundary and at ET
midnight.

**2. No bucket for hour 21, and the loss was silent.** `HOUR_PRIOR` ran 08–20,
but the stamp is written when a call is **logged**, not placed — a call opened at
20:55 is dispositioned at 21:0x. So the only real data point fell out of the hour
histogram entirely, while the footer still reported "1 of 1 calls carrying an
hour stamp." The report contradicted itself and read as fully covered. Added the
21:00 bucket, and out-of-range hours are now counted and printed as a warning
instead of absorbed.

After both fixes the call lands on **Fri** and in **21:00**, where it happened.
The corrupted row and the two dates it wrote into `deals.json` were corrected in
place (byte-level, validated before write — no JSON round-trip); with n=1 the
alternative was letting the entire tape say "Saturday."

**The lesson generalized past this lane, and the sweep found something worse.**
A timestamp assembled from two clocks is wrong in a window too narrow to notice —
here, only the last hour of the calling day. The same `toISOString()` pattern sat
in nine other places, and one of them was not tolerating it at all:

> **`getUsage()` reported `$0.00` and `0 runs` every evening.** It filters
> `runtime/agent-usage.log` with `line.startsWith(today)`, but that log stamps
> **local** time (`2026-08-28T20:25:11`) while `today` was the UTC day. From
> 20:00 ET onward the filter asked for a date no line in the file carried.
> Measured at the moment of the fix: the panel showed nothing while the fleet
> had spent **$151.54 across 75 runs** that day. The one gauge that decides
> whether to throttle the fleet read zero precisely during the overnight loop
> window it exists to watch — and zero looks like a quiet night, not a fault.

All ten sites now go through `lib/day.mjs` (`etToday` / `etDaysAgo` / `shiftDay`),
which is `.mjs` + `.d.mts` so it is directly testable under `npm test` —
13 cases pinned to fixed instants, because a test that calls `new Date()` passes
all afternoon and only fails after 20:00 ET, which is exactly why this survived.
`lib/playground.ts` was a third variant: it read the day with **local** getters,
shifted it, then serialized with `toISOString()` — two clocks on one value, so a
card graded after 20:00 ET came due a day late. Left alone deliberately: the
noon-anchored `addDays`/`shiftDay` helpers (correct UTC calendar arithmetic) and
true instants like a vCard `REV`.

**Found while regression-checking, same failure shape, different lane:** the
`/dash` Auctus KPI card read "no data yet" while `board.md` carried a 927-lead
funnel. Two generators write these boards in two shapes — Lambo the agent emits a
markdown table, `bin/lambo-board.py` emits bullets (`* **sourced**: 754`) — and
the parser only ever knew tables, so `hasData` went false against a populated
file. Its `## ⚠ Needs Action` heading also failed an exact `^##\s+Needs action`
match on the emoji alone, hiding 11 live items. Parser now reads both shapes;
the internships board is unchanged.

**Still true:** the queue is 687 (34 from the bosch sidecar), and one logged call
means every bucket in `learn.py` remains prior-dominated. The join from log to
lead is now confirmed live rather than by construction — `?filter=callbacks`
returns `the-agency-rutherford` with `attemptsLogged: 1`.

### DECISION (2026-08-28): Kenneth dials from his own handset. Tier 2 is off the table.

His call, his number, his caller ID, no per-minute cost, no telephony vendor, no
new third-party data processor to route Class A prospect PII through. This is
ratified, not provisional.

What it closes, permanently and by design:

- **Every AI layer in section 2 and most of section 3's ambitions.** AMD, live
  transcription, objection coaching and post-call summarization all run on the
  call's media stream. A `tel:` handoff gives the call to the phone's cellular
  radio, where no code of ours can reach the audio. There is no media stream, so
  there is nothing for those layers to attach to. They are not deferred — they
  are structurally unreachable on this transport.
- **Voicemail drop and local presence.** Tier 2 only. Voicemail drop was already
  an exposure rather than a win (FCC, 21 Nov 2022: ringless voicemail to a
  wireless phone is a call using a prerecorded voice and needs consent —
  $500/violation, uncapped, on a list that is largely realtor mobiles).

**Do not re-pitch Twilio.** Sections 1 and 2 stay in this doc as the record of
WHY the decision went this way, not as a plan waiting on budget.

**What replaced it: the two-screen handoff.** The desk (`/dial`) holds the queue,
the script, the notes and the outcome; the handset (`/dial/phone`, reached over
Tailscale) holds the number and places the call natively. `lib/dialSession.ts` is
the pointer between them — an append-only JSONL read from the tail, never a
rewritten JSON object, because this directory is polled and Windows throws
sharing violations when a read races a rename-based atomic write. Modes are
DERIVED, never toggled: LINKED when a desk handoff is under 90s old, SOLO
otherwise, so walking away from the desk degrades instead of freezing.

### 2026-08-30 — three corrections to the work order itself

All three are about what counts as one call. The console was fast; the list it
was fast at was wrong in three ways.

**A shared switchboard is one call, not seven.** 42 numbers in the book were
carrying about 100 leads — several agents at one brokerage, one receptionist.
The queue counted each as a separate dial, so a planned page of 60 calls was
really 45 numbers and 15 repeat rings at people who had already said no today.
`buildQueue` now collapses by normalized phone AFTER the sort (so the surviving
row is the highest-priority lead on that line) and BEFORE the limit (so a page of
N is N distinct calls). The others are not dropped — they ride on
`sharesNumberWith`, because the receptionist who picks up can be asked for any of
them, and hiding that turns one answered call into a dead end.

**Marking a number bad was a no-op.** `logCall` set
`channels.phone_verified === false` on the "Bad number" disposition and its own
comment promised "the queue stops burning slots on it." Nothing in `buildQueue`
ever read the flag, so a disconnected number returned to the queue the next day,
and the next. Now excluded. The value is kept, not deleted, so bosch can
re-enrich it.

**Toll-free is flagged, not excluded.** An 800/833/844/855/866/877/888 line
connects — to an IVR or a national call centre, never to the named
decision-maker this pipeline exists to reach. Surfaced on the row so the caller
knows what he is walking into before he spends the dial.

Net effect on the work order: **687 -> 641**. That is a correction, not a loss —
641 is the number of distinct calls that were ever there.

**Two counters that were measuring the wrong thing.** The desk and the handset
each counted the day in React state, so "today's dials" really meant "calls
logged by THIS TAB since it was opened." Log twelve at the desk, pick up the
phone, and the phone said zero; reload the desk and it said zero too. Neither
was lying about what it measured; both measured the wrong thing. `todayCallTally`
now tallies from the append-only log — the one file every device shares — so the
number means the same thing on the handset, at the desk, and after a reload.

**And the facts themselves had drifted apart.** The two surfaces had
independently hand-written field lists, so the desk showed rank/stage/band/
last-contacted and the phone showed none of those but did show next-action.
Both read the identical API payload; each rendered a different subset. Fixed at
the source, not by copying JSX: `lib/dialFacts.ts` holds ONE `leadFacts()` list
and both surfaces map over it. Layout stays per-surface; facts do not.

Coverage: 27 tests across `callTally.test.mjs`, `dialCounts.test.mjs`,
`dialQueue.test.mjs`, all green, including a live assertion that every `call` row
in the real log carries a parseable disposition.

### The standing state, and the actual constraint

As of 2026-08-30: **641 dialable, 1 call ever logged.** The learning layer in
section 3 reads 100% published prior — every bucket `n=0` except the two the
single call touched. It cannot begin to learn until the queue gets worked.

The console is no longer the constraint, and further work on it is no longer the
highest-value thing available. Four build sessions across three days have
produced one dial. The correct next action is a dialing block, not a feature.

## Sources

- [PhoneBurner — power dialer / how it works](https://www.phoneburner.com/power-dialer) (bridge model, ~80 dials/hr, one line at a time)
- [Nooks — power vs parallel dialer](https://www.nooks.ai/blog-posts/power-vs-parallel-dialer)
- [Belsmart — power vs parallel vs predictive](https://belsmart.io/power-dialer-vs-parallel-dialer/) (abandoned calls → spam flagging)
- [Twilio — Voice JavaScript SDK](https://www.twilio.com/docs/voice/sdks/javascript) and [Twilio.Device](https://www.twilio.com/docs/voice/sdks/javascript/twiliodevice)
- [HubSpot — best time to make a sales call](https://blog.hubspot.com/sales/best-time-to-make-a-sales-call)
- [ZoomInfo — best days to cold call](https://pipeline.zoominfo.com/sales/best-days-to-cold-call)
- [Klenty — what is a power dialer](https://www.klenty.com/blog/what-is-a-power-dialer/)
- [PUTPAD](https://getputpad.com/) — the UX reference: browser dialer, pay-per-minute, live dial counter, public leaderboard, live coaching
