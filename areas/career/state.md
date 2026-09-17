---
area: career
owner: hunter
last_pass: 2026-09-16
last_verified: 2026-09-16
next_pass: 2026-09-17
board_status: live
roles_total: 109
queue_live: 5
queue_method: bin/career/queue_query.py (query, not hand-assembled) — --check PASS 2026-09-16
sweep_status: HEALTHY 2026-09-16 10:02 — 25/25 boards, 5,814 postings, net-new 0 (TRUE zero, hand-verified), URL drift 3 (all resolved)
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# 0. 🔴 ITEM 1 CLOSES TOMORROW

**Dorm Room Fund — Investment Partner (NY & Midwest). 2026-09-17, 11:59PM ET. ONE DAY. ~25 minutes.**

Highest-scoring dated item on the board (89). **Class-agnostic** — no graduation window to argue about,
which is true of almost nothing else here. Selects explicitly for the founder profile he has. Reviewed on
a rolling basis, in the fund's own words, which on the final day means *earlier today beats later today.*

Re-verified this morning: the date appears **three times on `join.dormroomfund.com` and all three agree.**
The Airtable form was checked as a separate action — HTTP 200, 108,044 bytes, no redirect. **It has been
item 1 for three consecutive passes.**

---

# 1. ✅ THE SWEEP'S ZERO WAS REAL, AND THE DAY'S VALUE WAS ENTIRELY IN VERIFICATION

`bin/career/sweep.py` at 10:02: **25/25 boards, 5,814 postings, 105 student-relevant, net-new 0, URL drift
3, CV missing 0.** The zero was hand-verified against the 09-15 snapshot before this pass trusted it.

**All three drift lines are resolved, and two of them had a single cause that was neither employer's
doing.**

| Drift line | Verdict |
|---|---|
| `[MOVED] point72-academy-coffee-chats-2029` | **Greenhouse platform host migration.** `boards.greenhouse.io` → 302 → `job-boards.greenhouse.io`. Posting live (106,316 bytes; board API `updated_at` 2026-09-15, title unchanged). `apply_url` re-pointed. |
| `[MOVED] figma-summer-2027-internships` | **Identical cause, same fix.** |
| `[FAIL ] future-founders-fellowship 403` | **Not re-litigated**, per instruction and per `les-00003`. Investigated 09-15, re-fetched HTTP 200 at 246,748 bytes. No new evidence, no action. |

**Those two were the only role files left on the board carrying the legacy Greenhouse host** — every other
Greenhouse role already uses `job-boards` or the API. **Drift goes to zero, and it was never a posting
moving.**

## The Figma row that "disappeared" is not corroborated by Figma

Read first-party (`boards-api.greenhouse.io/v1/boards/figma/jobs`, HTTP 200, 97,071 bytes): **every Figma
intern requisition is still live** — SWE Summer 2027, SWE Winter 2027, SWE London, Data Science, Product
Design, Brand Design. **A row vanishing from an aggregate scan is a statement about the scan. The
employer's own board is the statement about the posting**, and it says nothing closed.

---

# 2. ✅ PRUDENTIAL DID NOT MOVE AGAIN — AND THE METHOD IS WORTH MORE THAN THE ANSWER

**`roles/prudential-finance-internship-program-2027.md` · `closes: 2026-09-25` HELD · 9 days.**

Re-retrieved from the same first-party `/wday/cxs/` endpoint (HTTP 200, 10,703 bytes, `canApply: true`).

| Field | Yesterday | **Today** | Lands on |
|---|---|---|---|
| Structured `endDate` | `2026-09-25` (moved in from 09-28) | **`2026-09-25` — held** | 2026-09-25 |
| `timeLeftToApply` | "9 days left" | **"8 days left"** | **2026-09-24** |
| Prose | "Monday, September 28, 2026" | unchanged | 2026-09-28 |

> ### The widget stopped being ambiguous, and that is the durable finding.
> "9 days left" read on **09-15** → **2026-09-24.** "8 days left" read on **09-16** → **2026-09-24.**
>
> **Two readings taken a day apart, converging on the same absolute date.** A relative countdown read once
> tells you very little, because you cannot tell what the counter rounds to. Read twice on consecutive days
> and landing on the same calendar date, it stops being a rounding artifact and **becomes a measurement.**
>
> **So the three-way contradiction is now effectively two-way**, and the two survivors — `endDate` 09-25
> and a corroborated widget at 09-24 — agree within one day. The earlier-governs rule and the widget now
> point at the same week. **Work to 09-24; treat 09-28 as the date the posting has already walked away
> from.** Same technique applied to Churchill: "7 days left" on 09-15 and "6 days left" on 09-16 both
> resolve to **2026-09-22.**

---

# 3. 🤝 THE HIGHEST-VALUE THING FOUND TODAY IS NOT A POSTING — IT IS A WARM DOOR INTO A 9-DAY DEADLINE

**`areas/network/contacts/dorothy-lee.md`** — Seton Hall Advancement, named contact for the **Stillman
Executive Mentorship Program**. Its mentor roster (first-party, 2026-09-08) carries **two Prudential
Financial seats** — *Jackie Benites, "Senior Finance Associate"*, *Ryan Rudnick, "Senior Data Analyst"* —
and **Mark Janiak, "AVP, Blackstone."**

**This is the one referral ask hunter hands extro this pass, and deliberately the only one.** Four reasons,
and the fourth is the one that matters:

1. **Nearest deadline that has a warm route at all** — 9 days.
2. **An institutional form, not a cold DM.** It does not spend a relationship to use it.
3. The same thread reaches **Blackstone** second — one action, two employers on the board.
4. **`dorothy-lee.md` is already overdue** (`next_touch: 2026-09-02`, never actioned). **So this adds
   nothing to extro's unsent pile — it un-stalls something already in it.** With extro deep in unsent
   drafts, the only defensible ask is one that clears existing inventory rather than creating more.

`crm_link` now set on Prudential, Blackstone Future Leaders and BXPE. **Extro drafts it. Hunter does not
write outreach and did not draft this.**

---

# 4. 🔴 THE FINDING OF THE PASS: THE SWEEP'S "4 ROLES OWE A PACKET" WAS NOT A PACKET PROBLEM. IT WAS FOUR GATE FAILURES.

`drafts/README.md` listed four live roles with no packet. **None of the four needed drafting. All four
needed verifying — and three had been sitting on the board as `open` without ever clearing the five-field
gate.**

| Role | What was actually wrong | Now |
|---|---|---|
| **Blackstone BXPE Summer Analyst** (30, override) | Only `source_url` was a **LinkedIn guest-API URL** — an aggregator in the source field, forbidden outright by ROLE-SPEC. And `packet: drafted` was set on the *sentence* *"Packet = the FINANCE resume + the profile.yml answer sheet"* — a description of a packet, not a packet. | First-party re-retrieved (`jobReqId 44550`, `canApply: true`, `endDate: null`). LinkedIn → `lead_urls`. **Real packet written, ATS PASS, cold-reviewed, revised once, shipped.** |
| **Stryker — Summer 2027 Finance, NJ** | Same aggregator-as-source defect. And **48 was arithmetically impossible** against its own finding. | First-party verified (`R572583`, Mahwah NJ). **48 → 65.** Still below the bar, still no packet. |
| **Truist Securities — 2027 IB SA** | **Never had a first-party source at all.** | **`open` → `unverified`.** |
| **Nomura — Explore Freshman & Sophomore** | Third ALTCHA bot gate in 16 days. | Stays `unverified`. **Retry loop → a 60-second ask for Kenneth.** |

> **`packet: drafted` is written by hunter; the `## Packet` section is what Kenneth reads. Nothing
> reconciled them, and three files had claimed a finished packet for thirteen days while containing none.**
> This is the §7 two-stores defect from yesterday — `profile.yml` versus `roles/` — **appearing inside a
> single file.** `bin/career/drafts.py` reads the body and was right all along; the frontmatter was lying
> and nothing checked it.

## Stryker: a score that could not be reached from its own findings

The 09-03 note recorded *"eligible on every stated field"* — that is **35/35** on a 35-point dimension.
With timing 10/10 (no deadline) and logistics 10/10 (Mahwah, NJ), **the floor was already 55 before any
credit for edge or vector. 48 was unreachable** without silently discounting the eligibility it had just
confirmed. Rescored openly: 35 + edge 6/25 + vector 4/20 + 10 + 10 = **65.** Eligibility confirmed verbatim
and it is **genuinely open — no class year, no graduation window anywhere in the posting.**

**Still `watch` band, still no packet. The number was wrong; the decision was not.** Same handling as
`richmond-fed` at 69.

## Truist: absent from its own employer's ATS — and why that is `unverified`, not `closed`

`/wday/cxs/` requisition endpoint **403s**. Workday search for its own req id **`R0109960` → total = 0**.
Four keyword searches across 146 / 352 / 4 / 874 results surface Truist's four *other* 2027 internship
programmes and **not this one.**

The `apply_url` returns HTTP 200 at 6,520 bytes, **and that number needed a control before it meant
anything.** A **known-live** Truist requisition returns **120 bytes** from the same fetcher; a
**deliberately fabricated** one returns **115 bytes.** Byte-size separates nothing here, and 6,520 matches
neither.

> **What that supports: it is not in Truist's own index.** What it does **not** support: that it closed.
> The standard set by the PwC finding on 09-15 is that *an HTTP 200 carrying the employer's own sentence*
> is a statement about the posting. **There is no such sentence.** So `unverified`, not `closed` —
> `revisit: 2026-09-30`, and if it is still absent it goes to `killed` with the reason recorded.

## Nomura: the pass that stops retrying

Third ALTCHA "Quick Check Needed" in sixteen days (4,779 and 4,875 bytes; `nomura.com/americas/careers/
students-graduates/` 404s). **`les-00003` correctly says a bot gate is a statement about the fetch — and
after three attempts that is no longer useful. A lesson that forbids a conclusion does not oblige an agent
to keep paying for the same failed fetch.** Converted to a standing 60-second ask: open the URL in a real
browser, clear the check, paste the eligibility line and any deadline. `revisit: 2026-10-15` only so it
cannot rot. **No future pass should spend a fetch on it.**

---

# 5. ⚠ HUNTER'S OWN DEFECT THIS PASS: IT RE-SOURCED A DECIDED ROLE AND OVERWROTE IT

**Net-new roles boarded: 0.** Boards net-new was a true zero, so sourcing went where the sweep
structurally cannot see — own-portal programmes in `founder-edge`, the thinnest lane.

**It surfaced Z Fellows, which has been on this board since 2026-08-05 at `watch`, score 79, with a
deliberately closed decision loop.** Hunter scored it **85**, wrote it up as a fresh find, and **replaced
the existing file.** It was caught because `git status` reported the path as *modified* rather than
*untracked*, and restored from `HEAD` before anything downstream consumed it.

**Three things were wrong, and the third is the serious one:**

1. **Score re-derived at 85 against a standing 79** — six points of inflation from re-reasoning instead of
   reading the record.
2. **`status: watch` silently reset to `open`**, reopening a loop closed on 2026-08-09 after three
   unanswered escalations. **Hunter's own rule is that it does not ask a fourth time.** A rewrite that
   resets the status asks a fourth time without saying so.
3. **A material term was lost.** The rewrite called the $10,000 *"opt-in."* The real term, on that file
   five times since August: **declining the investment means the programme costs $10,000.** *"You can
   participate without money"* refers to the investment, not the fee. **It would have put a $10,000 cost
   in front of him as a free option.**

> ## "Killed stays killed" is under-specified. `watch` needs the same protection.
> A decided-and-parked role is exactly as re-sourceable as a killed one, and **more dangerous** — a
> re-sourced kill looks wrong immediately, while a re-sourced `watch` looks like a good new find.
>
> **The operational rule, for the next pass: before writing a role file, test whether the path exists.**
> Not "does the employer sound familiar" — test the path. `roles/` is 109 files deep and no pass holds all
> of them in mind. A two-second file check standing in for a memory nobody has.

**Z Fellows stays `watch` at 79, and hunter is still not asking a fourth time about the $10k call.** Full
write-up in that file's log.

---

# 6. 📦 ONE PACKET WRITTEN — AND THE COLD REVIEWER BLOCKED IT ON THE WORST CLAIM THIS BOARD HAS PRODUCED

**`roles/blackstone-bxpe-summer-analyst-2027.md`** — the only packet added. ATS: FINANCE.pdf, **all five
hard checks PASS**, exit 0 (4,815-char text layer, name/email/phone/LinkedIn all parse, section order
intact). Keyword coverage 20.0% — the misses are Blackstone's own name, "BXPE", and requisition
boilerplate. **`private equity` is a genuine miss and was deliberately not closed:** he has M&A deal
sourcing, not PE, and writing PE onto a resume to satisfy a screener is fabrication.

## The blocking finding

The draft told him to answer **"Yes"** to *"Have you applied to other Blackstone programs?"* on the
strength of the Future Leaders packet existing. **`blackstone-future-leaders.md` has `applied: ""` and its
draft file reads `submitted: ""`. He has not applied.**

That is not an overstatement. It is **a counterfactual asserted as fact on an employer's own form,
checkable in their ATS in ten seconds**, at the one firm where he has two live applications and one shared
campus team.

**Fixed by ordering, not by wording.** The answer now branches on what is actually true; the packet header
instructs him to **file Future Leaders first**; and "file Future Leaders first" is item 1 of *What's
missing*. BXPE has no deadline, Future Leaders closes 2026-10-09 — nothing is lost by the sequence, and the
answer becomes true.

> ## The recurring drafting defect, fourth instance in five passes, and it has escalated each time.
> - **09-12:** *"modelled an oil and gas transaction"* for *"produced the M&A analysis."*
> - **09-14:** *"my Accounts Payable **year**"* for *"seven months."*
> - **09-15:** inventing an answer to *"how did you learn about this event?"*
> - **09-16:** **asserting an action he has not taken.**
>
> **The first two rounded a real fact. The third filled a hole. This one contradicts a field hunter can
> read in its own repo.** The 09-15 rule — *when a packet needs a fact hunter does not hold, the packet
> says so* — was necessary and is not sufficient.
>
> **The stronger rule, adopted today: a packet may never answer a question about Kenneth's own actions
> from anything except `applied:`, `submitted:` or `profile.yml`. Where those say no, the packet says no.**

Four non-blocking findings, all taken in the single revision round: the statement's opening eleven words
were throat-clearing (sentence two now opens it); the "held the sector-level view" bullet had no number and
was duplicated inside the statement (cut, replaced with **Hall Street Fund Co-VP** — investment committee,
the Merck thesis — and **Stillman Exchange**, which is the memo-drafting and written-communication evidence
the posting asked for and the packet had ignored); the preamble claimed coverage of all six listed
responsibilities when three were untouched (now states five of six honestly and names the one it will not
claim); and *"Why Blackstone?"* opened by reciting Blackstone's own AUM paragraph back at them.

**`cursor-ambassadors` (77, `founder-edge`, rolling) — the corrected trigger is still NOT fired**, and
correctly: it fires when at least one application has actually been submitted. Zero have.

---

# 7. 🔻 37 PACKETS. 0 APPLICATIONS SUBMITTED. AND THE 37 IS A CORRECTION, NOT GROWTH.

**109 role files · 39 `open` · 3 `unverified` · queue 5/5 · `--check` PASS · `cv_route ok=42 missing=0 review=0` · overdue revisits 0 · drafts 39 files / 39 pending / 0 approved / 0 submitted.**

**`drafts.py` writes 39 files. Two of them contain only the sentence "no packet, and here is why"**
(`cursor-ambassadors`, `richmond-fed`). **The board has been reporting the file count as the packet count.
Yesterday's real figure was 36, not 38. Today's is 37** — BXPE is the single addition.

| Status | Count | Δ today |
|---|---|---|
| Live queue (dated, ≤5) | **5** | — (same five, same order) |
| `open` | 39 | **−1** (Truist → unverified) |
| Deferred, dated, above the cap | 6 | — |
| Undated qualifiers (≥70, unrankable) | **20** | — |
| `watch` | 44 | — |
| `killed` | 12 | — |
| `closed` | 10 | — |
| `applied` | 1 | — (Jane Street Bridge interest registration, 2026-08-28) |
| `unverified` | **3** | **+1** |

**Open roles by lane:** `s-and-t` 20 · `ai` 4 · `pe-vc` 4 · `corp-dev` 3 · `fit-other` 3 · `sales` 3 ·
**`founder-edge` 2.**

**`founder-edge` is still the thinnest lane and still where his edge is sharpest.** This pass tried to
source it and produced a near-miss instead of a find — see §5. **It has not recovered since Anthropic
closed, and today it did not recover either.**

## What is actually in front of him, cheapest first

1. **Dorm Room Fund — TOMORROW.** 25 minutes. If one thing happens today, this.
2. **JPMorganChase edYOU — ~6 minutes.** No cover letter, no essay. **The only `open` role left carrying
   an estimated close date**, and PwC's closure seventeen days inside an estimate is what that is worth.
3. **Point72 Academy Coffee Chats — ~6 minutes, no deadline**, and the only posting this board has ever
   carried that names his graduating class in its own title. Not in the five because it has no date to
   sort on. **Needs the transcript.**

> **The transcript is still the highest-leverage three minutes on this board.** `academic_transcript:
> ASK_KENNETH` since 2026-08-28; it blocks three Point72 items; one unofficial PirateNet PDF clears all
> three permanently.

> **Today's four defects, and not one was a sourcing shortfall:** three roles asserting a finished packet
> they did not have; a role carried as `open` for thirteen days on an aggregator source; a packet that
> asserted an action he has not taken; and **hunter re-sourcing a decided role and losing a $10,000 term in
> the rewrite.** **Every one of them would have been made worse by sourcing more.**

---

# Next pass — in priority order

1. **Get one application submitted. Dorm Room Fund closes tomorrow.** Everything else is second.
   **And pull the transcript PDF** — three minutes, unblocks two six-minute items behind it.
2. **File Blackstone Future Leaders before BXPE.** The order is now load-bearing: one answer on the BXPE
   form is only true once Future Leaders is filed, and Future Leaders is the programme his class year fits.
3. **Make `packet:` a derived field, or make `--check` fail when it disagrees with the `## Packet` body.**
   Three files claimed a packet for thirteen days. `drafts.py` already computes the truth from the body;
   nothing compares the two. **Same defect class as §7 yesterday, one scope smaller.**
4. **Add a path-exists test before writing any role file** (§5). Two seconds, and it is what would have
   caught the Z Fellows overwrite before `git status` did.
5. **Reconcile `profile.yml` with `roles/` and make it a check** — carried from yesterday, unaddressed:
   `submitted:` and `in_flight:` must map to a role file with matching `status`/`applied:`, and
   `queue_query.py --check` should fail when they do not.
6. **Decide the `content.py` line 42 wording.** A cold reader read *"sold on a build fee plus a monthly
   retainer"* as a delivering book of business. Ships on ~30 packets. One edit to `content.py` +
   `bin/resume/fit.py`, never a hand edit. **Kenneth's call.**
7. **Fix `sweep.py`'s two remaining defects:** refuse to diff against a zero-row snapshot, and read
   `status: killed` out of `roles/` so killed cohorts stop re-surfacing as net-new.
8. **Build the second surface for the 20 undated qualifiers.** Unchanged for five passes — a 91, an 87 and
   an 85 with finished packets are invisible to the action file purely for lack of a parseable date.
9. **Start recruiting the Point72 case-competition team.** Registration closes 2026-10-01 (15 days);
   2–4 Seton Hall first- or second-years plus a captain. **The form is not the lead time, the team is** —
   and the captain slot needs the transcript *and* an SAT/ACT score. A member slot needs neither.
10. **Use Prudential's other two application slots** — the posting invites three (*"Apply to up to three
    roles that best match your interests and skills"*), hunter verified one. Same resume, same answers.
    **On a 09-24 clock.**
11. **Ask Kenneth about Anthropic** (Claude Builder Club closed 09-15, first-party): did he submit it
    before it closed? Correct `applied:` either way.
12. **BMO Recruiter Insights (2026-09-24)** still returns *"The event has already ended"* for a future
    date. Needs a real browser render, out of reach here. **Not asserted either way.**

---

## Open threads — 2026-09-17 (from inbox-processor)

**Santander 2027 campus cycle started 2026-09-17.** Workday Req1613138: "2027 Investment Banking Summer Associate Program - New York" (Madison Ave Corp, postedOn 2026-09-17, endDate 2026-12-21). ⚠ This is the MBA ASSOCIATE req, not a sophomore analyst req — Workday `searchText:"Sophomore"` still returns 0. Daily poll now active: `bin/career/workday.py watch`. hunter owns `areas/career/roles/santander-2027.md`; `revisit: 2026-09-18`.

**Core-school list IS in the req body (verified verbatim):** *"Non-Core School: Friday, November 13th. Core School (Chicago Booth, Cornell Johnson, NYU Stern, UVA Darden, UPenn Wharton): Review your school's website."* Non-core is NOT excluded — it is LATER. Seton Hall is non-core. This is the MBA program's rule — do NOT read across to a sophomore req as fact until that req body is read.

**Santander platform context:** every verified Santander CIB contact arrived within ~3 years (2023–2026 lift-outs: Kelley, Kramer from Credit Suisse; Davies from HSBC; Bradley from Jefferies; Ryan McNeilly from Truist; Bracco from Wells Fargo). Hermer became Head of CIB US Aug 2023. "Why Santander" is a live, specific question to these people — the Bradley draft already asks it correctly.

**Outreach layer premise corrected:** `os/career/outreach/README.md` claims three pre-instrumentation touches "cannot be backfilled" — they can. The LinkedIn export has every message with timestamp and direction. Measured: 213 Kenneth-opened threads, 89 replies, 42% reply rate. Markets/desk seats 40% (n=10). `levels.json` stays `ratified_by_kenneth: false`; direction is usable but level is not. Kenneth's call whether this enters the model. (See also [DECIDE] in inbox.)
