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
| `tel:` handler registered on this box | **blocked — see below; NOT 15 min** |
| Voicemail drop + local presence + recording | needs Tier 2 (Twilio) |
| Bridge dialing (~80/hr) | needs Tier 1/2 telephony |
| Parallel dialing | **deliberately excluded** |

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

The next real upgrade remains Twilio Voice for voicemail drop, which buys more
than any UI change left on the table.

### Correction (2026-08-28): "42 JS-rendered sites need a headless render"

Also wrong, and it would have sent effort at the wrong problem. Under that bucket
sat four ordinary extractor bugs, all fixed without a browser — the largest being
an **off-by-one that cut the homepage off every email-derived lead** (7 contact
paths, list sliced to 6). 19 leads called "unreachable" were serving HTTP 200 at
their root the entire time. A liveness sweep found only **3** genuinely dead
domains, not 31. Harvest recovered 23 → 34 routable numbers; dial queue **711**.

A residual JS-rendered bucket is real, but it is smaller than the label claimed,
and it was hiding cheaper bugs underneath. Full detail in
`areas/auctus/enrich/state.md` (slug `phone-harvest-2`).

---

## Sources

- [PhoneBurner — power dialer / how it works](https://www.phoneburner.com/power-dialer) (bridge model, ~80 dials/hr, one line at a time)
- [Nooks — power vs parallel dialer](https://www.nooks.ai/blog-posts/power-vs-parallel-dialer)
- [Belsmart — power vs parallel vs predictive](https://belsmart.io/power-dialer-vs-parallel-dialer/) (abandoned calls → spam flagging)
- [Twilio — Voice JavaScript SDK](https://www.twilio.com/docs/voice/sdks/javascript) and [Twilio.Device](https://www.twilio.com/docs/voice/sdks/javascript/twiliodevice)
- [HubSpot — best time to make a sales call](https://blog.hubspot.com/sales/best-time-to-make-a-sales-call)
- [ZoomInfo — best days to cold call](https://pipeline.zoominfo.com/sales/best-days-to-cold-call)
- [Klenty — what is a power dialer](https://www.klenty.com/blog/what-is-a-power-dialer/)
- [PUTPAD](https://getputpad.com/) — the UX reference: browser dialer, pay-per-minute, live dial counter, public leaderboard, live coaching
