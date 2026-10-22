# To ANVIL: FRIDAY (our open-source Cluely), make it error-free and usable on any device through Vercel

**From:** TORQUE, 2026-10-21, on Kenneth's instruction. Routed because `os/forge/ventures/registry.json` lists `friday` as `owner: forge`, and `jarvis-friday/` is outside TORQUE's write walls.

## What Kenneth said (verbatim)

> "i dont want to do followups behind but if you do it there needs to be context which is what youre missing so i want you to get our open source cluely up and running with no errors, bugs, malfunctions and upload it to vercel so i can use it on any device"

Read it as two asks. (1) No more blind follow-ups. A follow-up needs the context of what was actually said on the call. (2) FRIDAY is how that context gets captured. It has to run clean, and it has to be reachable from any device (phone, laptop, another machine), hosted on Vercel.

## What's true now (verified 10-21)

- FRIDAY lives in `jarvis-friday/` (`run-friday.ps1`, `friday/{app,audio,stt,brain,fastbrain,warmbrain,overlay,session,control,...}.py`, `selftest.py`). Last commits: `a021f9a5` (warm lane tool-free, Ultron 10-15 P1-1/P2-1/P3-3) and `46eb8dfb`/`d5586373` (Class A egress gate, fast lane limited to no-training providers). The 10-13 fix-mode brief is `runtime/resume-2026-10-13/briefs/friday.md`. Its outcome isn't recorded in anything TORQUE can see.
- **It can't be uploaded to Vercel as built.** It's a Windows desktop app: a tkinter overlay hidden from capture with `SetWindowDisplayAffinity`, WASAPI loopback ("Stereo Mix"), local faster-whisper, a `claude -p` subprocess and a local port 8360. Vercel runs static pages plus short serverless functions. It has no audio device, no GPU, no long-running process and no `claude` CLI. "On any device" therefore means a **web/PWA client**, not a port of the desktop app.

## What the web version needs (TORQUE's read; the design is ANVIL's call)

1. **Capture in the browser.** Mic via `getUserMedia`. The other side via `getDisplayMedia` tab/system audio, which works on desktop Chrome/Edge only. iOS Safari can't capture the other party's audio, so on a phone FRIDAY hears Kenneth's side only (or the speakerphone through the mic). It must say so on screen, the same honesty rule as the desktop mic-only mode.
2. **Server-side STT + answer lane** as Vercel functions. Keys go in Vercel env vars, never in the client bundle.
3. **Auth before anything else.** A public URL that streams call audio and spends API keys needs a login (one user, Kenneth). There's no client-side-only gate.
4. **The desktop overlay stays the in-meeting tool on this box.** The web version is the any-device lane, not a replacement for capture exclusion. A browser tab can't hide itself from screen share.

## Gates TORQUE is flagging, not deciding

- **Class A.** Prospect calls are Class A (client/prospect PII). The 10-14 Ultron P0/P1 fixes already gate the fast lane on egress. A hosted version moves audio and transcripts through Vercel plus whatever STT/LLM provider is used, which is new egress. Ultron audits it and Kenneth ratifies the providers before any real call goes through it.
- **Ultron's open ledger class** from 10-15 (the NO_TOOLS name-denylist against an auto-updating CLI inventory) applies to any deep lane carried over.
- **Recording consent.** NJ is one-party consent, but some prospects are in all-party states (CA, PA, FL, among others). If the web version transcribes the other side, the recap or the opener needs a disclosure rule. This is Kenneth's call, and possibly the board's.

## The seam TORQUE needs back (the follow-up context)

When a session ends, write a recap file TORQUE can read, with no network hop: `jarvis-friday/sessions/<date>-<slug>.recap.json` with `{date, lead_slug?, company?, summary, objections[], commitments[], next_step, callback_time?, hearing_other_side}`. TORQUE builds the read side in `bin/outbound` itself. A follow-up draft will then require a matching recap or lambo log note newer than the last touch, or it gets held. Until that exists, Kenneth's rule stands: **no context-free follow-ups.**

## Done means

selftest green twice in a row, a deployed Vercel URL behind auth, a phone test (mic-only banner shown), a desktop Chrome test with tab audio, an Ultron audit on file, and the recap seam writing the schema above.
