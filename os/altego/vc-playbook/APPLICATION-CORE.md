# Alt. Ego application core

PRISM, 2026-10-20. **DRAFT ONLY.** Kenneth edits and submits every application himself. Nothing here has been sent anywhere.

Every program's answers are adapted from this one file: `APPLICATIONS-WAVE0.md` (Z Fellows, DRF, Contrary) and `APPLICATIONS-DRAFT.md` (YC, speedrun), plus ERA NYC, Techstars NYC and TigerLaunch when their drafts get written. **When a fact changes, change it here first, then in each draft.** Program answers can be shorter than the core. They can't say more than the core, and they can't use a number the core doesn't carry.

Rules (from `RAISE-PLAYBOOK-research-2026-10-20.md`): the number goes in the first line. Every number carries its date window. Counts, never percentages without a denominator. Identity and behavior lead; personality types and archetypes are the hook, never the thesis. Solo and student are stated plainly, with the defusal right after. No hype words, no em dashes. Never "47 active members". Never describe the logo (it's being redesigned this week).

**16VC (settled 2026-10-20, from OUTCRY reading Kenneth's Gmail):** Kenneth is on the **waitlist** for 16VC Open Pitch (Sat Oct 31, Google Meet, host-approved), not accepted into any 16VC program. It is **not a credential**: never cite it on any form, in the deck, or in "accelerator participation". The waitlist pitch form is drafted in `16VC-OPEN-PITCH-DRAFT.md`. If an approval email arrives, it is an event slot, still not an accelerator.

**Pitch deck (2026-10-20):** 14 slides, built from this file's numbers only. PDF: `C:/Users/lionelke/Downloads/altego-brand/altego-pitch-deck-2026-10-20.pdf` (upload this where a form wants a file). Online deck: https://claude.ai/artifact/Jd3huk8UonUxmXBJKofpLA, **private until Kenneth shares it** from its Share menu, so never paste that link into a form before he does. Open [FILL]s in the deck: email, LinkedIn, raise amount and instrument, price, cohort size, "5 me included" vs "4 besides me".

## 1. What it is

**One line (85 characters):** Alt. Ego shows you who you are, then builds your plan around it. Live at alt-ego.org.

**Short (about 300 characters):** Alt. Ego tells you who you are, then builds a plan around it. You answer 36 questions and get a reveal and a card you can share. Then the app turns your profile into courses, routines and goals matched to you. Next are small groups that hold each other to the plan.

**The problem it answers:** Knowing yourself and acting on it live in different apps, so neither one sticks. Personality tests give you a label and nothing to do with it. Habit apps give you a checklist with no reason behind it. And nobody sees your progress, so it's easy to quit.

## 2. The three worlds (state each one as it is today)

| World | Promise | What's true on 2026-10-20 |
|---|---|---|
| **Astra** | Know yourself | Live. The intake (8 written prompts, 20 either/or choices, 8 shadow items: 36 answers), the reveal, a shareable card, and a deeper read on your profile. |
| **Higher-Self** | Build yourself | Live. Courses, routines and goals matched to your profile. The in-app mentor runs on **scripted replies, not a live AI model**, until sign-in and per-user limits on the model endpoint are finished. |
| **Brotherhood** | Prove yourself | **Screens built, not working yet.** Invites and matching aren't wired, so no group has formed. Say "built but not live", never "live". |

## 3. Why now

- AI is now good enough to coach one person at a time, and the money is moving into consumer identity and AI accountability this year. Midjourney bought Co-Star (reported July 24, 2026). Tomo raised a $5M seed led by Bain Capital Ventures (June 2026) on AI accountability over text. Status raised $17M (May 2026) for gamified identity worlds.
- What none of them do: turn the read on who you are into a plan, and put a small group behind it. Tomo is 1:1. Status is entertainment. The test apps stop at the label.
- Use with care: the live model isn't on in Alt. Ego yet. "Why now" is about the market, never a claim about our AI.

## 4. What's built

Built and shipped alone, live at www.alt-ego.org since October 4, 2026, as a free web beta:
- the intake, the reveal and the shareable card
- course and routine catalogs (Higher-Self)
- Google sign-in
- my own event tracking with per-link attribution (every link carries a tag since October 16)

Stack: Node/Express, a single-page web app, Postgres on Neon, deployed on Render. Code written with AI coding tools, mostly Claude Code; every change reviewed and shipped by Kenneth.

**Built and tested, not deployed yet** (beta branch `integ/beta-2026-10-20`, security review passed 2026-10-20, waiting on Kenneth's push and Render deploy):
- self-serve account deletion (needed before either app store)
- sign-in required on the AI mentor endpoint, with per-user and site-wide daily limits, so a key can go on safely
- "receipts" on the reveal: it quotes the user's own sentences that led to the result
- the prompt-1 fix (opens with a fill-in-the-blank)
- iPhone fixes (no zoom on text fields, tab bar hides behind the keyboard)

How to say it until deployed: "built and tested, shipping this week" (intent), **never "live"**. After the deploy, move each line up to the shipped list.

In progress: Capacitor iOS and Android apps. **Not built:** the live AI mentor (no key on), Brotherhood invites and matching, any paid tier.

## 5. Traction (all from the live funnel API, read by PRISM 2026-10-20)

| Window | Landings | Intake starts | Finished all 36 | Note |
|---|---|---|---|---|
| 30 days to 2026-10-18 | 68 | 14 | 5 | **Kenneth's own run is one of the 5.** Nearly all others were friends he texted. |
| 7 days to 2026-10-20 | 15 | 0 | 0 | 0 reels posted. The friends wave ended about 10-07. |

**Where people drop (30 days to 10-18):** 11 people saw prompt 1 and 6 submitted it. Everyone past prompt 2 finished all 36 answers. The leak is the first question (an open essay), not the length. **The fix** opens with a fill-in-the-blank. It's e2e-verified on Chromium and WebKit and merged into the beta branch, not deployed (cff68d6, in `integ/beta-2026-10-20`).

**What changes by the deadline** (only say it if it happened):
- the prompt-1 fix goes live (needs Kenneth's "push it")
- the first founder reels go up on Kenneth's personal Instagram
- the first tracked invites to people outside close friends (`kenneth-ep110`), counted after 10-21

**What we don't have:** revenue, a price, retention numbers (cohort too small), discovery interviews, any finisher from outside friends. Say so.

**Kill condition already set:** no finishers from outside my friends by Nov 1 means my distribution plan failed.

Caveats to keep out of answers: completes can over-count (audit B6, a new device adds a "complete"), so hand-check the 5 before submitting. Intake time is unmeasured at a usable n [VERIFY: Kenneth's own timing]. [DECIDE: "5, me included" or "4 besides me"; use one everywhere.]

**Paste-ready traction line:** In the 30 days to October 18, 68 people landed, 14 started the intake and 5 finished it, me included, nearly all friends I texted. In the 7 days to October 20: 15 landings, 0 starts. My tracking showed the drop is the first question, not the length, and the fix ships this week.

## 6. Founder

**Kenneth Lionel, solo founder.** Freshman at Seton Hall, BS in Mathematical Finance, class of 2029. Also runs Auctus Systems & Ops (AI consulting) and interns in investment banking at Acquisition Network (M&A deal sourcing) [CONFIRM both are current]. Trains 4-5 days a week; reads psychology and philosophy, which is where the idea came from. No formal psychology training.

**Solo, stated plainly, then the defusal:**
- Speed: shipped three product areas and live tracking alone before the beta.
- Learning: found the real drop-off from his own data when starts went to zero, and built the fix.
- The gap is named: distribution. The first person he'd add has grown a consumer app on short video, once there's a signal worth scaling. [FILL: an advisor's name, only if real]

**Student, stated plainly, then the defusal:** Decided 10-18: if accepted to YC or speedrun, he takes a leave of absence and works on it full-time during the program. Programs that don't need a leave (Z Fellows, DRF, Techstars NYC hybrid) get "I keep building while in school." ERA NYC requires full-time [DECIDE before 11-02 whether the leave covers ERA].

**Entity:** none today. No stock issued; he'd own 100% at formation. A Delaware C-corp and the 83(b) are filed before any program money moves (he'd take Z Fellows' $10K).

## 7. How each program adapts the core

| Program | Lead with | Length | Watch out for |
|---|---|---|---|
| Z Fellows | Founder + what's built | 500-char answers | "Technical builders": lead with shipping |
| Dorm Room Fund | Traction line + the flat week | Unknown (gated) | They track "whether conviction sharpens or softens" |
| YC (W27 or Early Decision) | Traction line, then the prompt-1 finding | Long form | Best-odds door: most hours here |
| speedrun SR008 | Founder and team ("most of our time") | 800-1000 chars | Long shot; don't let it crowd out YC |
| ERA NYC W27 | Traction line + NYC | 500-1,000 chars per field, 31 fields (form read 10-20) | Full-time rule vs school; Team Member 2 is a required field for a solo founder |
| Techstars NYC | Whatever the mid-November signal is | [VERIFY] | Exclusivity if accepted |
| TigerLaunch | Problem + what's built | [VERIFY: form JS-only] | **Applications close Oct 25, 2026** (tigerlaunch.com/competitors as indexed by search, plus TigerLaunch's Facebook; the page itself is JS-only and didn't render). Finals April 2027, Princeton. |
