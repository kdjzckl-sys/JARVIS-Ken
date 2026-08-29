---
title: Building an AI Speed Dialer on Your Own CRM — Research Brief
type: manual
created: 2026-08-28
author: JARVIS (web research, primary sources where available)
status: research-complete
purpose: Decide how to put an AI-assisted speed dialer on top of the existing /dial console and the 687-lead Auctus queue. Answers what to build, what it costs, what the AI layers actually buy, and which of them are legally closed.
upstream: docs/speed-dialer-architecture.md, areas/auctus/enrich/state.md, bin/dial/learn.py
downstream: if adopted, a Twilio Voice transport spec + an ultron audit of the third-party data-processor surface (Twilio + STT vendor see prospect PII)
---

# Building an AI Speed Dialer on Your Own CRM

## The finding that reorders everything

**The AI dialer is blocked on one thing, and that thing is not AI. It is audio.**

Every AI layer worth having in a dialer — answering-machine detection, live
transcription, objection coaching, post-call summarization, disposition
inference — operates on the *call audio*. Today `/dial` has none. A `tel:` click
hands the call to the phone's cellular radio, where no code can reach the media
stream.

That kills the Phone Link path as an *AI* roadmap, not merely as a weak
transport. Same for Google Voice: it places the call, but the audio is inside
Google's product, not in a stream you can tap. Both are fine as a stopgap for
placing calls by hand. Neither can ever carry an AI feature.

So: **there is exactly one transport that unlocks the entire AI roadmap, and it
is WebRTC in the browser** — Tier 2 in `docs/speed-dialer-architecture.md`, which
the doc had filed as a later luxury behind voicemail drop and local presence. It
is actually the prerequisite for all of it.

---

## 1. What it costs — the number that should drive the decision

Twilio's published US rates (primary source, pricing page):

| Line item | Rate |
|---|---|
| Browser leg (Voice JS SDK, WebRTC) | $0.0040 / min |
| Outbound leg to a US number | $0.0140 / min |
| **Combined per talk-minute** | **$0.0180 / min** |
| Answering Machine Detection | $0.0075 / **answered** call (busy/failed not charged) |
| Call recording | $0.0025 / min + $0.0005 / min / mo storage |
| Local phone number | $1.15 / mo |
| Deepgram Nova-3 streaming STT | ~$0.0077 / min |

**Modelled against the actual 687-lead queue, one full pass:**

- ~10% connect rate (benchmarks cluster 8–12%; the `learn.py` prior is 10–11%)
- ~69 connects × ~3 min = 213 talk-minutes
- ~618 non-connects × ~0.5 min ring/voicemail = 320 minutes
- ~533 billable minutes total

| | |
|---|---|
| Voice (533 min × $0.018) | $9.59 |
| AMD (~320 answered × $0.0075) | $2.40 |
| Recording (connects only, 213 min) | $0.53 |
| Streaming STT (connects only, 213 min) | $1.64 |
| Number | $1.15 |
| **Full pass over the entire queue** | **≈ $15** |

Compare: PhoneBurner is ~$149/mo/user for the bridge model; Orum and Nooks are
seat-priced well above that. **Working the whole book costs about fifteen
dollars.** That is the decision-grade number, and it is small enough that cost
is not a real input to this decision — which means the decision is about
control, compliance, and whether the learning layer gets fed.

---

## 2. What the AI actually buys, ranked by value for a solo caller

Most of the category is priced and marketed for SDR *teams*. A solo caller's
ranking is different, and two of the loudest features are worth nothing here.

**1. Answering-machine detection — the highest-ROI item, and it is not an LLM.**
Twilio AMD analyses the gap pattern between speech and silence in the greeting.
Two modes: `Enable` returns the moment it decides (`machine_start` / `human` /
`fax` / `unknown`); `DetectMessageEnd` waits for the beep (`machine_end_beep`,
`machine_end_silence`, `machine_end_other`). With `AsyncAmd=true` the call
proceeds while detection runs in the background, so the console can auto-advance
the queue the instant a machine is identified. Default detection timeout 30s,
tunable via `MachineDetectionSpeechThreshold`, `MachineDetectionSpeechEndThreshold`,
`MachineDetectionSilenceTimeout`, `MachineDetectionTimeout`.

At a ~45% machine-answer rate, skipping greetings recovers roughly 30–40 seconds
per machine-answered call — **on the order of 3 hours across one pass of the
687-lead queue.** Nothing else on this list is close.

*Documented failure mode:* AMD can read a very short (~2s) voicemail greeting as
a human. Tune toward false-human rather than false-machine — hanging up on a real
prospect is the expensive error.

**2. Post-call auto-disposition + CRM write.** The transcript goes to an LLM,
which returns a summary, a *suggested* disposition, and a drafted `next_action`.
The 1-key disposition stays — the model pre-fills it, never commits it. Vendor
claims cluster around a 30% cut in after-call work; the real benefit for a power
dialer is that after-call work is what destroys dial cadence.

**3. Live transcription → objection HUD.** Already built: `jarvis-friday` is
exactly this pattern. Deepgram Flux posts median end-of-turn under 300ms, which
is what makes a live HUD usable rather than distracting. **Reuse friday, do not
rebuild it.**

**4. Connect-rate learning.** Already built (`bin/dial/learn.py`), and starved —
every bucket still reads `n=0`, 100% published prior. Transport is what feeds it.

**5. Pre-call brief.** Already built (prefetched script).

**6. Autonomous voice agents (Vapi / Retell / Bland).** Legally closed — see §3.
Also worth noting even setting law aside: all three exceed 1.5s latency at P95
under load, which is where people hang up, and Bland's node-graph flows degrade
as soon as a call leaves the expected path.

---

## 3. Compliance — two findings that close doors the doc left open

### 3a. AI voice agents cannot cold-call this list. Hard stop.

FCC Declaratory Ruling, **8 February 2024** (FCC 24-17): an AI-generated voice on
a call **is** an "artificial or prerecorded voice" under the TCPA. Voice cloning
and similar synthesis fall inside the existing prohibition. Such calls therefore
require **prior express consent** of the called party.

Kenneth has no prior express consent from cold Auctus prospects. **Therefore the
entire "AI SDR that dials for you" category is unavailable for this use case** —
not risky, unavailable. This happens to validate the existing `/dial` design
principle: *Kenneth initiates every call.* Keep it.

### 3b. Prerecorded voicemail drop is NOT the free win the architecture doc claims.

`docs/speed-dialer-architecture.md` says Tier 2 "unlocks **voicemail drop** +
local presence, which move connect rate more than speed does." The voicemail-drop
half of that needs a correction.

FCC declaratory ruling, **21 November 2022**: ringless voicemail to a wireless
phone **is a "call"** under the TCPA using an artificial or prerecorded voice, and
requires consent. Prerecorded voice messages generally implicate the same
provisions. Penalties are $500/violation, $1,500 if willful, **uncapped**.

The exposure is specific to this list: **the Auctus pipeline is largely realtor
mobile numbers** (recorded in `project_auctus_speed_dial_console`). The B2B
carve-outs that soften DNC obligations do not reliably cover prerecorded voice to
a wireless number, and state mini-TCPAs sit on top.

**Practical split, and it costs nothing to adopt:**
- ✅ **AMD-driven voicemail *skip*** — pure time saving, no message left, no
  prerecorded voice, no legal surface. Build this.
- ⚠️ **Prerecorded voicemail *drop*** — do not ship without counsel. A voicemail
  Kenneth speaks live is unaffected and always safe.

### 3c. What is clear and cheap

- **Call recording:** NJ and NY are both **one-party consent** — Kenneth may
  record without disclosing. NJ violations are third-degree crimes, NY a Class E
  felony, so the margin matters. Disclosure is still best practice. **This is
  only true while the NJ/NY footprint gate holds** — the same coupling that makes
  the ET calling window correct. If the footprint moves, re-check before the
  first out-of-state dial.
- **Local presence is legal here, and Kenneth barely needs it.** The Truth in
  Caller ID Act bans misleading caller ID transmitted *with intent to defraud or
  cause harm*. Displaying a number you own and that rings back to you is not
  spoofing. Since the footprint genuinely is NJ/NY, a 201/732/973 number is
  simply local — no presence trick required. It also earns full **A-level
  STIR/SHAKEN attestation**, which a borrowed number would not.
- **Calling window** 8am–9pm — already hard-blocked in `lib/dialer.ts`. Correct.
- **DNC:** scrub against the National DNC Registry and maintain an internal list.
  B2B is not a universal shield.

### 3d. The cheapest item in the entire brief, and it is missing from the doc

**Register the number at FreeCallerRegistry.com before the first dial.** It is a
joint registry of First Orion (T-Mobile), Hiya (AT&T) and TNS (Verizon) — the
three analytics engines that decide whether a call renders as "Spam Likely."
Free, ~5 minutes.

Spam labels are triggered by unregistered numbers, rapid-fire dialing, short
call durations, and rotated caller ID — *the exact behavioural signature of a
power dialer*. A fresh Twilio number dialing 687 NJ/NY realtors while
unregistered is the textbook profile for getting flagged in week one. Register
first; a burned number is not recoverable by tuning.

---

## 4. Build vs buy

**Build.** Not on cost — on the fact that the hard parts are already done.

Already in the repo: pre-ranked queue with live 0–100 work-rank, prefetched call
script, one-keypress dispositions, calling-window guard, DNC/corporate/enterprise
exclusions, `logCall` instrumentation, the enrichment sidecar join, and a
learning layer with honest priors. That is the application. **What is missing is
the transport glue — on the order of a few hundred lines.**

Buying PhoneBurner or Orum means paying a seat fee to *lose* the auto-priority
engine, the intent layer, the sidecar join, and `learn.py` — the parts that are
specific to this pipeline and are the actual edge.

Reference implementations worth reading before writing any of it:
`TwilioDevEd/browser-dialer-react`, `kaiquelupo/twilio-power-dialer`,
`kaiquelupo/async-power-dialer`, `signalwire/signalwire-solutions` (AMD examples).

**On the carrier:** Telnyx is materially cheaper (~$0.002/min base + SIP trunk,
effective ~$0.007/min vs Twilio's $0.014). At a $15-per-pass total, that saving is
noise, and Twilio's AMD, Media Streams, and Voice JS SDK are the best-documented
in the category. Start on Twilio; revisit only if volume grows an order of
magnitude.

---

## 5. Concrete architecture for this repo

```
POST /api/dial/token    -> Twilio AccessToken + VoiceGrant (TwiML App SID)
POST /api/dial/voice    -> TwiML: <Dial callerId={local NJ number}><Number>
POST /api/dial/amd      -> asyncAmdStatusCallback; machine_* => auto-advance queue
WS   /api/dial/stream   -> <Start><Stream> media -> Deepgram -> friday HUD
POST /api/dial/wrap     -> transcript -> LLM -> summary + suggested disposition
```

- Browser: `Twilio.Device` inside `components/dial/DialConsole.tsx`;
  `device.connect({ params })`. The client never dials a number directly — it
  asks Twilio to fetch TwiML from `VoiceUrl`, which is what keeps the number
  server-side.
- AMD: `machineDetection=DetectMessageEnd`, `asyncAmd=true`.
- Recording: `record=record-from-answer-dual` — dual-channel separates the two
  speakers, which materially improves both diarization and transcript quality.
- Keep `logCall` exactly as it is: **log first, then patch deals.json**, so a
  crash loses the patch and not the fact of the call.
- Browsers: Chrome/Firefox/Safari/Edge supported. **Mobile browsers are
  explicitly unsuitable** — they cannot hold background connectivity or survive
  GSM interruption. This is a desk tool.

### Two constraints from CLAUDE.md that bind this design

1. **Call transcripts are Class A.** They carry prospect PII by construction.
   Under §8 the summarization/disposition model **stays on Anthropic** — the
   revolver and every free-tier lane are closed to this workload, permanently,
   regardless of cost argument.
2. **This introduces two new third-party data processors** (Twilio for audio, the
   STT vendor for transcripts) that will see prospect PII. §6's hard rule routes
   new external surfaces through **ultron** before they go live. Treat it as a
   supply-chain review, same as a new MCP server.

---

## 6. Benchmarks to hold the build to

From 2026 B2B cold-calling studies — useful as targets, and as priors to be
overwritten by `learn.py` once real data exists:

- Per-dial connect rate: **~9.9%** (2025 aggregate); cold outbound typically 3–10%
- Per-*prospect* connect rate across repeated attempts: **24.5%**
- **~8 call attempts** to reach a prospect — most reps quit at 2–3
- 25–35 dials per booked meeting on good data; top performers 12–18
- Only **31%** of non-bookings are hard rejections; **19%** asked for a follow-up

That third and fifth line are the ones that matter for `/dial`'s design: the
attempt-number dimension in `learn.py` is measuring exactly the variable where
most callers quit too early, and the queue must make the 4th–8th attempt as cheap
as the 1st.

---

## Sources

- [Twilio — US Voice pricing](https://www.twilio.com/en-us/voice/pricing/us) (primary)
- [Twilio — Answering Machine Detection docs](https://www.twilio.com/docs/voice/answering-machine-detection) (primary)
- [Twilio — Voice JavaScript SDK](https://www.twilio.com/docs/voice/sdks/javascript) (primary)
- [FCC — AI-generated voices are "artificial" under the TCPA (FCC 24-17, Feb 2024)](https://docs.fcc.gov/public/attachments/FCC-24-17A1.pdf) (primary)
- [FCC — Confirms TCPA applies to AI voice technologies](https://www.fcc.gov/document/fcc-confirms-tcpa-applies-ai-technologies-generate-human-voices) (primary)
- [Wilson Sonsini — FCC rules AI-generated voices are "artificial"](https://www.wsgr.com/en/insights/fcc-rules-ai-generated-voices-are-artificial-under-the-tcpa.html)
- [NCLC — Top TCPA/robocall developments 2024/2025](https://library.nclc.org/article/top-six-tcparobocall-developments-20242025)
- [MightyCall — is voicemail drop legal](https://www.mightycall.com/blog/is-voicemail-drop-legal/)
- [DropCowboy — ringless voicemail TCPA compliance](https://www.dropcowboy.com/resources/is-ringless-voicemail-legal)
- [Recording Law — New Jersey recording laws](https://www.recordinglaw.com/united-states-recording-laws/one-party-consent-states/new-jersey-recording-laws/)
- [Nimitai — sales call recording laws by state](https://nimitai.com/blog/sales-call-recording-laws-by-state)
- [Call Logic — local presence dialing vs spoofing](https://www.calllogic.com/blog/local-presence-dialing-vs-spoofing-whats-the-difference-and-whats-legal/)
- [LeadCompliant — how to legally use local presence dialing](https://leadcompliant.com/articles/cold-calling-rules/how-to-legally-use-a-local-presence-dialing-strategy)
- [Wikipedia — STIR/SHAKEN](https://en.wikipedia.org/wiki/STIR/SHAKEN)
- [Hiya — Free Caller Registry](https://blog.hiya.com/dont-pay-a-vendor-to-register-your-phone-numbers-across-carriers-use-free-caller-registry)
- [First Orion — free number registration](https://firstorion.com/products/free-number-registration)
- [PhoneBurner — how FreeCallerRegistry reduces spam flag risk](https://www.phoneburner.com/blog/how-freecallerregistry-helps-reduce-spam-flag-risk)
- [Deepgram — vs Speechmatics vs AssemblyAI 2026](https://deepgram.com/learn/deepgram-vs-speechmatics-vs-assemblyai)
- [Future AGI — speech-to-text APIs 2026 benchmarks and pricing](https://futureagi.com/blog/speech-to-text-apis-in-2026-benchmarks-pricing-developer-s-decision-guide/)
- [Telnyx vs Twilio Voice API](https://telnyx.com/resources/telnyx-vs-twilio-which-voice-api-is-better)
- [SignalWire — AMD with the Compatibility API](https://signalwire.com/blog/using-answering-machine-detection-with-signalwires-compatibility-api)
- [Nooks — power of parallel dialing](https://www.nooks.ai/blog-posts/the-power-of-parallel-dialing-how-ai-is-transforming-sales-outreach)
- [Orum — best AI sales dialer software 2026](https://www.orum.com/blog/best-ai-sales-dialer-software-in-2026)
- [TECHSY — Retell vs Vapi vs Bland, built on all three](https://techsy.io/en/blog/retell-ai-vs-vapi-vs-bland)
- [Skipcall — B2B cold call connect rate benchmarks](https://skipcall.io/en/blog/cold-call-connect-rate-benchmarks)
- [Belkins — B2B cold calling benchmarks 2026](https://belkins.io/blog/cold-calling-benchmarks)
- [Saleshandy — 7,699 cold calls analysed](https://www.saleshandy.com/blog/cold-calling-statistics/)
- [TwilioDevEd/browser-dialer-react](https://github.com/TwilioDevEd/browser-dialer-react)
- [kaiquelupo/twilio-power-dialer](https://github.com/kaiquelupo/twilio-power-dialer)
