# Alt. Ego application core

PRISM, 2026-10-20, **revised 2026-11-02** (OUTCRY's deck findings, routed `os/career/routed/2026-11-02-altego-deck-findings-for-prism.md`, plus PRISM's own live reads that day). **DRAFT ONLY.** Kenneth edits and submits every application himself. Nothing here has been sent anywhere.

Every program's answers are adapted from this one file: `APPLICATIONS-WAVE0.md` (Z Fellows, DRF, Contrary) and `APPLICATIONS-DRAFT.md` (YC, speedrun), plus ERA NYC, Techstars NYC and TigerLaunch. **When a fact changes, change it here first, then in each draft.** Program answers can be shorter than the core. They can't say more than the core, and they can't use a number the core doesn't carry. **The drafts still carry 10-20 facts** (prompt fix "ships this week", "freshman", the 10-20 traction line): re-adapt from this file before reusing any of them.

Rules (from `RAISE-PLAYBOOK-research-2026-10-20.md`): the number goes in the first line. Every number carries its date window. Counts, never percentages without a denominator. Identity and behavior lead; personality types and archetypes are the hook, never the thesis. Solo and student are stated plainly, with the defusal right after. No hype words, no em dashes. Never "47 active members". Never describe the logo (a new symbol is still being picked). **No beta usage numbers in decks** (Kenneth's rule). On 11-02 he extended it to the ERA form ("no traction fields") and to founder reels and captions: no usage counts there either, only what stage it's at. Ask before putting section 5's numbers into any other form.

**What changed on 11-02:** birth-first flow, guest run, account deletion, receipts, early stop and the secondary/shadow wheel moved to the shipped list; the Nov 1 kill conditions are read (both fired, section 5); founder line corrected (sophomore; the Acquisition Network internship ended March 2026); category phrase rule added (section 1); verified and banned numbers added (section 3a); competitor set added (section 3b).

**16VC (settled 2026-10-20, from OUTCRY reading Kenneth's Gmail):** Kenneth was on the **waitlist** for 16VC Open Pitch (Sat Oct 31), not accepted into any 16VC program. It is **not a credential**: never cite it on any form, in the deck, or in "accelerator participation".

**Pitch deck (2026-11-02):** the kept deck is OUTCRY's **v6**, `os/career/applications/altego-deck-v6.pptx` (+ `.pdf`), 10 slides, styled from the alt-ego.org CSS. Kenneth submitted TigerLaunch (as Alt. Ego) just after midnight 11-02, which was before v6 existed (the v6 files are stamped 01:33 ET). So the judges saw an earlier OUTCRY deck, and nobody has recorded whether TigerLaunch's public deck link now serves v6. It is OUTCRY's file; PRISM reads it, never edits it. The 10-20 deck (`Downloads/altego-brand/altego-pitch-deck-2026-10-20.pdf`, artifact Jd3huk8UonUxmXBJKofpLA) is **superseded**: its PDF still shows [FILL]s on pp 1, 11 and 14, so never upload it.

## 1. What it is

**One line (85 characters):** Alt. Ego shows you who you are, then builds your plan around it. Live at alt-ego.org.

**Short (about 300 characters):** Alt. Ego tells you who you are, then builds a plan around it. You start with your birth date, answer short questions and quick picks, and get a reveal that quotes your own words back, plus a card you can share. The app then matches courses, routines and goals to you. Next are small groups that hold each other to it.

**The problem it answers:** Knowing yourself and acting on it live in different apps, so neither one sticks. Personality tests give you a label and nothing to do with it. Habit apps give you a checklist with no reason behind it. And nobody sees your progress, so it's easy to quit.

**Category phrase: don't use "identity intelligence" publicly.** IDENTITY INTELLIGENCE is a live US registration: Reg. 4551031 (serial 86093227), owner Scott David LLC, registered 2014-06-17, renewed (last status change 2024-08-02), Class 41: "classes, seminars, conferences, workshops and personal coaching in the fields of personal and professional improvement". That is Higher-Self's lane. ESAI also markets "Identity Intelligence(TM)" to Gen Z; no ESAI filing turned up, so its (TM) looks like a common-law claim. **Confirmed first-party on tsdr.uspto.gov, 2026-11-02 15:00 ET** (serial 86093227): Principal Register, service mark, "The registration has been renewed" (Aug 2, 2024), owner SCOTT DAVID LLC (Wyoming LLC), Class 041, "educational services, namely, conducting classes, seminars, conferences, workshops and personal coaching in the fields of personal and professional improvement, communications, interpersonal relationships, management, and computer skills". Not legal advice: counsel decides whether even descriptive use is safe. Until then, describe Alt. Ego with the one-line above. The phrase was in the live /app meta descriptions; a swap is staged (section 4). Deck v6 doesn't use it.

## 2. The three worlds (state each one as it is today)

| World | Promise | What's true on 2026-11-02 (live tip `784bc64`, byte-checked against www.alt-ego.org/app) |
|---|---|---|
| **Astra** | Know yourself | Live. Birth date first (time and place optional), then the chart's starting read, then 8 written prompts, up to 20 quick picks (it can stop early at 8, 12 or 16 once the read is settled) and 8 shadow items. The reveal says whether the answers backed the chart or moved the result, quotes the user's own sentences ("receipts"), and gives a shareable card. Inside: Origin Report, Field Map, Daily Insight, Reflection, and a Current Life Phase card. |
| **Higher-Self** | Build yourself | Live. Courses, gym, hobbies and routines matched to your profile, plus a Trajectory view. The in-app mentor runs on **scripted replies, not a live AI model**: the endpoint now requires sign-in and has per-user and site-wide limits, but no model key is on (`/api/health` hasKey false, 2026-11-02). |
| **Brotherhood** | Prove yourself | **Screens built, not working yet.** Invites and matching aren't wired, so no group has formed. Say "built but not live", never "live". |

Testing a real user can reach the worlds: anyone can take the test signed out (guest run), but **saving the result needs Google sign-in** (email sign-in is off: `/api/auth/config` email false, 2026-11-02). Google refuses sign-in inside Instagram's in-app browser, so an IG visitor can finish the test but can't save it there.

## 3. Why now

- AI is now good enough to coach one person at a time, and the cost fell fast: GPT-3.5-level inference got **280x cheaper** from Nov 2022 to Oct 2024 (Stanford AI Index 2025). Never write "10x".
- The money is moving into consumer identity and AI accountability this year. Midjourney bought Co-Star (July 24, 2026). Tomo raised a $5M seed led by Bain Capital Ventures (June 2026) on AI accountability over text. Status raised $17M (May 2026) for gamified identity worlds.
- What none of them do: turn the read on who you are into a plan, and put a small group behind it. Tomo is 1:1. Status is entertainment. The test apps stop at the label.
- Use with care: the live model isn't on in Alt. Ego yet. "Why now" is about the market, never a claim about our AI.

### 3a. Numbers

**Safe to reuse** (fact-checked by kenny 11-01 and OUTCRY's research agent 11-02; PRISM has not re-pulled each source, so name the source every time it's used):

| Number | Source |
|---|---|
| 16.2M U.S. undergraduates, fall 2025 | National Student Clearinghouse |
| 200M+ tests taken in the U.S. on 16Personalities' counter | 16Personalities. These are **tests, not people**. |
| $6.8T global wellness economy, 2024 | Global Wellness Institute |
| 56% of Class of 2025 seniors pessimistic about their careers | Handshake |
| 280x cheaper GPT-3.5-level inference, Nov 2022 to Oct 2024 | Stanford AI Index 2025 |
| Co-Star bought by Midjourney (Jul 24, 2026); Tomo $5M seed, Bain Capital Ventures lead (Jun 2026); Status $17M (May 2026) | as dated |

**Never reuse** (from the April deck and the Feb "Alt. Ego PLAN"):
- Unsourced: $60B self-help, $457B e-learning, $102B social fitness, "180M men / $1,200", "400M views".
- Outdated: the $5.6T wellness figure (it's $6.8T, 2024).
- Understated: "10x cheaper AI" (it's 280x).
- Fiction about the company: the phantom team, $19/$49 pricing presented as live (on 11-02 Kenneth wrote $19.99 / $49.99 into ERA as his intended, "not set in stone" prices: allowed only in that framing, never as a price that exists), the $3.5M seed, $1.2M ARR, and the Kafka / agents / vector-store stack. The real stack is in section 4; there is no price and no revenue.

### 3b. Competitors to name, and how

| Company | What it is | How to answer it |
|---|---|---|
| Co-Star (Midjourney) / 16Personalities | The label: chart or type, no plan | "They stop at the label." |
| Archetype: Identity Blueprint (myarchetype.app) | Our exact archetype + shadow mechanic; its reels measured null reach (ferrari, 09-14) | The mechanic isn't the moat; the plan and the group are. |
| Dimensional | Type result + reveals a partial read mid-test; the competitor account to learn from (ferrari 10-28) | Same: label-first. Funding not yet read (bugatti queue #3). |
| Purpose (Mark Manson) | AI mentor + Quests, launched 2025-12-04 | Closest "build yourself" rival; 1:1, no group. |
| TrueYou by Truity | Test + AI coach "Sage" | Test-plus-coach, no group. |
| Blomma ($5M+ seed) / Pelgo ($5.5M seed) | AI career coaching | Career only; we start from who you are. Rounds per OUTCRY's research agent, unverified by PRISM. |
| ESAI | Gen Z, NYC; markets "Identity Intelligence(TM)" | Don't fight over the phrase (section 1). Its ~$3M raise is from a weak EIN Presswire source: never cite it. |
| Tomo / Status / Wishew 4.0 | 1:1 accountability / persona play / "social network for becoming" with peer-awarded points | Tomo is 1:1, Status is entertainment, Wishew has no groups (bugatti 10-21). |

## 4. What's built

Built and shipped alone, live at www.alt-ego.org since October 4, 2026, as a free web beta. Live tip `784bc64`:
- birth date first, with the chart as the starting read that the answers can move (shipped 10-29)
- the test: 8 written prompts with tap-to-start openers and a skip, up to 20 quick picks with early stop, 8 shadow items, resume on reload (early stop 10-22; openers, skip and resume 10-29)
- the reveal with receipts (the user's own sentences), a secondary and shadow placed on a wheel of the 12 archetypes (10-29), and the shareable card
- no sign-in before the test (guest run, 10-22); Google sign-in to save; self-serve account deletion (10-22, needed before either app store)
- course, gym, hobby and routine catalogs (Higher-Self), fed from three Google Sheets
- my own event tracking: per-link attribution since October 16, and every screen of the test measured since October 29
- sign-in required on the AI mentor endpoint, with per-user and site-wide daily limits, so a key can go on safely (10-22)

Stack: Node/Express, a single-page web app, Postgres on Neon, deployed on Render. Code written with AI coding tools, mostly Claude Code; every change reviewed and shipped by Kenneth, and the sign-in, deletion and guest-run changes security-reviewed before they shipped. A few other pushes went out ahead of review on Kenneth's call, so never claim "every change was audited".

**Built, not live:**
- a 6-digit sign-in code, so people in Instagram's browser can save. ultron re-gate 11-03: `8c3b0f6` SHIP-WITH-FIXES (cleared to push after a prod `db:push` of 0003); the email key waits on follow-up `0ea2306` (done, with ANVIL for a snippet check), Render env checks, and the sending domain
- a no-charge "Coming next" price card under the reveal (Core $19.99, Circle $49.99, "nothing is charged"), `2e82bac` on `feat/price-tap-2026-11-02`: ultron SHIP 11-03, unpushed (Kenneth's push)
- **pushed and LIVE 11-02 14:14 ET (`58380e3`, served /app byte-matches):** the /app meta descriptions without "identity-intelligence", and the Higher-Self fix: new users used to see "6 modules completed" and "All gates met" before doing anything (3 seeded courses with modules 1-2 pre-marked done); fixed for new and existing profiles.
- **in the repo but NOT in prod yet:** the Higher-Self module that still names the Deloitte simulation it no longer links to (now PwC, 4-5 hours per Forage). Course rows live in the prod DB, so it reaches users only after `npm run db:seed` on Render or an admin `/api/native-courses/save` of that one course. Live API still said Deloitte / 3 hours at 14:2x ET.
- iOS and Android apps (Capacitor): the native sign-in blocker is cleared, no store build yet

**Not built:** the live AI mentor (no key on), Brotherhood invites and matching, any paid tier.

How to say it: shipped items are "live"; built-not-live items are "built and tested, not live yet". Never promise a ship date in a form.

Career tracks (demo note): each archetype maps to career areas and four Forage job simulations. The course ids `forage_jpmc_swe`, `forage_deloitte_cyber` and `forage_gs_ib` are titled Walmart, PwC and Bank of America **on purpose**: the 10-13 catalog repair re-pointed dead courses at live ones and kept the ids because modules reference them. Users see the title and the link, which agree. Only the module copy above was wrong.

## 5. Traction (live funnel API, read by PRISM 2026-11-02, distinct browsers)

| Window | Landings | Test starts | Finished | Note |
|---|---|---|---|---|
| 30 days to 11-02 | 87 | 19 | 7 | Raw counts. 3 starts and 1 finish are PRISM's own test browsers (10-22), so about **16 starts / 6 finishes** by people. Kenneth's own run is one of the 6; nearly all the rest are friends from 10-05 to 10-08. |
| 14 days to 11-02 | 17 | 1 | 0 | Test browsers excluded. The one starter left at the second quick pick. |
| 7 days to 11-02 | 7 | 0 | 0 | 0 reels posted on either account; 0 tagged traffic. |
| Since the birth-first deploy (10-29) | | 0 | 0 | Nobody has used the current flow yet. |

**The Nov 1 kill conditions were read on 11-02. Both fired:**
- "No finishers from outside my friends by Nov 1 means my distribution plan failed": **0** non-friend finishers.
- VC Council line (unasked starts under 10 AND card finishers under 3, with both fixes live): **0 of 10 and 0 of 3.**
- The honest reading: the plan wasn't run, so it didn't fail on its merits. The committed inputs (10 reels, 80 tagged sends, 2 event QRs by 10-31) are all at 0. What the kill line prescribes next (change the offer or the hook) is Kenneth's call, not a form answer.

**Where people drop** (still true, from the 30 days to 10-18): 11 people saw prompt 1 and 6 submitted it; everyone past prompt 2 finished. The fix (easiest prompt first, with openers and a skip) has been live since 10-22, but no real user has reached it at a usable n.

**What we don't have:** revenue, a price, retention numbers, discovery interviews, any finisher from outside friends. Say so.

**Paste-ready traction line (forms only, never the deck):** Since launching October 4, about 16 people have started the test and 6 finished it, me included, nearly all friends I texted. I've posted no content yet, so the last two weeks brought 17 visitors and 1 start. My tracking found where people quit (the first written question) and that fix is live; the next test is distribution, not the product.

Caveats: completes can over-count (audit B6), so hand-check the 6 before quoting them. [DECIDE: "6, me included" or "5 besides me"; use one everywhere.]

## 6. Founder

**Kenneth Lionel, solo founder.** Sophomore at Seton Hall (started August 2025), BS in Mathematical Finance, class of 2029. Also runs Auctus Systems & Ops (AI consulting). At WOW Brand (May to August 2026, ended) he closed $3M+ in payment processing. **That's Kenneth's own statement** (made to OUTCRY 2026-11-02, about 00:20 ET, and confirmed true at 00:25). No third-party source exists, so it stays a claim in his own voice ("I closed...") and never sits next to a sourced statistic. Interned in investment banking at Acquisition Network (M&A deal sourcing) until March 2026: past tense. Trains 4-5 days a week; reads psychology and philosophy, which is where the idea came from. No formal psychology training.

**Solo, stated plainly, then the defusal:**
- Speed: shipped the test, the reveal, the catalogs, account deletion, a security-reviewed sign-in and per-screen tracking alone.
- Learning: found the real drop-off from his own data when starts went to zero, and shipped the fix.
- The gap is named: distribution. Zero posts so far, and he says so. The first person he'd add has grown a consumer app on short video. [FILL: an advisor's name, only if real]

**Student, stated plainly, then the defusal:** Decided 10-18: if accepted to YC or speedrun, he takes a leave of absence and works on it full-time during the program. (Both of those went to Auctus on 11-01, so for Alt. Ego the leave question now only arises with YC Early Decision or ERA.) Programs that don't need a leave (Z Fellows, DRF, Techstars NYC hybrid) get "I keep building while in school." ERA NYC requires full-time [DECIDE: does the leave cover ERA; its deadline is 11-02].

**Entity:** none on record. No stock issued; he'd own 100% at formation. A Delaware C-corp and the 83(b) are filed before any program money moves (he'd take Z Fellows' $10K).

## 7. How each program adapts the core

**Which company goes where (Kenneth, 11-01, from OUTCRY's record in `os/career/MEMORY.md`):** YC W27 = **Auctus** ("best chance with that company", ~22:10 ET; TORQUE drafts it). speedrun SR008 = **Auctus** (23:20 ET). TigerLaunch = **Alt. Ego**. Alt. Ego's YC route is **Early Decision** for a later batch (OUTCRY: Summer 2027 fits school; rolling, no deadline tonight). PRISM has not checked YC's rules on two applications from one founder; read ycombinator.com before filing the second.

| Program | Status on record (11-02) | Lead with | Length | Watch out for |
|---|---|---|---|---|
| TigerLaunch | **Submitted as Alt. Ego** just after midnight 11-02, with a deck that predates v6 (see the deck note at the top) | Problem + what's built | form | The "closes Oct 25" date in the old row came from a JS-only page as indexed; the route bundle said Nov 1 (OUTCRY, 11-01). NYC regional Feb 27, 2027. |
| YC W27 | **Auctus's application, not Alt. Ego's** (due 11-02, 20:00 PT). Kenneth, ~14:30 ET 11-02: not submitted yet | n/a here | | Nothing for PRISM to file tonight |
| YC Early Decision (Alt. Ego) | Not started; rolling | Traction line, then the prompt-1 finding | Long form | `APPLICATIONS-DRAFT.md` A1 still carries 10-20 facts: re-adapt from this file first |
| speedrun SR008 | Window closed Nov 1. Kenneth chose **Auctus**; OUTCRY filled 11 fields and Kenneth owned Submit (whether he clicked it isn't in PRISM's records) | | | Not an Alt. Ego application |
| ERA NYC W27 | Deadline 11-02. **Filled by PRISM in Kenneth's Chrome ~14:40 ET 11-02, NOT submitted**: answers in `ERA-W27-2026-11-02.md`. Kenneth's calls: version A (leave covers ERA), no usage numbers, email kenneth.lionel73@gmail.com. Left for him: company email, mobile, runway, "how did you hear", then Submit | Product + NYC, no numbers | 500-1,000 chars per field, 31 fields | Version A says Alt. Ego is the main company: conflicts if YC says yes to Auctus |
| Z Fellows | Not recorded as submitted (rolling) | Founder + what's built | 500-char answers | "Technical builders": lead with shipping |
| Dorm Room Fund | Not recorded | Traction line + the flat weeks, told straight | gated | They track "whether conviction sharpens or softens" |
| Techstars NYC | Final deadline 11-18 (first-party, re-read 11-02). Draft: `TECHSTARS-NYC-2026-11-02.md` | Customer pain, then execution speed | gated form, unread | If accepted: "full exclusivity ... no other academic or work engagements" = leave from school AND Auctus paused, Mar 8 to Jun 3, 2027. Not school-compatible (the 10-20 note was wrong) |
| 16VC Open Pitch | Oct 31 passed; waitlist only | | | Never a credential |
