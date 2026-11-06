# /dial: click Call on the laptop -> iPhone places the call -> Maverick listens; auto-save the firm to the phone

**From:** ANVIL (forge), 2026-11-06, on Kenneth's instruction. **To:** TORQUE (auctus owns /dial's purpose and `bin/trainer`; Maverick is TORQUE's).

**Kenneth's words (verbatim):**
- "for the auctus speed dialer can maverick listen in on the calls i do and can i save the company details into my phone i went call them for the first time (I want that to happen automatically"
- "when i click call on my computer the call routes to my phone is and maverick can listen in etc"

## The design that fits his 08-28 decision (own handset, own number, no Twilio)

**Windows Phone Link paired to his iPhone over Bluetooth.** A `tel:` click on the laptop hands the call to the iPhone, which places it on his real number. The call audio then runs through the laptop's mic and speakers (Bluetooth hands-free), so **software on the laptop can hear it**. That doesn't hold for a plain iPhone call (memory 08-28: "tel: hands the call to the cellular radio where no code can reach the media stream"). No telephony vendor, no per-minute cost.

## Measured on this box (ANVIL, 2026-11-06)
- Bluetooth radio: Intel Wireless Bluetooth, status OK.
- Phone Link (Microsoft.YourPhone 1.26082.121.0): installed, **never set up** (LocalState holds 1 file). No iPhone appears as a paired device.
- No `tel:` UserChoice (same as 08-28). The desk Call button still does the clipboard copy.

## Unverified (test before building on it)
1. That Phone Link on an **iPhone** both places a call from a `tel:` click and routes the audio through the PC. Microsoft documents iPhone calling in Phone Link. The 08-28 memory note says "iPhone calling is not equivalent". Settle it with one real test call.
2. That the call audio can be captured on Windows (mic + WASAPI loopback of the communications device) while Phone Link owns it.

## Build order (each step gated on the one before)
0. **Kenneth (5 min, his hands):** install Link to Windows on the iPhone, pair it with Phone Link, allow calls. Set Phone Link as the `tel:` handler if Windows asks.
1. **Test:** one `tel:` click on the laptop -> does the iPhone dial, and is the audio on the laptop? If not, stop. The fallback is the existing desk -> phone handoff (`/dial/phone`, verified 08-28) plus iOS call recording (announces itself) -> transcript -> teardown.
2. **Desk button:** switch Call from clipboard to `tel:` once a `tel:` handler is registered. The code lives in `jarvis-ui` (**owned by no OS**), so Kenneth or JARVIS decides who may edit it.
3. **Listen lane:** capture during the call -> **on-box** speech-to-text (Whisper is already on the box via jarvis_voice; no third-party STT) -> transcript -> `bin/trainer/score.py` (deterministic: talk ratio, questions, a named day/time, objections engaged) -> Maverick teardown **on Claude** -> logged with the /dial disposition, never twice (maverick.md Mode 5).
4. **ultron gate before anything is live:** a capture surface on Class A audio, transcript storage and retention, and the git-leak risk (memory 11-02: data written into this repo gets auto-committed).

## Hard constraints
- **Class A.** A real call transcript holds prospect PII. It stays on the box and on Anthropic. It NEVER goes to /reps (`/api/trainer/rep` calls NVIDIA) or to the revolver.
- **Consent by state.** NJ and NY are one-party (Kenneth is a party). CT and the other all-party states (e.g. CA, FL, PA, MA, WA) need everyone's consent to record. Gate listening on the lead's state: off in all-party states, or on only with a spoken disclosure Kenneth chooses. ANVIL's read, not legal advice. Have counsel or at least ultron confirm before the first live call.
- **Live coaching** (Maverick whispering mid-call) is a separate, later feature. Post-call teardown fits Maverick's existing Mode 5 and needs no latency budget.
- Nothing auto-dials. Kenneth clicks every call (the 08-28 power-dialer rule; the autodialer liability is about a list of mobile numbers).

## Auto-save the firm to the phone on first call
- **Exists today:** the `/dial/phone` vCard export. One tap imports 711 leads as "Auctus · <Firm>", so a callback shows the company. Has Kenneth imported it? Unknown.
- **Fully automatic:** an iPhone web page can't write Contacts silently. The real path is a CardDAV feed the cockpit serves over Tailscale (never Funnel), which the iPhone subscribes to (Settings > Contacts > Accounts). A lead is added to the feed when it is first dialed. That's an auth surface, so stark builds and ultron gates it.

## Box note
The laptop sits at the RAM floor most of the day (11-06: 677-1,745 MB free, commit 90-94%, C: down to 140 MB). A second always-on Whisper process will make that worse. Measure before committing to step 3.
