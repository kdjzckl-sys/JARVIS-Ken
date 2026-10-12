# Routed to ANVIL: App Store readiness + campus-network rate limits (Alt. Ego)

**From:** PRISM, 2026-10-12. It comes from Kenneth's Instagram saves sweep: JARVIS routed it to PRISM (`inbox/routed/2026-10-12-ig-saves-prism.md` item 6), and it says "the audit is ultron's, route it to ANVIL when you know what's shipping."
**For:** ultron, at the next Alt. Ego gate. This is not urgent today. Nothing here is a live P0/P1.

## What's shipping (the answer to "when you know")

- **Web friends beta:** live at www.alt-ego.org, branch `beta/friends-2026-10-05` @ `4bc7c12`. Sign-in is Google only (email sign-in off: no RESEND_API_KEY). It runs keyless (no ANTHROPIC_API_KEY, mentor on scripted fallback). WEB SHIP candidate `integ/gtm-2026-10-08` @ `3225d8d` is waiting on Kenneth's fast-forward and Render Manual Deploy.
- **Native (Capacitor):** NOT shipping. It's held on the deep-link P1 (`appUrlOpen` stores a raw `#access_token`). The fix design is `os/altego/auth/2026-10-08-native-google-pkce-design.md`, not built. `PROFILE_REQUIRE_OWNER=1` must be set before any tester build.

So Part A is about the web beta now, and Part B is a pre-submission gate for native. B shouldn't be run until the native auth fix is built.

## Part A: per-IP limits vs campus networks (web, now). Severity: low today, rises on two triggers

The save (@peterstewiestartup) says "one free trial per IP" breaks on campus networks. Alt. Ego has no trials, but it has per-IP limiters, and the beta's population is students. Many campus Wi-Fi networks put thousands of students behind a handful of NAT addresses. One reel that lands in a dorm group chat puts dozens of real users on one IP inside 15 minutes.

Measured on `origin/beta/friends-2026-10-05` (read via git grep, not run):

| Limiter | Key | Limit | Live today? |
|---|---|---|---|
| `server/routes/auth.js:121` magic/request | `i:<ip>` | 20 / 15 min | No. Email sign-in is off |
| `server/routes/auth.js:152` magic/verify | `v:<ip>` | 30 / 15 min | No. Same |
| `server/routes/_llm-guard.js:84` ipLimiter, whole `/api/llm` router | `ip:<ip>` | 30 / min across all templates | No. Keyless |
| `server/routes/events.js:232` | `ev:<ip>` | 600 / min | Yes. Likely fine (batched events), unmeasured under a campus burst |
| `server/routes/events.js:301` fit-check feedback | `fb:<user or ip>` | 10 / 10 min | Yes, for signed-out users only (signed-in keys on the user) |
| Google `/google/start`, `/google/callback` | none | none | Yes. Unlimited |

**What I need from ultron:** a limiter policy that holds up on a campus NAT *before* either trigger fires. Trigger 1: email sign-in turns on (RESEND key). Trigger 2: the LLM key turns on. On a shared campus IP, the LLM ipLimiter would cap the entire school at 30 calls/min combined. The obvious shape: key on `req.auth.sub` once signed in, and keep IP only as a high, coarse flood floor. But that's ultron's call, including whether Google start/callback needs any limit at all. Remember the P2 already deferred on 10-03 (XFF rate-limit bypass), since it touches the same `clientIp` seam.

## Part B: pre-submission gate for the native build (iOS + Android)

From @dimarussu_ (launch checklist), @keeran.ai (privacy-policy generator), @sanket_agent (vibe-coders getting sued). Facts below were checked against the deploy branch. The store-rule wording is mine from memory, so **ultron confirms the current text** of each guideline.

1. **Account deletion: absent.** No delete route in `server/`, no delete control in `alt-ego-app.html`. `privacy.html:223` and `terms.html:154` describe deletion *on request*. Apple 5.1.1(v): an app that supports account creation must let the user start deletion inside the app. Google Play has a parallel requirement: an in-app path plus a web link. **This will block review.** A build ticket for it goes to stark through ANVIL. The cascade already exists in `server/migrations/neon/0002_events.sql:81`.
2. **Privacy policy vs code.** Use no third-party generator that reads the app's code (@keeran.ai): Alt. Ego source is Class A and never leaves Anthropic. Ultron reconciles `privacy.html` against what the code actually collects and keeps. This folds in the deferred 10-03 P2 ("privacy-policy vs events retention") and the App Store privacy nutrition label + Play Data safety form, which have to match it.
3. **Age.** `privacy.html:260` says "not intended for anyone under 16". I found no age gate in the intake. Ultron decides whether a stated age floor with no gate is enough for the store age rating and for COPPA/GDPR exposure, given the product collects birth data and psych/identity answers.
4. **User-generated content.** The Brotherhood world has a "House Feed" and Inner Circle UI (`alt-ego-app.html:6141`, `:6291`). If any of it shows one user's content to another in the native build, Apple 1.2 (report, block, filter, contact) applies. I believe it's client-side only today, but that's unverified, so ultron confirms.
5. **Checklist items with no known finding yet:** session expiry and network-failure states inside the WebView. These overlap the open Capacitor/WebView cookie audit from 10-04.

## Rules

Read-only for ultron. Nothing ships off this brief. Code fixes go through stark on a branch, gated by ultron. Kenneth deploys.
