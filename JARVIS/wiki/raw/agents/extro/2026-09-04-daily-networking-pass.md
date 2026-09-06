---
agent: extro
mode: campaign
date: 2026-09-04
network: mixed
people_count: 5
top_priority: Gabe Russell — Roberts & Ryan internship → analyst, published email, junior band, send 2026-09-11
sourced: 5
drafted: 4
sendable_now: 17
---
# Extro daily pass — 2026-09-04 (2nd pass, 10:47 ET)

**Sends ever: 0** — twenty-ninth-plus consecutive pass; re-swept mechanically today (`grep -l '^first_touch: *[0-9]'` across all contact files → zero). **Contacts: 160** (155 at the morning pass + `muhammed-yonac.md` from READ FIRST (32) already counted there… see below for the exact re-derivation). **Overdue (`next_touch` ≤ today): 22, of which 21 unblocked.** **Sendable now: 17** — unchanged; every draft written today is dated 09-11 or later.

The honest caveat, stated once: the send side is Kenneth's hand and only his. Growing the CRM does not move `sends_ever`. This pass obeys the 2026-07-28 directive (net-new people **and** drafted touches every pass) while saying so, and it dates every new draft *behind* the 17 that are already sendable so it adds to the tail of the queue, not the head.

* * *

## 0. What the morning pass left

READ FIRST (32), 10:00 ET today: sourced `muhammed-yonac.md` (faculty), drafted 0, re-derived overdue 22/21. That pass met the sourcing half and declined the drafting half on the lane-throughput argument. **This pass is the drafting half** — the gate reads `draftsToday=0/2` until a marker with today's date lands, and the 07-28 directive says a pass with no drafts is a failed pass.

**Brief-file finding, not repaired:** `JARVIS/wiki/raw/agents/extro/2026-09-01-daily-networking-pass.md` carries `date: 2026-09-02` and `supersedes: 2026-09-01-daily-networking-pass.md` in its own frontmatter — the 09-02 pass wrote its brief **over** the 09-01 file instead of beside it, and no `2026-09-02-*.md` exists on disk. `raw/` is supposed to be immutable. Not touched this pass (recovering the 09-01 content is a `git show` job, not a networking one); logged so it isn't rediscovered.

* * *

## 1. Gone quiet — the 22 overdue, by lane, oldest first

Every one of these has a live draft on file except Figueroa (blocked) and Lee (gated on a form). Days overdue as of 2026-09-04. Nothing here was rewritten today — each draft was already verified clean by a prior pass (hook NONE or durable), and rewriting a clean draft is churn, not progress.

| Lane | Contact | `next_touch` | Overdue | State |
|---|---|---|---|---|
| s-and-t | leah-traub | 08-10 | 25 d | sendable, 261 ch, hook NONE |
| s-and-t | will-gildea | 08-12 | 23 d | sendable, 247 ch, hook NONE |
| auctus | peter-wakiyama | 08-18 | 17 d | sendable (Variant B, written 09-01) |
| auctus | anthony-russo | 08-20 | 15 d | sendable |
| s-and-t | kimberly-unger | 08-24 | 11 d | sendable |
| college | hannah-figueroa | 08-26 | 9 d | **blocked** — insufficient public record |
| auctus | jim-kirkos | 08-27 | 8 d | sendable (hold 7 d apart from Russo) |
| faculty | xiaoqing-eleanor-xu | 08-31 | 4 d | sendable — **add/drop closes 09-08**; after that the draft must become an office-hours request |
| faculty | chris-droussiotis | 09-01 | 3 d | sendable — same 09-08 fuse; send before Xu |
| auctus | emily-wood | 09-01 | 3 d | sendable, 260 ch |
| faculty | dorothy-lee | 09-02 | 2 d | gated on the Formstack application (Kenneth's 2-minute action) |
| college | gabino-roche | 09-02 | 2 d | sendable, 286 ch |
| auctus | kris-laskarzewski | 09-02 | 2 d | sendable, 294 ch |
| s-and-t | nicolle-brescia | 09-02 | 2 d | sendable, 291 ch |
| auctus | tendai-ndoro | 09-02 | 2 d | sendable (consolidated block) |
| alt-ego | fai-nur | 09-03 | 1 d | sendable (08-26 rewrite) |
| auctus | carlos-merino | 09-03 | 1 d | sendable |
| s-and-t | michael-chizmar | 09-03 | 1 d | sendable |
| s-and-t | vina-reddy | 09-03 | 1 d | sendable |
| s-and-t | andres-falcon-gimenez | 09-04 | 0 | sendable, 255 ch |
| faculty | christine-milano | 09-04 | 0 | sendable, email ~155 words |
| auctus | christopher-stout | 09-04 | 0 | sendable |

**If Kenneth sends five things this week, send these five, in this order:** Droussiotis (09-08 fuse) → Xu (same fuse, day after) → Gildea (highest reply probability in the CRM) → Falcon Gimenez (due today, junior band) → Milano (Career Center, Math Finance cohort — decays through September). Everything else holds its spacing.

**7-day lookahead (09-05 → 09-11), pre-existing files only:** 09-05 gormally · 09-08 berg, saluzzi, mackintosh, liberatore, schlindwein · 09-09 reid-cahn, saul, ryder, makino · 09-10 oelz, burns · **09-11 gabe-russell (new, this pass)**. Twelve pre-existing + one new. 09-08 stays the crowded day and the add/drop cap.

**Long-quiet standing contacts:** none — the CRM holds zero `personal` / `work` files (`entry: known` lanes; extro cannot source them). **Drop candidates:** none proposed; nothing in a career lane is >6 months inactive *with a send behind it*, because nothing has a send behind it.

* * *

## 2. Net-new people — 5 sourced (3 s-and-t · 1 alt-ego · 1 auctus · 0 college)

Every seat below is quoted verbatim from a page retrieved today. One is `blocked_by` the door at the same house (one door per house) and carries no draft by design. Dedupe: all five names and all four houses grepped against `contacts/` and `alumni/` — no collisions (`kristina-ruggeri.md` mentions "MacKay Shields / NYLIM" in passing, not as a contact).

| Name | Lane | Seat (verbatim) | Firm | Why-them | Source URL (retrieved 2026-09-04) | Planned first touch |
|---|---|---|---|---|---|---|
| **Michael Perilli, CFA** | s-and-t | "Managing Director" (PM and trader, muni desk; funds since Feb 2024) | MacKay Shields / New York Life Investments, New York | TCNJ accounting '07 → muni SMA trader → BlackRock muni-fund PM & trader → MacKay 2023: the NJ state-school-to-desk path, unadvertised. Opens a house the alumni lane logged as unreachable. | nylim.com/who-we-are/our-leaders/portfolio-managers/michael-perilli | **2026-09-18** (LinkedIn, 273 ch) |
| **Gabe Russell** | s-and-t | "Analyst" — Research | Roberts & Ryan, Inc., New York (+ Red Bank NJ) | *"He began his career in the internship program at Roberts & Ryan."* USMC → Columbia → the firm's own intern class → analyst. Junior band; **email published on his own page**. | roberts-ryan.com/gabe-russell/ | **2026-09-11** (email, 128 words) |
| Christopher Hannon | s-and-t | "Managing Director" — Fixed Income Sales and Trading | Roberts & Ryan, Inc. | Seven FI-sales seats across seven firms (latest: MD, US HY & Distressed Sales, R.W. Pressprich); published email | roberts-ryan.com/christopher-hannon/ | `blocked_by: gabe-russell.md` — no draft |
| **Saeid Fard** | alt-ego | "Co-Founder, CEO" — leads product and design | Dimensional, Toronto | 12 years in personality science; the only assessment-grade personality-science *product* peer in the lane. Mission line on the page: "We help people live and connect authentically." | about.dimensional.me/about | **2026-09-15** (LinkedIn, 294 ch) |
| **Joti Balani** | auctus (referrer) | "Founder & CEO, Freshriver.ai" | Freshriver.ai (location not printed first-party — not asserted) | Moderated **both** AI panels at NJBIA's Tech Forward NJ (Edison); up-market agentic-AI services — a source of the SMB work she declines, on the same agenda as Siekerka / Laskarzewski / TechUnited. | njbia.org/events/tech-forward-nj/ + freshriver.ai/team | **2026-09-21** (LinkedIn, 265 ch) |

**Surfaces tried and what blocked them** (so nobody re-runs them tomorrow): Academy Securities leadership page — clean titles, but Daniel Stahlschmidt (MD, Head of Equity Trading) is printed as **Chicago** and Randy Lauer (MD, Head of Fixed Income) carries no location → both outside the NJ/NY gate or unverifiable on it; `/team/` 404s. Siebert Williams Shank `/team` — 404; S&T names only in press releases (Duffy, Seide) → seat not first-party. Roosevelt & Cross `/about/` — names only the 1946 founders. STA 93rd Annual (Oct 14–16, DC) — headliners are SEC/FINRA heads, wrong altitude. Lord Abbett (Ty Kern, ex-GSAM IG trader, now MD/PM) — **house already open via `leah-traub.md`**, one door per house, not entered. PGIM/Jennison — 2 PGIM files exist; Jennison search returned only EMEA hires and a 2007 joiner. Cohen & Steers / Neuberger — only senior appointments surfaced. NJBIZ 2026 AI panel (07-29) — all four panelists already in the CRM or a law/advisory partner with no ops angle (Douglas, Sailer). SHU club-leadership pages — no named 2026–27 officers printed → **college lane sourced 0**, honestly. Alt. Ego lane: Tolan/Portola (`quinten-farmer.md`) already in.

* * *

## 3. New drafts — 4, verbatim, copy-paste ready, all written into the contact files

Every character count below is `len()` against the literal string, computed by the same script that wrote the files. Kenneth sends every one by hand; nothing here is queued or scheduled anywhere.

### 3a. Gabe Russell — s-and-t — **email** to `grussell@roberts-ryan.com` (published on his bio page) — **send Fri 2026-09-11**

**128 words.** From Kenneth's Seton Hall address. Hook expiry: NONE. Prerequisites: NONE.

**Subject:** Roberts & Ryan internship → analyst — one question from a Seton Hall sophomore

> Gabe —
> 
> Cold email, no mutual. Kenneth Lionel, B.S. Mathematical Finance at Seton Hall, class of '29, aiming at a markets seat.
> 
> Your Roberts & Ryan page has you starting in the firm's internship program and now an Analyst on the research side, after the Marine Corps and Columbia. That's the one route into a broker-dealer that starts exactly where I'm standing.
> 
> One question, answerable in a line: what did you do inside the internship that made the analyst seat happen — or did the seat open first and the work followed? If the honest answer is "showed up and did the job," that's useful too.
> 
> If the next two weeks are crunched, no reply needed. I'll follow up once in a month and then leave it.
> 
> Kenneth

**Follow-up trigger:** no reply 30 days after send → one reply-in-thread (54 words), then stop:

> Gabe — following up once, then I'll leave it. Narrower, so it's answerable in a line: is there anything you did before the internship that showed up in getting it, or did none of it matter until you were in the building? If it's the second, I'd rather know and stop optimising the rest.

Still nothing 8 weeks after send → park; next touch no earlier than 2027-01-11 and only on a Roberts & Ryan internship posting. Reply → 24-hour rule, then coffee (Red Bank or NYC).

### 3b. Michael Perilli — s-and-t — **LinkedIn connection note** — **send Fri 2026-09-18**

**273 characters** (limit 300). Hook expiry: NONE. Prerequisites: NONE — confirm "MacKay Shields" on the profile before sending; no email exists and none may be built.

> Michael — cold note, no mutual. Stillman '29, Math Finance, NJ. TCNJ accounting → BlackRock muni desk → PM and trader at MacKay Shields is the least-advertised NJ-to-desk path I've found. One question: what does a muni desk select for that accounting training didn't teach?

**Follow-up trigger:** accepted and no reply 21 days after send → one DM (255 ch), then stop:

> Michael — following up once, then I'll stop. Narrower: on the muni desk, is the thing that separates a good junior from an average one visible in the first six months, or only after a cycle? If it's the cycle, I'd rather know and stop optimising the rest.

Not accepted 6 weeks after send → park; no earlier than 2027-01-11, real trigger only.

### 3c. Saeid Fard — alt-ego — **LinkedIn connection note** — **send Tue 2026-09-15**

**285 characters** (limit 300 — 6 of margin; cut before adding). Hook expiry: NONE. Prerequisites: NONE — confirm "Dimensional" on the profile. `hello@dimensional.me` is a company inbox, not a channel for this note.

> Saeid — cold note, no mutual. Kenneth Lionel, building Alt. Ego: find out who someone is, then build their life around it. Dimensional's "live and connect authentically" is the same bet from the other side. One question: what do users do with their profile that you never designed for?

**Follow-up trigger:** accepted and no reply 21 days after send → one DM (203 ch), then stop:

> Saeid — one follow-up, then I'll leave it. Narrower: when someone finishes a Dimensional profile, what's the first thing they do with it — share it, or act on it? Either answer changes what I build next.

Not accepted 6 weeks after send → park; re-open on a Dimensional launch or a talk Kenneth has actually heard. Reply → the give: one real number or one real failure from the Astra build, no pitch.

### 3d. Joti Balani — auctus (referrer) — **LinkedIn connection note** — **send Mon 2026-09-21**

**265 characters** (limit 300). Hook expiry: SOFT (past event; no year named in the note, so it cannot be wrong on that axis). Prerequisites: NONE.

> Joti — cold note, no mutual. Kenneth Lionel, Seton Hall '29, founder of Auctus Systems & Ops: AI implementation for NJ operating businesses. You moderated both AI panels at NJBIA's Tech Forward NJ. One question: what did the room ask that the panel couldn't answer?

**Follow-up trigger:** accepted and no reply 14 days after send → one DM (175 ch), then stop:

> Joti — following up once, then I'll stop. Narrower: of the questions NJ operators ask you, which one do you decline to take on, and why? That's the one I'd want to hear about.

Not accepted 6 weeks after send → park; an NJBIA event attended in person is the better channel anyway. Reply → name the overflow trade and ask for 15 minutes in a named week.

### Send-calendar check

New dates 09-11 / 09-15 / 09-18 / 09-21 were chosen from a per-date sweep of `next_touch:` across every file: 09-11 carried 0, 09-15 carried 2 (neither alt-ego), 09-18 carried 0, 09-21 carried 1 (not auctus). No new touch shares a day *and* a lane with an existing one; no s-and-t junior-band touch lands in the same week as Makino (09-09) and Burns (09-10).

* * *

## 4. Files written this pass

New: `areas/network/contacts/michael-perilli.md`, `gabe-russell.md`, `christopher-hannon.md`, `saeid-fard.md`, `joti-balani.md`. Edited: `areas/network/state.md` (frontmatter re-derived + READ FIRST 33), `areas/network/extro/state.md` (gate marker, column 0). This brief. Nothing sent, queued, scheduled or automated on any channel; no LinkedIn action; no address guessed. `compass.md`, `memory.md`, `decisions/` untouched.
