# Alt. Ego product audit: bugs + "doesn't feel like AI" (2026-10-20)

**Scope.** Static read only: no browser, no server, no renders (box at ~0.2 GB RAM / 1.5 GB C:). Source = `Alt.-Ego-` worktree `altego-wt/taste`, branch `integ/taste-2026-10-19` @ `055dbc7` (e5e2b25 fabricated-state strip + stark's four-screen token pass). Line numbers are `alt-ego-app.html` unless marked. Everything tagged **verify on device** is a code-level inference that the phone has to confirm.

**What is live vs this branch.** www.alt-ego.org serves the landing v2 + an older app. `e5e2b25` is pushed to `origin/beta/friends` but has NOT been deployed (needs a Render Manual Deploy click), and `integ/taste` is unpushed. So most bugs below exist on live too, plus B1.

---

## 1. Bugs, ranked

### P1 (trust: the product says something that isn't true)

**B1. "47 active members" is live right now.**
- Where: live `/app` HTML (2 hits, checked 2026-10-20). Already fixed at `e5e2b25` on `origin/beta/friends`; this branch counts the real roster instead (12220-12222, `bhHouseCountLine`).
- Who: every signed-in user who opens Brotherhood, and any YC/speedrun reviewer who clicks through.
- Fix: one Render **Manual Deploy → Deploy latest commit**. Root-file changes don't auto-deploy (rootDir = server). Kenneth's click.

**B2. Brotherhood confirms actions that never happen.**
- `inviteToCircle()` (19195-19206) saves the handle locally, then toasts **"Invite sent to <handle>"**. Nothing is sent: there's no email, DM or link.
- `requestCirclePairing()` (19207-19212) toasts **"Matching you with brothers in your season…"**. No matching exists.
- `applyToBecomeElder()` (19217-19241) says **"Application submitted, you'll hear back as the House grows"**. Nobody reads it: it's a field in the profile blob, with no admin queue.
- This is the same class of problem as R3/R6, except worse: the user acted, and we told them it worked.
- Who: any user who tries the social layer, which is the "Prove yourself" world.
- Fix (CRAFT):
  - Invite: route it to the native share sheet with a tracked link (`bhShareInvite()` already exists at 19487), and toast "Shared" only on share success.
  - Pairing: "Noted. You'll be paired when your House has members."
  - Elder: "Saved. Elders are chosen once the House has members."

**B3. The Mentor is a keyword script presented as AI.**
- The beta is keyless, so `mentorChatAsync` (8778) rejects and every reply comes from `generateAstraResponse()` (18689-18740), a substring pattern-matcher. The UI dresses it as live AI:
  - typing dots (18587)
  - a chat stream
  - the placeholder "Ask your mentor anything..." (5797)
  - the Astra portal copy "private AI guidance" on the worlds screen
- What a real user sees:
  - `'work'` is a substring match, so "network", "homework" and "framework" trigger the career speech.
  - `how` + `be` fires on almost any "how" question, because "be" is inside "because", "better" and "maybe". The reply is **"That's the wrong question. The X doesn't become, they decide and then act."** That's condescending to a sincere first question.
  - The relationship branch always asks "What did they ask of you that you couldn't give?"
  - Fallback 1 quotes the user's first 8 words back ("Notice that you said '…'"), the classic chatbot tell.
  - Under 20 characters it says "Short answers are usually the X hiding."
- The greetings fake mind-reading:
  - "You feel a lot today. **I can tell.**" (10040)
  - "**I see** you spent today holding everyone else" (10091)
  - "tonight" at any hour (9955, 10142)
  - "You don't come here often" on the very first visit (9989)
- Fix (CRAFT):
  - Say what it is: "Field notes from your archetype. The live Mentor opens soon."
  - Drop the typing dots and bubbles in stub mode.
  - Switch to whole-word matching (reuse `kwHit`).
  - Make greetings time-aware and first-visit-aware.
- Real fix: merge **`fix/llm-requireauth` @ `649c71f`**, which already exists and is NOT in this branch (it makes `/api/llm` signed-in only with per-user caps). Then an ultron gate, then the key. Kenneth decides on the key.

**B4. No account deletion.**
- `server/routes/profile.js` has only GET/PUT (228, 246), and the `altego-wt/acctdel` worktree has no commits past `3225d8d`.
- Blocks App Store 5.1.1(v) and Play review; privacy/terms say "on request."
- FEATURE by the rule, but it's compliance, so it's already in stark's order (R3/R6 → tokens → A2 → A3).

### P2 (breaks a flow or a number)

**B5. A second `enterApp()` throws for returning users who have Mentor history.**
- At 12237-12241 the stream is rebuilt and the greeting div is recreated **without `id="mentor-greeting"`**. The next `enterApp()` then dies at 12225 (`getElementById(...)` is null).
- The second call always happens for a signed-in returning user:
  - page load runs `enterApp()` (20564), then
  - `onAltEgoSignedIn` pulls the server profile and runs `enterApp('home')` (16116) inside a try/catch that swallows the error.
- So after the pull, these are skipped: field map, reflections, pattern history, actions, commitments, the pacing banner, and the server's mentor stream. A user on their second device sees pre-pull lists until they switch tabs.
- Fix: one line, `greeting.id = 'mentor-greeting'` at 12239 (or null-guard 12225).
- Test: seed `mentorMessages`, call `enterApp` twice, and assert no throw.

**B6. `intake_complete` fires on every app entry, not once.**
- `enterApp()` tracks it unconditionally (12163). That covers every returning page load, every sign-in restore, and every world-select.
- The funnel counts distinct `anon_id` (`server/routes/events.js:507`), so the same browser isn't double-counted. A new device, cleared storage, a private tab, or the future Capacitor WebView plus sign-in each adds a "complete" with no matching start.
- That inflates completes/starts, the ratio the C-suite steers on. Kenneth's own runs count too.
- Fix (CRAFT, measurement): emit only when `computeAndReveal()` produced the archetype in this session (set a session flag there, check it in `enterApp`).

**B7. iOS zooms the page on every text field after the reveal.**
- `phone-readability` (21080-21081) lifts only the intake and feedback fields to 16px. The viewport has no `maximum-scale` (48).
- Still under 16px, so iOS Safari and the Capacitor WKWebView zoom on focus and shove the layout sideways:

| Field | Size | Line |
|---|---|---|
| `.mentor-input` | 14px | 2678 |
| `.reflection-area` (Astra chronicle + reflection) | 15px | 2575 |
| `.commitment-add input` (actions, commitments, Inner Circle invite, Elder, hobbies) | 13px | 2778 |
| `.modal-textarea` (Council, proof, carry note) | 14px | 3192 |
| `.hs-reflection-area` | 14px | 2247 |
| `.field-detail-input` | 13px | 2560 |
| `.hmem-search` | 14px | 6541 |
| `#ical-input` | 11px inline | 5870 |

- Fix (CRAFT): add one rule inside the existing phone block:
  `#app-shell input:not([type=checkbox]):not([type=radio]), #app-shell textarea, #app-shell select, .modal-backdrop input, .modal-backdrop textarea { font-size: 16px; }`
- Verify on device.

**B8. Fixed bottom chrome has no keyboard handling.**
- `.mobile-tabbar` is `position:fixed; bottom:0; z-index:300` (1031), with floating pills ~138px up.
- There's no `visualViewport`, `focusin` or Capacitor Keyboard handling anywhere in the file.
- With the keyboard up on the Mentor or Commitments input, the bar and pills can sit over the input row or jump while typing.
- Fix (CRAFT): on `focusin` of a text field, add `body.kb-open`, hide the tab bar and pills, and remove the class on `focusout`.
- Verify on device: Playwright WebKit can't show it.

**B9. The day-1 Home card is the same for all 12 archetypes.**
- `computeDailyInsight()` default branch (20452-20453): the title is "**The X and the cost of standing alone.**" and the body is "notice where this strength becomes a wall".
- It's correct for a Sovereign and wrong for a Caregiver, Lover, Jester or Innocent. It's also the first card every new user reads after the reveal.
- Fix (CRAFT, copy): 12 hand-written day-1 lines keyed by primary + shadow.

**B10. Prompt 1 is the measured intake leak, and the fix is sitting unpushed.**
- Live 30d: 11 people viewed p1, 6 submitted, and everyone past p2 finished.
- `exp/easy-first-prompt` @ `cff68d6` opens with the p8 fill-in-the-blank and is e2e-verified. It's not pushed because it wasn't explicitly approved.
- CRAFT (prompt order). Needs Kenneth's "push it."

### P3

- **Worlds-screen portals are clickable `<div>`s** (`.world-portal` onclick, ~5254+). There's no button role or keyboard/VoiceOver activation. Make them `<button>`.
- **The phase strip claims steps the user never did.** At "Question 1 of 8" it shows **Mapped ✓ · Aligned ✓** (4977-4985), but the birth step became optional in P2. Show only real steps.
- **World switches animate.** `html { scroll-behavior: smooth }` (207) makes `window.scrollTo(0,0)` on a world switch (12330) scroll visibly under the view transition. Use `behavior:'instant'`.
- **The reveal has two `btn-primary` buttons** (Share your Origin Card, Enter Your Worlds) competing for one thumb. Pick one primary.
- **Outside the four token-passed screens:** 714 em dashes (was 949), 42 glow/radial-gradient rules, 32 `backdrop-filter`s, and neon `#7dffaa` "met" states (2844, 2862, 12567).
- **Higher-Self placeholder** "Follow up with Marcus re: pilot" (5890) reads as B2B sales, not a 25-40 career changer.
- **Native:**
  - `ios/` is empty: the iOS project needs `npx cap add ios` on a Mac or Codemagic.
  - Google sign-in inside the WebView likely hits `disallowed_useragent`, and the deep-link P1 is open.
  - Sign in with Apple is required (4.8).
  - All already tracked by ANVIL; no new finding here.

**Clean on this pass:**
- All 119 inline `on*=` handlers resolve to a defined function (scratch scan, 0 missing).
- No seeded fake names (Marcus etc. are gone, except the Marcus Aurelius citations).
- No hardcoded member, streak or point counts in the markup.
- The carry picker has an honest empty state (6289).

---

## 2. "Doesn't feel like AI": per screen

The slop isn't the palette. It's the product speaking in a voice that pretends to know you: mind-reading greetings, typing dots, "three worlds, one transformation," and the same insight for everyone. Being authored means every line is either the user's own words, a specific archetype's line that a human wrote, or a plain true statement. The identity to lean on: 12 archetypes, each with a shadow and a House; the chart plate as an engraved object; Michroma for the wordmark only; Fraunces for the voice; Ink/Paper/Violet.

| Screen | What reads as generic AI today | Authored change | Tag |
|---|---|---|---|
| Entry | "Begin Initiation" (mystic-app stock); the stacked tagline pair | One plain promise + the honest length already there. "Begin" → a verb in Kenneth's voice (his call: e.g. "Start", "Find out") | CRAFT |
| Intake prompts | The generic phase strip (B-P3); p1 is an abstract 80-word essay | Ship R8 (B10). Under each prompt, one human line about why it's asked ("We read this for what you protect"), no emoji, no sparkle | CRAFT |
| Dilemmas | 20 identical either/or cards in a row feel like a BuzzFeed quiz | Name the tension being weighed on each card (the framework already exists in `philosophy/items.json`). Keep the card a two-sided physical object: the choice strikes, it doesn't fade | CRAFT |
| Reveal | Archetype + essence reads like a horoscope: nothing proves we read the answers | **Receipts.** `extractAllAnswers()` already computes `motives` (spans of the user's own text, "I want to…") and `evidence` (keyword→dimension per prompt) (7577-7611), and **nothing displays them**. Show 2-3 under the name: "You wrote: 'I want to lead and take responsibility…'" (reveal screen only, never the Origin Card) | CRAFT |
| Origin Card | Fine since Glow was retired; risk is template sameness | Mint it: "Struck 2026-10-20 · No. of 12" as an engraved line. Still archetype ids + a date only, no birth or answers. Update `card-pixel-identity.mjs` to fix the date | CRAFT |
| Worlds select | "— Your field is mapped —", "Three worlds. One transformation.", "private AI guidance" | Cut the decorative em dashes. One true sentence per world. Remove "AI" until the key is on | CRAFT |
| Home / Astra | B9 same insight for everyone; "The system is asking you…" | 12 written day-1 lines; drop "the system" voice; Fraunces italic for the one line of the day | CRAFT |
| Mentor | Chat bubbles + typing dots + scripted replies posing as AI (B3) | Stub mode becomes **Field notes**: a dated margin note in Fraunces italic from your archetype, no bubbles, no dots, honest label. The chat UI returns when the real model is on | CRAFT |
| Higher-Self | Empty actions and commitments on day 1 = dead screens | Pre-fill the first commitment from the user's own p7 answer ("You said you keep not starting: …. Lock it?") | FEATURE |
| Brotherhood | Fake confirmations (B2); "brothers" for a mixed 25-40 cohort | Honest toasts + share sheet. Gendered naming is a positioning call, not a bug: Kenneth's | CRAFT / Kenneth |

### Top 5, ranked by impact on completes/starts vs effort

1. **Ship R8 easiest-first prompt (`cff68d6`).**
   - Highest impact: p1 loses 5 of 11, the only measured leak.
   - Effort ≈ 0: it's built and e2e-verified. CRAFT. Needs "push it."
2. **Receipts reveal.**
   - The single most anti-slop change: it proves the product read you, using data already computed.
   - Lifts fit-check "Fits" and share rate, and the share rate feeds starts.
   - Effort S (one render function + CSS on the reveal). CRAFT.
3. **Honest Brotherhood invite → share sheet with a tracked `?via=` link (B2).**
   - Turns a fake "Invite sent" into the one in-app referral path that actually creates starts.
   - Effort S. CRAFT.
4. **Mentor as honest Field notes (B3) + time-aware greetings.**
   - Trust and retention more than starts, but it's the screen most likely to make a reviewer say "AI wrapper."
   - Effort S. CRAFT.
5. **12 hand-written day-1 Home lines (B9) + iOS 16px inputs (B7).**
   - The first post-reveal screen and the first thing you type into.
   - Effort S, copy and one CSS rule. CRAFT.

Measurement fix B6 should ship with #1, or R8's effect will be read through an inflated completes count.

---

## 3. Device test plan (after a restart)

**Honest limits.**
- A true iOS Simulator needs macOS + Xcode, and this box is Windows.
- What's available here:
  - (a) Playwright WebKit with the iPhone 13 profile. Close to Safari's engine, but no real keyboard, `env(safe-area-inset-*)` = 0, Fraunces renders too heavy (a Windows artifact), and no Capacitor WebView.
  - (b) Chrome device emulation. Layout only, Blink not WebKit.
  - (c) Kenneth's real iPhone.
- B7 and B8 can only be confirmed on (c).

**Before running.** Restart the box (needs >2 GB RAM, >5 GB C:).

**Automated, local only.** Never run these against www.alt-ego.org: demo runs must not write prod events.
```
# 1. server from the taste worktree (node_modules already present)
cd C:/Users/lionelke/Downloads/altego-wt/taste/server
PORT=3077 SERVE_STATIC=1 DATABASE_URL= node server.js

# 2. from the JARVIS root, in a second shell
node os/altego/beta-launch/e2e-intake.mjs http://localhost:3077 webkit      # full intake -> reveal -> 4 worlds, 0 page errors expected
node os/altego/beta-launch/e2e-intake.mjs http://localhost:3077 chromium
node os/altego/beta-launch/visibility-audit.mjs http://localhost:3077        # 360x740 / 375x667 / 414x896 / iPhone13-WebKit; optional 2nd arg = profile filter
node os/altego/brand-system/token-audit.mjs http://localhost:3077            # entry / intake / reveal must stay PASS
node os/altego/beta-launch/check-double-tap.mjs                              # dilemma double-tap guard
# If "Executable doesn't exist": from server/  npx playwright install --only-shell chromium ; npx playwright install webkit
```

**Not covered by any script yet:**
- B5: no test calls `enterApp` twice with mentor history.
- B6: no test asserts a single `intake_complete`.
- B7: nothing measures post-reveal input sizes. `visibility-audit` checks iOS zoom on intake screens only.

Add these three checks before fixing, so each fix has a red-to-green test.

### Kenneth's 15-minute iPhone checklist (Safari)

Use a **Private tab** so you're a new user. Add `?debug=1`, and confirm with PRISM that debug runs are excluded from the funnel before trusting the counts. Take a screenshot at every ✗ and drop them in one folder.

1. Landing → **Start free**. Start a stopwatch.
2. Entry: does the length line match what follows (8 questions + 28 picks)?
3. Prompt 1: tap the text box. Does the page **zoom or shift**? Does the keyboard cover **Continue**?
4. All 8 prompts: note the one you'd quit on.
5. 20 dilemmas: does one tap ever skip two cards? Is anything under the notch?
6. 8 shadow picks, then the reveal. Wait 5 s. Does anything on it prove it read *your* answers?
7. **Share your Origin Card**: does the iOS share sheet open with the image? Then try **Copy link**.
8. **Enter Your Worlds → Astra → Mentor**. Tap the input: zoom? (B7). Keyboard up: does the tab bar cover the input? (B8). Type "how do I become more disciplined" and note the reply (expect B3).
9. Higher-Self: add an action and a commitment. Zoom on focus?
10. Brotherhood: does it say **47 active members**? (B1 until the deploy.) Invite "@test": does it say "Invite sent"? (B2)
11. Rotate to landscape and back. Background Safari for 1 minute and return.
12. Sign in with Google, close the tab, reopen www.alt-ego.org: "Welcome back" in the worlds?
13. Sign out: are you back at the entry with nothing of yours left?
14. Stop the stopwatch. Total time + the ✗ list is the report.
