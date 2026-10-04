# Alt. Ego: Chasing Greatness — Friends-Beta Kit (Mon 2026-10-05)

[launch mode — friends beta, T-0 = Mon 2026-10-05]

**Kenneth sends/posts every item by hand. Nothing here auto-posts or schedules.**
Goal chain: invited -> signed up -> finished identity test -> sent feedback.
Replace `{{link}}` with the live beta URL before sending. Sign up yourself Sunday night and finish the test end to end on your phone first (beta-readiness.md, 09-05: prod DB had 0 users and magic-link had never succeeded in prod).

---

## 1. Personal invites (each ≤50 words)

Send as plain text/iMessage/DM, one at a time. No emoji, no "excited to announce."

**A. Close friend (45 words)**
> Man, I've been building something for a year and it's finally real enough to show you. Alt. Ego: it tells you who you actually are, then builds your life around it. You're in the first group. Take the identity test and be honest with me. {{link}}

**B. Teammate (43 words)**
> Hey, I built an app called Alt. Ego and I'm letting a few people from the team in first. It's an identity test, then a plan built around the result. Takes about 25 minutes, worth it. Tell me what feels off, I want real feedback. {{link}}

**C. Acquaintance (42 words)**
> Hey [name], it's Kenneth. I'm launching a beta of an app I built, Alt. Ego. It's an identity test that maps who you are. I'm asking a small group to try it and tell me what's wrong with it. No pressure at all. {{link}}

Note: no file states the test length. "A few minutes" is a placeholder; swap in the real number after you time your own run.

---

## 2. Group-chat drop (one message)

> Alt. Ego beta is open to you guys first. It's the app I've been building: an identity test that tells you who you are, then a path built around it. I need people to take it and tell me honestly what's broken or boring. Link: {{link}}
> Finish the test and text me one thing you'd change. That's the whole ask.

---

## 3. Instagram (@altdotego), launch day

ig-format-spec.md keeps the FEED faceless (text-card grid). Kenneth on camera is **stories only** (personal, 24h, off the grid).

### Story sequence (4 frames, post 10:00-12:00 ET)

| # | Copy (on screen) | Visual direction |
|---|---|---|
| 1 | "I've been building something for a year." | Kenneth on camera, 3-4s. Phone selfie, natural light, says the line out loud, unpolished. Text in top third. `raw: founder` |
| 2 | "Alt. Ego. It tells you who you are, then builds your life around it." | Near-black field, serif type, no UI, text visible at 0s. `canva` |
| 3 | "Friends beta opens today. If you're reading this, you're early." | Real screen recording of the first test screen, no fake data. If the reveal card isn't ready, use a text card. `raw: founder` |
| 4 | "Link below. Finish the test, then tell me what's wrong with it." + link sticker | Kenneth on camera, 2-3s: "Take it and be honest with me." Link sticker bottom-center, copy in top third. `raw: founder` |

Answer every story reply within the hour on launch day.

### Feed post (single static text card)

**Card text (on image):** `Alt. Ego: Chasing Greatness. Friends beta, today.`

**Caption (hook above the fold):**
> Alt. Ego opens to friends today.
> It tells you who you are, then builds your life around it. Know yourself, build yourself, prove yourself. I need honest feedback before anyone else sees it.
> Send this to the one who'd tell you the truth about it. Save it for when you want the link. Waitlist in bio.
>
> #egodevelopment #selfdevelopment #knowyourself #altego

Spec checks: 1 tiny + 2 mid + 1 branded tag; send-first two-verb outro; hook line first.
Generation plan: card = `canva` (dark/serif, template-matched to grid). Stories 1, 3, 4 = `raw: founder`. Nothing needs `gen`.
Mechanism: personal-circle social proof + founder-first trust; funnel stage = acquisition (friends); metric = signups.

---

## 4. Day-3 feedback questions (send Thu 2026-10-08, one message)

Lead-in: "Thanks for trying it. Five quick questions. One line each or a voice note is fine."

| # | Question | What we learn | What we change |
|---|---|---|---|
| 1 | "Where did you stop, or almost stop?" | Drop-off point in signup/test | Fix or cut that step first |
| 2 | "Did the result sound like you? What was wrong or missing?" | Accuracy and trust in the reveal | Test wording, archetype copy |
| 3 | "What did you do after seeing it?" | Whether the result leads anywhere (Higher-Self / Brotherhood pull) | Post-reveal next-step CTA |
| 4 | "Would you send it to anyone? Who, and what would you say?" | Organic send behavior, their real words | Share prompt; hooks go to Ferrari |
| 5 | "If this vanished tomorrow, would you notice? Why or why not?" | Retention pull, honest value | Roadmap priority, positioning |

Log answers verbatim. Ask permission before quoting anyone publicly.

---

## 5. 7-day cadence (Mon 10-05 to Sun 10-11)

| Day | Who gets asked | Action |
|---|---|---|
| Mon 10-05 | Close friends (~10) + group chat | Variant A one by one in the morning. Group drop ~12pm. IG stories + feed post. Reply to everything within the hour. |
| Tue 10-06 | Teammates (~15) | Variant B. Nudge Monday invitees who haven't opened it ("did the link work?"). |
| Wed 10-07 | Acquaintances (~15) | Variant C. Message anyone who signed up but didn't finish; ask if something broke. |
| Thu 10-08 | Everyone who finished the test | Day-3 feedback questions. |
| Fri 10-09 | Non-responders from Mon/Tue | One last nudge, then stop. Thank feedback givers by name. |
| Sat 10-10 | No new asks | Read all feedback, tag themes, pick top 3 fixes. |
| Sun 10-11 | Nobody | Midas post-mortem: score the week, write Feedback to Ferrari. Decide whether to widen the circle. |

### Target numbers (assumes 40 invited; swap in your real list. Ratios are targets, not data)

| Stage | Target | Rate |
|---|---|---|
| Invited | 40 | n/a |
| Signed up | 24 | 60% of invited |
| Finished identity test | 17 | 70% of signed up |
| Sent feedback | 10 | 60% of finishers |

Diagnosis rule at 48h: signups <50% of the Monday cohort means invite copy or link is the problem. Finishers <50% of signups means the test is the problem, not the marketing. Don't widen invites until you know which.

### Logging
Create `areas/alt-ego/beta-launch/tracker.md` Monday. Columns: `name | tier (close/team/acq) | invited (date) | signed up (Y/N) | finished test (Y/N) | feedback (Y/N + one line) | next action`. Update after each conversation; cross-check signed-up/finished counts against the DB. Row 0 is you. Record only what they said about the app.

---

## Where I'm uncertain
- Test length and post-reveal experience are not in any file I read; "a few minutes" is a placeholder.
- Beta readiness (09-05) showed prod had never completed a signup. Test the real flow before sending.
- Spec says faceless; you asked for on camera. I limited camera to stories so the grid stays compliant. Override if you disagree.
- The 40-person list and conversion ratios are assumptions.
