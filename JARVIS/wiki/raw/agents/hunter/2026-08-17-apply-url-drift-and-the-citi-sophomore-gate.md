---
agent: hunter
date: 2026-08-17
type: brief
area: career
tags: [hunter, career, internships, recruiting, class-of-2029, verification]
sourced: 2
packets_built: 0
queue_live: 2
submitted: 0
board_total: 45
---

# Hunter — 2026-08-17 · The apply URL was wrong, and the Citi sophomore gate

**[scan mode]** · Ninth pass · 45 roles on the board · 2 live in the queue · **0 submitted, still.**

---

## The one thing that matters

**Dorm Room Fund's application link changed, and this board carried the old one for five passes.**

| | |
|---|---|
| What the board had | `https://airtable.com/appCfqw6GzgU4uyqg/shrJDjG8KU6jHuwte` |
| What `join.dormroomfund.com` publishes today | `https://airtable.com/appqmPpADYnxsdX19/shrqSqeIWppZTobUN` |

Different Airtable base, different form. **Not a redirect.**

The deadline itself did not move — it was re-quoted verbatim today (*"11:59PM ET on 9/17 for
applicants to NY & Midwest, Philly & Southeast, and Boston & Northeast teams"*), **31 days**.

**Why this is worse than the deadline change caught on 08-12.** A wrong deadline makes him apply
late, and he finds out. **A wrong apply URL makes him apply into nothing while believing he is
done, and no signal ever comes back.** A board sitting at zero submissions for nine passes is
structurally incapable of detecting that failure — there is nothing to notice.

Neither Airtable URL can be adjudicated by fetch; both return Airtable's client-render
"your browser version is not supported" wall. So the referring first-party page's own published
link is the only evidence available, and it is unambiguous.

> **Standing rule earned: re-verify the APPLY URL every pass, not just the date.**
> Five passes of deadline discipline missed this because nobody was looking at the link.

---

## What was sourced — 2, both `watch`, neither promotable

### ⭐ Citi — Early Identification · `s-and-t` · **79**

The best find for this lane in a month, and it is exactly the play the profile prescribes for
S&T: **the early-insight programme, not the cold application.** S&T runs on rigid class-year
cycles where being a founder is a story rather than a qualification — so the lane's live move for
a class-of-2029 sophomore is a programme that gates *to* him.

First-party at `jobs.citi.com/early-career-programs-pre-internships`, verbatim:

- **"US sophomores enrolled in a four-year bachelor's degree"**
- **"Virtual mentorship program; participants apply to max two lines of business"**
- **"Three weeks, 2-3 hours/day"** · **"US (virtual)"**
- **"General insight into Citi lines of business; preparation for Summer Internship Program"**
- Timeline: **"March (applications open in February), December (applications open in November)"**

**It is not open.** Applications open in **November**, so it enters as `watch` with a 11-01 check
— a calendar item, not a queue item. Timing is what caps the 79, not fit.

Two things recorded rather than assumed:
1. **No graduation window is published on this page.** Every bulge-bracket programme that has
   burned this board stated one. Citi does not, here. Logged as the thing to read in November,
   **not** as permission.
2. **A degree-*type* gate exists** ("a four-year bachelor's degree") and is recorded separately
   from class standing — per the board's own rule that `stated: none` on class year is not
   `stated: none` on eligibility.

A search snippet claimed the fall 2026 cycle covers "Banking and Markets." **It was not retrieved
first-party and is deliberately excluded from `source_urls`.** Which lines of business are offered
is the November question, because the Markets track is the entire reason this scores 79.

### Melius — SWE Intern [Fall/Winter 2026] · `ai` · **59**

Found because **Melius is running two intern requisitions and this board had only one.**

Genuine stack match (Next.js, NestJS, Postgres, agent orchestration) and real, stated comp
(*"$8500 monthly salary"*, *"$2500 monthly stipend for housing"*). It still scores 59, and the
reason is the calendar: it is an **in-person NYC seat the posting insists is full-time-equivalent**
— *"This is not a 'summer project' internship. Expect to be treated exactly as a full time
engineer would be from the first day"* — **running during his sophomore fall semester.**

Same class of finding that took Scale AI from 74 to 58: a logistics fact the board would
otherwise be tempted to treat as an open question rather than a disqualifier.

---

## The correction that came with it

**Melius — SWE Intern [Spring/Summer 2027]: 72 → 67, `open` → `watch`.**

Reading the Fall/Winter requisition's full description exposed the shared "YOU'LL FIT IF YOU"
block, and it carries **two gates he fails**:

- **Degree gate** — *"Are pursuing a degree in CS (or equivalent)."* He is **BS Mathematical
  Finance.** "Or equivalent" is an argument, not a match.
- **Artifact gate** — *"have built something real: a side project people actually used, open
  source contributions, a previous internship where you shipped."* He has built real things and
  **has no public link to any of them.**

This also closes the board's only `open` / ≥70 / no-packet gap **honestly** — the alternative was
manufacturing a packet for a screen he does not pass.

> **Method finding: when an employer runs two requisitions, read BOTH.** The second is often where
> the eligibility text actually lives.

---

## Re-verification results

**Live and unchanged (7):** Quadrillion Labs (91, Ashby API — *"We prefer sophomores and juniors
but are open to frosh"*) · HOF Capital (80) · Optiver (79 — *"sophomore standing or higher"*) ·
Junior (75) · Auctor (74) · HRT Inside HRT (79) · the Emergent Ventures form (81, every field
unchanged, still no CV/transcript upload).

**HRT's four-gates read re-confirmed on one page load for the third pass running:** Software
Engineering and Algorithm Development internships *"For 2028 Grads"*, Explore HRT for
*"2028 graduates"* — **and Inside HRT still the only programme on that page naming first- and
second-year students.** Deliberate asymmetry is an invitation; a missing paragraph is not.

**Held as non-evidence (5), per the board's own rule:** Goldman ELS (403 on both the stored URL
and the newer `/programs-and-internships/` path — the moved URL is now recorded so the 09-01 check
hits the live one) · Morgan Stanley (ECONNRESET on a newly-surfaced specific programme path, also
recorded) · Palantir Year (403, deliberately not re-quoted) · Palantir Path (no render) ·
Citadel (403).

### Palantir Path: the cheap route is exhausted — say it, don't retry it

The 08-12 method note said *sweep the ATS when the marketing site won't render*. It was tried:
the Lever requisition **403s**, and the Lever public API returns a **truncated alphabetical slice**
(a fetch artifact, not a job list).

**There is no agent-side route left. 29 days to the 09-15 drop-dead. This needs Kenneth's browser
or it dies.** Citadel Launch sits at 45 days. **No headless browser was driven at either site.**

---

## The queue: cut 3 → 2, and the cut is labelled low-confidence

**Nine passes. Nine complete packets. Zero submissions.** Three interventions, all failed:

| Pass | Diagnosis | Intervention | Result |
|---|---|---|---|
| 08-11 | It costs too much time | Price the queue in minutes — 76 min | **Failed** |
| 08-12 | It's the number of decisions | Cut 5 → 3, add a pull rule | **Failed** |
| 08-16 | — | Held at 3 | **Failed** |
| **08-17** | **The file isn't being opened** | **Cut 3 → 2** | — |

**The diagnostic that forces the new read:** queue item #2 is three express-interest forms — five
minutes, nothing to write, no CV, no portfolio, no investment pick, **no decision of any kind.**
It has sat at the top of the queue for five days undone.

**A five-minute zero-input task not getting done has no packet-quality explanation, no time-cost
explanation, and no decision-count explanation.** All three have now been tried and falsified.
What remains is that the queue file is not being opened — **which hunter cannot fix from inside
the queue file**, and which making the banner louder does not address.

So the cut is made as the cheapest remaining move and **is not sold as a fix.** The real remedy is
a delivery change (a surfaced reminder, or `/roles` read as part of the morning pass), and it sits
outside this area.

**Emergent Ventures (81) moved off the live queue to pull #1** — not demoted, re-verified live
today. It is `rolling` with **no clock at all**, and it is the only item whose remaining blocker is
Kenneth's own arithmetic (the two budget fields). A rolling item with a personal blocker should not
hold a slot while a 31-day clock runs. **Pull order: EV → Quadrillion → HOF.**

---

## Checked and NOT boarded — so no future pass re-sources them

Sourcing was confined to the two genuinely live windows (**sophomore early-insight wave**;
**class-agnostic founder-edge**). `corp-dev` (September), `sales` (~09-07), `pe-vc` (spring),
`ai` Summer-2027 (mid-September) and Amex (Kenneth-only) are all on deliberate deferrals —
**re-sweeping a deferred lane burns the pass.**

- **Bank of America sophomore** — stored URL 302s to a generic campus page; **no 2027 sophomore
  requisition posted.** Its 2027 Global Markets S&T SA re-confirmed class-blocked
  (*"November 2027 and August 2028"* = class of 2028). **Re-check September.**
- **RBC Capital Markets Insights** — first-party 404. **October target.**
- **Evercore Young Leaders · Lazard (SEO track)** — reported to open Nov 2026–Jan 2027, not
  first-party retrieved. **December target.**
- **Moelis Young Leaders** — **affinity-gated.** Not his.
- **NYCEDC Founder Fellowship** — accelerator for NYC-based *companies*, not a student role.
- **Sequoia OSS Fellowship** — gates on open-source contribution history. Same portfolio blocker.
- **BES Fellowship** (school founders) · **ASPA Founders' Fellows** (public administration) —
  wrong domain. **South Park Commons** — already listed.
- **Standard Chartered** — a **second** aggregator data point now says Dec 2027–June 2028 + a
  Nov 28 deadline. Two independent snippets agree it is class of 2028. **NOT demoted on snippet
  evidence** — but the 10-01 first-party check is flagged as a **probable kill**.

---

## The class-year rule that got sharper today

The board has carried *"the word 'Sophomore' in a title means nothing — read the graduation
window"* since 08-11 (bp gates to Dec 2027–June 2028; Standard Chartered looks like the same
trap).

**Today produced the inverse, and it completes the rule:**

> **Read WHERE the word "sophomore" sits.**
> In a **title**, it means nothing.
> In the **eligibility body**, it is a real gate — Citi: *"US sophomores enrolled in a four-year
> bachelor's degree."*

The old heuristic was half the rule and would have caused Citi to be discarded.

---

## Referrals — zero asks, deliberately

Extro is **23+ drafts deep unsent.** All **101** CRM files (up from 90) grepped for every board
employer, including both net-new ones: **Citi/Citigroup** and **Melius plus its named backers**
(General Catalyst, Vine Ventures, Genius Ventures, Antifund). **Zero hits.**

Recorded explicitly so it is not stretched later: **`areas/network/contacts/david-silber.md`
(Citadel Securities) must NOT be reached for on Citi just because the names look alike.** Different
firm — and it remains an employer-class adjacency, not a referral path, across six role files now.

The single queued future ask stands and remains unspent: **when Citadel Launch verifies and opens,
`david-silber.md` is the best ask on the board — and it is extro's to draft, not hunter's.**

---

## Flags

1. **⚠ The CV is still an un-hydrated iCloud stub. Open since 2026-07-13 — 35 days.** Every packet
   on this board is built from `compass.md` + `memory.md` and the profile table. **Nothing has been
   invented to fill the gap, and nothing will be.**
2. **No public portfolio or repo link — and today it cost a demotion, not just a queue slot.**
   **Both** Melius requisitions state it verbatim as a screening criterion. It is now the `ai`
   lane's literal screen.
3. **The DRF investment pick.** One named company unblocks DRF permanently. It was Pear's blocker
   too, and Pear is gone.
4. **P0, not hunter's to fix:** `JARVIS-Agent-Hunter` fires daily but exits `0xC0000142`
   (DLL-init cluster crash — see `project_overnight_loops_wake_fix.md`). The trigger is live; the
   runner dies before writing state. **Infrastructure.**

## The fall calendar — eight programmes on one clock

Future Founders (09-01) · Goldman ELS / Morgan Stanley (09-01) · NEA (09-15) ·
**Palantir Path browser check (09-15 — hard drop-dead)** · Two Sigma / Thrive / Standard
Chartered / Virtu (10-01) · JPMorganChase (10-15) · **Citi Early Identification (11-01) ⭐ new**.

**Three programmes expire with his sophomore year and never return:** Two Sigma New Seekers
Summit, HRT Inside HRT, JPMorganChase Fellowship. **KKR Scholars has already been missed.** Two
Sigma is sharpest — **it publishes no notification mechanism at all**, so the 10-01 manual check
is the only safety net.

---

## Files written

- `areas/career/roles/citi-early-identification.md` *(new)*
- `areas/career/roles/melius-swe-intern-fall-winter-2026.md` *(new)*
- `areas/career/roles/melius-swe-intern.md` *(demoted 72 → 67, `open` → `watch`)*
- `areas/career/roles/dorm-room-fund-investment-partner.md` *(apply URL corrected)*
- 11 further role files — re-verification log lines
- `areas/career/apply-queue.md` *(rewritten — 2 live items)*
- `areas/career/state.md` *(rewritten — 45 roles)*
- `areas/career/hunter/state.md` *(run-log marker)*
