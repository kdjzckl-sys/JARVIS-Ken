---
area: career
owner: hunter
last_pass: 2026-09-22
last_verified: 2026-09-22
next_pass: 2026-09-23
board_status: live
roles_total: 118
queue_live: 5
queue_method: bin/career/queue_query.py (query, not hand-assembled) — --check PASS 2026-09-22, exit 0. NEW this pass — bin/career/undated.py renders the undated qualifiers as a second surface; --check PASS.
sweep_status: 2026-09-22 10:10 — 25 boards, 5,869 postings, 114 student-relevant, net-new 1 (killed on first read), URL drift 2 (both previously investigated and confirmed, not re-litigated), CV missing 0
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# 0. 🔻 THE ONLY NUMBER THAT MATTERS: **0 SUBMITTED**

**35 packets live · 35 pending review · 0 approved · 0 submitted · 13 passes.**

**Churchill was still open when this pass ran** — Workday's countdown read **`"12 hours left to
apply"`** with `canApply: true`. It closes tonight. ~20 minutes, most of which is creating the TIAA
Workday account.

> **Nothing in the queue is blocked on hunter.** Every item has a first-party verified deadline, a
> finished packet, a named resume whose ATS gate was run against *that* resume, and pre-written
> short answers. **All five are blocked on one click each.**

---

# 1. 🟢 THE SECOND SURFACE SHIPPED — AND CAUGHT A DEATH ON ITS FIRST RUN

`bin/career/undated.py`. Class C, deterministic, $0. **Eight passes deferred this; it had already
cost an 87 (Houlihan Lokey) and an 80 (Optiver).**

**The defect it closes:** `queue_query.py` sorts by close date, so **a role with no published close
date can never be ranked, so it is never surfaced, so it is never submitted — however high it
scores.** Those roles had been printed to stdout since 09-08 and rendered into the file Kenneth
actually opens **never**.

**What shipped:** all **18** undated ≥70 roles rendered into `apply-queue.md` between markers,
**below** the five dated items, with a `--check` mode. It takes no queue slot and never creates a
sixth live item.

> ### The ranking is score DESC, then staleness DESC — and the second key is the whole point.
> Houlihan Lokey was the **top-scoring** undated role when it died. **Ranking by score alone would
> not have saved it.** An undated role's only real urgency is *decay risk* — it can close with no
> announcement — and the observable proxy is how long since a pass last opened the file.

## On its first run it flagged 14 of 18 rows as 14+ days untouched. All 14 were checked.

Including the board's **top-scoring role (Quadrillion Labs, 91) at 16 days**, and four at 22 days.

| Outcome | Roles |
|---|---|
| **Dead** | **NewForm — BD Intern (70)** |
| **False alarm, caught by a control** | Verition (82) |
| **Held, re-verified first-party** | Quadrillion Labs 91 · PGIM Credit 87 · Garda Rates 84 · SIG 83 · PGIM RE 83 · T. Rowe 82 · Garda Credit 82 · Emergent Ventures 81 · HOF 80 · Simular 78 · Revise 74 · Auctor 72 · KPMG 71 · Junior 70 |

---

# 2. 🔴 NEWFORM IS THE SIXTH ROLE TO DIE WITH A FINISHED PACKET AND ZERO SUBMISSIONS

After Pear VC, Dorm Room Fund, Prudential FIP, Houlihan Lokey and Optiver. **Three of the six died
in the last eight days, and all three were undated.**

**Conclusive, with controls.** Posting ID `c3902487-…` is absent from an Ashby board endpoint that
returned **HTTP 200 with 22 live jobs on the same request**, while **five sibling boards queried in
the same run each resolved their exact target ID with `isListed: true`.** Nothing 403'd — the
endpoint answered, and the answer was that the requisition no longer exists. Not `les-00003`
territory.

> ### It is the first one that was CAUGHT rather than discovered.
> NewForm was checked *because* the new surface flagged it at 16 days stale, on the surface's first
> run. **The three before it were found by accident, weeks late.** That is the difference the tool
> was built to make, measured on day one.

**`sales` is now down to 2 open roles.**

---

# 3. 🟡 THE MOST DANGEROUS THING FOUND TODAY WAS A ONE-WORD TITLE DIFFERENCE

Probing the Prudential Workday tenant directly — an **own-portal employer the daily sweep cannot
see** — surfaced **five net-new 2027 requisitions, four posted in the last 48 hours.** All five
killed on the employer's own words:

> *"Candidates must be enrolled in an accredited bachelor's program graduating between **December
> 2027 and May 2028**."*

He graduates **May 2029**.

| Track | Stated window | Whose |
|---|---|---|
| *"Sophomore **Externship** Program"* | Dec 2028 – May 2029 | **HIS** — on the board at 87 and 83 |
| *"**Internship** Program"* | Dec 2027 – May 2028 | Class of 2028 |

Same `PGIM: 2027` prefix, same Newark location, same Workday tenant, **graduation windows a year
apart.** **Two of the five are sales seats — in the lane that emptied today when NewForm died.**
Scoring by employer and programme name would have put a class-of-2028 seat in the queue; scoring by
requisition ID and reading the education line on each is what caught it.

**`les-00008` confirmed on a live employer**, and it closes the PGIM half of the pair-enumeration
task: a tenant-wide search for *"Externship"* returns **total = 2** — the two sophomore seats already
on the board. **There is no third, and no junior-track sibling of either.**

**Also killed:** IMC Trading — 2026 Chess Academy ANZ, the sweep's only net-new row. *"Currently
enrolled as a full-time undergraduate or postgraduate student at an **Australian or New Zealand**
college or university."* The most *tempting* bad lead this board has seen — IMC is a real
market-maker, the programme is class-agnostic and open to all majors, and **Kenneth is a 2x High
School Chess Champion.** Wrong continent.

---

# 4. 🆕 THE REVISIT MECHANISM CAUGHT A SOPHOMORE-ONLY PROGRAMME ON ITS OPENING DAY

**Bain Consulting Kickstart**, parked at `watch` on 09-08 as *"the highest-urgency watch on the
board"* with `revisit: 2026-09-22`. **The date came due today and the cycle is open.**

> *"We welcome **second-year (sophomore) undergraduate students attending a four-year university in
> the United States or Canada**."* · *"Submit your application by **Monday, October 5th at 11:59pm
> PST**."*

**`watch` → `open`, rescored 64 → 79, packet written, `apply_url` populated for the first time.** It
names his **class standing** and attaches nothing else — no GPA gate, no major gate, no graduation
window to interpret. **Sixth by close date today; fifth tomorrow when Churchill clears.**

**The source URL on file was a 404 and it nearly buried this.**
`bain.com/careers/find-a-role/campus-programs/` returns **HTTP 404** against **controls at
`/careers/find-a-role/` and `/careers/` returning 200** — a real 404, not a bot wall. The live page
was found through Bain's own `sitemap.xml`. **`les-00001`: a wrong apply link fails silent**, and a
pass that read the 404 as "not open yet" would have re-dated the revisit and missed a 13-day window.

**Two other revisits fell due and were actioned.** **Morgan Stanley Early Insights → `closed`**
(*"This program is no longer active"*, against a control board serving 124 live requisitions). **And
the real finding is that it was never his:** the requisition metadata reads **Region "Europe, Middle
East, Africa"** and **Event-Location "United Kingdom"**, sessions ran *"10:00–11:00 GMT"* — **carried
as a live 74 for eleven passes with none of that recorded.** A `tal.net` URL ending `/en-GB` is a
region tell that was read as a locale string. *(Open, cheap next-pass item: the Americas board shows
36 live results — does a US equivalent exist? Not checked, not guessed.)*

---

# 5. 🟠 CONTRARY: TWO FIRST-PARTY SURFACES DISAGREE, AND THE NEW SURFACE IS WHERE IT LANDS

**Deadline passed nine days ago** (*"final deadline of Sunday, September 13th at 11:59pm PT"*).
**Application still live** — `applications.contrary.com` badges it **"Open"**; the Typeform serves a
working "Begin Application" screen, not Typeform's closed screen. Control: a bogus slug on the same
host redirects away, so VP2026 genuinely resolves.

> **The correct response to two contradictory first-party surfaces is not to pick one.** Killing it
> ignores a live form their own dashboard calls Open; queueing it with a 09-13 date puts an expired
> deadline on the action page. **So: `open`, `closes: ""`, 80 → 75 (only timing moved), and it lands
> in the undated block.** That is the exact case the surface was built for. **First live use, same
> day it shipped.**

**Packet written, and the retrieved form settled an eligibility question the prose could not:**
*"What year do you graduate?"* offers **2027 | 2028 | 2029 | 2030+** — **2029 is selectable.**
Contrary publishes no graduation window in prose; its form publishes one in its choices.

**Recorded honestly, because it is real and not disqualifying:** Contrary's partners page lists the
twelve schools where VPs currently sit (Berkeley, Columbia, Dartmouth, Duke, Georgia Tech, Harvard,
MIT, Michigan, Penn, Princeton, Stanford, Waterloo). **Seton Hall is not among them, and the page
does not require it.** A base rate, not a rule — and the packet turns it into the argument.

---

# 6. 🧪 THREE DEFECTS IN HUNTER'S OWN PROCESS

**(a) A `## Packet` heading is not a packet.** `drafts.py` keyed off the heading, so two role files
whose entire packet body was a paragraph *explaining why no packet was written* were exported as
finished review drafts and counted in the headline. **The real number yesterday was 33, not 35.**
One of the phantoms — **Cursor Ambassadors — scores above the ≥70 gate and had been counted as done
for fifteen days.** Fixed: `drafts.py` now trusts the frontmatter `packet:` field, which ROLE-SPEC
already defines. Its "hunter owes these" list is also split by the ≥70 gate, so deliberately
sub-threshold roles stop being reported as debts.

**(b) Hunter read `apply_url` when `source_urls` already had the answer.** The Verition 404 came from
guessing a Greenhouse board token off the employer name — **while the correct token was on line 18 of
that same role file**, recorded when the role was sourced. A pass that re-derives what the gate
already verified will occasionally re-derive it wrong. **The control is what stopped a false death:
all four guessed tokens 404'd on the BOARD INDEX, not just the job.** A 404 under a token whose index
also 404s proves nothing.

**(c) The reviewer was handed a paraphrase and produced a false fabrication finding.** It flagged
*"falsified 5 parameters"* as invented. **It is verbatim on the AI FOUNDER resume.** The reviewer
never saw it because hunter's brief pasted a *summarised* resume instead of the extracted PDF text
layer. **A summary silently converts every real claim it drops into a fabrication finding** — which
costs a revision round and erodes trust in the one gate that blocks. **Hand the reviewer the
extracted text, never a précis.**

---

# 7. 📦 TWO PACKETS WRITTEN, AND ONE SCORE WENT DOWN

**Cursor Ambassadors** — the only open role scoring ≥70 with no packet, deferred three times against
a queue-cap argument that **did not apply to it**: `closes: rolling` means it could never enter the
dated queue, so it was never competing with Churchill for a slot. Its own file set a trigger twice;
the trigger fired on 09-15 and was not honoured.

**Retrieving the actual Typeform dropped the score 77 → 71.** Four of its eleven questions are about
his relationship with the *product*; **none is about building.** There is no `.cursor/` directory in
the repo and nothing on the resume recording Cursor usage, so **three answers are left blank for
him** — writing warm product prose hunter cannot evidence is fabrication, and they are the first
thing a reviewer reads. **Honest read: a 71 with a career vector of 6/20, the lowest on the board,
and no stated stipend.**

**The reviewer blocked it on first read.** Cut an unevidenced "mailing list"; "eight production
systems" → "working" (what the resume says); cut an unsourced student count; **cut a wrong distance
claim** (Seton Hall to Stevens is ~12 miles, not "a few"); **fixed a contrast drawn against an
engineering school Seton Hall does not have.** It also found the strongest unused argument, sitting
in plain text on the posting: **the four listed ambassador cities are Bangalore, San Francisco,
Florence and Tallinn — nothing on the US East Coast.** Revised once.

**Contrary VP** — packet written the same pass as the promotion, seventeen fields enumerated
first-party, four required long-text answers written in full. **Reviewer not run on it** — the
budget went to the surface, six kills and fourteen re-verifications. **Two claims flagged for the
next reviewer:** the 970+/210+ figures (verbatim on the resume, but `content.py:6` warns they drift
and the standing record on those lanes is 0 sends) and *"live clients"* in Q4.

---

# 8. 📊 BOARD

**118 role files · 36 `open` · 43 `watch` · 18 `killed` · 17 `closed` · 1 `applied` · 3 `unverified`
· queue 5/5 · `queue_query --check` PASS exit 0 · `undated --check` PASS · `cv_route check`
missing=0, review=1 (deliberate, documented) · `cv_route prose` 0 disagreeing · overdue revisits 0 ·
strict-YAML failures 0.**

| Status | Count | Δ today |
|---|---|---|
| Live queue (dated, ≤5) | **5** | — (same five; all re-verified) |
| `open` | **36** | **+2** (Bain, Contrary promoted from `watch`) **−1** (NewForm → closed) |
| Deferred, dated, above cap | **5** | **+1** (Bain — 6th today, 5th tomorrow) |
| Undated qualifiers (≥70) | **18** | **+1 net** (−NewForm, +Cursor rescored in, +Contrary) — **and now VISIBLE** |
| `watch` | **43** | **−3** (Bain, Contrary → open; Morgan Stanley → closed) |
| `killed` | **18** | **+2** (IMC Chess ANZ; PGIM/Prudential ×5 as one cohort file) |
| `closed` | **17** | **+2** (NewForm, Morgan Stanley) |
| `applied` | 1 | — (Jane Street Bridge, 2026-08-28) |

**Open roles by lane:** `s-and-t` 17 · `ai` 4 · `corp-dev` 4 · `pe-vc` 4 · `fit-other` 3 ·
`founder-edge` 2 · **`sales` 2.**

## Roles whose stored ATS verdict names a PDF they no longer attach — **4** (was 6, none queued)

`blackstone-bxpe-summer-analyst-2027` · `deutsche-bank-early-careers-info-session` ·
`moelis-discovery-and-ldp` · `sig-discovery-program`

**Both PGIM externships cleared this pass**, re-run on BUYSIDE-SELLSIDE against posting text
retrieved today. **Credit coverage rose 26.7% → 30.0%** (the re-route measurably improved it);
**Real Estate FELL 40.0% → 33.3%**, recorded honestly rather than used to argue a re-route —
coverage is a report, never a routing input.

## What is NOT actionable, said plainly

- **`s-and-t` is 17 of 36 open roles and almost none of it is a September application.** Evercore
  (90 and 88) don't close until 11-15; Citi early-ID opens November. The live S&T work this month is
  Goldman and the NY Fed, both already queued.
- **`sales` is down to 2** after NewForm died, and the two fresh Newark sales seats found today were
  class of 2028.
- **`founder-edge` is 2**, one of which is the Cursor 71.
- **Sourcing was deliberately narrow and the saturation judgment stands.** One sweep row, killed.
  The net-new work was a *targeted probe* of an own-portal employer already on the board — which
  produced five requisitions and five kills. **A pass that adds two promotions and six kills is
  better than one that adds eight postings.**

---

# 9. 🤝 REFERRAL PATHS — UNCHANGED, AND STILL NOT WARM

Cross-referenced for all five queue items plus both new packets. Matches exist at **Goldman**
(`ashley-ye`, `aidan-kelly`, `ingrid-tierens`), **Point72** (`reha-tutuncu`) and **NY Fed**
(`jeff-garofano`, `julian-gonzalez-murphy`). **Every one is `status: cold`, `entry: sourced`, no
email, no recorded touch, empty `last_touch`.** No CRM match for Cursor/Anysphere, Contrary or Bain
(285 files grepped).

**A sourced name is not a relationship.** No packet describes any of them as a referral path; each
application goes in cold and stands on its own.

**Zero new referral asks handed to extro, for the fourth consecutive pass.** The single outstanding
ask — `dorothy-lee.md`, Stillman Executive Mentorship — **has been overdue since 2026-09-02, now 20
days.** Extro's constraint is Kenneth's send action, not draft availability.

---

# Next pass — in priority order

1. **Did Churchill get submitted?** It was open with 12 hours left when this pass ran. Set
   `applied:` either way. If it expired, that is the eighth unactioned expiry.
2. **Bain closes 2026-10-05 and enters the queue today** as Churchill clears. ~10 minutes.
3. **Start Blackstone's written half** (closes 10-09). Pymetrics + digital interview cannot be done
   on the last evening, and a date-ordered queue will never surface it in time.
4. **Re-run `ats_check.py` on the remaining 4 roles in §8** before any ships.
5. **Re-probe Bank of America by typing into the search box.** The `?search=` parameter is proven not
   to work — the control returned zero. BofA and Nomura stay in the needs-a-real-browser bucket.
6. **Does a US/Americas Morgan Stanley Early Insights exist?** The Americas board shows 36 live
   results. Cheap and concrete.
7. **Poll Santander on 09-29.** Prior cycle opened that date.
8. **Finish `les-00008` pair enumeration at Point72, Citi and Stifel.** PGIM is now closed out — two
   externships, no third, no junior sibling — and the probe found five class-of-2028 lookalikes, so
   the method is proven worth running.
9. **Run the reviewer on the Contrary packet**, with the **verbatim resume text layer**, not a
   summary. Attack the 970+/210+ figures and *"live clients"* first.
10. **Fix `sweep.py` defect 7** — read `status: killed` out of `roles/`. Didn't bite today.
11. **Ask Kenneth about Anthropic** (Claude Builder Club closed 09-15): did he submit? **Carried,
    unanswered, fifth pass.**
12. **Decide the `content.py` line 42 wording.** A cold reader read *"sold on a build fee plus a
    monthly retainer"* as a delivering book of business. Ships on ~35 packets. **Kenneth's call.**
